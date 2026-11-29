#!/usr/bin/env bash
# Target-only Lean check: the three checks of scripts/lean_check.sh, with the build
# restricted to the target's root module, so that the build log names only the target
# and its Mathlib dependencies (not the other files of a shared Lake project).
# Usage: bash scripts/lean_check_target.sh <lean-project-dir> <Slug> <empty-out-dir>
# Writes into <empty-out-dir>: versions.txt, build.log, sorry_scan.txt, axioms.log, result.txt.
# PASS requires all three checks:
#   (1) lake build Pipeline.<Slug>.Main succeeds, with no "error:" line;
#   (2) no sorry or admit in lean/Pipeline/<Slug>/*.lean;
#   (3) every "#print axioms" line of Main.lean reports only propext, Classical.choice, Quot.sound.
set -uo pipefail
proj="$(cd "${1:?usage: lean_check_target.sh <lean-project-dir> <Slug> <empty-out-dir>}" && pwd)"
slug="${2:?missing Slug}"
outarg="${3:?missing output dir}"
mkdir -p "$outarg"
out="$(cd "$outarg" && pwd)"
if [ -n "$(ls -A "$out")" ]; then echo "FAIL: output dir $out is not empty"; exit 1; fi
dir="Pipeline/$slug"
cd "$proj"
[ -d "$dir" ] || { echo "FAIL: no directory $proj/$dir"; exit 1; }
export PATH="$HOME/.elan/bin:$PATH"

{
  echo "date_utc: $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "command: lake build Pipeline.$slug.Main ; lake env lean $dir/Main.lean"
  echo "lean: $(lean --version 2>/dev/null | head -1)"
  echo "lake: $(lake --version 2>/dev/null | head -1)"
  echo "lean-toolchain: $(cat lean-toolchain)"
  python -I -c 'import json,sys; m=json.load(open(sys.argv[1])); [print("manifest: %s %s" % (p["name"], p.get("rev",""))) for p in m["packages"]]' lake-manifest.json
  echo "sha256 of the target's .lean files (LF-normalized):"
  for f in "$dir"/*.lean; do
    printf '  %s  %s\n' "$(tr -d '\r' < "$f" | sha256sum | cut -d' ' -f1)" "$f"
  done
} > "$out/versions.txt"

echo "== lake build Pipeline.$slug.Main"
lake build "Pipeline.$slug.Main" > "$out/build.log" 2>&1
rc=$?
tail -1 "$out/build.log"
if [ $rc -ne 0 ]; then echo "FAIL: build (exit $rc)" | tee "$out/result.txt"; exit 1; fi
if grep -q "error:" "$out/build.log"; then echo "FAIL: build errors" | tee "$out/result.txt"; exit 1; fi

echo "== sorry / admit scan"
if grep -rnE '\b(sorry|admit)\b' --include=*.lean "$dir" > "$out/sorry_scan.txt"; then
  echo "FAIL: sorry or admit present" | tee "$out/result.txt"; exit 1
fi
echo "no sorry or admit in $dir" >> "$out/sorry_scan.txt"

echo "== axioms"
lake env lean "$dir/Main.lean" > "$out/axioms.log" 2>&1
n=$(grep -c "depends on axioms" "$out/axioms.log")
bad=$(grep -E "depends on axioms" "$out/axioms.log" | sed 's/.*\[\(.*\)\].*/\1/' | tr ',' '\n' | sed 's/ //g' \
      | grep -vE '^(propext|Classical.choice|Quot.sound)$' | grep -v '^$' || true)
if [ -n "$bad" ]; then echo "FAIL: non-standard axioms: $bad" | tee "$out/result.txt"; exit 1; fi
if grep -q "declaration uses 'sorry'" "$out/axioms.log" "$out/build.log"; then echo "FAIL: sorry" | tee "$out/result.txt"; exit 1; fi

echo "PASS lean_check_target $slug ($n axiom lines, all standard) ($(lean --version 2>/dev/null | head -1))" | tee "$out/result.txt"
