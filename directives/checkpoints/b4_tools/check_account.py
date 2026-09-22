#!/usr/bin/env python3
"""B4-0 step 1: does the account authenticate, and is it funded? Costs nothing.

`appendix/user_data` is free. Running it first means a credential problem surfaces
before a single paid call, and it prints the balance, which is the independent
check on B4-L24's "funded with USD 50".
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from dfs_client import api, client  # noqa: E402

with client() as c:
    resp = api("AppendixApi", c).user_data()

if resp.status_code != 20000:
    print(f"FAIL  auth: {resp.status_code} {resp.status_message}")
    raise SystemExit(1)

d = resp.tasks[0].result[0]
print("PASS  authenticated to DataForSEO")
print(f"  login        {d.login}")
print(f"  balance USD  {d.money.balance}")
print(f"  total spent  USD {d.money.total}")
print(f"  limits/day   USD {d.money.limits.day.total}")
