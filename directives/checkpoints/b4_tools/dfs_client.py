#!/usr/bin/env python3
"""B4-0: one authenticated way into DataForSEO, and one definition of "this answered".

WHY A WRAPPER OVER THE GENERATED CLIENT. `dataforseo-client` is generated from the
API spec, so every endpoint takes its own typed request model and every response
comes back wrapped the same way: a top-level envelope carrying `status_code`,
`cost` and a `tasks` list, where the task carries its OWN `status_code` and the
data sits under `tasks[0].result`. Almost every real failure in this API is a 200
at the envelope with a non-20000 status on the task, or a task that succeeded and
returned `result: null`. `unwrap()` below is where that distinction is enforced
once instead of at nine call sites.

WHAT COUNTS AS PROVEN (B4-L24). Not a 200. Not a task that came back. A result
list with at least one row in it, carrying the field the caller actually asked
for. `unwrap()` raises on anything less, which is why the prove script has no
success path that can be reached by an empty answer.

CREDENTIALS. Read from the gitignored repo-root `.env.local` via `ledger.load_env`.
Never printed, never written to a report, never passed on a command line.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import dataforseo_client
from dataforseo_client.api_client import ApiClient
from dataforseo_client.configuration import Configuration

import ledger

SLICE = "B4-0"


class NotProven(RuntimeError):
    """The call returned, but not with real data. Never treated as a pass."""


class EmptyResult(NotProven):
    """The task succeeded and genuinely found nothing.

    This is a FACT ABOUT THE WORLD and may be cached and reported: this domain has
    no organic data, this seed has no suggestions. It is the only failure a caller
    is allowed to write down as an absence.
    """


class ShapeRejected(NotProven):
    """Rows came back, but not carrying the field we asked for. A BUG IN US.

    L38 was about a malformed request cached as "no demand". The same mistake has
    a second form: a caller guesses the wrong `require` field, the shape check
    rejects a perfectly good response, and a broad `except NotProven` writes that
    down as an absence too. The data was there and we mislabelled it. Splitting
    the two exceptions is what stops a `try/except` from erasing the difference,
    because the honest handler for this one is to fix the caller, never to cache.
    """


def client() -> ApiClient:
    env = ledger.load_env()
    user = env.get("DATAFORSEO_USER")
    pwd = env.get("DATAFORSEO_API_PASS")
    if not user or not pwd:
        raise RuntimeError(
            "DATAFORSEO_USER / DATAFORSEO_API_PASS missing from .env.local "
            "(the key was renamed from the DATAFORSRO typo in B4-0)"
        )
    cfg = Configuration(username=user, password=pwd)
    return ApiClient(cfg)


def api(name: str, api_client: ApiClient):
    """`keywords_data` -> KeywordsDataApi(api_client), via the package's lazy loader."""
    cls = getattr(dataforseo_client, name)
    return cls(api_client)


def unwrap(resp, *, endpoint: str, require: str | None = None) -> tuple[list, float]:
    """Return (result rows, envelope cost). Raise unless real data came back."""
    env_status = getattr(resp, "status_code", None)
    if env_status != 20000:
        raise NotProven(
            f"{endpoint}: envelope status {env_status} "
            f"{getattr(resp, 'status_message', '')}"
        )
    cost = float(getattr(resp, "cost", 0.0) or 0.0)
    tasks = getattr(resp, "tasks", None) or []
    if not tasks:
        raise NotProven(f"{endpoint}: envelope ok but no tasks")
    task = tasks[0]
    task_status = getattr(task, "status_code", None)
    if task_status != 20000:
        raise NotProven(
            f"{endpoint}: task status {task_status} "
            f"{getattr(task, 'status_message', '')}"
        )
    result = getattr(task, "result", None)
    if not result:
        raise EmptyResult(f"{endpoint}: task succeeded but result is empty")
    if require is not None:
        first = result[0]
        val = getattr(first, require, None)
        if val is None:
            raise ShapeRejected(
                f"{endpoint}: result rows carry no {require!r} — "
                "a shape we cannot call proven"
            )
    return result, cost


def paid_call(fn, *, endpoint: str, api_name: str, est_usd: float,
              require: str | None = None, note: str = "",
              slice_id: str | None = None):
    """Reserve against the cap, call, unwrap, record the cost DataForSEO reported.

    `slice_id` names the slice the spend belongs to, and therefore WHICH CAP is
    enforced. It defaulted to B4-0 when this module was written for one slice; a
    caller in another slice then silently billed its calls to B4-0's cap, which
    is both the wrong ledger row and the wrong ceiling. Callers pass their own.
    """
    sid = slice_id or SLICE
    ledger.reserve(sid, est_usd)
    resp = fn()
    try:
        result, cost = unwrap(resp, endpoint=endpoint, require=require)
    except NotProven:
        # THE MONEY LEFT THE ACCOUNT WHETHER OR NOT THE SHAPE WAS WHAT WE EXPECTED.
        # Recording only on the success path made the ledger under-report real
        # spend the first time a `require` guess was wrong (L40). The cap is only
        # a cap if it counts the calls that disappointed us too.
        ledger.record(sid, api_name, endpoint,
                      float(getattr(resp, "cost", 0.0) or 0.0),
                      ledger.MEASURED, f"{note} [REJECTED BY unwrap, still billed]",
                      rows=0)
        raise
    ledger.record(sid, api_name, endpoint, cost, ledger.MEASURED, note,
                  rows=len(result))
    return result, cost


# ---------------------------------------------------------------------------
# The raw path, and the two reasons it exists.
#
# 1. THE GENERATED CLIENT CANNOT PARSE A REAL on_page/summary RESPONSE.
#    `PageMetrics.onpage_score` is typed `int` in dataforseo-client 2.1.7, and the
#    API returns a float (92.98 on the first real crawl we ran). Pydantic rejects
#    it, so the call raises AFTER a perfectly good HTTP 200. The typed client is
#    still the right route everywhere it works; for this endpoint it cannot be.
#
# 2. 40104 IS TRANSIENT WHILE ACCOUNT VERIFICATION PROPAGATES.
#    Measured on 22-09-2026, minutes after verification: the same GET to the same
#    url returned 20000 on 2 of 8 attempts and 40104 on the other 6. The flag had
#    reached some nodes in their fleet and not others. Retrying a "verify your
#    account" error is normally wrong, which is why this retry is bounded, is
#    logged every time it fires, and gives up with the real message rather than
#    pretending the call worked.
# ---------------------------------------------------------------------------

import base64  # noqa: E402
import json  # noqa: E402
import time  # noqa: E402
import urllib.error  # noqa: E402
import urllib.request  # noqa: E402

API_ROOT = "https://api.dataforseo.com/v3"


def _basic_auth() -> str:
    env = ledger.load_env()
    pair = f"{env['DATAFORSEO_USER']}:{env['DATAFORSEO_API_PASS']}"
    return base64.b64encode(pair.encode()).decode()


def raw(path: str, payload: list | None = None, *, attempts: int = 8,
        backoff_s: float = 6.0, quiet: bool = False) -> dict:
    """GET or POST a v3 path and return the parsed envelope, retrying 40104 only."""
    auth = _basic_auth()
    data = json.dumps(payload).encode() if payload is not None else None
    last = ""
    for i in range(attempts):
        req = urllib.request.Request(
            f"{API_ROOT}/{path.lstrip('/')}", data=data,
            method="POST" if data else "GET",
            headers={"Authorization": f"Basic {auth}",
                     "Content-Type": "application/json"},
        )
        try:
            with urllib.request.urlopen(req, timeout=120) as resp:
                return json.load(resp)
        except urllib.error.HTTPError as e:
            body = e.read().decode(errors="replace")
            try:
                status = json.loads(body).get("status_code")
            except Exception:  # noqa: BLE001
                status = None
            last = f"HTTP {e.code} status {status}: {body[:200]}"
            if status != 40104:
                raise NotProven(f"{path}: {last}") from None
            if not quiet:
                print(f"    40104 on attempt {i + 1}/{attempts}, "
                      "account verification still propagating, retrying")
            time.sleep(backoff_s)
    raise NotProven(f"{path}: {last}")


def unwrap_dict(env: dict, *, endpoint: str, require: str | None = None) -> tuple[list, float]:
    """`unwrap()` for the raw/JSON path: same three checks, on plain dicts.

    The typed client parses responses into pydantic models whose numeric types are
    sometimes wrong (L36: `onpage_score` typed int, API returns 92.98). Keyword
    results carry far more numeric fields than On-Page does, so the harvest reads
    plain JSON instead and this is where its envelope, task and result are checked.
    Identical bar to `unwrap()`: rows exist AND carry the field the caller asked for.
    """
    env_status = env.get("status_code")
    if env_status != 20000:
        raise NotProven(
            f"{endpoint}: envelope status {env_status} {env.get('status_message', '')}"
        )
    cost = float(env.get("cost") or 0.0)
    tasks = env.get("tasks") or []
    if not tasks:
        raise NotProven(f"{endpoint}: envelope ok but no tasks")
    task = tasks[0]
    if task.get("status_code") != 20000:
        raise NotProven(
            f"{endpoint}: task status {task.get('status_code')} "
            f"{task.get('status_message', '')}"
        )
    result = task.get("result") or []
    if not result:
        raise EmptyResult(f"{endpoint}: task succeeded but result is empty")
    if require is not None and result[0].get(require) is None:
        raise ShapeRejected(
            f"{endpoint}: result rows carry no {require!r} - a shape we cannot call proven"
        )
    return result, cost


def paid_raw(path: str, payload: list, *, api_name: str, est_usd: float,
             require: str | None = None, note: str = "",
             slice_id: str | None = None,
             on_envelope=None) -> tuple[list, float]:
    """`paid_call()` over the raw JSON path: reserve, POST, unwrap_dict, record.

    `on_envelope` is handed the parsed envelope BEFORE the shape check. Pass a
    cache-writer here: an endpoint whose result nests one level deeper than you
    guessed will raise on `require`, and without this hook the only copy of a
    response you have already paid for is gone (L40). Caching first makes a wrong
    guess free to correct.
    """
    sid = slice_id or SLICE
    ledger.reserve(sid, est_usd)
    env = raw(path, payload)
    if on_envelope is not None:
        on_envelope(env)
    try:
        result, cost = unwrap_dict(env, endpoint=path, require=require)
    except NotProven:
        # Billed regardless. See the note in `paid_call` above.
        ledger.record(sid, api_name, path, float(env.get("cost") or 0.0),
                      ledger.MEASURED, f"{note} [REJECTED BY unwrap, still billed]",
                      rows=0)
        raise
    ledger.record(sid, api_name, path, cost, ledger.MEASURED, note, rows=len(result))
    return result, cost
