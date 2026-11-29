# Reproducing the combined paper on Ozawa's questions (5)(i) and (5)(ii)

All commands run from the root of this folder in a POSIX shell (Git Bash on Windows was used). Nothing here downloads anything except the optional Mathlib cache step of section 3, which you run yourself.

## 0. Versions used

| Tool | Version |
| --- | --- |
| Python | 3.12.10 (Windows-11-10.0.26200-SP0) |
| python-flint (FLINT/Arb bindings) | 0.7.1 |
| sympy / mpmath (variant certificates of (5)(ii) only) | 1.14.0 / 1.3.0 |
| bash | GNU bash 5.3.15 (MINGW64) |
| Lean | 4.37.0-rc1 (commit 0b77e12952ad39077d80d8bd6b66d601f225c321); Lake 5.0.0-src+0b77e12 |
| Mathlib | rev 8ec7bd8e5f837ab7e335374928e18341c4e9f385 (`lean/lake-manifest.json`) |
| TeX | Tectonic 0.17.0 (XeTeX engine). pdflatex is **not installed** on the build machine; the source is plain ASCII with standard packages and should also build with `pdflatex`/`latexmk -pdf`, but that was not run. |

Install: `pip install python-flint==0.7.1 sympy==1.14.0 mpmath==1.3.0`.

## 1. Certificates for question (5)(i)

The runner scripts `part-i/cert/run_cert.sh` and `run_w10.sh` hard-code the development repository layout; run the four scripts directly instead:

```bash
mkdir -p out-i
python -I part-i/cert/OZ-1.py   > out-i/OZ-1.new
python -I part-i/cert/OZ-1_x.py > out-i/OZ-1_x.new
python -I part-i/cert/W10.py    > out-i/W10.new
python -I part-i/cert/W10_x.py  > out-i/W10_x.new
```

Compare the bodies with the archive (headers differ by date and path):

```bash
body() { tr -d '\r' < "$1" | grep -vE '^(run_cert\.sh|run_w10\.sh):|^(command|cwd|date|commit|script|python|flint) *:'; }
diff <(body out-i/OZ-1.new)   <(body part-i/cert/OZ-1.out)
diff <(body out-i/OZ-1_x.new) <(body part-i/cert/OZ-1_x.out)
diff <(body out-i/W10.new)    <(body part-i/cert/W10-20261128/W10.out)
diff <(body out-i/W10_x.new)  <(body part-i/cert/W10-20261128/W10_x.out)
```

Expected: no diff output, and these PASS lines (verbatim). The four archived outputs are omitted from the public copy of this folder (their SHA-256 are listed in `README.md`); with the public copy, check the PASS lines alone:

```
PASS: OZ-1 primary certificate (Arb). Literal inequality violated for m = 4..7 (natural log)
      and m = 5..7 (base 2); not violated for m = 1..3 (natural) and m = 1..4 (base 2).
PASS: OZ-1 cross-check (pure Fractions). Literal inequality violated for m = 4..7 (natural log)
      and m = 5..7 (base 2); not violated for m = 1..3 (natural) and m = 1..4 (base 2).
PASS: W10 primary certificate (Arb). In base 10, W10a, W10b, W10c (both left terms) are
      certified strictly positive: (L) and the corrected form with the constant 8 fail.
PASS: W10 cross-check (pure Fraction; exact power comparison and series enclosures agree).
      In base 10, W10a, W10b, W10c (both left terms) are strictly positive.
```

("(L)" is the literal inequality of (5)(i); "the corrected form" is the other reading; W10a–c are the base-10 instances of the paper.)

Runtimes: archived run 2026-11-27 (fresh clone): 27.74 s and 449.63 s; reruns 2026-11-28 (`part-i/cert/rerun/*/`): 1.5–2.0 s each; W10 2026-11-28: 3.19 s and 2.69 s. Rerun from this folder on 2026-11-29 (`reruns/20261129T031245Z/p1/`, omitted from the public copy): 3 s, 1 s, 2 s, 2 s; all four bodies identical to the archive.

## 2. Certificates for question (5)(ii)

Each runner takes an empty output folder, refuses to overwrite, and finds its scripts through its own path:

```bash
bash part-ii/cert/run_cert.sh out-ii/cert     # reading-table and supplementary-witness certificates
bash part-ii/cert/run_n48.sh  out-ii/n48      # variant certificate I
bash part-ii/cert/run_n9.sh   out-ii/n9       # variant certificate II
bash part-ii/cert/r3/run_r3.sh out-ii/r3      # one-implementation exact check (NOT a certificate)
```

Expected lines (verbatim, from `compare.txt`, `compare_n48.txt`, `compare_n9.txt`, `r3_exact_check.out`):

```
A: PASS (exit 0), 102 decisions
B: PASS (exit 0), 102 decisions
DECISIONS IDENTICAL (oz2_p1 / oz2_p1_x)
A: PASS (exit 0), 34 decisions
B: PASS (exit 0), 34 decisions
DECISIONS IDENTICAL (oz2_n12 / oz2_n12_x)
PASS

A: PASS (exit 0), 81 decisions, 204 compared lines
B: PASS (exit 0), 81 decisions, 204 compared lines
ALL COMPARED LINES IDENTICAL (DECISION, VALUE, RULE, FACT)
PASS

A: PASS (exit 0), 164 decisions, 383 compared lines
B: PASS (exit 0), 164 decisions, 383 compared lines
ALL COMPARED LINES IDENTICAL (DECISION, VALUE, RULE, FACT)
PASS

# ONE implementation (fractions, integers); exact check of hand-proof steps; NOT a certificate
RESULT PASS
```

`run_cert.sh` also compares the reading-table bodies with the earlier archived run `part-ii/cert/out/20261128T193353Z/` and writes `REPRODUCED=1` to `reproduce_prev.txt`.

Archived runs: `part-ii/cert/out/` (2026-11-28T20:15:09Z, 21:25:04Z, 22:52:28Z), fresh-clone reruns in `part-ii/cert/rerun/`, exact check `part-ii/cert/r3/20261129T005235Z/`. Recorded wall times (A / B): reading table 6 s / 10 s, supplementary 7 s / 6 s, variant I 5 s / 8 s, variant II 31 s / 11 s. Rerun from this folder on 2026-11-29 (`reruns/20261129T031245Z/`): all four runners exit 0 with the lines above (20 s, 13 s, 16 s, 4 s in total per runner).

## 3. Lean

```bash
cd lean
lake exe cache get      # optional: downloads Mathlib's compiled files for rev 8ec7bd8 (you run this yourself)
cd ..
bash scripts/lean_check.sh Ozawa     # question (5)(i)
bash scripts/lean_check.sh Ozawa2    # question (5)(ii)
```

`lean_check.sh` runs `lake build` on the whole project (root module `lean/Pipeline.lean` imports both parts), scans the part's files for `sorry`/`admit`, and checks every `#print axioms` line of the part's `Main.lean`. It overwrites `lean/Pipeline/<Slug>/build.log` and `axioms.log` in your copy.

To build only one part's module and keep the logs outside `lean/`, use the target-only variant (same three checks; it needs an empty output folder):

```bash
bash scripts/lean_check_target.sh lean Ozawa  out-lean/Ozawa     # question (5)(i)
bash scripts/lean_check_target.sh lean Ozawa2 out-lean/Ozawa2    # question (5)(ii); not run with this script here
```

It writes `versions.txt` (date, Lean and Lake versions, manifest revisions, SHA-256 of the part's `.lean` files), `build.log`, `sorry_scan.txt`, `axioms.log` and `result.txt`.

Archived target-only record for (5)(i): `part-i/lean_logs/20261129T035632Z/` (2026-11-29T03:56:32Z; run in the development repository's Lake project, same toolchain and `lake-manifest.json`, Part I files byte-identical to `lean/Pipeline/Ozawa/`, hashes in `versions.txt`). Build log ends "Build completed successfully (6954 jobs)."; 28 of 28 axiom lines standard, identical to the 2026-11-28 record `lean/Pipeline/Ozawa/axioms.log`. Wall time 4 min 56 s (build mostly replayed from the Lake cache, about 2 min; axiom step about 3 min). Expected last line (verbatim; the platform part depends on the machine):

```
PASS lean_check_target Ozawa (28 axiom lines, all standard) (Lean (version 4.37.0-rc1, x86_64-w64-windows-gnu, commit 0b77e12952ad39077d80d8bd6b66d601f225c321, Release))
```

Expected for `lean_check.sh` (archived record of 2026-11-28, development repository; its whole-project build log is not shipped because it names files unrelated to this paper):

```
PASS lean_check Ozawa (Lean (version 4.37.0-rc1, x86_64-w64-windows-gnu, commit 0b77e12952ad39077d80d8bd6b66d601f225c321, Release))
```

with 28 axiom lines for (5)(i) and 20 for (5)(ii), each `[propext, Classical.choice, Quot.sound]`. For (5)(ii) the archived record is of `lake build Pipeline.Ozawa2.Main` (2026-11-28T23:38:15Z, `part-ii/lean_logs/`): "Build completed successfully (5746 jobs)." and 20 of 20 axiom lines standard; no archived `lean_check.sh Ozawa2` line exists, so the expected line is `PASS lean_check Ozawa2 (<first line of lean --version>)`. The platform part of the PASS line depends on the machine.

The standalone `lean/` folder was **not** built in this folder (Mathlib's compiled files are not shipped and were not downloaded); its `.lean` files are byte-identical to the development repository's files at commit e92a1fd, where both checks passed.

## 4. Paper

```bash
tectonic -X compile paper.tex        # or: latexmk -pdf paper.tex (not tested here)
```

Build of 2026-11-29 (after the pre-release audit fixes, the DOI line, the credit lines, the outside-model cross-check fix and a revision of the wording of the abstract, the introduction, the review record and the credit lines, with one added sentence in the computer-verification section on the outputs omitted from the public copy) with Tectonic 0.17.0: `paper.pdf`, 81 pages, 718,256 bytes; no errors, no undefined references or citations, no overfull boxes; the only warnings are 83 underfull-box notes. SHA-256 (`paper.tex` with LF line ends): `paper.tex` `998d3c3e70a9e11a26c25fa8bcf9c1196aa1d50f5562336318a17ab518e7c7e5`, `paper.pdf` `badebddf78a54b8dd4c741d056f6c9aa990c056a58e560b3a9205f8c11a31301`.

## 5. Provenance

Proof packages: `proof/PROOF-part-I.md` (synced 2026-11-29, commit bd6c346), `proof/PROOF-part-II.md` (version 1, synced commit 3204b80). In the public copy of this folder, these two files, the two `CERT.md` files and the two Lean notes are edited for wording only (no mathematical change); the reviewed versions are archived privately. Review passes: (5)(i) round 10 at commit 2bd228c (fixes verified at c80d61e); (5)(ii) round 6 at commit 7b5a4e6 (fixes verified at e92a1fd).
