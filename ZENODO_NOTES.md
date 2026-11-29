# Zenodo notes: Ozawa's questions (5)(i) and (5)(ii), Oberwolfach Report 22/2018

Updated 2026-11-29 for the **combined** paper (the human's decision of 2026-11-29: "I want Ozawa 1 and 2 combined into 1 paper"). The notes of 2026-11-28 were for question (5)(i) alone; their history is kept at the end. Nothing has been uploaded. The owner publishes on Zenodo by hand.

## DOI

- **DOI 10.5281/zenodo.24636172.** Reserved by the owner on 2026-11-28 for question (5)(i) alone; the owner decided on 2026-11-29 to use it for the combined paper.
- It is printed in the paper's front matter (below the abstract) and at the top of `README.md`.

## Before you publish

Files cannot be changed after a Zenodo record is published, so these come first:

1. **Credit lines.** Done 2026-11-29: approved by the owner as drafted in the two release records (§5), with line 2 of each dropped, and merged into one list in Section "Credit lines" of the paper and in the README.
2. **Version 2 addendum of (5)(ii)** (held; not in this paper). Decide whether it stays out.
3. **Stage-10 double audit.** Done 2026-11-29 (Opus and Sonnet proofreaders, blind to each other, at commit 7bd3d17); every confirmed item fixed (`targets/ozawa-entropy-variation/audit/2026-11-29-response.md`). The DOI line and the credit lines were added after the audit.
4. **Outside-model cross-check.** Done 2026-11-29 by the owner on the PDF with SHA-256 `5eef1264…` (81 pages): Gemini, 0 ERROR and 7 MINOR; ChatGPT, 0 ERROR and 3 MINOR; neither found a mathematical error. Reports: `targets/ozawa-entropy-variation/audit/2026-11-29-outside-model-reports.md`; item-by-item response: `targets/ozawa-entropy-variation/audit/2026-11-29-outside-model-response.md`. One item changed the paper (the definition of h in §1.2); the others were already correct in the source, not changed for a stated reason, or deferred (item 6 below).
5. **Public repository**: https://github.com/nebulousice/ozawa-entropy-inequality-problem was updated on 2026-11-29 with your approval (commit acd1faa); further updates need your OK.
6. **Deferred to a version 2: a remark on the unrescaled τ convention** (outside-model cross-check, Gemini item 7). The reviewer proposes one sentence for §3.2: Part I checks that δ is unchanged when ρ is rescaled to dρ under τ_d, while Part II (R2) uses −τ_d(ρ ln ρ) = H(ρ)/d without rescaling; under that convention, says the reviewer, δ is divided by d, the negative verdicts are unchanged, and the positive constants of Corollary 7.5(i), Remark 8.5 and Proposition 9.1 scale by d. This is new mathematics, not in the reviewed proof packages, and has not been reviewed; under the rule that late new mathematics goes to a separate version 2, it is not in this paper. Decide whether it goes into a version 2.
7. **Upload the final `paper.pdf`** (after steps 1–3), not the current build. Record its SHA-256 below.

## Metadata to enter (draft for the combined record)

- **Resource type:** Publication / Preprint
- **Title:** Ozawa's questions (5)(i) and (5)(ii) from Oberwolfach Report 22/2018 *(must match the title page of `paper.pdf` exactly; the source prints the items as "(5) Narutaka Ozawa: (i) … (ii) …" in the section "Open Problems"; they are questions, not conjectures, and the source does not number them "Problem 5")*
- **Creators:** Sachdeva, Sukhraj
- **Publication date:** the upload date
- **Language:** English
- **Version:** v1
- **License:** Creative Commons Attribution 4.0 International (CC BY 4.0)
- **Keywords:** von Neumann entropy; quantum Jensen–Shannon divergence; completely positive trace-preserving maps; entropy gain; operator inequality; density matrices; Oberwolfach open problem; Lean 4; formal verification
- **Subjects (MSC 2020):** 81P45 (primary); 94A17, 47A63, 15A45, 81P47 (secondary). 81P47 (quantum channels) is added for part (ii) and is a suggestion to confirm; the other four are the codes of the (5)(i) notes, with the reasons below.
- **Files:** `paper.pdf` (required). Optionally `paper.tex`.

### Description (plain language, for the combined record)

> This paper studies two questions that Narutaka Ozawa posed in the report of the 2018 Oberwolfach workshop "Interactions between Operator Space Theory and Quantum Probability with Applications to Quantum Information" (Oberwolfach Report 22/2018, section "Open Problems", items (5)(i) and (5)(ii)). Both are taken exactly as printed.
>
> Question (5)(i) asks whether |φ−ψ|(A) is bounded by (8 δ(φ,ψ) (φ+ψ)(A²))^{1/2} for every A ≥ 0, where δ is the quantum Jensen–Shannon divergence of the two states. Read literally, the answer is negative: explicit rational 2×2 examples violate the inequality, for the natural logarithm and for base 2, and no constant in place of 8 repairs it. The inequality does hold whenever δ ≥ 1/4. For commuting states, and for the other reading with |(φ−ψ)(A)| on the left, it follows from published results, which the paper credits.
>
> Question (5)(ii) asks whether 1 − ‖T(φ^{1/2})‖₂² ≤ 4 (H(T(φ)) − H(φ)) for every quantum channel T and every density matrix φ. The printed statement leaves three trace normalizations and the logarithm base open, which gives sixteen readings. With the entropy evaluated by its formula, the answer is negative under fifteen of them, already for a simple channel on 2×2 matrices; under the sixteenth it is negative exactly when channels between matrix algebras of different sizes are allowed. The paper also treats other conventions, other logarithm bases, the spectral norm and some infinite-dimensional cases, and lists the cases it leaves open. For every channel, with the unnormalized trace and the natural logarithm, a chain of known inequalities gives the inequality with the constant 1 in place of 4.
>
> Verification. The negative answers in dimension two are formalized in Lean 4 with Mathlib. Their witnesses, and further examples, are checked by pairs of independent rigorous computations (interval arithmetic against exact rational arithmetic) with archived outputs. The hand proofs passed internal review by AI referees on three models. The work has not been refereed externally; expert verification is required.
>
> Disclosure: Human researcher assisted by AI systems during search, proof drafting, and verification. Internally audited and computationally verified, externally unrefereed.

### Additional notes field

> Disclosure: Human researcher assisted by AI systems during search, proof drafting, and verification. Internally audited and computationally verified, externally unrefereed.
>
> Code, certificates, Lean files and full proof packages: [repository URL to be decided by the owner]

### Related identifiers

| Relation | Identifier | Resource type |
| --- | --- | --- |
| References | 10.4171/OWR/2018/22 (Oberwolfach Report 22/2018, Open Problems, p. 1373) | Publication / Report |
| References | arXiv:2009.00837 (Ozawa, "An entropic proof of cutoff on Ramanujan graphs") | Publication / Preprint |
| References | arXiv:2303.01952 (Liu; Comput. Complexity 34 (2025), DOI 10.1007/s00037-025-00273-8) | Publication / Preprint |
| References | 10.1109/18.850703 (Topsøe, IEEE Trans. Inform. Theory 46 (2000) 1602–1609) | Publication / Journal article |
| References | arXiv:1504.00233 (Tomamichel, Quantum Information Processing with Finite Resources, v5) | Publication / Book |
| Is supplemented by | [repository URL to be decided by the owner] | Software |

### Why these MSC codes

- **81P45** (quantum information, communication, networks): both questions concern entropies of density matrices; the witnesses are qubit states and qubit channels.
- **94A17** (measures of information, entropy): δ and the entropy gain are entropy differences; the positive results use entropy inequalities (Topsøe, Holevo, Petz–Rényi).
- **47A63** (linear operator inequalities): both questions are inequalities between traces of operators.
- **15A45** (miscellaneous inequalities involving matrices): explicit rational matrices and matrix computations.
- **81P47** (quantum channels, fidelity): question (5)(ii) is about CPTP maps. Suggested; confirm.
- 46L53 (noncommutative probability) was considered: the workshop's subject; the results are finite-dimensional except a few statements on B(𝓗). Add it if you want.

## Compile log summary

- Build of 2026-11-29, with the stage-10 audit fixes, the DOI line, the approved credit lines (credit line 5 as updated on 2026-11-29) and credit line 7 updated for the outside-model cross-checks, and the outside-model cross-check fix (Writer, combined paper), with Tectonic 0.17.0 (`tectonic -X compile paper.tex`; XeTeX engine; pdflatex is not installed on this machine, so the pdflatex build was not run): `paper.pdf`, **81 pages**, 717,139 bytes. No errors, no undefined references or citations, no overfull boxes; the only warnings are 83 underfull-box notes (cosmetic). No placeholder remains.
  - SHA-256 `paper.tex`: `2326c953c4dfdf05d3fbd3231b7ae3c8c9e75cbc8f6448aaedc2e11fe42f18da`
  - SHA-256 `paper.pdf`: `0fb7322d0f99551a715762c242f52a74d69942d0b3706f6eee2e7f55aa584326`
- Earlier builds of 2026-11-29: the version read by the outside-model cross-check (before credit line 5 was updated and before the cross-check fix): 81 pages, 717,043 bytes, SHA-256 `paper.tex` `06ea89a2bbca8da188914dc2efc6b14480ece1334b557411a66f394cee4a7b1f`, `paper.pdf` `5eef1264b4a92d88a5f76cc50c3469dcb275cd8d20a6a888095567d61813f163`; after the audit fixes, before the DOI and credit lines: 79 pages, 706,669 bytes, SHA-256 `paper.tex` `11bdd9b1ace0733396be14c92646947612e7492b0848dae88df2abeb0be2877f`, `paper.pdf` `0878bcbadc1f4b04c1baeac2c88f131db4442033c4e5faf69f026902ad573acb`; the audited version (commit 7bd3d17): 78 pages, 703,908 bytes, SHA-256 `paper.tex` `dc387000c06f80d2d8c72b3bc25000e1bdad1fd0cacada3a5d7742da19f55fbc`, `paper.pdf` `bdc5bf795f396370012c5c022a7849c9771b838ebe47789640df9b4d89995613`.
- The DOI line and the credit lines were added after the stage-10 audit (2026-11-29, at commit 7bd3d17). Whether this build is the upload version is the owner's decision (open items above: the version 2 addendum, the deferred version 2 remark, the public repository). The final build records here: engine and version, page count, byte size, SHA-256 of `paper.pdf` and `paper.tex`.

## History

- 2026-11-28: notes prepared for question (5)(i) alone (title "Ozawa's question (Oberwolfach Report 22/2018, Open Problems, item (5)(i)): the literal reading has a negative answer"; reserved DOI 10.5281/zenodo.24636172; draft build with Tectonic 0.17.0, 22 pages, SHA-256 pdf `c6edaf1bf2acd989068ff493f2aaf0ce2947ac2db24d0e70ba508c44ffe0185d`, tex `9aad1be90cd81b9ad8a9a39e5d0af4e53feb5358580d27fe75c886242fe9e986`). That draft is not part of this folder; its files are in the git history of the development repository, in commits before 7bd3d17.
- 2026-11-29: replaced by the combined paper (this file).
- 2026-11-29 (later): the owner decided the DOI (10.5281/zenodo.24636172 for the combined paper) and approved the credit lines; the title and description above were regenerated for the combined paper. The earlier description was the plain text of the paper's abstract.
- 2026-11-29 (later): outside-model cross-check (Gemini, ChatGPT; 0 ERROR between them) answered item by item in `targets/ozawa-entropy-variation/audit/2026-11-29-outside-model-response.md`. One change to the paper: §1.2 now gives the formula of the binary entropy h with the natural logarithm (Gemini item 5; mirrored in the README). Gemini item 7 deferred to a version 2 (open item 6). Rebuilt: 81 pages, SHA-256 `paper.pdf` `0fb7322d0f99551a715762c242f52a74d69942d0b3706f6eee2e7f55aa584326`.

## Public copy (human decision, 2026-11-29: "Keep raw runs private")

Archived outputs record the local Windows account in paths and the machine name in `uname` lines. Archived outputs are never edited, so any public copy (Zenodo, public GitHub) leaves out every file listed below. The private repository keeps them all. The public README lists the SHA-256 of each omitted certificate output, so a reader who reruns the scripts can compare bodies. The paper, scripts, Lean files, Lean logs without local paths (part-i/lean_logs/20261129T035632Z/) and README/REPRODUCE stay in the public copy.

Omitted from the public copy (contain the account name or machine name):

- `part-i/cert/OZ-1.out`
- `part-i/cert/OZ-1_x.out`
- `part-i/cert/W10-20261128/W10.out`
- `part-i/cert/W10-20261128/W10_x.out`
- `part-i/cert/W10-20261128/rerun-20261128T224105Z/W10.out`
- `part-i/cert/W10-20261128/rerun-20261128T224105Z/W10_x.out`
- `part-i/cert/W10-20261128/rerun-20261128T224105Z/compare.txt`
- `part-i/cert/W10-20261128/rerun-20261128T224105Z/versions.txt`
- `part-i/cert/W10-20261128/versions.txt`
- `part-i/cert/rerun/20261128T182724Z/OZ-1.out`
- `part-i/cert/rerun/20261128T182724Z/OZ-1_x.out`
- `part-i/cert/rerun/20261128T182724Z/compare.txt`
- `part-i/cert/rerun/20261128T182724Z/versions.txt`
- `part-i/cert/rerun/20261128T185852Z/OZ-1.out`
- `part-i/cert/rerun/20261128T185852Z/OZ-1_x.out`
- `part-i/cert/rerun/20261128T185852Z/compare.txt`
- `part-i/cert/rerun/20261128T185852Z/versions.txt`
- `part-ii/cert/out/20261128T193353Z/versions.txt`
- `part-ii/cert/out/reproduce_prev.txt`
- `part-ii/cert/out/versions.txt`
- `part-ii/cert/out/versions_n48.txt`
- `part-ii/cert/out/versions_n9.txt`
- `part-ii/cert/rerun/fresh_clone_20261128T193606Z/versions.txt`
- `part-ii/cert/rerun/fresh_clone_20261128T201609Z/reproduce_prev.txt`
- `part-ii/cert/rerun/fresh_clone_20261128T201609Z/versions.txt`
- `part-ii/cert/rerun/fresh_clone_20261128T212544Z/versions_n48.txt`
- `part-ii/cert/rerun/fresh_clone_20261128T225349Z/versions_n9.txt`
- `part-ii/lean_logs/versions.txt`
- `reruns/20261129T031245Z/cert/reproduce_prev.txt`
- `reruns/20261129T031245Z/cert/versions.txt`
- `reruns/20261129T031245Z/n48/versions_n48.txt`
- `reruns/20261129T031245Z/n9/versions_n9.txt`
- `reruns/20261129T031245Z/p1/OZ-1.new`
- `reruns/20261129T031245Z/p1/OZ-1_x.new`
- `reruns/20261129T031245Z/p1/W10.new`
- `reruns/20261129T031245Z/p1/W10_x.new`

SHA-256 of the omitted certified outputs:

```text
e2ea17e4fdd0808f22d2f5d2a845e92ebccd43736f32cd94e3264ea4d88943df *part-i/cert/OZ-1.out
1d4d2d1faa106a824f0c1919eabae3b4dbdb1f53de9b7df263eae8d88d38cf3b *part-i/cert/OZ-1_x.out
4ff95c5da3d5d8801a40b2b5d9d58dbfc2e607d50b2bc8f4a1bc35cadd4d3f9f *part-i/cert/W10-20261128/W10.out
129811834818b0496788b32725328ca8b89825b41f20e36ed126e1c93e6ee56f *part-i/cert/W10-20261128/W10_x.out
```
