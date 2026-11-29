#!/usr/bin/env bash
# Run the W10 certificates (W10.py, Arb; W10_x.py, pure Fraction) for the base-10 witnesses
# W10a, W10b, W10c of PROOF.md section 11, either to make the archive or to reproduce it.
#
# Usage (from anywhere):
#   bash targets/ozawa-entropy-variation/cert/run_w10.sh archive
#       Runs both scripts from this working copy and writes the archive to cert/W10-20261128/
#       (W10.out, W10_x.out, versions.txt). Refuses if that folder exists, so the archive is
#       written once and never overwritten.
#   bash targets/ozawa-entropy-variation/cert/run_w10.sh rerun <scratch-dir> [<out-dir>]
#       Clones this repo at HEAD into <scratch-dir>/clone (replaced), copies W10.py and W10_x.py in
#       if they are not committed at HEAD, runs both there, writes W10.out, W10_x.out,
#       versions.txt and compare.txt to <out-dir> (default cert/W10-20261128/rerun-<UTC stamp>/;
#       must not exist), and compares the output bodies with the archive.
#       REVIEWERS: pass both directories, inside your own work folder, so nothing is written
#       under cert/.
#
# Body of an output = its text with CR removed and the run-specific lines removed: lines starting
# "run_w10.sh:", "command :", "cwd     :", "date    :", "commit  :", "script  :", "python  :",
# "flint   :". The rerun exits 0 iff both scripts exit 0, both bodies are identical to the archived
# bodies, and the archived outputs have the same sha256 before and after the run.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
repo="$(cd "$here/../../.." && pwd)"
rel="targets/ozawa-entropy-variation/cert"
arch="$here/W10-20261128"
ids="W10 W10_x"
mode="${1:?usage: run_w10.sh archive | run_w10.sh rerun <scratch-dir> [<out-dir>]}"
stamp="$(date -u +%Y%m%dT%H%M%SZ)"
commit="$(git -C "$repo" rev-parse HEAD)"

hashes() {  # $1 = directory holding the scripts
  for id in $ids; do
    f="$1/$id.py"
    echo "  $id.py: sha256 (file as run) $(sha256sum < "$f" | cut -d' ' -f1)"
    echo "  $id.py: sha256 (LF form)     $(tr -d '\r' < "$f" | sha256sum | cut -d' ' -f1)"
    echo "  $id.py: git blob (LF form)   $(tr -d '\r' < "$f" | git hash-object --stdin)"
  done
}

versions() {  # $1 = out dir, $2 = script dir, $3 = where
  {
    echo "date (UTC)  : $(date -u +%Y-%m-%dT%H:%M:%SZ)"
    echo "mode        : $mode"
    echo "repo        : $repo"
    echo "base commit : $commit"
    echo "ran in      : $3"
    echo "out-dir     : $1"
    echo "uname       : $(uname -a)"
    echo "bash        : $(bash --version | head -n 1)"
    echo "git         : $(git --version)"
    echo "python      : $(python -I -c 'import sys, platform; print(sys.version.split()[0], platform.platform())')"
    echo "python-flint: $(python -I -c 'import flint; print(flint.__version__)' 2>/dev/null || echo 'not installed')"
    echo "scripts run:"
    hashes "$2"
    echo "run script run_w10.sh: sha256 (LF form) $(tr -d '\r' < "$here/run_w10.sh" | sha256sum | cut -d' ' -f1)"
  } > "$1/versions.txt"
}

runall() {  # $1 = out dir, $2 = script path prefix (relative to cwd), $3 = description
  for id in $ids; do
    {
      echo "run_w10.sh: $3"
      echo "run_w10.sh: invoking: python -I $2/$id.py"
      start=$(date +%s.%N)
      set +e
      python -I "$2/$id.py"
      rc=$?
      set -e
      end=$(date +%s.%N)
      echo "run_w10.sh: exit code $rc, wall time $(python -I -c "import sys;print(round(float(sys.argv[2])-float(sys.argv[1]),2))" "$start" "$end") s"
    } 2>&1 | tr -d '\r' > "$1/$id.out"
    cat "$1/$id.out"
  done
}

body() { tr -d '\r' < "$1" | grep -Ev '^(run_w10\.sh:|command +:|cwd +:|date +:|commit +:|script +:|python +:|flint +:)' || true; }

case "$mode" in
  archive)
    if [ -e "$arch" ]; then echo "run_w10.sh: $arch exists; refusing to overwrite the archive" >&2; exit 2; fi
    mkdir -p "$arch"
    versions "$arch" "$here" "working copy $repo"
    cd "$repo"
    runall "$arch" "$rel" "working copy $repo at base commit $commit (W10 scripts not committed)"
    for id in $ids; do grep -q '^run_w10.sh: exit code 0,' "$arch/$id.out" || { echo "NONZERO EXIT in $id"; exit 1; }; done
    echo "run_w10.sh: archive written to $arch"
    ;;
  rerun)
    scratch="${2:?usage: run_w10.sh rerun <scratch-dir> [<out-dir>]}"
    out="${3:-$arch/rerun-$stamp}"
    if [ -e "$out" ]; then echo "run_w10.sh: $out exists; refusing to write into it" >&2; exit 2; fi
    [ -f "$arch/W10.out" ] && [ -f "$arch/W10_x.out" ] || { echo "run_w10.sh: no archive in $arch" >&2; exit 2; }
    mkdir -p "$out"; out="$(cd "$out" && pwd)"
    ahash() { (cd "$arch" && sha256sum W10.out W10_x.out); }
    before="$(ahash)"
    mkdir -p "$scratch"; rm -rf "$scratch/clone"
    git clone --quiet --no-hardlinks "$repo" "$scratch/clone"
    git -C "$scratch/clone" checkout --quiet "$commit"
    mkdir -p "$scratch/clone/$rel"
    for id in $ids; do
      [ -f "$scratch/clone/$rel/$id.py" ] || cp "$here/$id.py" "$scratch/clone/$rel/$id.py"
    done
    versions "$out" "$scratch/clone/$rel" "fresh clone $scratch/clone"
    cd "$scratch/clone"
    runall "$out" "$rel" "fresh clone of $repo at commit $commit in $scratch/clone (W10 scripts copied in if not committed)"
    status=0
    {
      echo "Body comparison of this reproduction with the archive $arch"
      echo "(body = CR removed; lines starting run_w10.sh:, command, cwd, date, commit, script, python, flint removed)"
      echo
      for id in $ids; do
        new="$out/$id.out"; old="$arch/$id.out"
        if grep -q '^run_w10.sh: exit code 0,' "$new"; then rcmsg="exit code 0"; else rcmsg="NONZERO EXIT"; status=1; fi
        if cmp -s <(body "$old") <(body "$new"); then
          echo "$id: $rcmsg; body IDENTICAL to archived $id.out ($(body "$new" | wc -l) lines; PASS line: $(body "$new" | grep -E '^(PASS|FAIL)' | head -n 1))"
        else
          echo "$id: $rcmsg; body DIFFERS from archived $id.out. diff archived -> new:"
          diff <(body "$old") <(body "$new") || true
          status=1
        fi
      done
      after="$(ahash)"
      echo
      if [ "$before" = "$after" ]; then echo "archived outputs unchanged (sha256 before = after):"; else echo "ERROR: archived outputs changed during the run"; status=1; fi
      echo "$after" | sed 's/^/  /'
      echo
      if [ "$status" -eq 0 ]; then echo "REPRODUCED: both W10 certificates PASS with bodies identical to the archive"; else echo "NOT REPRODUCED"; fi
    } | tee "$out/compare.txt"
    grep -q '^REPRODUCED:' "$out/compare.txt"
    ;;
  *) echo "run_w10.sh: unknown mode $mode" >&2; exit 2 ;;
esac
