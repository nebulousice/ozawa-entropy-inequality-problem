#!/usr/bin/env bash
# OZ2 certificates (Ozawa's question (ii), OWR 22/2018, Problem (5)): run both implementations of every
# item, archive their outputs with tool versions, and compare their decisions item by item.
#
#   pair P1  : oz2_p1.py  (A, python-flint) / oz2_p1_x.py  (B, fractions)  -- Theorem A table, OZ2-6
#   pair N12 : oz2_n12.py (A, python-flint) / oz2_n12_x.py (B, fractions)  -- N1 (OZ2-13), N2 (OZ2-12)
#
# Usage (from anywhere):  bash targets/ozawa-owr-5ii/cert/run_cert.sh [<out-dir>]
#   <out-dir>  default: targets/ozawa-owr-5ii/cert/out (the archived run). None of the output files
#              below may exist there yet (subfolders holding earlier archived runs are allowed), so an
#              archived output is never overwritten. Reviewers: pass a folder in your own work directory.
#   PREV_RUN   (env) a folder holding an earlier archived run of pair P1; default
#              cert/out/20261128T193353Z. If it exists, the bodies (everything after the 7-line run
#              header) of oz2_p1.out and oz2_p1_x.out must be byte-identical to it.
#
# Writes to <out-dir>:
#   oz2_p1.out, oz2_p1_x.out, oz2_n12.out, oz2_n12_x.out   full stdout+stderr, each with its run header
#   versions.txt         date, commit, platform, python / python-flint versions, sha256 of every script
#   compare.txt          the DECISION lines of A and B side by side for each pair, and the verdict
#   reproduce_prev.txt   body comparison of pair P1 against PREV_RUN
# Exit 0 iff all four scripts exit 0 (PASS), the DECISION lists of each pair are identical, and (when
# PREV_RUN exists) pair P1 reproduces the earlier run unchanged.
set -uo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
out="${1:-$here/out}"
prev="${PREV_RUN:-$here/out/20261128T193353Z}"
outs="oz2_p1.out oz2_p1_x.out oz2_n12.out oz2_n12_x.out versions.txt compare.txt reproduce_prev.txt"
for f in $outs; do
  if [ -e "$out/$f" ]; then echo "run_cert.sh: refusing to overwrite $out/$f" >&2; exit 2; fi
done
mkdir -p "$out"
out="$(cd "$out" && pwd)"
PY="${PYTHON:-python}"

{
  echo "run_cert.sh: OZ2-P1 + N1/N2"
  echo "date    : $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "commit  : $(git -C "$here" rev-parse HEAD 2>/dev/null || echo unknown)"
  echo "cert dir status (git status --porcelain):"
  git -C "$here" status --porcelain -- . 2>/dev/null | sed 's/^/  /'
  echo "platform: $(uname -a)"
  echo "python  : $("$PY" -c 'import sys; print(sys.version.replace(chr(10), " "))')"
  echo "flint   : $("$PY" -c 'import flint; print("python-flint", flint.__version__)' 2>&1)"
  echo "bash    : $BASH_VERSION"
  for f in oz2_p1.py oz2_p1_x.py oz2_n12.py oz2_n12_x.py run_cert.sh; do
    echo "sha256  : $(sha256sum "$here/$f" | cut -d' ' -f1)  $f"
  done
} > "$out/versions.txt"

cd "$here"
declare -A rc
for s in oz2_p1 oz2_p1_x oz2_n12 oz2_n12_x; do
  t0=$(date +%s)
  "$PY" "$s.py" > "$out/$s.out" 2>&1; rc[$s]=$?
  t1=$(date +%s)
  echo "exit code $s: ${rc[$s]} ; wall time $((t1-t0))s" >> "$out/versions.txt"
done

allsame=1
: > "$out/compare.txt"
for pair in "oz2_p1 oz2_p1_x" "oz2_n12 oz2_n12_x"; do
  set -- $pair; a=$1; b=$2
  grep '^DECISION ' "$out/$a.out" | tr -d '\r' > "$out/.dA"
  grep '^DECISION ' "$out/$b.out" | tr -d '\r' > "$out/.dB"
  na=$(wc -l < "$out/.dA"); nb=$(wc -l < "$out/.dB")
  {
    echo "== pair $a / $b"
    echo "A: $(tail -n 1 "$out/$a.out" | tr -d '\r') (exit ${rc[$a]}), $na decisions"
    echo "B: $(tail -n 1 "$out/$b.out" | tr -d '\r') (exit ${rc[$b]}), $nb decisions"
    echo
    paste -d'|' "$out/.dA" "$out/.dB" | awk -F'|' '{split($1,a," "); split($2,b," ");
        printf "%-30s A=%-13s B=%-13s %s\n", a[2], a[3], b[3], ((a[2]==b[2] && a[3]==b[3]) ? "agree" : "DISAGREE")}'
    echo
    if [ "$na" -gt 0 ] && cmp -s "$out/.dA" "$out/.dB"; then echo "DECISIONS IDENTICAL ($a / $b)"; else echo "DECISIONS DIFFER ($a / $b)"; fi
    echo
  } >> "$out/compare.txt"
  grep -q "^DECISIONS IDENTICAL ($a / $b)$" "$out/compare.txt" || allsame=0
done
rm -f "$out/.dA" "$out/.dB"

repro=1
{
  echo "Reproduction of pair P1 against PREV_RUN = $prev"
  if [ -d "$prev" ]; then
    for s in oz2_p1 oz2_p1_x; do
      if cmp -s <(tail -n +8 "$prev/$s.out" | tr -d '\r') <(tail -n +8 "$out/$s.out" | tr -d '\r'); then
        echo "  $s.out: body (after the 7-line header) IDENTICAL to $prev/$s.out"
      else
        echo "  $s.out: body DIFFERS from $prev/$s.out:"
        diff <(tail -n +8 "$prev/$s.out" | tr -d '\r') <(tail -n +8 "$out/$s.out" | tr -d '\r') | sed 's/^/    /'
        repro=0
      fi
    done
  else
    echo "  PREV_RUN not found: comparison skipped"
  fi
  echo "REPRODUCED=$repro"
} > "$out/reproduce_prev.txt"

ok=1
for s in oz2_p1 oz2_p1_x oz2_n12 oz2_n12_x; do [ "${rc[$s]}" -eq 0 ] || ok=0; done
if [ "$ok" -eq 1 ] && [ "$allsame" -eq 1 ] && [ "$repro" -eq 1 ]; then
  echo "PASS" | tee -a "$out/compare.txt"; exit 0
else
  echo "FAIL" | tee -a "$out/compare.txt"; exit 1
fi
