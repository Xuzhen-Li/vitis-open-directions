#!/usr/bin/env bash
# Preflight gate. Run from the project root: bash scripts/00_preflight.sh reference.fa
set -euo pipefail

REF="${1:?usage: bash scripts/00_preflight.sh reference.fa}"
OUT="results/00_preflight"
mkdir -p "$OUT" logs

if [ -e "$OUT/GATE_PASSED.json" ] || [ -e "$OUT/STOP_TRIGGERED.md" ]; then
  echo "A gate decision already exists in $OUT. Start a new run directory." >&2
  exit 2
fi

for f in PREREGISTRATION.md config/manifest.yaml config/gates.yaml config/stop_rules.yaml config/LOCK.sha256; do
  [ -s "$f" ] || { echo "Missing $f" >&2; exit 2; }
done

sha256sum -c config/LOCK.sha256

if grep -q "LOCK_BEFORE_RUN" config/manifest.yaml; then
  echo "manifest.yaml still has LOCK_BEFORE_RUN placeholders" >&2
  exit 2
fi

EXPECTED=$(grep -E '^  sha256_fasta:' config/manifest.yaml | cut -d'"' -f2)
ACTUAL=$(sha256sum "$REF" | cut -d' ' -f1)
if [ "$EXPECTED" != "$ACTUAL" ]; then
  echo "Reference sha256 mismatch" >&2
  exit 2
fi

python3 scripts/00_check_prereg_gate.py \
  --gates config/gates.yaml \
  --metrics "$OUT/pilot_metrics.json" \
  --out "$OUT"

test -f "$OUT/GATE_PASSED.json"
echo "Preflight passed."
