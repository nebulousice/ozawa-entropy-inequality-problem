#!/usr/bin/env bash
# Reproduce both OZ-1 certificates from a fresh clone of this repo at HEAD and compare them with the
# archived outputs. The archived outputs cert/OZ-1.out and cert/OZ-1_x.out are never written.
#
# Usage: bash targets/ozawa-entropy-variation/cert/run_cert.sh <empty-scratch-dir> [<out-dir>]
#   <scratch-dir>  where the fresh clone is made (its subdirectory clone/ is replaced)
#   <out-dir>      where this reproduction is written; default cert/rerun/<UTC timestamp>/.
#                  It must not exist yet, so no earlier output (archived or rerun) is ever overwritten.
#
# REVIEWERS AND ANYONE OTHER THAN THE CERTIFIER: always pass BOTH arguments, and put both inside
# your own work folder, so that nothing is written under cert/ (in particular not under cert/rerun/,
# which holds only the reproductions recorded in cert/CERT.md). For example, from the repo root:
#   bash targets/ozawa-entropy-variation/cert/run_cert.sh \
#     targets/ozawa-entropy-variation/reviews/R4-checker-work/scratch \
#     targets/ozawa-entropy-variation/reviews/R4-checker-work/rerun
# The default <out-dir> (cert/rerun/<UTC timestamp>/) is for a recorded reproduction only.
#
# Writes to <out-dir>:
#   OZ-1.out, OZ-1_x.out  full output of each script, with the run header (as in the archived files)
#   versions.txt          date, commit, tool versions, script and archive sha256
#   compare.txt           body comparison with the archived cert/OZ-1.out and cert/OZ-1_x.out
# Exit code 0 iff both scripts exit 0, both bodies are identical to the archived bodies, and the
# archived outputs have the same sha256 before and after the run.
#
# Body of an output = its text with CR removed and the run-specific lines removed: lines starting
# "run_cert.sh:", "command :", "cwd     :", "date    :", "commit  :", "script  :", "python  :",
# "flint   :". What is left runs from the first data line to the PASS/FAIL line. The removed lines
# are still in the .out files, and the versions are also in versions.txt.
#
# The cert scripts are copied into the clone only if they are not committed at HEAD (each script
# prints its own sha256, so every output identifies the exact script text that ran).
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
repo="$(cd "$here/../../.." && pwd)"
scratch="${1:?usage: run_cert.sh <empty-scratch-dir> [<out-dir>]  (reviewers: pass both, inside your own work folder)}"
rel="targets/ozawa-entropy-variation/cert"
ids="OZ-1 OZ-1_x"
stamp="$(date -u +%Y%m%dT%H%M%SZ)"
out="${2:-$here/rerun/$stamp}"
if [ -e "$out" ]; then
  echo "run_cert.sh: $out already exists; refusing to write into it (choose a new directory)" >&2
  exit 2
fi
mkdir -p "$out"
out="$(cd "$out" && pwd)"

archive_hashes() { (cd "$here" && sha256sum OZ-1.out OZ-1_x.out); }
before="$(archive_hashes)"

commit="$(git -C "$repo" rev-parse HEAD)"
mkdir -p "$scratch"
rm -rf "$scratch/clone"
git clone --quiet --no-hardlinks "$repo" "$scratch/clone"
git -C "$scratch/clone" checkout --quiet "$commit"
mkdir -p "$scratch/clone/$rel"
for id in $ids; do
  [ -f "$scratch/clone/$rel/$id.py" ] || cp "$here/$id.py" "$scratch/clone/$rel/$id.py"
done

{
  echo "date (UTC)  : $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "repo        : $repo"
  echo "commit      : $commit"
  echo "clone       : $scratch/clone"
  echo "out-dir     : $out"
  echo "uname       : $(uname -a)"
  echo "bash        : $(bash --version | head -n 1)"
  echo "git         : $(git --version)"
  echo "python      : $(python -I -c 'import sys, platform; print(sys.version.split()[0], platform.platform())')"
  echo "python-flint: $(python -I -c 'import flint; print(flint.__version__)' 2>/dev/null || echo 'not installed')"
  echo "scripts run (sha256 of the files in the clone; the CRLF/LF form depends on git's checkout settings):"
  (cd "$scratch/clone/$rel" && sha256sum OZ-1.py OZ-1_x.py | sed 's/^/  /')
  echo "archived outputs before the run (sha256):"
  echo "$before" | sed 's/^/  /'
} > "$out/versions.txt"

cd "$scratch/clone"
for id in $ids; do
  {
    echo "run_cert.sh: fresh clone of $repo at commit $commit in $scratch/clone"
    echo "run_cert.sh: invoking: python -I $rel/$id.py"
    start=$(date +%s.%N)
    set +e
    python -I "$rel/$id.py"
    rc=$?
    set -e
    end=$(date +%s.%N)
    echo "run_cert.sh: exit code $rc, wall time $(python -I -c "import sys;print(round(float(sys.argv[2])-float(sys.argv[1]),2))" "$start" "$end") s"
  } 2>&1 | tee "$out/$id.out"
done

body() { tr -d '\r' < "$1" | grep -Ev '^(run_cert\.sh:|command +:|cwd +:|date +:|commit +:|script +:|python +:|flint +:)' || true; }

status=0
{
  echo "Body comparison of this reproduction with the archived outputs in $here"
  echo "(body = CR removed; lines starting run_cert.sh:, command, cwd, date, commit, script, python, flint removed)"
  echo
  for id in $ids; do
    new="$out/$id.out"; old="$here/$id.out"
    if grep -q '^run_cert.sh: exit code 0,' "$new"; then rcmsg="exit code 0"; else rcmsg="NONZERO EXIT"; status=1; fi
    nb="$(body "$new" | wc -l)"; ob="$(body "$old" | wc -l)"
    if cmp -s <(body "$old") <(body "$new"); then
      echo "$id: $rcmsg; body IDENTICAL to archived $id.out ($nb lines; PASS line: $(body "$new" | grep -E '^(PASS|FAIL)' | head -n 1))"
    else
      echo "$id: $rcmsg; body DIFFERS from archived $id.out (new $nb lines, archived $ob lines). diff archived -> new:"
      diff <(body "$old") <(body "$new") || true
      status=1
    fi
  done
  after="$(archive_hashes)"
  echo
  if [ "$before" = "$after" ]; then
    echo "archived outputs unchanged (sha256 before = after):"
  else
    echo "ERROR: archived outputs changed during the run. before:"; echo "$before"; echo "after:"
    status=1
  fi
  echo "$after" | sed 's/^/  /'
  echo
  if [ "$status" -eq 0 ]; then echo "REPRODUCED: both certificates PASS with bodies identical to the archive"; else echo "NOT REPRODUCED"; fi
} | tee "$out/compare.txt"
grep -q '^REPRODUCED:' "$out/compare.txt"
