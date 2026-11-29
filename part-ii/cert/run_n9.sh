#!/usr/bin/env bash
# OZ2 item N9 (PROOF.md section 9 item N9; reviews/R2-response.md "For the certifier"): run both
# implementations, archive their outputs with tool versions, and compare them line by line.
#
#   pair N9  : oz2_n9.py (A, python-flint/Arb, Kraus form) / oz2_n9_x.py (B, Fraction + sympy, Choi LDL, artanh and exact power comparisons)
#
# Usage (from anywhere):  bash targets/ozawa-owr-5ii/cert/run_n9.sh [<out-dir>]
#   <out-dir>  default: targets/ozawa-owr-5ii/cert/out. None of the four output files below may exist
#              there yet, so an archived output is never overwritten. Reviewers: pass a folder in your
#              own work directory. run_cert.sh (P1, N12) and run_n48.sh (N48) are separate and unchanged.
#
# Writes to <out-dir>:
#   oz2_n9.out, oz2_n9_x.out   full stdout+stderr of each script (each begins with its own run header:
#                                command, UTC date, commit, script sha256, python and library versions)
#   versions_n9.txt             date, commit, platform, python / python-flint / sympy versions, sha256 of
#                                the three files, exit codes and wall times
#   compare_n9.txt              the DECISION lines of A and B side by side, then a full comparison of every
#                                DECISION / VALUE / RULE / FACT line (FACT lines without their trailing
#                                "   [method]" note, which names the method and differs by design)
# Exit 0 iff both scripts exit 0 (PASS) and the compared lines of A and B are identical.
# All files are written with LF line endings (the scripts set newline="\n" on stdout).
set -uo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
out="${1:-$here/out}"
outs="oz2_n9.out oz2_n9_x.out versions_n9.txt compare_n9.txt"
for f in $outs; do
  if [ -e "$out/$f" ]; then echo "run_n9.sh: refusing to overwrite $out/$f" >&2; exit 2; fi
done
mkdir -p "$out"
out="$(cd "$out" && pwd)"
PY="${PYTHON:-python}"

{
  echo "run_n9.sh: OZ2 item N9"
  echo "date    : $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "commit  : $(git -C "$here" rev-parse HEAD 2>/dev/null || echo unknown)"
  echo "cert dir status (git status --porcelain):"
  git -C "$here" status --porcelain -- . 2>/dev/null | sed 's/^/  /'
  echo "platform: $(uname -a)"
  echo "python  : $("$PY" -c 'import sys; print(sys.version.replace(chr(10), " "))')"
  echo "flint   : $("$PY" -c 'import flint; print("python-flint", flint.__version__)' 2>&1)"
  echo "sympy   : $("$PY" -c 'import sympy, mpmath; print("sympy", sympy.__version__, "/ mpmath", mpmath.__version__)' 2>&1)"
  echo "bash    : $BASH_VERSION"
  for f in oz2_n9.py oz2_n9_x.py run_n9.sh; do
    echo "sha256  : $(sha256sum "$here/$f" | cut -d' ' -f1)  $f"
  done
} > "$out/versions_n9.txt"

cd "$here"
declare -A rc
for s in oz2_n9 oz2_n9_x; do
  t0=$(date +%s)
  "$PY" "$s.py" > "$out/$s.out" 2>&1; rc[$s]=$?
  t1=$(date +%s)
  echo "exit code $s: ${rc[$s]} ; wall time $((t1-t0))s" >> "$out/versions_n9.txt"
done

sel() { grep -E '^(DECISION|VALUE|RULE|FACT) ' "$1" | tr -d '\r' | sed 's/   \[.*$//'; }
sel "$out/oz2_n9.out" > "$out/.lA"; sel "$out/oz2_n9_x.out" > "$out/.lB"
grep '^DECISION ' "$out/.lA" > "$out/.dA"; grep '^DECISION ' "$out/.lB" > "$out/.dB"
same=0
{
  echo "== pair oz2_n9 / oz2_n9_x"
  echo "A: $(tail -n 1 "$out/oz2_n9.out" | tr -d '\r') (exit ${rc[oz2_n9]}), $(wc -l < "$out/.dA") decisions, $(wc -l < "$out/.lA") compared lines"
  echo "B: $(tail -n 1 "$out/oz2_n9_x.out" | tr -d '\r') (exit ${rc[oz2_n9_x]}), $(wc -l < "$out/.dB") decisions, $(wc -l < "$out/.lB") compared lines"
  echo
  paste -d'|' "$out/.dA" "$out/.dB" | awk -F'|' '{na=split($1,a," "); nb=split($2,b," ");
      printf "%-44s A=%-18s B=%-18s %s\n", a[2], a[3], b[3], ((a[2]==b[2] && a[3]==b[3]) ? "agree" : "DISAGREE")}'
  echo
  if [ -s "$out/.lA" ] && cmp -s "$out/.lA" "$out/.lB"; then
    echo "ALL COMPARED LINES IDENTICAL (DECISION, VALUE, RULE, FACT)"; same=1
  else
    echo "COMPARED LINES DIFFER:"; diff "$out/.lA" "$out/.lB" | sed 's/^/  /'
  fi
  echo
} > "$out/compare_n9.txt"
rm -f "$out/.lA" "$out/.lB" "$out/.dA" "$out/.dB"

if [ "${rc[oz2_n9]}" -eq 0 ] && [ "${rc[oz2_n9_x]}" -eq 0 ] && [ "$same" -eq 1 ]; then
  echo "PASS" | tee -a "$out/compare_n9.txt"; exit 0
else
  echo "FAIL" | tee -a "$out/compare_n9.txt"; exit 1
fi
