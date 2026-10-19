#!/bin/bash
# L-2: 3 rounds x (nl mobile, pro mobile, nl desktop, pro desktop), one log, same hour (L-A18).
T=$(cd "$(dirname "$0")" && pwd); OUT=$T/psi; LOG=$OUT/runs.jsonl; mkdir -p $OUT
for r in 1 2 3; do
  for form in mobile desktop; do
    for site in nl pro; do
      u="https%3A%2F%2Fspandesign.$site%2F"
      echo "== round $r $site $form $(date -u +%H:%M:%S)"
      uv run --no-project --with websockets python3 $T/psi_run.py \
        "https://pagespeed.web.dev/report?url=$u&form_factor=$form" \
        $OUT/${site}_${form}_r$r.png 9450 $LOG $site $form $r || echo "   FAILED (exit $?)"
      sleep 5
    done
  done
done
echo "== done $(date -u +%H:%M:%S)"
