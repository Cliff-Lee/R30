#!/usr/bin/env bash
set -euo pipefail
ROOT=$(cd "$(dirname "$0")/.." && pwd)
RDIR="$ROOT/data/R_to36"
BIN="$ROOT/bin/extract_joint_records"
OUT="$ROOT/data/records_all"
for K in $(seq 17 36); do
  "$BIN" "$RDIR" "$K" "$OUT/K${K}.json" 10 2>> "$OUT/run.log"
done
