#!/usr/bin/env bash
# Runs r3_exact_check.py (ONE implementation; an exact check of hand-proof steps; NOT a certificate)
# and writes <out-dir>/r3_exact_check.out: six header lines (prefixed #), the script's stdout and
# stderr with CR removed, and a trailer with the exit code.
#
# Usage (from anywhere):  bash targets/ozawa-owr-5ii/cert/r3/run_r3.sh [<out-dir>]
#   <out-dir>  default: targets/ozawa-owr-5ii/cert/r3. If <out-dir>/r3_exact_check.out exists the
#              script refuses to run, so an archived output is never overwritten. Reviewers: pass a
#              folder in your own work directory. Archived runs: one dated folder per run in cert/r3/.
# Exit code: that of r3_exact_check.py (0 iff RESULT PASS); 2 if it refused to overwrite.
set -u
here="$(cd "$(dirname "$0")" && pwd)"
S="$here/r3_exact_check.py"
W="$here/run_r3.sh"
out="${1:-$here}"
if [ -e "$out/r3_exact_check.out" ]; then
  echo "run_r3.sh: refusing to overwrite $out/r3_exact_check.out" >&2; exit 2
fi
mkdir -p "$out"
O="$(cd "$out" && pwd)/r3_exact_check.out"
PY="${PYTHON:-python}"
st() { if git -C "$here" diff --quiet HEAD -- "$1" 2>/dev/null && git -C "$here" ls-files --error-unmatch "$1" >/dev/null 2>&1; then echo committed; else echo uncommitted; fi; }
{
  echo "# r3_exact_check.py, run $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "# $("$PY" --version 2>&1); platform $(uname -srm)"
  echo "# sha256(r3_exact_check.py, LF) $(tr -d '\r' < "$S" | sha256sum | cut -d' ' -f1) ($(st "$S"))"
  echo "# sha256(run_r3.sh, LF) $(tr -d '\r' < "$W" | sha256sum | cut -d' ' -f1) ($(st "$W"))"
  echo "# repo HEAD $(git -C "$here" rev-parse HEAD 2>/dev/null || echo unknown)"
  echo "# ONE implementation (fractions, integers); exact check of hand-proof steps; NOT a certificate"
} > "$O"
"$PY" -I "$S" 2>&1 | tr -d '\r' >> "$O"
rc=${PIPESTATUS[0]}
echo "# exit code $rc" >> "$O"
exit $rc
