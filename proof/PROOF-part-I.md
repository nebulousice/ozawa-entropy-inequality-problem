# Ozawa's question OWR 22/2018 (5)(i), literal reading: a negative answer. Proof package (ledger ids OZ-1 to OZ-6 and OZ-W10)

*Proof package for review. Written 2026-11-27; revised 2026-11-28: the Lean sections were resynced with the formalisation record ([lean_notes.md](lean_notes.md)), and the findings of the priority re-check ([GATE-RECHECK-2026-11-28b.md](GATE-RECHECK-2026-11-28b.md)) were applied. Revised again on 2026-11-28: Statement P is named by its ledger id OZ-6; the two works behind Liu's closed form are identified from his reference list; the decimal digits of §5.5 are cut to those that both certificate outputs print; the file hashes of §12 are those of the committed files; two one-line sharpness witnesses and a few range and wording corrections were added. No argument was changed. Revised a third time on 2026-11-28, after review round 2 ([reviews/R2-response.md](reviews/R2-response.md)): the continuity step of §5.6 is stated; the remark on $\delta=0$ in §0 is marked as cited, not proved; Liu's logarithm base, proposition number, footnote and table are quoted exactly (§7.2, §8.1); the Lean auxiliary bounds (§9 row L3, §12.4), the `Real.sqrt` convention (§12.3) and the status of each part of OZ-1 (§9) are stated precisely. No argument was changed. Revised a fourth time on 2026-11-28, after review round 3 ([reviews/R3-response.md](reviews/R3-response.md)): the provenance of the source quotation is stated with its records (§1.1, §13); the sign $\delta\ge0$ used in the base-2 forms is justified where it is used (§1.4, Statement P); the sentence linking the `certified` digits to the two certificate outputs is corrected (§5.5); the superseded names in the gate re-check are noted (§8.1); the file list is completed (§14). No argument was changed. Revised a fifth time on 2026-11-28, after review round 4 ([reviews/R4-response.md](reviews/R4-response.md)): the closing sentence of §6.4 is restricted to what Corollary B′ proves, a bound required for all pairs with a given value of $\delta$; the file list records the round-4 corrections of `cert/CERT.md` (§14). No argument was changed. Revised a sixth time on 2026-11-28, after review round 5 ([reviews/R5-response.md](reviews/R5-response.md)): new §8.4 (Proposition 8.2) decides Remark C and Statement P for every logarithm base $b>1$, and Corollaries B′ and A5 are extended to every base (§6.4, §6.5 (c)); §6.5 (b) adds the block extension to $B(\mathcal H)$ and states what is not claimed; the status-word table copies CLAUDE.md; the word `certified` is restricted in rows A1-mat5 and A1-mat7 of §9; row N of §9 quotes no unsourced decimal; the file list is completed (§14). These are new arguments for the base question and for $B(\mathcal H)$; no earlier argument was changed. Changed on 2026-11-28 between the round-5 consolidation (commit 879a5bd) and the round-6 review commit 80876e2 (commit 3d9fe60): certificate W10 for the base-10 instances of §8.4 was added (`cert/CERT.md` §7, ledger id OZ-W10), and §8.4 and §11 were changed to cite it; no argument was changed. Revised a seventh time on 2026-11-28, after review round 6 ([reviews/R6-response.md](reviews/R6-response.md)): the word `certified` is restricted in §8.4 and §11 to what both W10 scripts establish; the status convention, the claims table, §9 and §14 name certificate W10 and ledger id OZ-W10; Proposition 8.2 is stated for every real $c$; new §8.5 (Proposition 8.3) decides the commuting inequality and the corrected form for normal states on $B(\mathcal H)$ with $\dim\mathcal H=\infty$, in every base, and states what the printed $\delta$ is when entropies are infinite; a new paragraph "Scope: which readings and settings are decided" in §0 lists the readings and settings decided and where; inline thin spaces were removed from inline math (text only). Proposition 8.3 is a new argument; no earlier argument was changed. Revised an eighth time on 2026-11-29, after review round 7 ([reviews/R7-response.md](reviews/R7-response.md)): Proposition 8.3 (a) now proves, given the cited finite-dimensional bound $H(\frac12\rho+\frac12\sigma)\le\frac12H(\rho)+\frac12H(\sigma)+\ln2$, that $H(\omega)=\infty$ exactly when $H(\rho)+H(\sigma)=\infty$, so that for these pairs the printed $\delta$ is the undefined expression $\infty-\infty$; the impossible case $H(\omega)=\infty$, $H(\rho)+H(\sigma)\lt\infty$ is no longer treated as a live case (§0, §8.5 (a) and Step 5); Corollary A5 (b) adds the block extension with $\hat B=B_m\oplus I$, so the failures with $A>0$ of Corollary B′ occur on $M_d$ for every $d\ge2$ and on $B(\mathcal H)$ (§2, §6.5 (b), §0); Step 1 of §8.5 no longer identifies the eigenvectors of $D$ with those of $\lvert D\rvert$, and the letter $T$ is no longer used for three things in §8.5; the account of the uses of $\delta\ge0$ (§1.4), the best-constant remark of §8.3 (now with the case $D=0$), the account of decimals (status convention), the remark on general von Neumann algebras (§0, §6.5 (b)), the one-script list of OZ-W10 (claims table, §8.4, §9), the code font of status words, the Lean hash range (§12) and the file list (§14) were corrected. Step 5 of §8.5 and the paragraph "*With $A>0$*" of §6.5 (b) are new arguments; the argument of Step 1 of §8.5 was corrected, and the case $D=0$ was added to the best-constant remark of §8.3; no other argument was changed (this sentence was corrected after review round 8: before, it named only Step 5 of §8.5). Revised a ninth time on 2026-11-29, after review round 8 ([reviews/R8-response.md](reviews/R8-response.md)): Step 7 of §8.5 now proves from (7.2), termwise, that a commuting pair with $H(\omega)\lt\infty$ has $H(\rho),H(\sigma)\lt\infty$ and $\delta\ge0$, so the proof of Proposition 8.3 (i) no longer uses part (a), Step 4 or the cited Holevo bound, and Step 8 uses only the bound $\ln d$ stated at the end of (a); the Hilbert space is written $\mathcal H$, the added summand of §6.5 (b) and of Step 8 of §8.5 is written $\mathcal K$, and the support of $\omega$ in §8.5 is written $K_\omega$, so that the letter $H$ always denotes the entropy and each of $\mathcal H$, $\mathcal K$ and $K_\omega$ has one meaning (notation only; other letters keep the local meanings declared where they are used; this clause was corrected after review round 9, as it claimed before one meaning for every letter of the file); Proposition B and Corollary B′ (i) are stated on $M_d$ for every $d\ge1$, as proved (Corollary B′ (i) said "in every dimension" before), and the Scope paragraph of §0 says so; the Scope paragraph states that $\varphi,\psi$ are states and what is not decided for other functionals; the restriction to the pairs with $H(\omega)\lt\infty$ is stated wherever results on $B(\mathcal H)$ are said to be decided or extended (§1.2, §6.5 (b), §8.4, §8.5); the remark on cited facts in §6.2 now says that Step 5 of §8.5 uses the cited bound on the entropy of a mixture to prove an inequality of Proposition 8.3 (a); the account of the uses of $\delta\ge0$ (§1.4, Remark C, Statement P) was extended and names the cited Holevo bound where the sign rests on it (its list of failures was completed only after review round 9; see the tenth revision below); the cited inputs are named in the claims table (OZ-4, OZ-5, OZ-6), in the summary table (rows A5, C, P), in §9 (rows A5b, 8.3 and the paragraph "Ledger"), in §11 and in §13; "first violating integer" replaces "first violation" (§6.1); the matrix $A$ of the remark after (7.3) is now defined when $p_i+q_i=0$; the Lean hash range (§12) and the file list (§14) were updated. Step 7 of §8.5 has a new argument; no other argument was changed. Revised a tenth time on 2026-11-29, after review round 9 ([reviews/R9-response.md](reviews/R9-response.md)): the last place where the Hilbert space was written with the letter of the entropy (Step 1 of §8.5) now writes it $\mathcal H$; the common eigenbasis of $\rho$ and $\sigma$ in Step 7 of §8.5 is written $(\xi_j)_{j\in J'}$, so that $(f_j)_{j\in J}$ denotes only the eigenbasis of $\omega$ of Step 1, which defines $Q_n$ and which the paragraph "Smallest cases" uses; Step 7 now proves $\lvert D\rvert\xi_j=\lvert p_j-q_j\rvert\xi_j$ from Step 1; in §1.4 the list of failures in the account of the uses of $\delta\ge0$ now includes the failure parts of Propositions 8.2 and 8.3 and the instances W10a–c of §11, says where $\delta>0$ is computed for them, and names this as a fourth use of the sign; in `lean_notes.md` the notation of the item on higher dimensions and the stale sentence "Nothing has been committed" of its section "Build" were corrected, and the file list (§14) was updated. The justification added to Step 7 is a new two-line argument inside the `proposed` Step 7; no other argument was changed. The question is due to Narutaka Ozawa. No priority or novelty is claimed for anything in this file (§13). A write-up of OZ-1 based on an earlier state of this file was made public on 2026-11-27 by the human's decision ([RELEASE.md](RELEASE.md)); this revision has not been released.*

Status words resynced to the ledger on 2026-11-29 after the final gate (blocker B1); no argument, number, certificate or Lean file changed.

Revised an eleventh time on 2026-11-29, after review round 10 ([reviews/R10-response.md](reviews/R10-response.md)): in §1.4 the account of the uses of $\delta\ge0$ now lists every use (the equivalence at the end of §1.4 as used in §5.1, §5.2, §6.4 (i) and §6.5 (a), (c) under kind (2), and the proof of (A3) in §6.1 under kind (4)) and states exactly which quantity is assumed to be at least $1/4$ in Corollary B′ ($\delta$ in (i), $\delta_2$ resp. $\delta_b$ in its base-2 form and in (iii)); in §5.5 the standard library used by `OZ-1_x.py` is named as in the certificate (`fractions` and `math.isqrt`); in §12 the hash range is extended to 2465a48 and 2bd228c; in §14 the row on `reviews/` now says that the work folders of R4 to R9 are committed. No argument, number, certificate, status word or Lean file was changed.

**How to read this file.** It is self-contained: every definition, every argument and the reason for every constant are written here. The only outside inputs are the certificate folder `cert/` (for the decimal digits and the sign checks of §5.5, certificate OZ-1, and of §11, certificate W10), the Lean files of §12 and the cited literature (§13). Files under `prover/`, `scripts/` and `logs/` are scripts and their logs. They are `numerical` sanity checks, with three exceptions that are run records and not `numerical` checks: `prover/out/lean_check.2026-11-28.out` (the output of Lean run 4, §12.1) and `prover/out/OZ-1.rerun.out`, `prover/out/OZ-1_x.rerun.out` (a rerun of the two certificate scripts, §5.5). No argument depends on any of these files.

**Status words.**

| Word | Meaning |
| --- | --- |
| `formalized` | Checked by Lean 4 with Mathlib: `lake build` passes, no `sorry`, standard axioms only |
| `proved` | Complete argument that passed the review rule (CLAUDE.md, "Review rule (2-of-3 concurrence)": in round 1, Checker and Adversary both accept the same commit with zero issues; otherwise, after a consolidation, at least 2 of the 3 referees (Checker, Adversary, Arbiter) accept the same commit with zero issues and no reviewer has an unresolved major issue; or, under item 4 of that rule, a round with zero major issues, after which the orchestrator verifies the fixes of the minor issues and no further round is run) |
| `certified` | Rigorous computation (exact, Sturm or Arb), reproduced by an independent second implementation, output archived |
| `numerical` | Floating-point or finite evidence |
| `heuristic` | Plausible, no proof |
| `proposed` | Written but not yet reviewed |

The definitions are copied from CLAUDE.md. The words `refuted` and `open` of CLAUDE.md are not used as status words in this file (the plain words "open" and "disproved" occur in their ordinary sense). The hand arguments of this file passed review under item 4 of the CLAUDE.md review rule (round R10 at 2bd228c with zero major issues; the minor fixes were verified at c80d61e; human decision of 2026-11-29; no further round), and carry the word `proved`. Status words are always written in code font. The plain verb, as in "proved by hand" or "(A1) is proved for base 2", means only that a complete argument is written in this file; it is not the status `proved`.

**Status convention.**
- Every hand argument in §§1–7 is written in full, with no step left open. Each carries the word `proved`: the package passed review under item 4 of the CLAUDE.md review rule (R10 at 2bd228c, 0 MAJOR; minor fixes verified at c80d61e). **No step of Theorem A depends on a computation**: every inequality has a hand proof in this file.
- `certified` refers to one of two certificates: OZ-1 ([cert/CERT.md](cert/CERT.md) §§1–6; the witnesses of Theorem A) and W10 ([cert/CERT.md](cert/CERT.md) §7; ledger id OZ-W10; the base-10 instances W10a–c of §8.4, listed in §11). Each consists of Arb at 256 bits and an independent pure-`Fraction` implementation, both computing from the definitions, in agreement, outputs archived; for each, only what both scripts establish is called `certified` (§9, rows A1-mat5 and A1-mat7, for OZ-1; §11 for W10). OZ-1 confirms the explicit witnesses of Theorem A independently of the hand proofs, and it is the source of every decimal digit of the table of §5.5. W10 is the source of the decimals of §11 (prefixes of the constants of `cert/CERT.md` §7.4). The only other decimals in this file are the parameter values $\theta=0.3,0.1,0.01$ and the three ratios 1.51, 3.78, 29.4, all quoted from the intake report (§9, row N; §11, item 2; the ratios are reported values, labelled `numerical`), and Mathlib's two decimal bounds on $\ln2$ named in §12.4 (statements of Mathlib lemmas). Software version numbers (such as Lean 4.37.0-rc1) are not numbers of the mathematics and are not counted.
- `formalized` always refers to the Lean 4 theorems of `lean/Pipeline/Ozawa/` (`Rational.lean`, `Scalar.lean`, `Spectral.lean`, `Witness.lean`, `Main.lean`; Lean 4.37.0-rc1, Mathlib rev 8ec7bd8e5f837ab7e335374928e18341c4e9f385), checked with `bash scripts/lean_check.sh Ozawa`: PASS on 2026-11-27 (the formalisation run and an independent rerun) and again on 2026-11-28 (§12.1). In these files every quantity of the final theorems is defined from the matrices through Mathlib's continuous functional calculus. The two steps that were hand steps in the first Lean version, G1 ($\lvert\rho-\sigma\rvert=s\cdot1$) and G2 ($\delta=h(x)$), are machine-checked for both witnesses. §12 lists exactly what is and what is not `formalized`. In short: the headline of Theorem A and (A1), in $M_2(\mathbb{C})$, are `formalized`; nothing of OZ-2 to OZ-6 is.
- `numerical` marks exploratory checks. No argument uses them.
- §7.1 (which reading was intended) is evidence only, status `heuristic`. §7.2 (commuting states) restates a **known** result, with a proof. §8 (the corrected form) derives a **corollary of published results**; it is ledger id OZ-6 (status `proved`, passed review under item 4) and is not claimed as new.

**Claims under review, by ledger id.**

| Ledger id | Claim | Statements | Sections | Status |
| --- | --- | --- | --- | --- |
| OZ-1 | The literal question has a negative answer; closed form on a qubit family; no constant in place of 8 rescues it | Theorem A (A1), (A2), (A3); §5.6 | §§2–5, §6.1 | headline and (A1): `formalized`; signs and decimal digits: `certified`; hand proofs: `proved` |
| OZ-2 | No function of $\delta$ that is somewhere below 2 rescues it | Theorem A (A4) | §6.2 | `proved` |
| OZ-3 | $\mathrm{Tr}(\lvert\rho-\sigma\rvert A)^2\le2 \mathrm{Tr}((\rho+\sigma)A^2)$ for all states on $M_d$, every $d\ge1$, so **(L)** holds whenever $\delta\ge1/4$ (in base $b$: whenever $\delta_b\ge1/4$) | Proposition B, Corollary B′ | §6.3, §6.4 | `proved`; an elementary Cauchy–Schwarz bound, not presented as a contribution |
| OZ-4 | Faithful (full-rank) witnesses; witnesses in $M_d$ for every $d\ge2$ and in $B(\mathcal H)$ with $\dim\mathcal H=\infty$; in every logarithm base $b>1$; the failures with $A>0$ of Corollary B′ (ii), (iii) also occur on $M_d$ for every $d\ge2$ and on $B(\mathcal H)$ with $\dim\mathcal H=\infty$ (with $\hat B=B_m\oplus I$, §6.5 (b)) | Corollary A5 | §6.5 | `proved`; the statements on $B(\mathcal H)$ given the cited standard fact that, for a trace-class self-adjoint $D$, the absolute value of $\mathrm{Tr}(D\ \cdot\ )$ is $\mathrm{Tr}(\lvert D\rvert\ \cdot\ )$ (Takesaki, §1.3; (F3) of §8.5) |
| OZ-5 | For commuting states **(L)** holds with the constant 8 for the natural logarithm and for every base $b\le e^2$ (base 2 included), and fails for some commuting pair for every base $b>e^2$; in base $b$ the constant $c$ works for all commuting pairs exactly when $c\ge4\ln b$; this holds on $M_d$ for each $d\ge2$ (on $M_1$ both sides are 0) and for normal states on $B(\mathcal H)$ with $\dim\mathcal H=\infty$ whose midpoint $\omega$ has $H(\omega)\lt\infty$ (for the other pairs on $B(\mathcal H)$, $H(\rho)+H(\sigma)=\infty$, the printed $\delta$ is the undefined expression $\infty-\infty$, and nothing is claimed) | Remark C, Proposition 8.2 (i), Proposition 8.3 (a), (i) | §7.2, §8.4, §8.5 | `proved`; the natural-log case is a **known** result (Topsøe's inequality gives the better constant 4), kept only as a self-contained remark; no novelty is claimed for the base-$b$ statements, which follow from the sharpness of the constant 4, nor for the statements on $B(\mathcal H)$ (Proposition 8.3 (i), `proved`, given the cited standard facts (F1)–(F3) of §8.5, without the Holevo bound; the statement that the other pairs on $B(\mathcal H)$ have $H(\rho)+H(\sigma)=\infty$ is part of Proposition 8.3 (a), given the cited bound on the entropy of a mixture, remark of §6.2) |
| OZ-6 | The corrected form: with $\lvert(\varphi-\psi)(A)\rvert$ in place of $\lvert\varphi-\psi\rvert(A)$ the inequality holds with the constant 4 for the natural logarithm and every base $b\le e$ (base 2 included), and with the question's constant 8 exactly for the bases $b\le e^2$; in base $b$ the constant $c$ works for all pairs exactly when $c\ge4\ln b$; this holds on $M_d$ for each $d\ge2$ (on $M_1$ both sides are 0) and for normal states on $B(\mathcal H)$ with $\dim\mathcal H=\infty$ whose midpoint $\omega$ has $H(\omega)\lt\infty$ (for the other pairs on $B(\mathcal H)$, $H(\rho)+H(\sigma)=\infty$, the printed $\delta$ is the undefined expression $\infty-\infty$, and nothing is claimed) | Statement P, Lemma 8.1, Proposition 8.2 (ii), Proposition 8.3 (a), (ii) | §8 | `proved`; a **corollary of published results** (Liu; Topsøe; the Holevo bound), not claimed as new; on $B(\mathcal H)$ (Proposition 8.3 (ii)) also given the cited standard facts (F1)–(F3) of §8.5, and, for the statement that the other pairs have $H(\rho)+H(\sigma)=\infty$, the cited bound on the entropy of a mixture (remark of §6.2) |
| OZ-W10 | The base-10 instances W10a–c of Proposition 8.2 (instances of OZ-5 and OZ-6): in base 10, **(L)** and the corrected form with the constant 8 fail for explicit commuting qubit pairs | §8.4 (explicit instances), §11 | §8.4, §11; `cert/CERT.md` §7 | `certified` (W10, both scripts): the signs of $Q_a,Q_b,Q_c,Q_c'$, the exact values of $\mathrm{Tr}(SA^2)$, the decimal constants of `cert/CERT.md` §7.4 and the other two-script checks listed there in §7.1; checked by one script only, not `certified`: the exact left terms, the bounds on $\delta$, the comparisons with the hand bounds, the parameter identification, and the rearranged forms after "Equivalently" in §11 (hand rewritings, `proved`; in that form `W10.py` only); hand proofs (§8.4): `proved` |

## 0. Summary

Ozawa asked (verbatim in §1.1) whether $\lvert\varphi-\psi\rvert(A)\le(8\delta(\varphi,\psi)(\varphi+\psi)(A^2))^{1/2}$ for every $A\ge0$. Read literally, with $\lvert\varphi-\psi\rvert$ the absolute value of the hermitian functional $\varphi-\psi$, the answer is **no**, already for pure states on $M_2(\mathbb{C})$ and for an explicit rational witness.

| Id | Statement (short) | Ledger | Status |
| --- | --- | --- | --- |
| A1 | Two explicit rational witnesses ($m=5$ and $m=7$) violate the inequality strictly, with the natural logarithm and with base 2 | OZ-1 | `formalized`: the full statement, with every quantity defined from the matrices (`ozawa_literal_fails_m5`, `_m5_bits`, `_m7`, `_m7_bits`), and the negated universal statement (`ozawa_question_literal_false`, `_bits`, `_rpow`), see §12. The sign of LHS² − RHS² is also `certified` (OZ-1). Complete hand proof (§5): `proved` |
| A2 | Closed form on a one-parameter family of pure qubit states | OZ-1 | `proved` (§4) |
| A3 | No constant in place of 8 rescues the inequality: LHS/RHS is unbounded on the family, with an explicit lower bound | OZ-1 | `proved` (§6.1) |
| A4 | On the same states, with $A=(\rho+\sigma)^{-1}$, the quotient $\lvert\varphi-\psi\rvert(A)^2/(\varphi+\psi)(A^2)$ equals 2 at every value of $\delta$ in $(0,\ln2]$: no function of $\delta$ that is somewhere below 2 rescues it, in particular no $C\delta^{\alpha}$ with $C>0$, $\alpha>0$ | OZ-2 | `proved` (§6.2) |
| B, B′ | Complement, elementary (Cauchy–Schwarz): $\mathrm{Tr}(\lvert\rho-\sigma\rvert A)^2\le2 \mathrm{Tr}((\rho+\sigma)A^2)$ for all states on $M_d$, every $d\ge1$, and all self-adjoint $A$ (so the quotient of the two sides is at most 2 wherever it is defined). So the literal inequality holds for every pair with $\delta\ge1/4$ and, at every value $\delta\in(0,1/4)$, fails for some pair and some $A>0$. The same holds in base 2, and in every base $b>1$ with $\delta_b$ in place of $\delta$, for the values $t\in(0,1/4)$ with $t\le\log_b2$ (every $t\in(0,1/4)$ when $b\le16$). (The case $\delta=0$ is not part of OZ-3. By the strict concavity of $H$, which is cited in the remark of §6.2 and not proved in this file, $\delta=0$ only for $\rho=\sigma$, and then both sides are 0.) | OZ-3 | `proved` (§6.3, §6.4) |
| A5 | Variants: an explicit witness with faithful (full-rank) states (natural log and base 2); faithful witnesses in every base $b>1$; witnesses in $M_d(\mathbb{C})$ for every $d\ge2$ and in $B(\mathcal H)$ with $\dim\mathcal H=\infty$, in every base | OZ-4 | `proved` (§6.5; the cases on $B(\mathcal H)$ given the cited Takesaki fact of §1.3) |
| C | **Known result.** For commuting states the literal inequality is true, with the natural logarithm and in base 2. Topsøe's inequality ([IEEE Trans. Inform. Theory 46 (2000) 1602–1609](https://doi.org/10.1109/18.850703)) with the Cauchy–Schwarz inequality gives it with the constant 4; the two-point case of the Taylor argument of Ozawa's own paper [arXiv:2009.00837](https://arxiv.org/abs/2009.00837), display (17), gives the constant 8. In base $b$ it holds for every $b\le e^2$ and fails for some commuting pair for every $b>e^2$ (Proposition 8.2 (i)); the same for normal states on $B(\mathcal H)$, $\dim\mathcal H=\infty$, with $H(\omega)\lt\infty$ (Proposition 8.3 (i)) | OZ-5 | `proved` (self-contained proof on $M_d$, §7.2, §8.4; on $B(\mathcal H)$, §8.5, given the cited standard facts (F1)–(F3) named there); not a contribution |
| — | The literal reading is the intended one | none | `heuristic` (evidence in §7.1; no claim) |
| P | Corrected form with $\lvert(\varphi-\psi)(A)\rvert$ and the constant 4 (natural log, base 2, every base $b\le e$): a corollary of published results (the measured triangular discrimination of Liu, [arXiv:2303.01952](https://arxiv.org/abs/2303.01952); Topsøe's inequality; the Holevo bound). With the question's constant 8 it holds in base $b$ exactly for $b\le e^2$ (Proposition 8.2 (ii)); the same for normal states on $B(\mathcal H)$, $\dim\mathcal H=\infty$, with $H(\omega)\lt\infty$ (Proposition 8.3 (ii)) | OZ-6 | derivation `proved` (§8; given the cited Holevo bound, and on $B(\mathcal H)$, §8.5, also the cited standard facts (F1)–(F3)); **not claimed as new** |

**Scope: which readings and settings are decided.** Throughout, $\varphi,\psi$ are states: on $M_d$, normalised positive functionals given by density matrices; on $B(\mathcal H)$, normal states, given by density operators (§1.2, §8.5). This is because $H(\varphi)$ is the von Neumann entropy of a state and item (ii) speaks of density matrices (§1.1). The literal reading (bars around the functional) is decided negatively for states on $M_d$, every $d\ge2$ (Theorem A, Corollary A5 (b)), and for normal states on $B(\mathcal H)$ with $\dim\mathcal H=\infty$ (Corollary A5 (b)), in every base $b>1$ (Theorem A (A3), Corollary A5 (c)), with $A\ge0$ as printed (Theorem A, Corollary A5 (b)) and also with $A>0$ (on $M_2$ by Corollary B′ (ii), (iii); on $M_d$ for every $d\ge2$ and on $B(\mathcal H)$ with $\dim\mathcal H=\infty$ by Corollary A5 (b), with the invertible $\hat B=B_m\oplus I\ge0$ of §6.5 (b)); for $d=1$ it holds trivially (§6.5). The other reading, $\lvert(\varphi-\psi)(A)\rvert$, is decided in every base, for every $A\ge0$ and for every self-adjoint $A$: on $M_d$ for each $d\ge2$ by Statement P and Proposition 8.2 (ii) (on $M_1$ both sides are 0), and on $B(\mathcal H)$ with $\dim\mathcal H=\infty$ by Proposition 8.3, for the pairs with $H(\omega)\lt\infty$. The pairs with $H(\omega)=\infty$ exist only when $\dim\mathcal H=\infty$; for them $H(\rho)+H(\sigma)=\infty$ as well (Proposition 8.3 (a), given a cited finite-dimensional bound), so the printed $\delta$ is the expression $\infty-\infty$, which has no value in $\mathbb{R}$ or in the extended reals; the printed right side is then not defined, and nothing is claimed for these pairs, under either reading. Giving $\infty-\infty$ a value would be an added convention, not a reading of the printed formula; no such convention is adopted or decided here. The normalised trace changes nothing (§1.2). The formula $-\mathrm{Tr}(\rho\ln\rho)$ of §1.2 uses a trace and a density operator; for a general von Neumann algebra this file fixes no definition of $H(\varphi)$ (definitions of the entropy of a state of a general operator algebra exist in the literature and were not examined), and nothing is claimed there (§6.5 (b)). Two further classes of functionals are not decided here: positive functionals that are not normalised ($\mathrm{Tr}\rho\ne1$, with $H(\rho)=-\mathrm{Tr}(\rho\ln\rho)$), and singular (non-normal) states on $B(\mathcal H)$, which have no density operator, so that the formula $-\mathrm{Tr}(\rho\ln\rho)$ does not apply to them. For the literal reading the negative answer holds a fortiori on any class of functionals that contains the states and on which the three quantities of the question agree with those of this file for states, since the witnesses are states; beyond that, nothing is claimed for these classes, under either reading. Proposition B and Corollary B′ (i) are stated and proved on $M_d$, $d\ge1$, only; on $B(\mathcal H)$ with $\dim\mathcal H=\infty$ they are not decided here (Corollary B′ (ii), (iii) are carried to $B(\mathcal H)$ by Corollary A5 (b)).

Exact data of the witnesses (all `proved` by hand in §5 and `formalized`, §12; `certified` by OZ-1 with the restriction stated in §9, rows A1-mat5 and A1-mat7: the exact forms $\lvert\varphi-\psi\rvert(A)=5/13$, $7/25$ and $\delta=h(1/26)$, $h(1/50)$ are computed by one certificate script only, the violation itself by both):

| $m$ | $\lvert\varphi-\psi\rvert(A)$ | $(\varphi+\psi)(A^2)$ | $\delta(\varphi,\psi)$ | violation is equivalent to |
| --- | --- | --- | --- | --- |
| 5 | $5/13$ | $1/13$ | $h(1/26)$ | $h(1/26)\lt 25/104$ (natural log), $h(1/26)/\ln2\lt 25/104$ (base 2) |
| 7 | $7/25$ | $1/25$ | $h(1/50)$ | $h(1/50)\lt 49/200$ (natural log), $h(1/50)/\ln2\lt 49/200$ (base 2) |

## 1. The question, conventions, and the literal reading

### 1.1 The question

Source: Oberwolfach Report 22/2018, *Interactions between Operator Space Theory and Quantum Probability with Applications to Quantum Information* (workshop 6–12 May 2018; Oberwolfach Rep. 15 (2018), no. 2), section "Open Problems", item (5), p. 1373; [DOI 10.4171/OWR/2018/22](https://doi.org/10.4171/OWR/2018/22). The text below is the verbatim extraction recorded in the priority-gate report ([GATE.md](GATE.md), 2026-11-27, glyphs checked by Unicode name).

> (5) Narutaka Ozawa:
> (i) Let $H(\varphi)$ denote the von Neumann entropy of $\varphi$ and
>
> ```math
> \delta(\varphi,\psi)=H\bigl((\varphi+\psi)/2\bigr)-\bigl(H(\varphi)+H(\psi)\bigr)/2 .
> ```
>
> Is it true that $|\varphi-\psi|(A)\le\bigl(8\delta(\varphi,\psi)(\varphi+\psi)(A^2)\bigr)^{1/2}$ for every $A\ge 0$?

This file concerns item (i) only. The statement used here is GATE.md's verbatim extraction of 2026-11-27; the publisher PDF was not re-read for this file. It was compared with the publisher PDF ([EMS Press](https://ems.press/content/serial-article-files/46743), p. 1373) by referees on 2026-11-28, who found agreement in every symbol (the bars around $\varphi-\psi$ with the argument $(A)$ outside, the constant 8, the power $1/2$, "for every $A\ge0$", and the same $\delta$). The records: review round 1, adversary, issue 8, with the PDF's content stream decoded by its own script ([reviews/R1-adversary.md](reviews/R1-adversary.md); script `reviews/R1-adversary-work/rawpdf.py`); review round 2, adversary ("Attacks that failed", reading of the source; `pdftotext -layout`) and arbiter ("Checks run", source statement), in [reviews/R2-adversary.md](reviews/R2-adversary.md) and [reviews/R2-arbiter.md](reviews/R2-arbiter.md); the round-2 arbiter's copy of the PDF and its text extraction are kept as `reviews/R2-arbiter-work/src/owr.pdf` and `owr.txt` (item (5)(i) at line 4707 of the text, with the Greek letters and relation signs dropped by the extractor). These are referee records; the statement of this file rests on GATE.md's extraction. Part (ii) of the same item uses the same letters in the same setting (a CPTP map $T$ and $\varphi^{1/2}$) and ends with the words "for every density matrix $\varphi$". So the source places $\varphi,\psi$ among density matrices on a matrix algebra; for such $\varphi,\psi$, $\lvert\varphi-\psi\rvert$ is the absolute value of a hermitian matrix, which is the reading of §1.3. The source fixes no logarithm base (§1.2).

### 1.2 Conventions

- $M_d=M_d(\mathbb{C})$, $d\ge1$; $I$ is the identity and $\mathrm{Tr}$ the trace. $\mathcal H$ denotes a Hilbert space and $B(\mathcal H)$ the bounded operators on it; the letter $H$ always denotes the entropy. For hermitian $X$, $X\ge0$ means positive semidefinite and $X>0$ positive definite. $\lVert X\rVert$ is the operator norm.
- A **state** on $M_d$ is a functional $\varphi(X)=\mathrm{Tr}(\rho X)$ with a **density matrix** $\rho$ ($\rho\ge0$, $\mathrm{Tr}\rho=1$). Throughout, $\varphi,\psi$ have density matrices $\rho,\sigma$, and

```math
D=\rho-\sigma,\qquad S=\rho+\sigma,\qquad \omega=\tfrac12(\rho+\sigma).
```

- A state is **pure** if its density matrix is a rank-one orthogonal projection, and **faithful** if its density matrix is positive definite.
- **Entropy.** Put $\eta(\lambda)=-\lambda\ln\lambda$ for $\lambda>0$ and $\eta(0)=0$. For a density matrix $\tau$ with eigenvalues $\lambda_1,\dots,\lambda_d$ (with multiplicity), $H(\tau)=\sum_j\eta(\lambda_j)$; this is $-\mathrm{Tr}(\tau\ln\tau)$ with the usual convention $0\ln0=0$. The logarithm is natural unless stated. The source does not fix the base. For a base $b>1$ the entropy is $H/\ln b$ and $\delta$ becomes $\delta_b=\delta/\ln b$; in particular $\delta_2=\delta/\ln2$ for base 2. (A1) is proved for the natural logarithm and for base 2; (A3), (A4), Corollary B′ and Corollary A5 are proved for every base $b>1$; Remark C and Statement P are decided for every base $b>1$ in §8.4, and for normal states on $B(\mathcal H)$ with $\dim\mathcal H=\infty$ in §8.5, for the pairs with $H(\omega)\lt\infty$ (for the others the printed $\delta$ is the undefined expression $\infty-\infty$; Proposition 8.3 (a)). If the entropy is defined with the normalised trace $\mathrm{Tr}/d$ (so that the density of the state $\varphi$ is $d\rho$), then $H$ becomes $H-\ln d$ for every state on $M_d$ (since $-\frac1d\mathrm{Tr}(d\rho\ln(d\rho))=-\mathrm{Tr}(\rho\ln\rho)-\ln d$) and $\delta$ is unchanged; the two other quantities of the question, $\lvert\varphi-\psi\rvert(A)$ and $(\varphi+\psi)(A^2)$, are values of functionals and do not involve a trace normalisation. So this choice changes nothing below.
- $\delta(\rho,\sigma)=H(\omega)-\tfrac12(H(\rho)+H(\sigma))$.
- Binary entropy: $h(x)=-x\ln x-(1-x)\ln(1-x)$ for $0\lt x\lt 1$, and $h(0)=h(1)=0$.
- Vectors are columns. For $a,b\in\mathbb{R}^2$, $ab^{T}$ is the matrix with entries $a_ib_j$ and $\langle a,b\rangle=a^{T}b$.

### 1.3 The absolute value $\lvert\varphi-\psi\rvert$

Let $D\in M_d$ be hermitian with spectral decomposition $D=\sum_j\lambda_jP_j$ (distinct real eigenvalues $\lambda_j$; orthogonal projections $P_j\ne0$ with $P_jP_k=0$ for $j\ne k$ and $\sum_jP_j=I$). Define

```math
D_+=\sum_{\lambda_j>0}\lambda_jP_j,\qquad D_-=-\sum_{\lambda_j<0}\lambda_jP_j,\qquad |D|=D_++D_-=\sum_j|\lambda_j|P_j .
```

Then $D_\pm\ge0$, $D=D_+-D_-$, $D_+D_-=0$, $\lvert D\rvert\ge0$ and $\lvert D\rvert^2=\sum_j\lambda_j^2P_j=D^2$. (So $\lvert D\rvert$ is the positive semidefinite square root of $D^2$.)

**Literal reading (the convention of this file).** $\lvert\varphi-\psi\rvert$ is the absolute value of the hermitian functional $\varphi-\psi$, and

```math
|\varphi-\psi|(A)=\mathrm{Tr}\bigl(|\rho-\sigma|A\bigr).
```

In operator algebras, $\lvert\omega\rvert$ for a (normal) functional $\omega$ is its absolute value from the polar decomposition, and for hermitian $\omega$ it equals $\omega_++\omega_-$, the sum of the two parts of the Jordan decomposition, the unique decomposition $\omega=\omega_+-\omega_-$ into positive functionals with $\lVert\omega\rVert=\lVert\omega_+\rVert+\lVert\omega_-\rVert$ (see for example Takesaki, *Theory of Operator Algebras I*, Springer 1979, [DOI 10.1007/978-1-4612-6188-9](https://doi.org/10.1007/978-1-4612-6188-9), Chapter III, §4; cited for the general notion and not re-read for this file). Lemma 0 proves, for $M_d$, the only fact needed here: the functional $X\mapsto\mathrm{Tr}(DX)$ has exactly one such decomposition, and its parts are $X\mapsto\mathrm{Tr}(D_\pm X)$. So the display above is the literal meaning of the printed formula, not a choice.

**Lemma 0** (`proved`). Let $D\in M_d$ be hermitian and $\omega(X)=\mathrm{Tr}(DX)$, with norm $\lVert\omega\rVert=\sup\lbrace\lvert\omega(X)\rvert:\lVert X\rVert\le1\rbrace$. A functional is positive if it is nonnegative on positive semidefinite matrices.
1. $\lVert\omega\rVert=\mathrm{Tr}\lvert D\rvert$.
2. The functionals $\omega_\pm=\mathrm{Tr}(D_\pm\ \cdot\ )$ are positive, $\omega=\omega_+-\omega_-$ and $\lVert\omega_+\rVert+\lVert\omega_-\rVert=\lVert\omega\rVert$.
3. Conversely, if $\omega=\omega_1-\omega_2$ with positive functionals $\omega_1,\omega_2$ and $\lVert\omega_1\rVert+\lVert\omega_2\rVert=\lVert\omega\rVert$, then $\omega_1=\omega_+$ and $\omega_2=\omega_-$. Hence $\omega_1+\omega_2=\mathrm{Tr}(\lvert D\rvert\ \cdot\ )$.

*Proof.* (a) For $B\ge0$ and any $X$: $\lvert\mathrm{Tr}(BX)\rvert\le\lVert X\rVert\mathrm{Tr}B$. Indeed, for an orthonormal basis $(e_k)$, $\mathrm{Tr}(BX)=\mathrm{Tr}(B^{1/2}XB^{1/2})=\sum_k\langle B^{1/2}e_k,XB^{1/2}e_k\rangle$, and each term is at most $\lVert X\rVert\lVert B^{1/2}e_k\rVert^2$ in absolute value; $\sum_k\lVert B^{1/2}e_k\rVert^2=\mathrm{Tr}B$.

(b) Part 1. By (a), $\lvert\omega(X)\rvert\le\lvert\mathrm{Tr}(D_+X)\rvert+\lvert\mathrm{Tr}(D_-X)\rvert\le\lVert X\rVert(\mathrm{Tr}D_++\mathrm{Tr}D_-)=\lVert X\rVert\mathrm{Tr}\lvert D\rvert$. Let $P=\sum_{\lambda_j>0}P_j$. Then $PD=DP=D_+$ and $(I-P)D=-D_-$. The matrix $X_0=2P-I$ is hermitian with $X_0^2=I$, so $\lVert X_0\rVert=1$, and $\omega(X_0)=\mathrm{Tr}(PD)-\mathrm{Tr}((I-P)D)=\mathrm{Tr}D_++\mathrm{Tr}D_-$. So the supremum equals $\mathrm{Tr}\lvert D\rvert$.

(c) Every linear functional on $M_d$ is $X\mapsto\mathrm{Tr}(BX)$ for a unique $B\in M_d$ (the bilinear form $(B,X)\mapsto\mathrm{Tr}(BX)$ is nondegenerate, since $\mathrm{Tr}(BB^\dagger)>0$ for $B\ne0$, and $M_d$ is finite-dimensional). If the functional is positive then $\langle\xi,B\xi\rangle=\mathrm{Tr}(B\xi\xi^\dagger)\ge0$ for every vector $\xi$, so $B\ge0$; and then its norm is $\mathrm{Tr}B$ by part 1 applied to $B$. Conversely, for $B\ge0$ the functional $\mathrm{Tr}(B\ \cdot\ )$ is positive, since $\mathrm{Tr}(BX)=\mathrm{Tr}(X^{1/2}BX^{1/2})\ge0$ for $X\ge0$.

(d) Part 2. By (c), $\omega_\pm$ are positive with norms $\mathrm{Tr}D_\pm$; $\omega=\omega_+-\omega_-$ because $D=D_+-D_-$; and $\mathrm{Tr}D_++\mathrm{Tr}D_-=\mathrm{Tr}\lvert D\rvert=\lVert\omega\rVert$ by part 1.

(e) Part 3. By (c), $\omega_i=\mathrm{Tr}(B_i\ \cdot\ )$ with $B_i\ge0$, $B_1-B_2=D$ and $\mathrm{Tr}B_1+\mathrm{Tr}B_2=\mathrm{Tr}D_++\mathrm{Tr}D_-$. For $B\ge0$ and an orthogonal projection $Q$, $\mathrm{Tr}(QB)=\mathrm{Tr}(QBQ)\ge0$. With $P$ as in (b),

```math
\mathrm{Tr}D_+=\mathrm{Tr}(PD)=\mathrm{Tr}(PB_1)-\mathrm{Tr}(PB_2)\le\mathrm{Tr}(PB_1)\le\mathrm{Tr}B_1,
```

```math
\mathrm{Tr}D_-=-\mathrm{Tr}((I-P)D)=\mathrm{Tr}((I-P)B_2)-\mathrm{Tr}((I-P)B_1)\le\mathrm{Tr}((I-P)B_2)\le\mathrm{Tr}B_2 .
```

Adding the two lines gives $\mathrm{Tr}D_++\mathrm{Tr}D_-\le\mathrm{Tr}B_1+\mathrm{Tr}B_2$, which is an equality by hypothesis. So every inequality above is an equality; in particular $\mathrm{Tr}(PB_2P)=0$ and $\mathrm{Tr}((I-P)B_1(I-P))=0$. A positive semidefinite matrix with trace 0 is 0, so $PB_2P=0$, that is $(B_2^{1/2}P)^\dagger(B_2^{1/2}P)=0$, hence $B_2P=0=PB_2$. In the same way $B_1(I-P)=0=(I-P)B_1$, so $B_1=PB_1P$. Therefore $D_+=PDP=PB_1P-PB_2P=B_1$ and $B_2=B_1-D=D_+-D=D_-$. ∎

### 1.4 The literal inequality

With these conventions Ozawa's inequality (i) reads

```math
\textbf{(L)}\qquad \mathrm{Tr}\bigl(|\rho-\sigma|A\bigr)\le\Bigl(8\,\delta(\rho,\sigma)\,\mathrm{Tr}\bigl((\rho+\sigma)A^2\bigr)\Bigr)^{1/2}\qquad\text{for every }A\ge0 .
```

We write LHS and RHS for its two sides. For $A\ge0$ the left side is nonnegative: $\mathrm{Tr}(\lvert D\rvert A)=\mathrm{Tr}(A^{1/2}\lvert D\rvert A^{1/2})\ge0$. The right side is defined when $\delta\ge0$. (That $\delta\ge0$ for every pair of states, by concavity of $H$, is a standard fact; it is not cited as an input of this file. Wherever the sign is used, it is derived for the pairs in question, as follows. For the failures of **(L)** and of the corrected form (Theorem A, Corollaries B′ (ii), (iii) and A5; the failure parts of Propositions 8.2 (i), (ii) and 8.3 (i), (ii), which include the failures of **(L)** for commuting pairs in every base $b>e^2$ (Remark C); and the base-10 instances W10a–c of §11), $\delta$ is computed explicitly and positive, or the inequality is stated in squared form; in Corollary B′ (i), $\delta$ is assumed to be at least $1/4$, and in its base-2 form and in (iii), $\delta_2$, resp. $\delta_b$, is assumed to be at least $1/4$ (so $\delta>0$). For the failure parts of Propositions 8.2 and 8.3, $\delta>0$ is computed for both witnesses in the proof of Proposition 8.2 (first witness: $\delta=\frac12\phi(t)\ge\frac12t^2>0$; second witness: $0\lt\delta$ in the first display) and is kept by the extension of Step 8 of §8.5 ("$\delta$ is unchanged"); W10a and W10b are the first witness with $t=\frac1{10}$ and W10c is the second witness (§8.4), and $\delta>0$ is also one of the two-script checks of W10 (`cert/CERT.md` §7.1). The sign is used in four ways. (1) Where a multiple $k\delta$ is bounded by $k\delta/\ln b$ with $\ln b\le1$, or $4\delta$ by $c\delta_b$ with $c\ge4\ln b$, that is, wherever $\delta$ is rescaled to $\delta_b=\delta/\ln b$: in the base-2 form of Remark C ($8\delta\le8\delta_2$), in the base-2 form of Statement P ($4\delta\le4\delta_2$), in the base-$b$ sentences of Remark C and of Statement P and in the sufficiency parts of Proposition 8.2 (i), (ii) ($4\delta\le c\delta_b$), and in the sufficiency parts of Proposition 8.3 (i), (ii) (Steps 7 and 6 of §8.5). (2) Where a squared inequality is restated in the printed form with a square root, whose radicand must be nonnegative: Remark C ("So **(L)** is true for commuting states") and Statement P ("that is, …"); and, with $\delta$ computed or assumed as stated above, the equivalence at the end of this subsection as used in §5.1, §5.2 and §6.5 (a), (c), and §6.4 (i) ("take square roots"). (3) In Steps 4–6 of §8.5, for the matrix approximants: $\delta_n\ge0$. (4) Where a strict inequality between the two sides is concluded from a bound on their quotient by $\delta\cdot\mathrm{Tr}(SA^2)$ or $\delta_b\mathrm{Tr}(SA^2)$, which must be positive: in the proof of (A3) ("Since $\delta>0$ and $\mathrm{Tr}(S_mA_m^2)>0$", §6.1; so also in Corollary A5 (c)), and in the failure parts of Propositions 8.2 (i), (ii) and 8.3 (i), (ii) ("since $\delta_b \mathrm{Tr}(SA^2)>0$ both inequalities fail", proof of Proposition 8.2; Step 8 of §8.5). The sign is derived: by (7.1) for commuting pairs on $M_d$ (a complete argument in this file); by the chain of §8.3, $4\delta\ge T\ge0$ with $T$ the constant of Lemma 8.1, for all pairs on $M_d$, given the cited Holevo bound; by (7.2), termwise, for commuting pairs on $B(\mathcal H)$ with $H(\omega)\lt\infty$ (Step 7 of §8.5, given the cited standard facts (F1)–(F3)); and by Proposition 8.3 (a), whose proof uses the chain of §8.3 and so the cited Holevo bound, for all pairs on $B(\mathcal H)$ with $H(\omega)\lt\infty$.) So **(L)** fails for $(\rho,\sigma,A)$ with $\delta(\rho,\sigma)\ge0$ exactly when

```math
\mathrm{Tr}\bigl(|\rho-\sigma|A\bigr)^2>8\,\delta(\rho,\sigma)\,\mathrm{Tr}\bigl((\rho+\sigma)A^2\bigr).
```

## 2. Statements

**The family.** For a real number $m>0$ put $N=m^2$ and

```math
\rho=\begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad
\sigma_m=vv^{T},\quad v=\Bigl(\frac{N-1}{N+1},\frac{2m}{N+1}\Bigr),\qquad
A_m=\frac{1}{N+1}\begin{pmatrix}1&-m\\-m&N\end{pmatrix}=\frac{1}{N+1}uu^{T},\quad u=(1,-m).
```

Write $D_m=\rho-\sigma_m$ and $S_m=\rho+\sigma_m$. (In terms of the angle $\theta\in(0,\pi)$ with $\cos\theta=(N-1)/(N+1)$ and $\sin\theta=2m/(N+1)$, that is $m=\cot(\theta/2)$: $\sigma_m$ is the projection onto $(\cos\theta,\sin\theta)$, and $1/(N+1)=\sin^2(\theta/2)$. The ledger row OZ-1 states the family in this angle form, with $x=\sin^2(\theta/2)=1/(N+1)$.)

The two rational witnesses:

```math
m=5:\quad \sigma_5=\frac{1}{169}\begin{pmatrix}144&60\\60&25\end{pmatrix},\ v=\Bigl(\frac{12}{13},\frac{5}{13}\Bigr),\qquad A_5=\frac{1}{26}\begin{pmatrix}1&-5\\-5&25\end{pmatrix},\ u=(1,-5);
```

```math
m=7:\quad \sigma_7=\frac{1}{625}\begin{pmatrix}576&168\\168&49\end{pmatrix},\ v=\Bigl(\frac{24}{25},\frac{7}{25}\Bigr),\qquad A_7=\frac{1}{50}\begin{pmatrix}1&-7\\-7&49\end{pmatrix},\ u=(1,-7).
```

> **Theorem A (negative answer to (5)(i), literal reading).**
>
> **(A1) Explicit witnesses.** For $m=5$ and for $m=7$: $\rho$ and $\sigma_m$ are density matrices of pure states on $M_2(\mathbb{C})$, $A_m\ge0$, and **(L)** fails strictly for $(\rho,\sigma_m,A_m)$, with the entropy taken in natural logarithm and also in base 2. Exactly:
> - $m=5$: LHS $=5/13$, $\mathrm{Tr}(S_5A_5^2)=1/13$, $\delta=h(1/26)$, and $8\cdot h(1/26)\cdot\frac{1}{13}\lt \bigl(\frac{5}{13}\bigr)^2$, $\ 8\cdot\frac{h(1/26)}{\ln 2}\cdot\frac{1}{13}\lt \bigl(\frac{5}{13}\bigr)^2$;
> - $m=7$: LHS $=7/25$, $\mathrm{Tr}(S_7A_7^2)=1/25$, $\delta=h(1/50)$, and $8\cdot h(1/50)\cdot\frac{1}{25}\lt \bigl(\frac{7}{25}\bigr)^2$, $\ 8\cdot\frac{h(1/50)}{\ln 2}\cdot\frac{1}{25}\lt \bigl(\frac{7}{25}\bigr)^2$.
>
> **(A2) Closed form.** For every real $m>0$: $\rho,\sigma_m$ are pure states, $A_m$ is a rank-one orthogonal projection, $\lvert D_m\rvert=\frac{2m}{N+1}I$, and
>
> ```math
> \mathrm{Tr}(|D_m|A_m)=\frac{2m}{N+1},\qquad \mathrm{Tr}(S_mA_m^2)=\frac{2}{N+1},\qquad \delta(\rho,\sigma_m)=h\Bigl(\frac{1}{N+1}\Bigr),
> ```
>
> ```math
> \frac{\mathrm{LHS}^2}{\mathrm{RHS}^2}=\frac{\mathrm{Tr}(|D_m|A_m)^2}{8\,\delta(\rho,\sigma_m)\,\mathrm{Tr}(S_mA_m^2)}=\frac{N}{4\bigl((N+1)\ln(N+1)-N\ln N\bigr)} .
> ```
>
> **(A3) No constant.** For every real $m\ge1$,
>
> ```math
> \mathrm{Tr}(|D_m|A_m)^2>\frac{m}{\sqrt2}\ \delta(\rho,\sigma_m)\,\mathrm{Tr}(S_mA_m^2).
> ```
>
> So for every $C>0$ the inequality **(L)** with $C$ in place of 8 fails for $(\rho,\sigma_m,A_m)$ whenever $m\ge\max(1,\sqrt2 C)$, and LHS/RHS $>(m/(8\sqrt2))^{1/2}\to\infty$. With the logarithm to a base $b>1$ (so $\delta_b=\delta/\ln b$) the same holds for $m\ge\max(1,\sqrt2 C/\ln b)$.
>
> **(A4) No function of $\delta$.** For every real $m>0$ the matrix $B_m=S_m^{-1}$ exists, is positive definite, and
>
> ```math
> \mathrm{Tr}(|D_m|B_m)^2=2\,\mathrm{Tr}(S_mB_m^2).
> ```
>
> Moreover $\lbrace\delta(\rho,\sigma_m):m\ge1\rbrace=(0,\ln2]$. Consequently, for every $t_0\in(0,\ln2]$ and every real $c\lt 2$ there are pure states $\varphi,\psi$ on $M_2(\mathbb{C})$ with $\delta(\varphi,\psi)=t_0$ and a matrix $A>0$ with $\lvert\varphi-\psi\rvert(A)^2>c (\varphi+\psi)(A^2)$. In particular, if $F:(0,\ln2]\to\mathbb{R}$ is any function with $F(t_0)\lt 2$ for some $t_0$, then the inequality $\lvert\varphi-\psi\rvert(A)^2\le F(\delta(\varphi,\psi)) (\varphi+\psi)(A^2)$ fails for some pure qubit states and some $A>0$. This covers $F(t)=Ct^{\alpha}$ for all $C>0$, $\alpha>0$, and $F(t)=8t$ at every $t_0\lt 1/4$.

> **Proposition B (the quotient is at most 2 wherever it is defined; an elementary Cauchy–Schwarz bound).** For all $d\ge1$, all density matrices $\rho,\sigma\in M_d$ and all self-adjoint $A\in M_d$:
>
> ```math
> \bigl|\mathrm{Tr}(|\rho-\sigma|A)\bigr|\le\sqrt{\mathrm{Tr}(\rho A^2)}+\sqrt{\mathrm{Tr}(\sigma A^2)},\qquad\text{hence}\qquad \mathrm{Tr}(|\rho-\sigma|A)^2\le2\,\mathrm{Tr}\bigl((\rho+\sigma)A^2\bigr).
> ```
>
> The proof (§6.3) applies the Cauchy–Schwarz inequality once to each state. The proposition is recorded because it fixes the threshold in Corollary B′, not as a contribution.

> **Corollary B′ (threshold).** (i) **(L)** holds for every pair of states with $\delta(\rho,\sigma)\ge1/4$, on $M_d$ for every $d\ge1$. (ii) For every $t\in(0,1/4)$ there are pure states on $M_2(\mathbb{C})$ with $\delta=t$ and some $A>0$ for which **(L)** fails. The same two statements hold with $\delta_2$ in place of $\delta$ (base 2), with $t\in(0,1/4)$ again. (iii) *Every base.* For a base $b>1$, (i) holds with $\delta_b$ in place of $\delta$, and (ii) holds with $\delta_b$ in place of $\delta$ for every $t\in(0,1/4)$ with $t\le\log_b2=\ln2/\ln b$; for $b\le16$ this is every $t\in(0,1/4)$, since $\log_b2\ge1/4$ exactly when $b\le16$. (For $b>16$ the family does not attain the values $t\in(\log_b2,1/4)$ of $\delta_b$; by the bound $\delta\le\ln2$, cited in the remark of §6.2 and not proved in this file, no pair attains them.) (The number $1/4$ is the bound 2 of Proposition B divided by the constant 8 of **(L)**: $8\delta\ge2$ exactly when $\delta\ge1/4$.)

> **Corollary A5 (variants).** (a) *Faithful states.* Let $\varepsilon=1/1000$, $\rho_\varepsilon=(1-\varepsilon)\rho+\frac{\varepsilon}{2}I$ and $\sigma_\varepsilon=(1-\varepsilon)\sigma_7+\frac{\varepsilon}{2}I$. These are positive definite density matrices, and **(L)** fails strictly for $(\rho_\varepsilon,\sigma_\varepsilon,A_7)$, in natural logarithm and in base 2. (b) *All dimensions.* For every $d\ge2$ there are states on $M_d(\mathbb{C})$ and $A\ge0$ for which **(L)** fails; the same holds for normal states on $B(\mathcal H)$ with $\dim\mathcal H=\infty$. The failures with $A>0$ of Corollary B′ (ii), (iii) also occur on $M_d$ for every $d\ge2$, with a positive definite $A$, and for normal states on $B(\mathcal H)$ with $\dim\mathcal H=\infty$, with an $A$ such that $A\ge\varepsilon I$ for some $\varepsilon>0$ (so $A$ is positive and invertible). (c) *Every base.* For every base $b>1$ there are faithful states on $M_2(\mathbb{C})$ and $A\ge0$ for which **(L)** with $\delta_b$ in place of $\delta$ fails, and (b) holds with $\delta_b$ in place of $\delta$.

> **Remark C (commuting states; a known result, restated for completeness).** If $\rho\sigma=\sigma\rho$, then for every self-adjoint $A$ (in particular every $A\ge0$), with the natural logarithm,
>
> ```math
> \mathrm{Tr}(|\rho-\sigma|A)^2\le8\,\delta(\rho,\sigma)\,\mathrm{Tr}\bigl((\rho+\sigma)A^2\bigr).
> ```
>
> The same holds in base 2, since $\delta_2=\delta/\ln2\ge\delta$ (here $\delta\ge0$ by (7.1), which also makes the square root in **(L)** defined for commuting pairs, and $\ln2\lt 1$ by Lemma 3 (b)). So **(L)** is true for commuting states, with the natural logarithm and in base 2. With the logarithm to a base $b>1$ ($\delta_b=\delta/\ln b$) the inequality with the constant 8 holds for all commuting pairs when $b\le e^2$, and fails for some commuting pair of states on $M_2(\mathbb{C})$ with $A=I$ when $b>e^2$ (Proposition 8.2 (i), §8.4). This is not new: Topsøe's inequality (2000) with the Cauchy–Schwarz inequality gives it with the better constant 4, and the commutative argument of Ozawa's own paper has the same shape and gives 8. Both are credited in §7.2, before the proof.

Theorem A answers the question as printed. Proposition B, Remark C and the corollaries are complements: they are not needed for the negative answer.

## 3. Preliminaries

**Lemma 1** (`proved`). Let $D\in M_d$ be hermitian and $s\ge0$. If $D^2=s^2I$, then $\lvert D\rvert=sI$.

*Proof.* In the spectral decomposition $D=\sum_j\lambda_jP_j$ we have $D^2P_j=\lambda_j^2P_j$, and also $D^2P_j=s^2P_j$. Since $P_j\ne0$, $\lambda_j^2=s^2$, so $\lvert\lambda_j\rvert=s$ for every $j$. Hence $\lvert D\rvert=\sum_j\lvert\lambda_j\rvert P_j=s\sum_jP_j=sI$. ∎

(The second certificate script uses the equivalent route "$sI\ge0$ and $(sI)^2=D^2$, and the positive semidefinite square root is unique". Lemma 1 does not need the uniqueness theorem.)

**Lemma 2** (`proved`). (a) If $P\in M_d$ is a rank-one orthogonal projection, then $H(P)=0$. (b) If $P\in M_2$ is a rank-one orthogonal projection and $0\le x\le1$, then $\tau=(1-x)(I-P)+xP$ is a density matrix with eigenvalues $x$ and $1-x$, and $H(\tau)=h(x)$.

*Proof.* (a) The eigenvalues of $P$ are $1$ (once) and $0$ ($d-1$ times), and $\eta(1)=\eta(0)=0$. (b) In $M_2$ the projection $I-P$ also has rank one. Take unit vectors $f$ in the range of $P$ and $f'$ in the range of $I-P$; they are orthogonal, $\tau f=xf$ and $\tau f'=(1-x)f'$. So $\tau$ has eigenvalues $x,1-x\ge0$ with sum 1, and $H(\tau)=\eta(x)+\eta(1-x)=h(x)$. ∎

**Lemma 3 (scalar facts)** (`proved`).
- (a) $e^{s}\ge1+s$ for all real $s$, with equality only at $s=0$. Hence $\ln t\le t-1$ for $t>0$, with equality only at $t=1$, and $\ln(1+w)\lt w$ for $w>0$.
- (b) $e>2$. Hence $\ln2\lt 1$.
- (c) $\ln2>2/3$.
- (d) $\ln y\le2\sqrt y-2$ for $y>0$.
- (e) For $0\lt x\lt 1$: $h(x)>0$ and $h(x)\lt x\bigl(1+\ln(1/x)\bigr)$. The function $h$ is continuous and strictly increasing on $(0,1/2]$, $h(1/2)=\ln2$ and $h(x)\to0$ as $x\to0^+$. So $h$ maps $(0,1/2]$ bijectively onto $(0,\ln2]$.

*Proof.* (a) Let $g(s)=e^s-1-s$. Then $g(0)=0$ and $g'(s)=e^s-1$ is negative for $s\lt 0$ and positive for $s>0$, so $g(s)>0$ for $s\ne0$. With $s=\ln t$ this is $t\ge1+\ln t$, with equality only at $t=1$. With $t=1+w$, $w>0$: $\ln(1+w)\lt w$.

(b) $e=\sum_{k\ge0}1/k!>1+1=2$, and $\ln$ is strictly increasing, so $\ln2\lt \ln e=1$.

(c) The line $t\mapsto\frac23-\frac49(t-\frac32)$ is the tangent to the graph of $1/t$ at $t=\frac32$, and the graph lies above it: for $t>0$,

```math
\frac1t-\Bigl(\frac23-\frac49\Bigl(t-\frac32\Bigr)\Bigr)=\frac{4t^2-12t+9}{9t}=\frac{(2t-3)^2}{9t}\ge0,
```

with equality only at $t=3/2$. Integrating over $[1,2]$, where $\int_1^2(t-\frac32)dt=0$: $\ln2=\int_1^2\frac{dt}{t}>\frac23$.

(d) By (a) with $t=\sqrt y$: $\frac12\ln y\le\sqrt y-1$.

(e) For $0\lt x\lt 1$ both terms $x\ln(1/x)$ and $(1-x)\ln(1/(1-x))$ of $h(x)$ are positive. By (a) with $w=x/(1-x)$: $(1-x)\ln\frac{1}{1-x}=(1-x)\ln\bigl(1+\frac{x}{1-x}\bigr)\lt x$, so $h(x)\lt x\ln(1/x)+x$. By (d) with $y=1/x$: $\ln(1/x)\lt 2/\sqrt x$, so $h(x)\lt 2\sqrt x+x\to0$ as $x\to0^+$. Next, $h'(x)=-\ln x+\ln(1-x)=\ln\frac{1-x}{x}>0$ for $0\lt x\lt 1/2$, so $h$ is strictly increasing on $(0,1/2]$; it is continuous there, and $h(1/2)=\ln2$. By the intermediate value theorem every value in $(0,\ln2]$ is attained exactly once on $(0,1/2]$. ∎

## 4. The family: proof of (A2)

**Lemma 4** (`proved`). Let $m>0$ be real, $N=m^2$, $e_1=(1,0)$, $u=(1,-m)$, $u'=(m,1)$, and $v$ as in §2. Put $f_1=u'/\sqrt{N+1}$, $f_2=u/\sqrt{N+1}$, $A'=f_1f_1^{T}$ and $E=f_1f_2^{T}+f_2f_1^{T}$.
1. $(f_1,f_2)$ is an orthonormal basis of $\mathbb{R}^2$ (hence of $\mathbb{C}^2$). $A_m=f_2f_2^{T}$ and $A'$ are rank-one orthogonal projections with $A_m+A'=I$ and $A_mA'=A'A_m=0$. In particular $A_m\ge0$, $A_m^2=A_m$ and $\mathrm{Tr}A_m=1$.
2. $e_1=(mf_1+f_2)/\sqrt{N+1}$ and $v=(mf_1-f_2)/\sqrt{N+1}$. In particular $\lvert v\rvert=1$, so $\sigma_m=vv^{T}$ is a rank-one orthogonal projection, and so is $\rho=e_1e_1^{T}$.
3. $\rho=\dfrac{NA'+mE+A_m}{N+1}$ and $\sigma_m=\dfrac{NA'-mE+A_m}{N+1}$. Hence

```math
D_m=\frac{2m}{N+1}E,\qquad S_m=\frac{2N}{N+1}A'+\frac{2}{N+1}A_m .
```

4. $E^2=I$. Hence $D_m^2=\bigl(\frac{2m}{N+1}\bigr)^2I$.

*Proof.* 1. $\langle u,u'\rangle=m-m=0$ and $\lvert u\rvert^2=1+m^2=N+1=\lvert u'\rvert^2$, so $f_1,f_2$ are orthonormal. For a unit vector $f$, the matrix $ff^{T}$ is real symmetric, $(ff^{T})^2=f(f^{T}f)f^{T}=ff^{T}$, and $\langle y,ff^{T}y\rangle=\lvert\langle f,y\rangle\rvert^2\ge0$ for all $y\in\mathbb{C}^2$ (with $f$ real); its range is spanned by $f$ and its trace is $\lvert f\rvert^2=1$. So $A'$ and $f_2f_2^{T}$ are rank-one orthogonal projections. $f_2f_2^{T}=uu^{T}/(N+1)$, which is $A_m$ as defined in §2 (the entries of $uu^{T}$ are $1,-m,-m,m^2$). The matrix $f_1f_1^{T}+f_2f_2^{T}$ fixes $f_1$ and $f_2$, so it is $I$. Finally $f_2f_2^{T}f_1f_1^{T}=f_2(f_2^{T}f_1)f_1^{T}=0$, and likewise in the other order.

2. $mu'+u=(m^2+1,\ m-m)=(N+1)e_1$ and $mu'-u=(m^2-1,\ 2m)=(N+1)v$. Dividing by $N+1$ and using $u'=\sqrt{N+1}f_1$, $u=\sqrt{N+1}f_2$ gives the two formulas. By orthonormality $\lvert v\rvert^2=(m^2+1)/(N+1)=1$.

3. By 2, $\rho=e_1e_1^{T}=\frac{1}{N+1}(mf_1+f_2)(mf_1+f_2)^{T}=\frac{1}{N+1}\bigl(m^2f_1f_1^{T}+m(f_1f_2^{T}+f_2f_1^{T})+f_2f_2^{T}\bigr)$, and the same with $-f_2$ in place of $f_2$ for $\sigma_m$. Subtracting and adding gives $D_m$ and $S_m$.

4. $E^2=f_1(f_2^{T}f_1)f_2^{T}+f_1(f_2^{T}f_2)f_1^{T}+f_2(f_1^{T}f_1)f_2^{T}+f_2(f_1^{T}f_2)f_1^{T}=f_1f_1^{T}+f_2f_2^{T}=I$. ∎

**Proof of (A2).** Let $s=2m/(N+1)>0$ and $x=1/(N+1)\in(0,1)$.
- By Lemma 4 (2), $\rho$ and $\sigma_m$ are rank-one orthogonal projections: pure states. By Lemma 4 (1), $A_m$ is a rank-one orthogonal projection.
- By Lemma 4 (4) and Lemma 1, $\lvert D_m\rvert=sI$. So $\mathrm{Tr}(\lvert D_m\rvert A_m)=s \mathrm{Tr}A_m=s$.
- By Lemma 4 (3) and (1), $S_mA_m=\frac{2}{N+1}A_m$, so $\mathrm{Tr}(S_mA_m^2)=\mathrm{Tr}(S_mA_m)=\frac{2}{N+1}=2x$.
- By Lemma 4 (3) and $A'=I-A_m$: $\omega=\frac12S_m=(1-x)(I-A_m)+xA_m$. By Lemma 2 (b), $H(\omega)=h(x)$, and by Lemma 2 (a), $H(\rho)=H(\sigma_m)=0$. So $\delta(\rho,\sigma_m)=h(x)$.
- Therefore, using $s^2=4Nx^2$,

```math
\frac{\mathrm{Tr}(|D_m|A_m)^2}{8\,\delta\,\mathrm{Tr}(S_mA_m^2)}=\frac{4Nx^2}{16\,x\,h(x)}=\frac{N}{4(N+1)h(x)},
\qquad (N+1)h(x)=\ln(N+1)+N\ln\frac{N+1}{N}=(N+1)\ln(N+1)-N\ln N. \qquad\blacksquare
```

*Smallest case, $m=1$.* Then $\sigma_1=\mathrm{diag}(0,1)$ commutes with $\rho$, $D_1=\mathrm{diag}(1,-1)$, $\lvert D_1\rvert=I$, $S_1=I$, $A_1=\frac12\begin{pmatrix}1&-1\\-1&1\end{pmatrix}$. Directly: LHS $=\mathrm{Tr}A_1=1$, $\mathrm{Tr}(S_1A_1^2)=1$, $\delta=H(I/2)=\ln2$; these agree with $2m/(N+1)=1$, $2/(N+1)=1$, $h(1/2)=\ln2$, and the closed form gives $1/(8\ln2)\lt 1$: no violation at $m=1$, as Remark C (§7.2) requires for commuting states.

## 5. The explicit witnesses: proof of (A1)

(A1) is the case $m=5$ and $m=7$ of (A2) together with four scalar inequalities. For the reader who wants to check the two witnesses without Lemma 4, §5.1 and §5.2 verify them by entry arithmetic.

### 5.1 The witness $m=5$, entry by entry

- $v=(12/13,5/13)$ has $\lvert v\rvert^2=(144+25)/169=1$, so $\sigma_5=vv^{T}=\frac{1}{169}\begin{pmatrix}144&60\\60&25\end{pmatrix}$ is a rank-one orthogonal projection, like $\rho$. Both are density matrices of pure states: $H(\rho)=H(\sigma_5)=0$ (Lemma 2 (a)).
- $u=(1,-5)$ has $\lvert u\rvert^2=26$, so $A_5=\frac{1}{26}uu^{T}$ is the orthogonal projection onto the line spanned by $u$: $A_5\ge0$, $A_5^2=A_5$, $\mathrm{Tr}A_5=1$.
- $D=\rho-\sigma_5=\frac{1}{169}\begin{pmatrix}25&-60\\-60&-25\end{pmatrix}$, and $D^2=\frac{1}{169^2}\begin{pmatrix}25^2+60^2&0\\0&60^2+25^2\end{pmatrix}=\frac{4225}{169^2}I=\frac{25}{169}I$, because the off-diagonal entries are $25\cdot(-60)+(-60)\cdot(-25)=0$ and $4225=25\cdot169$. By Lemma 1, $\lvert D\rvert=\frac{5}{13}I$, so LHS $=\mathrm{Tr}(\lvert D\rvert A_5)=\frac{5}{13}$.
- $S=\rho+\sigma_5=\frac{1}{169}\begin{pmatrix}313&60\\60&25\end{pmatrix}$. With $u'=(5,1)$:

```math
Su=\frac{1}{169}\begin{pmatrix}313-300\\60-125\end{pmatrix}=\frac{1}{169}\begin{pmatrix}13\\-65\end{pmatrix}=\frac{1}{13}u,\qquad
Su'=\frac{1}{169}\begin{pmatrix}1565+60\\300+25\end{pmatrix}=\frac{325}{169}\begin{pmatrix}5\\1\end{pmatrix}=\frac{25}{13}u'.
```

- Hence $SA_5=\frac{1}{26}(Su)u^{T}=\frac{1}{13}A_5$ and $\mathrm{Tr}(SA_5^2)=\mathrm{Tr}(SA_5)=\frac{1}{13}$.
- $u\perp u'$, and $I-A_5$ is the projection onto the line spanned by $u'$. So $\omega=S/2$ has eigenvalue $\frac{1}{26}$ on $u$ and $\frac{25}{26}$ on $u'$: $\omega=\frac{25}{26}(I-A_5)+\frac{1}{26}A_5$, and by Lemma 2 (b), $H(\omega)=h(1/26)$. So $\delta=h(1/26)$.
- **(L)** fails if and only if $\bigl(\frac{5}{13}\bigr)^2>8 \delta\cdot\frac{1}{13}$, that is $\delta\lt\frac{25}{104}$ (and $\delta_2=\delta/\ln2\lt\frac{25}{104}$ in base 2). The threshold is $\frac{25}{169}\cdot\frac{13}{8}=\frac{25}{104}$.

### 5.2 The witness $m=7$, entry by entry

- $v=(24/25,7/25)$ has $\lvert v\rvert^2=(576+49)/625=1$; $\sigma_7=vv^{T}=\frac{1}{625}\begin{pmatrix}576&168\\168&49\end{pmatrix}$ is a rank-one orthogonal projection. $u=(1,-7)$ has $\lvert u\rvert^2=50$; $A_7=\frac{1}{50}uu^{T}\ge0$ is the orthogonal projection onto the line spanned by $u$.
- $D=\rho-\sigma_7=\frac{1}{625}\begin{pmatrix}49&-168\\-168&-49\end{pmatrix}$, $D^2=\frac{49^2+168^2}{625^2}I=\frac{30625}{625^2}I=\frac{49}{625}I$ (off-diagonal entries $49\cdot(-168)+(-168)\cdot(-49)=0$; $30625=49\cdot625$). By Lemma 1, $\lvert D\rvert=\frac{7}{25}I$ and LHS $=\frac{7}{25}$.
- $S=\rho+\sigma_7=\frac{1}{625}\begin{pmatrix}1201&168\\168&49\end{pmatrix}$. With $u'=(7,1)$:

```math
Su=\frac{1}{625}\begin{pmatrix}1201-1176\\168-343\end{pmatrix}=\frac{1}{625}\begin{pmatrix}25\\-175\end{pmatrix}=\frac{1}{25}u,\qquad
Su'=\frac{1}{625}\begin{pmatrix}8407+168\\1176+49\end{pmatrix}=\frac{1225}{625}\begin{pmatrix}7\\1\end{pmatrix}=\frac{49}{25}u'.
```

- Hence $\mathrm{Tr}(SA_7^2)=\mathrm{Tr}(SA_7)=\frac{1}{25}$, $\omega=\frac{49}{50}(I-A_7)+\frac{1}{50}A_7$, and $\delta=h(1/50)$.
- **(L)** fails if and only if $\bigl(\frac{7}{25}\bigr)^2>8 \delta\cdot\frac{1}{25}$, that is $\delta\lt\frac{49}{200}$ (and $\delta_2\lt\frac{49}{200}$ in base 2). The threshold is $\frac{49}{625}\cdot\frac{25}{8}=\frac{49}{200}$.

### 5.3 By hand, $m=5$, natural logarithm: $\ln26\lt 21/4$

By definition $h(1/26)=\frac{1}{26}\ln26+\frac{25}{26}\ln\frac{26}{25}$. By Lemma 3 (a), $\ln\frac{26}{25}=\ln\bigl(1+\frac{1}{25}\bigr)\lt\frac{1}{25}$, so

```math
h\Bigl(\frac{1}{26}\Bigr)<\frac{1+\ln26}{26},\qquad\text{and}\qquad \frac{1+\ln26}{26}<\frac{25}{104}\iff\ln26<\frac{21}{4}.
```

(Multiply the second inequality by 26: $1+\ln26\lt\frac{25\cdot26}{104}=\frac{25}{4}$, that is $\ln26\lt\frac{21}{4}$.) Now $26\lt 32=2^5$, so $\ln26\lt 5\ln2\lt 5\lt\frac{21}{4}$ by Lemma 3 (b). Hence $h(1/26)\lt\frac{25}{104}$, and

```math
8\cdot h\Bigl(\frac{1}{26}\Bigr)\cdot\frac{1}{13}<8\cdot\frac{25}{104}\cdot\frac{1}{13}=\frac{25}{169}=\Bigl(\frac{5}{13}\Bigr)^2. \qquad\blacksquare
```

### 5.4 By hand, the other three cases

All three use $h(1/n)\lt(1+\ln n)/n$ for $n=N+1$, which is Lemma 3 (e) at $x=1/n$.

- **$m=7$, natural logarithm.** $50\lt 64=2^6$, so $\ln50\lt 6\ln2\lt 6$ (Lemma 3 (b)). Hence $h(1/50)\lt\frac{1+6}{50}=\frac{28}{200}\lt\frac{49}{200}$.
- **$m=7$, base 2.** $\frac{h(1/50)}{\ln2}\lt\frac{1}{50}\bigl(\frac{1}{\ln2}+\frac{\ln50}{\ln2}\bigr)\lt\frac{1}{50}\bigl(\frac32+6\bigr)=\frac{30}{200}\lt\frac{49}{200}$, using $1/\ln2\lt 3/2$ (Lemma 3 (c)) and $\ln50\lt 6\ln2$.
- **$m=5$, base 2.** $26=2^5\cdot\frac{13}{16}$ and $\ln\frac{13}{16}\le\frac{13}{16}-1=-\frac{3}{16}$ (Lemma 3 (a)), so $\ln26\le5\ln2-\frac{3}{16}$. Hence

```math
\frac{h(1/26)}{\ln2}<\frac{1}{26}\Bigl(\frac{1}{\ln2}+5-\frac{3}{16\ln2}\Bigr)=\frac{1}{26}\Bigl(5+\frac{13}{16}\cdot\frac{1}{\ln2}\Bigr)<\frac{1}{26}\Bigl(5+\frac{13}{16}\cdot\frac32\Bigr)=\frac{199}{832}<\frac{200}{832}=\frac{25}{104}.
```

With §5.1 and §5.2 this proves (A1). ∎

### 5.5 Values `certified` by OZ-1

Independently of §§5.1–5.4, certificate OZ-1 evaluates both sides of **(L)** from the definitions (eigenvalues, spectral projections or the square-root characterisation of $\lvert D\rvert$, entropies) for the family at $m=1,\dots,7$, and decides the sign of LHS² − RHS². What it certifies, exactly ([cert/CERT.md](cert/CERT.md) §1, §3):
- **Inputs:** the exact rational matrices $\rho,\sigma_m,A_m$ of §2 for $m=1,\dots,7$ (for $m=5,7$ also typed in literally and compared with the family formula). Exact checks: trace 1, positive semidefinite, $A_m\ge0$.
- **Decision:** `OZ-1.py` (python-flint 0.7.1, Arb, 256 bits): the ball of LHS² − 8δ·Tr(SA²) is strictly positive or strictly negative. `OZ-1_x.py` (Python standard library only: `fractions` and `math.isqrt`): exact rational eigenvalues, rational enclosures of the logarithms from the series $\ln y=2 \mathrm{artanh}\frac{y-1}{y+1}$ with 60 terms and an explicit tail bound, and LHS² compared with the rational interval for 8δ·Tr(SA²). An undecided interval counts as FAIL; there is no tolerance other than strict separation. The working precision (256 bits) and the number of series terms (60) are implementation parameters, not thresholds: they only have to be large enough for the intervals to separate from 0, and a script fails if they are not.
- **Result:** both PASS and all 14 verdicts agree. Violation for $m=4,5,6,7$ (natural log) and $m=5,6,7$ (base 2); no violation for $m=1,2,3$ (natural log) and $m=1,2,3,4$ (base 2).

`Certified` constants, copied from [cert/CERT.md](cert/CERT.md) §4. Digits are truncated, not rounded: for each quoted string $t$ with $k$ decimals, the value lies in $[t,t+10^{-k})$. Each output proves this on its own. The Arb ball in the "Certified constants" block of `cert/OZ-1.out` is contained in $[t,t+10^{-k})$. `cert/OZ-1_x.out` prints the two exact endpoints of its rational interval truncated toward zero to 25 decimals; the two printed strings coincide and begin with $t$, and since every value in the table is positive, the exact interval lies in $[t,t+10^{-k})$. (A printed interval of `cert/OZ-1_x.out` is a pair of truncated endpoints, not an enclosure; its decisions use the exact `Fraction` endpoints. See [cert/CERT.md](cert/CERT.md) §3, which also records that the docstring of the printing routine says "toward -inf" by mistake.) No more decimals are quoted than `cert/OZ-1_x.out` prints, which is 25 for the values of $\delta$:

| $m$ | LHS | $\mathrm{Tr}((\rho+\sigma)A^2)$ | $\delta$ (natural log) | (LHS/RHS)², natural log | $\delta_2$ (base 2) | (LHS/RHS)², base 2 |
| --- | --- | --- | --- | --- | --- | --- |
| 5 | 5/13 | 1/13 | 0.1630236294943659404692593… | 1.47453848334865481700577… | 0.2351933818192414914154291… | 1.02207219236025795050724… |
| 7 | 7/25 | 1/25 | 0.0980391132797319806122594… | 2.49900261032501436705753… | 0.1414405425418206451543789… | 1.73217661355872738185832… |

Status of this table: `certified` (OZ-1), with one restriction: the exact equality LHS $=5/13$, resp. $7/25$, is computed by `OZ-1_x.py` only, while `OZ-1.py` gives an Arb ball of LHS that contains it (row A1-mat5 of §9); the column $\mathrm{Tr}((\rho+\sigma)A^2)$ is exact in both scripts. The hand proofs above do not use the table. On 2026-11-27 both scripts were also run again unchanged (the same script text as archived; for the hashes see [cert/CERT.md](cert/CERT.md) §6); their output bodies are identical to the archived ones (`prover/out/OZ-1.rerun.out`, `prover/out/OZ-1_x.rerun.out`; a convenience check, not a new certificate). On 2026-11-28 the reproduction harness `cert/run_cert.sh` was run twice from a fresh clone, with the same result (`cert/rerun/20261128T182724Z/`, `cert/rerun/20261128T185852Z/`; [cert/CERT.md](cert/CERT.md) §6).

### 5.6 Remark: where the family starts to violate

By (A2), (LHS/RHS)² $=(1-x)/(4h(x))$ with $x=1/(N+1)$. On $(0,1/2]$ the numerator is positive and strictly decreasing in $x$ and $h$ is positive and strictly increasing (Lemma 3 (e)), so the quotient is strictly decreasing in $x$, hence strictly increasing in $m$ on $[1,\infty)$ (`proved`); in base 2 the quotient is $\ln2$ times this one and has the same properties. It is also continuous in $m$: $m\mapsto x=1/(m^2+1)$ is continuous, the numerator $1-x$ is continuous, and $h$ is continuous and positive on $(0,1/2]$ (Lemma 3 (e)). The `certified` signs are strict: the quotient (in the base used) is $\lt 1$ at $m=3$ and $>1$ at $m=4$ (natural log), and $\lt 1$ at $m=4$ and $>1$ at $m=5$ (base 2). By the intermediate value theorem and strict monotonicity, the quotient equals 1 at exactly one real $m_\ast\ge1$, which lies in $(3,4)$ (natural log), resp. $(4,5)$ (base 2); it is $\lt 1$ for $m\lt m_\ast$ and $>1$ for $m>m_\ast$. So, among real $m\ge1$, the triple $(\rho,\sigma_m,A_m)$ violates **(L)** exactly for $m>m_\ast$ with a threshold $m_\ast\in(3,4)$ for the natural logarithm and $m_\ast\in(4,5)$ for base 2. In particular the first violating integer is $m=4$ (natural log) and $m=5$ (base 2).

## 6. Unboundedness and the exact size of the failure

### 6.1 Proof of (A3)

Let $m\ge1$, so $N\ge1$, and $x=1/(N+1)$. By (A2),

```math
\frac{\mathrm{Tr}(|D_m|A_m)^2}{\delta(\rho,\sigma_m)\,\mathrm{Tr}(S_mA_m^2)}=\frac{2N}{(N+1)h(x)} .
```

By Lemma 3 (e), $(N+1)h(x)\lt(N+1)x\bigl(1+\ln(1/x)\bigr)=1+\ln(N+1)$. By Lemma 3 (d), $1+\ln(N+1)\le2\sqrt{N+1}-1\lt 2\sqrt{N+1}$. And $N+1\le2N$. Hence

```math
\frac{2N}{(N+1)h(x)}>\frac{2N}{1+\ln(N+1)}>\frac{N}{\sqrt{N+1}}\ge\frac{N}{\sqrt{2N}}=\frac{m}{\sqrt2}.
```

Since $\delta>0$ and $\mathrm{Tr}(S_mA_m^2)>0$, this is the displayed inequality of (A3). If $m\ge\max(1,\sqrt2 C)$ then $m/\sqrt2\ge C$, so $\mathrm{Tr}(\lvert D_m\rvert A_m)^2>C \delta \mathrm{Tr}(S_mA_m^2)$. With $C=8$: (LHS/RHS)² $>m/(8\sqrt2)$. For base $b$, $\delta_b=\delta/\ln b$, so the quotient with $\delta_b$ exceeds $m\ln b/\sqrt2$, which is at least $C$ when $m\ge\sqrt2 C/\ln b$. ∎

*Check against the certificate.* For $C=8$ the bound guarantees a violation from $m=12$ on ($11^2\lt 128\le12^2$). It is cruder than, and consistent with, the `certified` first violating integer $m=4$ (natural log).

### 6.2 Proof of (A4)

By Lemma 4 (3), $S_m=\frac{2N}{N+1}A'+\frac{2}{N+1}A_m$ with $A',A_m$ orthogonal projections, $A'A_m=A_mA'=0$, $A'+A_m=I$. Put

```math
B_m=\frac{N+1}{2N}A'+\frac{N+1}{2}A_m .
```

Then $S_mB_m=A'+A_m=I$, so $B_m=S_m^{-1}$; its eigenvalues $\frac{N+1}{2N}$ and $\frac{N+1}{2}$ are positive, so $B_m>0$; and $\mathrm{Tr}B_m=\frac{N+1}{2N}+\frac{N+1}{2}=\frac{(N+1)^2}{2N}$. Since $\lvert D_m\rvert=sI$ with $s=2m/(N+1)$ (A2), and $S_mB_m^2=B_m$:

```math
\frac{\mathrm{Tr}(|D_m|B_m)^2}{\mathrm{Tr}(S_mB_m^2)}=\frac{s^2(\mathrm{Tr}B_m)^2}{\mathrm{Tr}B_m}=s^2\,\mathrm{Tr}B_m=\frac{4N}{(N+1)^2}\cdot\frac{(N+1)^2}{2N}=2 .
```

*Range of $\delta$.* $\delta(\rho,\sigma_m)=h(1/(m^2+1))$ by (A2). The map $m\mapsto1/(m^2+1)$ is continuous and strictly decreasing on $[1,\infty)$, equals $1/2$ at $m=1$ and tends to $0$; so it maps $[1,\infty)$ onto $(0,1/2]$. By Lemma 3 (e), $\lbrace\delta(\rho,\sigma_m):m\ge1\rbrace=(0,\ln2]$.

*Consequences.* Let $t_0\in(0,\ln2]$ and $c\lt 2$. Choose $m\ge1$ with $\delta(\rho,\sigma_m)=t_0$. Then $\mathrm{Tr}(\lvert D_m\rvert B_m)^2=2 \mathrm{Tr}(S_mB_m^2)>c \mathrm{Tr}(S_mB_m^2)$, because $\mathrm{Tr}(S_mB_m^2)=\mathrm{Tr}B_m>0$. If $F(t_0)\lt 2$, take $c=F(t_0)$. For $F(t)=Ct^\alpha$ take any $t_0\in(0,\ln2]$ with $t_0\le C^{-1/\alpha}$, so that $F(t_0)\le1$. For $F(t)=8t$ take any $t_0\lt 1/4$ (note $1/4\lt 2/3\lt\ln2$ by Lemma 3 (c)). ∎

*Smallest case, $m=1$:* $B_1=I$, $\lvert D_1\rvert=I$, and $\mathrm{Tr}(I)^2=4=2 \mathrm{Tr}(I)$.

*Remark (cited facts; used in no proof of a failure of **(L)**).* $(0,\ln2]$ is the whole range of $\delta$ over pairs of distinct states: $\delta>0$ for $\rho\ne\sigma$ by strict concavity of $H$, and $\delta\le\ln2$ by the standard bound $H(\sum_ip_i\rho_i)\le\sum_ip_iH(\rho_i)+H(p)$ (for example Nielsen–Chuang, *Quantum Computation and Quantum Information*, [DOI 10.1017/CBO9780511976667](https://doi.org/10.1017/CBO9780511976667), the section on the entropy of a mixture of quantum states; cited from memory, not re-read for this file). The bound is stated there for density matrices. It is used in exactly two places, and each statement that rests on it holds only given this cited bound. (1) The parenthesis of Corollary B′ (iii): for $b>16$ no pair attains the values $t\in(\log_b2,1/4)$ of $\delta_b$. (2) Step 5 of §8.5, for two density matrices with equal weights, $H(\frac12\rho+\frac12\sigma)\le\frac12H(\rho)+\frac12H(\sigma)+\ln2$: there it proves the inequality $H(\omega)\le\frac12(H(\rho)+H(\sigma))+\ln2$ of Proposition 8.3 (a) for normal states on $B(\mathcal H)$ with $H(\rho)+H(\sigma)\lt\infty$, and hence that a pair on $B(\mathcal H)$ with $H(\omega)=\infty$ has $H(\rho)+H(\sigma)=\infty$. It is used in no proof of a failure of **(L)** and in no proof of an inequality between the two sides of the question or of its corrected form (Theorem A, Proposition B, Corollaries B′ (i), (ii) and A5, Remark C, Statement P, Propositions 8.2 and 8.3 (i), (ii)).

*Every base.* With the logarithm to a base $b>1$, $\delta_b=\delta/\ln b$, so by the range statement above the family attains every value of $\delta_b$ in $(0,\log_b2]$, where $\log_b2=\ln2/\ln b$. The identity $\mathrm{Tr}(\lvert D_m\rvert B_m)^2=2 \mathrm{Tr}(S_mB_m^2)$ does not involve a logarithm, so the consequences above hold with $\delta_b$ in place of $\delta$ and $(0,\log_b2]$ in place of $(0,\ln2]$ (for $F(t)=Ct^\alpha$ take $t_0\in(0,\log_b2]$ with $t_0\le C^{-1/\alpha}$; for $F(t)=8t$ take any $t_0\in(0,\log_b2]$ with $t_0\lt 1/4$).

### 6.3 Proof of Proposition B

Proposition B is elementary: it is the Cauchy–Schwarz inequality, applied once to each state, after writing $\lvert D\rvert=UD$ with a hermitian unitary $U$. The priority re-check ([GATE-RECHECK-2026-11-28b.md](GATE-RECHECK-2026-11-28b.md)) found no source that states it, but it is not presented as a contribution; its role is to locate the threshold of Corollary B′.

Let $D=\rho-\sigma=\sum_j\lambda_jP_j$ and $P=\sum_{\lambda_j\ge0}P_j$. The matrix $U=2P-I$ is hermitian with $U^2=I$, and $UP_j=P_j$ if $\lambda_j\ge0$, $UP_j=-P_j$ if $\lambda_j\lt 0$. Hence $UD=\sum_j\lvert\lambda_j\rvert P_j=\lvert D\rvert$, and

```math
\mathrm{Tr}(|D|A)=\mathrm{Tr}(U\rho A)-\mathrm{Tr}(U\sigma A).
```

Let $\tau$ be a density matrix. With the Hilbert–Schmidt inner product $\langle X,Y\rangle=\mathrm{Tr}(X^\dagger Y)$ and $(\tau^{1/2}U)^\dagger=U\tau^{1/2}$, the Cauchy–Schwarz inequality gives

```math
|\mathrm{Tr}(U\tau A)|=\bigl|\langle\tau^{1/2}U,\ \tau^{1/2}A\rangle\bigr|\le\bigl(\mathrm{Tr}(U\tau U)\bigr)^{1/2}\bigl(\mathrm{Tr}(A\tau A)\bigr)^{1/2}=\bigl(\mathrm{Tr}(\tau A^2)\bigr)^{1/2},
```

because $\mathrm{Tr}(U\tau U)=\mathrm{Tr}(\tau U^2)=\mathrm{Tr}\tau=1$ and $\mathrm{Tr}(A\tau A)=\mathrm{Tr}(\tau A^2)$ for self-adjoint $A$. Applying this to $\tau=\rho$ and $\tau=\sigma$ gives the first inequality, and $(a+b)^2\le2(a^2+b^2)$ gives the second. ∎

*Smallest cases.* $d=1$: $\rho=\sigma=1$, $D=0$, and $0\le4A^2$. $d=2$, $m=1$, $A=I$: $4\le2\cdot2$, an equality, as in (A4).

### 6.4 Proof of Corollary B′

(i) Let $A\ge0$. By Proposition B, $\mathrm{Tr}(\lvert D\rvert A)^2\le2 \mathrm{Tr}(SA^2)\le8 \delta \mathrm{Tr}(SA^2)$ when $\delta\ge1/4$; take square roots (both sides of **(L)** are nonnegative). (ii) Let $t\in(0,1/4)$. By (A4) there is $m\ge1$ with $\delta(\rho,\sigma_m)=t$, and $\mathrm{Tr}(\lvert D_m\rvert B_m)^2=2 \mathrm{Tr}(S_mB_m^2)>8t \mathrm{Tr}(S_mB_m^2)$ since $8t\lt 2$ and $\mathrm{Tr}(S_mB_m^2)>0$; so **(L)** fails for $(\rho,\sigma_m,B_m)$, and $B_m>0$. For base 2 repeat both arguments with $\delta_2=\delta/\ln2$, whose values on the family fill $(0,1]\supset(0,1/4)$. (iii) For base $b$: Proposition B involves no logarithm, so $\mathrm{Tr}(\lvert D\rvert A)^2\le2 \mathrm{Tr}(SA^2)\le8\delta_b\mathrm{Tr}(SA^2)$ when $\delta_b\ge1/4$, which is (i). For (ii), by the remark "Every base" of §6.2 the values of $\delta_b$ on the family fill $(0,\log_b2]$; for $t\in(0,1/4)$ with $t\le\log_b2$ choose $m\ge1$ with $\delta_b(\rho,\sigma_m)=t$ and argue as in (ii). Finally $\log_b2\ge1/4\iff4\ln2\ge\ln b\iff b\le16$. ∎

So, as a bound required to hold for all pairs with a given value of $\delta$, the literal inequality is decided by the comparison of $8\delta$ with the number 2 alone (for particular pairs, for example commuting ones, it holds below that threshold: Remark C). (Corrected 2026-11-28, review round 4; this sentence said before that the constant 8 and the factor $\delta$ play no role beyond the comparison of $8\delta$ with the number 2.)

### 6.5 Proof of Corollary A5

(a) (The value $\varepsilon=1/1000$ is only a convenient small rational number: the last bullet shows that the inequality needed holds with a wide margin.) Let $x=1/50$, $s=7/25$ and $A=A_7$, and recall from (A2) and Lemma 4 for $m=7$: $D_7^2=s^2I$, $S_7A=\frac{1}{25}A$, $\omega=(1-x)(I-A)+xA$.
- For a rank-one orthogonal projection $P\in M_2$: $(1-\varepsilon)P+\frac{\varepsilon}{2}I=(1-\frac{\varepsilon}{2})P+\frac{\varepsilon}{2}(I-P)$. By Lemma 2 (b) (with $1-\frac{\varepsilon}{2}$ in the place of $x$) this is a density matrix with eigenvalues $1-\frac{\varepsilon}{2}=\frac{1999}{2000}$ and $\frac{\varepsilon}{2}=\frac{1}{2000}$, both positive, and with entropy $h(1-\frac{\varepsilon}{2})=h(\frac{\varepsilon}{2})$. So $\rho_\varepsilon,\sigma_\varepsilon$ are positive definite density matrices and $H(\rho_\varepsilon)=H(\sigma_\varepsilon)=h(\frac{1}{2000})$.
- $\rho_\varepsilon-\sigma_\varepsilon=(1-\varepsilon)D_7$, whose square is $((1-\varepsilon)s)^2I$. By Lemma 1, $\lvert\rho_\varepsilon-\sigma_\varepsilon\rvert=(1-\varepsilon)sI=\frac{6993}{25000}I$, so LHS $=\frac{6993}{25000}$.
- $\rho_\varepsilon+\sigma_\varepsilon=(1-\varepsilon)S_7+\varepsilon I$, so $(\rho_\varepsilon+\sigma_\varepsilon)A=\bigl(\frac{999}{1000}\cdot\frac{1}{25}+\frac{1}{1000}\bigr)A=\frac{128}{3125}A$ and $\mathrm{Tr}((\rho_\varepsilon+\sigma_\varepsilon)A^2)=\frac{128}{3125}$.
- $\frac12(\rho_\varepsilon+\sigma_\varepsilon)=(1-\varepsilon)\omega+\frac{\varepsilon}{2}I=(1-y)(I-A)+yA$ with $y=(1-\varepsilon)x+\frac{\varepsilon}{2}=\frac{999}{50000}+\frac{25}{50000}=\frac{64}{3125}$. By Lemma 2 (b) its entropy is $h(y)$. So $\delta_\varepsilon:=\delta(\rho_\varepsilon,\sigma_\varepsilon)=h(\frac{64}{3125})-h(\frac{1}{2000})$, and $0\lt\delta_\varepsilon\lt h(\frac{64}{3125})$ ($h$ is strictly increasing on $(0,1/2]$ and $\frac{1}{2000}\lt\frac{64}{3125}$).
- **(L)** fails if and only if $\delta_\varepsilon\lt\bigl(\frac{6993}{25000}\bigr)^2\big/\bigl(8\cdot\frac{128}{3125}\bigr)=\frac{48902049}{204800000}$.
- By Lemma 3 (e), $h(y)\lt y(1+\ln(1/y))$, and $\frac{1}{y}=\frac{3125}{64}\lt 64=2^6$ (as $3125\lt 4096$), so $\ln(1/y)\lt 6\ln2\lt 6$. Natural logarithm: $\delta_\varepsilon\lt 7y=\frac{448}{3125}=\frac{29360128}{204800000}\lt\frac{48902049}{204800000}$. Base 2: $\frac{\delta_\varepsilon}{\ln2}\lt y\bigl(\frac{1}{\ln2}+6\bigr)\lt y\bigl(\frac32+6\bigr)=\frac{480}{3125}=\frac{31457280}{204800000}\lt\frac{48902049}{204800000}$, by Lemma 3 (c).

(b) Let $d\ge2$ and let $(\rho,\sigma,A)$ be a triple in $M_2$ violating **(L)** (from (A1)). Put $\hat\rho=\rho\oplus0$, $\hat\sigma=\sigma\oplus0$, $\hat A=A\oplus0$ in $M_d$ (block diagonal, with a zero block of size $d-2$). Then $\hat\rho,\hat\sigma$ are density matrices and $\hat A\ge0$. The eigenvalues of $\hat\rho$, $\hat\sigma$, $\frac12(\hat\rho+\hat\sigma)$ are those of $\rho$, $\sigma$, $\omega$ together with $d-2$ further zeros, so $\delta(\hat\rho,\hat\sigma)=\delta(\rho,\sigma)$ (as $\eta(0)=0$). Next, $\lvert\hat\rho-\hat\sigma\rvert=\lvert\rho-\sigma\rvert\oplus0$ (the spectral projections of a block-diagonal hermitian matrix are block diagonal), so $\mathrm{Tr}(\lvert\hat\rho-\hat\sigma\rvert\hat A)=\mathrm{Tr}(\lvert\rho-\sigma\rvert A)$; and $\mathrm{Tr}((\hat\rho+\hat\sigma)\hat A^2)=\mathrm{Tr}((\rho+\sigma)A^2)$. So **(L)** fails for $(\hat\rho,\hat\sigma,\hat A)$.

*Infinite dimension.* Let $\mathcal H$ be a Hilbert space with $\dim\mathcal H=\infty$, write $\mathcal H=\mathbb{C}^2\oplus\mathcal K$, and put $\hat\rho=\rho\oplus0$, $\hat\sigma=\sigma\oplus0$, $\hat A=A\oplus0$ on $\mathcal H$. Then $\hat\rho,\hat\sigma$ are density operators (positive, trace class, trace 1), so $X\mapsto\mathrm{Tr}(\hat\rho X)$ and $X\mapsto\mathrm{Tr}(\hat\sigma X)$ are normal states on $B(\mathcal H)$, and $\hat A\ge0$ is bounded. Each of $\hat\rho$, $\hat\sigma$, $\frac12(\hat\rho+\hat\sigma)$ has the nonzero eigenvalues of $\rho$, $\sigma$, $\omega$ and is 0 on $\mathcal K$, so its von Neumann entropy $-\mathrm{Tr}(\tau\ln\tau)=\sum\eta(\lambda)$ is that of $\rho$, $\sigma$, $\omega$ (as $\eta(0)=0$), and $\delta(\hat\rho,\hat\sigma)=\delta(\rho,\sigma)$; $\lvert\hat\rho-\hat\sigma\rvert=\lvert\rho-\sigma\rvert\oplus0$, and $X\mapsto\mathrm{Tr}(\lvert\hat\rho-\hat\sigma\rvert X)$ is the absolute value of the normal hermitian functional $\varphi-\psi$ (for a trace-class self-adjoint $D$, the absolute value of $\mathrm{Tr}(D\ \cdot\ )$ is $\mathrm{Tr}(\lvert D\rvert\ \cdot\ )$; this is the standard fact cited from Takesaki in §1.3, not re-read, of which Lemma 0 proves the finite-dimensional case); the traces $\mathrm{Tr}(\lvert\hat\rho-\hat\sigma\rvert\hat A)$ and $\mathrm{Tr}((\hat\rho+\hat\sigma)\hat A^2)$ equal those in $M_2$. So **(L)** fails for $(\hat\rho,\hat\sigma,\hat A)$ on $B(\mathcal H)$.

*With $A>0$.* Let $(\rho,\sigma_m,B_m)$ be a triple of Corollary B′ (ii) or (iii) (natural logarithm, base 2 or base $b$), so $B_m>0$ in $M_2$ and **(L)** fails for it. On $M_d$ ($d\ge3$) put $\hat\rho=\rho\oplus0$, $\hat\sigma=\sigma_m\oplus0$ and $\hat B=B_m\oplus I_{d-2}$ (the identity on the added block, in place of the zero block); on $B(\mathcal H)=B(\mathbb{C}^2\oplus\mathcal K)$ put $\hat B=B_m\oplus I_{\mathcal K}$. Then $\hat B\ge\varepsilon I$ with $\varepsilon=\min(\lambda_{\min}(B_m),1)>0$, so $\hat B$ is positive definite on $M_d$ and positive and invertible on $B(\mathcal H)$. The states and $\delta$ are those of the zero-block extension above. Since $\hat\rho$, $\hat\sigma$ and $\lvert\hat\rho-\hat\sigma\rvert=\lvert\rho-\sigma_m\rvert\oplus0$ vanish on the added block, $\mathrm{Tr}(\lvert\hat\rho-\hat\sigma\rvert\hat B)=\mathrm{Tr}(\lvert\rho-\sigma_m\rvert B_m)$ and $\mathrm{Tr}((\hat\rho+\hat\sigma)\hat B^2)=\mathrm{Tr}((\rho+\sigma_m)B_m^2)$, as $\hat B^2=B_m^2\oplus I$. So **(L)** (in the same base) fails for $(\hat\rho,\hat\sigma,\hat B)$ with $\hat B>0$. (For $d=2$ there is nothing to extend.)

The formula $-\mathrm{Tr}(\tau\ln\tau)$ uses a trace and a density operator; for a general von Neumann algebra this file fixes no definition of $H(\varphi)$ (definitions of the entropy of a state of a general operator algebra exist in the literature and were not examined), and nothing is claimed there. (The other reading, $\lvert(\varphi-\psi)(A)\rvert$, and the commuting case on $B(\mathcal H)$ are decided in §8.5 for the pairs with $H(\omega)\lt\infty$; for the other pairs the printed $\delta$ is the undefined expression $\infty-\infty$, Proposition 8.3 (a).) ∎

(c) Let $b>1$. By (A3) with $C=8$ and base $b$, fix $m\ge\max(1,8\sqrt2/\ln b)$, so that $\mathrm{Tr}(\lvert D_m\rvert A_m)^2>8\delta_b(\rho,\sigma_m)\mathrm{Tr}(S_mA_m^2)$. Let $x=1/(N+1)\in(0,1/2]$, $s=2m/(N+1)$, and for $0\le\varepsilon\lt 1$ put $\rho_\varepsilon=(1-\varepsilon)\rho+\frac\varepsilon2I$, $\sigma_\varepsilon=(1-\varepsilon)\sigma_m+\frac\varepsilon2I$. The computation of (a) uses only Lemma 1, Lemma 2 (b), Lemma 4 and the identities $D_m^2=s^2I$, $S_mA_m=2xA_m$, $\omega=(1-x)(I-A_m)+xA_m$ of the proof of (A2), all valid for every real $m>0$; with $m$ in place of 7 it gives: $\rho_\varepsilon,\sigma_\varepsilon$ are density matrices, positive definite for $\varepsilon>0$; $\mathrm{Tr}(\lvert\rho_\varepsilon-\sigma_\varepsilon\rvert A_m)=(1-\varepsilon)s$; $\mathrm{Tr}((\rho_\varepsilon+\sigma_\varepsilon)A_m^2)=(1-\varepsilon)2x+\varepsilon$; $\delta(\rho_\varepsilon,\sigma_\varepsilon)=h(y_\varepsilon)-h(\frac\varepsilon2)$ with $y_\varepsilon=(1-\varepsilon)x+\frac\varepsilon2\in(0,\frac12]$. The function

```math
g(\varepsilon)=(1-\varepsilon)^2s^2-\frac{8}{\ln b}\Bigl(h(y_\varepsilon)-h\bigl(\tfrac\varepsilon2\bigr)\Bigr)\bigl((1-\varepsilon)2x+\varepsilon\bigr)
```

is continuous on $[0,1)$, because $h$ is continuous on $(0,\frac12]$ and $h(z)\to0=h(0)$ as $z\to0^+$ (Lemma 3 (e)), and $g(0)>0$ by the choice of $m$ (at $\varepsilon=0$ the three quantities are those of (A2)). So $g(\varepsilon)>0$ for some $\varepsilon\in(0,1)$. For it $\delta(\rho_\varepsilon,\sigma_\varepsilon)>0$, because $y_\varepsilon-\frac\varepsilon2=(1-\varepsilon)x>0$ and $h$ is strictly increasing on $(0,\frac12]$; so **(L)** in base $b$ fails strictly for the faithful states $\rho_\varepsilon,\sigma_\varepsilon$ and $A_m\ge0$. For (b) in base $b$ apply the block extension above to the triple $(\rho,\sigma_m,A_m)$; it does not change $\delta_b$ or the two traces. ∎

For $d=1$ there is only one state and **(L)** is $0\le0$; more generally Remark C (§7.2) covers every commuting pair on $M_d$, with the natural logarithm and for every base $b\le e^2$ (§8.4).

## 7. Why the literal reading, and the commutative case

### 7.1 Evidence about the intended reading (`heuristic`; no claim about intent)

Theorem A is a statement about the printed formula under the standard meaning of its symbols. Whether that meaning was intended cannot be settled from the sources. The evidence we have, all of it circumstantial:

1. **Notation.** The source prints $\lvert\varphi-\psi\rvert(A)$: the bars enclose the functional and the argument $A$ stands outside, in the same way as in $(\varphi+\psi)(A^2)$ on the right. For a functional, $\lvert\ \cdot\ \rvert$ is the standard notation for the absolute value (§1.3). The other reading would be printed $\lvert(\varphi-\psi)(A)\rvert$. Two further textual points (§1.1): part (ii) of the same item ends "for every density matrix $\varphi$", so $\varphi,\psi$ are density matrices and $\lvert\varphi-\psi\rvert$ is then the absolute value of a matrix; and the restriction "for every $A\ge0$" is natural for the positive functional $\lvert\varphi-\psi\rvert$, while for $\lvert(\varphi-\psi)(A)\rvert$ the inequality would be just as natural for every self-adjoint $A$ (Statement P holds for all of them).
2. **The commutative inequality has exactly this shape and this constant.** In Ozawa's paper [arXiv:2009.00837](https://arxiv.org/abs/2009.00837) ("An entropic proof of cutoff on Ramanujan graphs"; v2 of 2020-11-06, read on 2026-11-27, §2), the proof of his Lemma 2 puts $f(t)=t\log t$, observes $f''(t)=1/t\ge1/(a+b)$ for $t\in[a,b]$, and states the Taylor estimate (17): for $a_i\ge0$, weights $\lambda_i$ and $\bar a=\sum_i\lambda_ia_i$,

```math
\sum_i\lambda_i\bigl(f(a_i)-f(\bar a)\bigr)\ \ge\ \frac12\sum_i\lambda_i\frac{(a_i-\bar a)^2}{a_i+\bar a}\ \ge\ \frac12\sum_i\lambda_i\bigl(a_i^{1/2}-\bar a^{1/2}\bigr)^2 .
```

   (Transcribed from a text extraction of the PDF in which the relation signs were lost; their direction is fixed by the sentence before (17) and by its use in (18).) The two-point case of the first inequality (weights $1/2$, $a_1=p_x$, $a_2=q_x$), then the harmonic–arithmetic mean inequality and the Cauchy–Schwarz inequality, give for probability vectors $p,q$ and real $a_x$ the inequality $\sum_x\lvert p_x-q_x\rvert a_x\le(8\delta(p,q)\sum_x(p_x+q_x)a_x^2)^{1/2}$: this is the inequality of Remark C, proved in full in §7.2. Here $\lvert p-q\rvert$ occurs literally and the derivation produces the constant 8. So item (i), read literally, is the word-for-word noncommutative transcription of an inequality that the commutative argument of Ozawa's paper yields with the same constant. The derivation of the two-point inequality from (17) was written down in our priority-gate report and in this file; the weighted inequality is not stated in his paper. By §7.2 it is in any case a known consequence of Topsøe's inequality, with the better constant 4.
3. **Item (ii) of the same question** is, in the same way, a noncommutative form of the chain (18)–(19) of that paper, $H(P\nu)-H(\nu)\ge\frac12\sum_i\lambda_i\lVert\nu_i^{1/2}-\bar\nu^{1/2}\rVert_2^2\ge1-\lVert P\nu^{1/2}\rVert_2$ with $\bar\nu=P\nu$ (an observation of the priority-gate report, [GATE.md](GATE.md); the displays were read on 2026-11-27, with the same caveat about lost relation signs).
4. **Against, or neutral.** The problem session (2018) predates the paper (2020); the paper never mentions a noncommutative version; no source states the intended reading. A slip for $\lvert(\varphi-\psi)(A)\rvert$, or an unstated restriction, cannot be excluded.

Conclusion, and nothing more: the literal reading is the standard one and is consistent with all the evidence; Theorem A answers the question as printed. If $\lvert(\varphi-\psi)(A)\rvert$ was meant, Theorem A does not address it; §8 shows that the inequality with that reading, and with the constant 4, follows from published results.

### 7.2 The commuting case: a known result, with a self-contained proof (ledger OZ-5)

**What is known.** For commuting states the literal inequality **(L)** is true, and this is not new.

- **Topsøe's inequality.** For probability vectors $p,q$ on a finite set, write $J=\lbrace i:p_i+q_i>0\rbrace$ and $\delta(p,q)=H\bigl(\frac{p+q}{2}\bigr)-\frac12\bigl(H(p)+H(q)\bigr)$ with $H(p)=\sum_i\eta(p_i)$ (natural logarithm). This $\delta(p,q)$ is the Jensen–Shannon divergence of $p$ and $q$, and it is $\delta(\rho,\sigma)$ for the diagonal density matrices $\rho=\mathrm{diag}(p)$, $\sigma=\mathrm{diag}(q)$. Then

  ```math
  \sum_{i\in J}\frac{(p_i-q_i)^2}{p_i+q_i}\ \le\ 4\,\delta(p,q).
  ```

  This is due to F. Topsøe, "Some inequalities for information divergence and related measures of discrimination", [IEEE Trans. Inform. Theory 46 (2000) 1602–1609](https://doi.org/10.1109/18.850703). Topsøe's paper was not read for this file: its bibliographic record was checked through Crossref on 2026-11-28, and the inequality is taken from the gate re-check and from Liu's paper (§8.1). Liu's Table 3 ("A comparison between classical and quantum distances with usages related to QSZK") lists $\frac12\mathrm{TD}\le\mathrm{JS}\le\ln2\cdot\mathrm{TD}$, with $\mathrm{TD}=\frac12\sum_i(p_i-q_i)^2/(p_i+q_i)$ and $\mathrm{JS}=\delta(p,q)$ in natural logarithm (§8.1, item 2), with the citation "[Top00]" and no theorem number; the running text of Liu's §3.3 cites the same two inequalities as "[Top00, Theorem 2]" (HTML and PDF text of v5, read on 2026-11-28; [Top00] in Liu's reference list is the IEEE paper above). The theorem number is Liu's; Topsøe's own numbering was not checked. Because the primary source was not read, a complete proof is given below: (7.2) and (7.3).
- **Consequence for commuting states, with the constant 4.** Topsøe's inequality and the Cauchy–Schwarz inequality give, for commuting $\rho,\sigma$ and self-adjoint $A$,

  ```math
  \mathrm{Tr}(|\rho-\sigma|A)^2\le4\,\delta(\rho,\sigma)\,\mathrm{Tr}\bigl((\rho+\sigma)A^2\bigr),
  ```

  which is the inequality of Remark C with the better constant 4 in place of 8. (The proof is the proof of Remark C below with (7.3) in place of (7.1).) The constant 4 cannot be lowered, already for commuting qubit states: see the remark after (7.3), whose last sentence gives a witness for this inequality.
- **Ozawa's commutative argument.** The Taylor estimate (17) of [arXiv:2009.00837](https://arxiv.org/abs/2009.00837), quoted in §7.1, has the same shape. Its two-point case, followed by the harmonic–arithmetic mean inequality, is (7.1) below, and it gives the constant 8 of the question.

So Remark C is a known result, and the constant 8 in it is not the best one. It is kept here, as a remark with a self-contained proof, for two reasons: it shows that, with the natural logarithm, in base 2 and more generally in every base $b\le e^2$, **(L)** can only fail for noncommuting states on $M_d$ (for a base $b>e^2$ it fails for some commuting pairs as well, Proposition 8.2 (i)), and its proof through (7.1) is the mechanism that explains where the constant 8 of the question may come from (§7.1). No novelty is claimed for it.

Put $f(t)=t\ln t$ for $t>0$ and $f(0)=0$, so that $H(\tau)=-\sum_jf(\lambda_j)$.

**Two-point inequality (7.1), with the constant 8** (`proved`; this is Ozawa's Taylor argument). For $p,q\ge0$ with $p+q>0$ and $a=(p+q)/2$:

```math
\frac{f(p)+f(q)}{2}-f(a)\ \ge\ \frac{(p-q)^2}{8(p+q)} .
```

*Proof.* First, for $a>0$ and $c\ge0$:

```math
f(c)-f(a)-f'(a)(c-a)\ \ge\ \frac{(c-a)^2}{2(a+c)} .\qquad(\ast)
```

If $c>0$: $f$ is twice continuously differentiable on $(0,\infty)$ with $f''(t)=1/t$, so by Taylor's formula with integral remainder the left side of $(\ast)$ equals $\int_a^c(c-t)\frac{dt}{t}$. Every $t$ between $a$ and $c$ satisfies $0\lt t\le a+c$, so $1/t\ge1/(a+c)$. If $c\ge a$, then $c-t\ge0$ on $[a,c]$ and $\int_a^c\frac{c-t}{t}dt\ge\frac{1}{a+c}\int_a^c(c-t)dt=\frac{(c-a)^2}{2(a+c)}$. If $c\lt a$, then $\int_a^c\frac{c-t}{t}dt=\int_c^a\frac{t-c}{t}dt\ge\frac{1}{a+c}\int_c^a(t-c)dt=\frac{(a-c)^2}{2(a+c)}$. If $c=0$: the left side is $0-a\ln a+(\ln a+1)a=a$ and the right side is $a/2$.

Apply $(\ast)$ with $c=p$ and with $c=q$ and take the average. The linear terms cancel, since $(p-a)+(q-a)=0$, and $(p-a)^2=(q-a)^2=(p-q)^2/4$:

```math
\frac{f(p)+f(q)}{2}-f(a)\ \ge\ \frac{(p-q)^2}{16}\Bigl(\frac{1}{a+p}+\frac{1}{a+q}\Bigr)\ \ge\ \frac{(p-q)^2}{16}\cdot\frac{4}{2a+p+q}=\frac{(p-q)^2}{8(p+q)},
```

using $\frac1y+\frac1z\ge\frac{4}{y+z}$ for $y,z>0$ (equivalent to $(y+z)^2\ge4yz$). ∎

This is the argument of Ozawa's (17) for two points with weights $1/2$, followed by the harmonic–arithmetic mean inequality.

**Inequality (7.2): Topsøe's inequality, termwise, with the constant 4** (`proved`; a proof of a published inequality). For $p,q\ge0$ with $p+q>0$ and $a=(p+q)/2$:

```math
\frac{f(p)+f(q)}{2}-f(a)\ \ge\ \frac{(p-q)^2}{4(p+q)} .
```

*Proof.* Put $t=(p-q)/(p+q)\in[-1,1]$, so that $p=a(1+t)$ and $q=a(1-t)$. For $c\ge0$ we have $f(ac)=ac\ln a+af(c)$ (for $c>0$ because $\ln(ac)=\ln a+\ln c$; for $c=0$ both sides are 0). Hence

```math
\frac{f(p)+f(q)}{2}-f(a)=a\ln a\cdot\frac{(1+t)+(1-t)}{2}+\frac a2\bigl(f(1+t)+f(1-t)\bigr)-a\ln a=\frac a2\,\phi(t),\qquad \phi(t)=f(1+t)+f(1-t),
```

and $\frac{(p-q)^2}{4(p+q)}=\frac{(2at)^2}{8a}=\frac a2t^2$. So (7.2) is equivalent to $\phi(t)\ge t^2$ for $t\in[-1,1]$. The function $\phi$ is even, so let $0\le t\le1$. On $[0,1)$ it is twice differentiable, with

```math
\phi(0)=0,\qquad \phi'(t)=\ln(1+t)-\ln(1-t),\quad\phi'(0)=0,\qquad \phi''(t)=\frac{1}{1+t}+\frac{1}{1-t}=\frac{2}{1-t^2}\ \ge\ 2 .
```

So $g(t)=\phi(t)-t^2$ satisfies $g(0)=g'(0)=0$ and $g''\ge0$ on $[0,1)$. Then $g'\ge0$ on $[0,1)$, and so $g\ge0$ on $[0,1)$. At $t=1$: $\phi(1)=f(2)+f(0)=2\ln2>\frac43>1$ by Lemma 3 (c). ∎

**Topsøe's inequality (7.3).** Let $p,q$ be probability vectors on a finite set, $a_i=(p_i+q_i)/2$ and $J=\lbrace i:p_i+q_i>0\rbrace$. Since $H(\tau)=-\sum_jf(\lambda_j)$, summing (7.2) over $i\in J$ (the terms with $i\notin J$ vanish) gives

```math
\delta(p,q)=\sum_i\Bigl(\frac{f(p_i)+f(q_i)}{2}-f(a_i)\Bigr)\ \ge\ \frac14\sum_{i\in J}\frac{(p_i-q_i)^2}{p_i+q_i}.
```

*Remark (the constant 4 is the best one; not used).* For $0\le t\lt 1$, Taylor's formula with integral remainder gives $\phi(t)=\int_0^t(t-u)\phi''(u)du\le\frac{2}{1-t^2}\cdot\frac{t^2}{2}$, so $t^2\le\phi(t)\le t^2/(1-t^2)$. For $p=\bigl(\frac{1+t}{2},\frac{1-t}{2}\bigr)$ and $q=\bigl(\frac{1-t}{2},\frac{1+t}{2}\bigr)$ the right-hand sum in (7.3) is $2t^2$ and, by the first display of the proof of (7.2) with $a=\frac12$, $\delta(p,q)=\frac12\phi(t)$. So the ratio of the sum to $\delta(p,q)$ is $4t^2/\phi(t)\ge4(1-t^2)$, which tends to 4 as $t\to0$. The same pair shows that 4 cannot be lowered in the commuting inequality $\mathrm{Tr}(\lvert\rho-\sigma\rvert A)^2\le4\delta(\rho,\sigma)\mathrm{Tr}((\rho+\sigma)A^2)$ either: for $\rho=\mathrm{diag}(p)$, $\sigma=\mathrm{diag}(q)$ and $A=I$ one has $\lvert\rho-\sigma\rvert=tI$, $\mathrm{Tr}(\lvert\rho-\sigma\rvert A)^2=4t^2$, $\mathrm{Tr}((\rho+\sigma)A^2)=2$ and $\delta=\frac12\phi(t)$, so $\mathrm{Tr}(\lvert\rho-\sigma\rvert A)^2/(\delta\mathrm{Tr}((\rho+\sigma)A^2))=4t^2/\phi(t)\ge4(1-t^2)\to4$. (In general, the matrix $A=\mathrm{diag}(\zeta_i)\ge0$ with $\zeta_i=\lvert p_i-q_i\rvert/(p_i+q_i)$ for $i\in J$ and $\zeta_i=0$ for $i\notin J$ makes the Cauchy–Schwarz step in the proof of Remark C an equality; here this $A$ is $tI$.)

*Proof of Remark C.* Commuting hermitian matrices have a common orthonormal eigenbasis. Conjugating $\rho,\sigma,A$ by the corresponding unitary changes none of $\mathrm{Tr}(\lvert\rho-\sigma\rvert A)$, $\delta(\rho,\sigma)$, $\mathrm{Tr}((\rho+\sigma)A^2)$. So assume $\rho=\mathrm{diag}(p_1,\dots,p_d)$ and $\sigma=\mathrm{diag}(q_1,\dots,q_d)$ with probability vectors $p,q$. Then $\lvert\rho-\sigma\rvert=\mathrm{diag}(\lvert p_i-q_i\rvert)$, $\omega=\mathrm{diag}(a_i)$ with $a_i=(p_i+q_i)/2$, and

```math
\delta(\rho,\sigma)=\sum_i\Bigl(\frac{f(p_i)+f(q_i)}{2}-f(a_i)\Bigr)\ \ge\ \sum_{i\in J}\frac{(p_i-q_i)^2}{8(p_i+q_i)},\qquad J=\lbrace i:p_i+q_i>0\rbrace,
```

by (7.1) (the terms with $i\notin J$ vanish). For self-adjoint $A$, $\mathrm{Tr}(\lvert\rho-\sigma\rvert A)=\sum_{i\in J}\lvert p_i-q_i\rvert A_{ii}$ with real $A_{ii}$, and by the Cauchy–Schwarz inequality

```math
\Bigl(\sum_{i\in J}|p_i-q_i|A_{ii}\Bigr)^2\le\sum_{i\in J}\frac{(p_i-q_i)^2}{p_i+q_i}\cdot\sum_{i\in J}(p_i+q_i)A_{ii}^2\ \le\ 8\,\delta(\rho,\sigma)\sum_i(p_i+q_i)(A^2)_{ii}=8\,\delta(\rho,\sigma)\,\mathrm{Tr}\bigl((\rho+\sigma)A^2\bigr),
```

where $A_{ii}^2\le\sum_j\lvert A_{ij}\rvert^2=(A^2)_{ii}$. ∎

With (7.3) in place of the bound by (7.1), the same two displays give $\mathrm{Tr}(\lvert\rho-\sigma\rvert A)^2\le4\delta(\rho,\sigma)\mathrm{Tr}((\rho+\sigma)A^2)$: this is the known form with the constant 4.

*Smallest cases.* (7.1) and (7.2) at $p=q$: $0\ge0$. At $p=0$, $q=1$ the left side of both is $-f(\frac12)=\frac12\ln2$, and $\frac12\ln2\ge\frac14\ge\frac18$ since $\ln2>\frac23$. Remark C and (7.3) at $d=2$, $p=(1,0)$, $q=(0,1)$ (the pair $m=1$ of the family): $\sum_i(p_i-q_i)^2/(p_i+q_i)=2\le4\ln2\le8\ln2$, again since $\ln2>\frac23$.

*Where the noncommutative transcription breaks.* Commutatively $\lvert p-q\rvert\le p+q$ entrywise, which is what makes the weight $(p_i+q_i)$ in the Cauchy–Schwarz step sufficient. For matrices $\lvert\rho-\sigma\rvert\le c(\rho+\sigma)$ fails for every constant $c$: on the family, $\lvert D_m\rvert=\frac{2m}{N+1}I$ while $S_m$ has the eigenvalue $\frac{2}{N+1}$, so $\langle u,\lvert D_m\rvert u\rangle/\langle u,S_mu\rangle=m$ (by (A2) and Lemma 4).

## 8. The corrected form: a corollary of published results (ledger OZ-6; not claimed as new)

**This section is ledger id OZ-6 (status `proved`). It is not part of OZ-1 to OZ-5 or of Theorem A, and nothing in it is claimed as a result of ours.** It is recorded so that a reader of Theorem A knows what holds for the other reading of the printed formula, $\lvert(\varphi-\psi)(A)\rvert$ in place of $\lvert\varphi-\psi\rvert(A)$.

> **Statement P (a corollary of published results; not claimed).** For all density matrices $\rho,\sigma\in M_d$ and all self-adjoint $A$, with the natural logarithm,
>
> ```math
> \bigl|\mathrm{Tr}\bigl((\rho-\sigma)A\bigr)\bigr|^2\le4\,\delta(\rho,\sigma)\,\mathrm{Tr}\bigl((\rho+\sigma)A^2\bigr),
> ```
>
> that is, $\lvert(\varphi-\psi)(A)\rvert\le(4\delta(\varphi,\psi)(\varphi+\psi)(A^2))^{1/2}$: Ozawa's inequality with $\lvert(\varphi-\psi)(A)\rvert$ in place of $\lvert\varphi-\psi\rvert(A)$, and with 4 in place of 8. It also holds in base 2, because $\delta_2=\delta/\ln2\ge\delta$. (Here $\delta\ge0$, which also makes the square root of the "that is" form defined: the chain of §8.3 gives $4\delta(\rho,\sigma)\ge T\ge0$, with $T\ge0$ by Lemma 8.1 (c), given the cited Holevo bound; and $\ln2\lt 1$ by Lemma 3 (b).) With the logarithm to a base $b>1$ ($\delta_b=\delta/\ln b$): the inequality with the constant 4 holds for all pairs exactly when $b\le e$, and with the constant 8 of the question exactly when $b\le e^2$; for larger $b$ it fails for some commuting pair of states on $M_2(\mathbb{C})$, both for some self-adjoint $A$ and for some $A\ge0$ (Proposition 8.2 (ii), §8.4). For normal states on $B(\mathcal H)$ with $\dim\mathcal H=\infty$ the same holds for every pair whose midpoint has finite entropy; for the other pairs $H(\rho)+H(\sigma)=\infty$ as well, the printed $\delta$ is the undefined expression $\infty-\infty$, and nothing is claimed (Proposition 8.3, §8.5).

### 8.1 Credit: the published ingredients

1. **Liu's measured triangular discrimination.** Y. Liu, "Quantum state testing beyond the polarizing regime and quantum triangular discrimination", computational complexity 34 (2025), article 11, [DOI 10.1007/s00037-025-00273-8](https://doi.org/10.1007/s00037-025-00273-8); [arXiv:2303.01952](https://arxiv.org/abs/2303.01952) v5 (2025-08-31), which is the version read for this revision. With $\rho_0=\rho$ and $\rho_1=\sigma$, Liu defines:
   - the classical triangular discrimination $\mathrm{TD}(p,q)=\frac12\sum_x(p_x-q_x)^2/(p_x+q_x)$;
   - the measured quantum triangular discrimination $\mathrm{QTD}^{\mathrm{meas}}(\rho,\sigma)$, the supremum of $\mathrm{TD}$ of the two outcome distributions over all measurements (POVMs);
   - its closed form $\mathrm{QTD}^{\mathrm{meas}}(\rho,\sigma)=\mathrm{Tr}\bigl(\rho_-\Omega_{\rho_+}(\rho_-)\bigr)$, where $\rho_\pm=\frac12(\rho\pm\sigma)$ and $\Omega_\tau$ is the inverse of the map $X\mapsto\frac12(\tau X+X\tau)$.

   In the notation of Lemma 8.1 below, $\Omega_{\rho_+}(\rho_-)=L$, and the closed form is $\frac12\mathrm{Tr}(DL)=\frac12T$. So **the constant $T$ that governs the corrected form is twice Liu's measured triangular discrimination.** Liu states the closed form in footnote 22 of v5 and attributes it to earlier work (his citation keys [TV15, Lemma 5] and [BOW19, Section 3.1.2]). In the reference list of v5 (PDF, extracted on 2026-11-28) these keys are:
   - [TV15] K. Temme and F. Verstraete, "Quantum chi-squared and goodness of fit testing", J. Math. Phys. 56 (2015), no. 1, 012202; [arXiv:1112.6343](https://arxiv.org/abs/1112.6343);
   - [BOW19] C. Bădescu, R. O'Donnell and J. Wright, "Quantum state certification", Proceedings of the 51st Annual ACM SIGACT Symposium on Theory of Computing (STOC 2019), 503–514; [arXiv:1708.06002](https://arxiv.org/abs/1708.06002).

   (The reference list prints the keys and the entries in two columns, in the same order; the entry after [Top00], Topsøe, is Temme–Verstraete, and it belongs to [TV15]. The round-2 arbiter's text extraction of the v5 PDF, `reviews/R2-arbiter-work/src/liu.txt`, shows [BOW19] at lines 2003–2005 and the keys [TKR+10], [Top00], [TV15] with their entries at lines 2135–2146.) The priority re-check ([GATE-RECHECK-2026-11-28b.md](GATE-RECHECK-2026-11-28b.md)) named these keys "Tóth–Vértesi" and "Böhm et al." as unverified guesses; those names are superseded by the identification above, and a dated correction note at the top of that file says so. These two works were not read for this file; the cited lemma and section must be checked in them before any credit line is drafted.
2. **Liu's proposition $\mathrm{QJS}^{\mathrm{meas}}\le\mathrm{QJS}$**: Proposition 2.13 of v5 ("Quantum Jensen–Shannon divergence is at least its measured variant", in his §2.2). (The gate re-check called it "Proposition 2.2", which is the section number.) Liu proves it from the Holevo bound (item 4).

   *Logarithm base.* Liu's Definition 2.10 defines $\mathrm{QJS}(\rho_0,\rho_1)=S\bigl(\frac{\rho_0+\rho_1}{2}\bigr)-\frac12\bigl(S(\rho_0)+S(\rho_1)\bigr)$ with $S(\rho)=-\mathrm{Tr}(\rho\ln\rho)$, the natural logarithm; his footnote 6 reserves the subscript 2 ($\mathrm{QJS}_2$, and $\mathrm{JS}_2$ of his Definition 2.3, defined with $\log_2$) for base 2. So $\mathrm{QJS}(\rho,\sigma)=\delta(\rho,\sigma)$ exactly, in nats. His Table 2 defines $\mathrm{QJS}^{\mathrm{meas}}(\rho_0,\rho_1)=\sup_E\mathrm{JS}(p_0(E),p_1(E))$ over POVMs $E$ with the unsubscripted $\mathrm{JS}$, and the inequality $\frac12\mathrm{TD}\le\mathrm{JS}\le\ln2\cdot\mathrm{TD}$ of his Table 3 and §3.3 also fixes $\mathrm{JS}$ as the natural-log version (in bits the upper bound would read $\mathrm{JS}_2\le\mathrm{TD}$). Proposition 2.13 can only hold with $\mathrm{QJS}^{\mathrm{meas}}$ in nats: for two orthogonal pure states the measured base-2 value is 1 and $\mathrm{QJS}=\ln2\lt 1$. (One formula of Liu's, his Proposition 2.14 inside the proof of Proposition 2.13, writes the classical value as $1-H(T\vert X)$, which is the base-2 form; this does not change the reading above.) So in Liu's notation, as used in this section, $\mathrm{QJS}=\delta(\rho,\sigma)$ and $\mathrm{QJS}^{\mathrm{meas}}=\sup_E\delta(p,q)$, both in natural log, with $p,q$ the two outcome distributions. The derivation in §8.3 does not depend on this identification: it uses the hand-proved (7.3) in nats and the Holevo bound in nats.
3. **Topsøe's inequality** (§7.2, (7.3)). In Liu's normalisation (natural log) it reads $\mathrm{TD}(p,q)\le2\delta(p,q)$, the left half of $\frac12\mathrm{TD}\le\mathrm{JS}$.
4. **The Holevo bound.** A. S. Holevo, Probl. Inf. Transm. 9 (1973) 177–183 (English translation; Russian original Problemy Peredachi Informatsii 9(3) (1973) 3–11, which is the entry [Hol73] of Liu's reference list); textbook form: Nielsen–Chuang, *Quantum Computation and Quantum Information*, [DOI 10.1017/CBO9780511976667](https://doi.org/10.1017/CBO9780511976667), Theorem 12.1. Both are cited from memory and were not re-read for this revision.

In Liu's notation the whole argument is the chain

```math
T=2\,\mathrm{QTD}^{\mathrm{meas}}(\rho,\sigma)\ \le\ 4\,\mathrm{QJS}^{\mathrm{meas}}(\rho,\sigma)\ \le\ 4\,\mathrm{QJS}(\rho,\sigma)=4\,\delta(\rho,\sigma),
```

first by Topsøe's inequality applied to every measurement, then by Liu's Proposition 2.13; every quantity in the chain is in natural log (item 2). Together with Lemma 8.1 (c) this is Statement P. The chain was written down in the gate re-check ([GATE-RECHECK-2026-11-28b.md](GATE-RECHECK-2026-11-28b.md)) and is written out with complete hand arguments in §8.2 and §8.3 (given the cited Holevo bound). Liu's paper does not state the chain or the resulting linear bound of $\mathrm{QTD}^{\mathrm{meas}}$ by $\mathrm{QJS}$, and it does not mention Ozawa's question (gate re-check, row 5d; no such inequality was found in the parts of the text read for this revision either: two segments covering all but about 7,000 characters of the HTML text).

### 8.2 The elementary part

Let $D=\rho-\sigma$ and $S=\rho+\sigma$. Fix an orthonormal eigenbasis $(e_i)$ of $S$, with $Se_i=s_ie_i$ and $s_i\ge0$, and write $X_{ij}=\langle e_i,Xe_j\rangle$ for the entries of a matrix $X$ in this basis.

**Lemma 8.1** (`proved`).
- (a) If $s_i=0$, then $De_i=0$. Hence $D_{ij}=0$ whenever $s_i=0$ or $s_j=0$.
- (b) Let $L$ be the matrix with entries $L_{ij}=2D_{ij}/(s_i+s_j)$ if $s_i+s_j>0$ and $L_{ij}=0$ if $s_i=s_j=0$. Then $L$ is hermitian and $\frac12(SL+LS)=D$.
- (c) Put $T=\mathrm{Tr}(DL)$. Then $T=\sum_{s_i+s_j>0}2\lvert D_{ij}\rvert^2/(s_i+s_j)\ge0$, and for every hermitian $A$:

```math
\mathrm{Tr}(DA)^2\le T\cdot\mathrm{Tr}(SA^2),\qquad\text{with equality for }A=L .
```

- (d) Let $L=\sum_k\ell_kE_k$ be the spectral decomposition of $L$ (distinct real $\ell_k$; orthogonal projections $E_k$ with sum $I$), and put $p_k=\mathrm{Tr}(\rho E_k)$, $q_k=\mathrm{Tr}(\sigma E_k)$. Then $p$ and $q$ are probability vectors, $p_k-q_k=\ell_k(p_k+q_k)$ for every $k$, and

```math
\sum_{k:\,p_k+q_k>0}\frac{(p_k-q_k)^2}{p_k+q_k}=T .
```

*Proof.* (a) If $s_i=0$, then $0=\langle e_i,Se_i\rangle=\langle e_i,\rho e_i\rangle+\langle e_i,\sigma e_i\rangle$ and both terms are nonnegative, so $\lVert\rho^{1/2}e_i\rVert^2=\langle e_i,\rho e_i\rangle=0$. Hence $\rho e_i=\rho^{1/2}\rho^{1/2}e_i=0$, likewise $\sigma e_i=0$, and $De_i=0$. Then $D_{ji}=\langle e_j,De_i\rangle=0$ for all $j$, and $D_{ij}=\overline{D_{ji}}=0$ because $D$ is hermitian.

(b) $L_{ji}=2D_{ji}/(s_j+s_i)=\overline{L_{ij}}$, so $L$ is hermitian. Since $S$ is diagonal in the basis $(e_i)$, $(SL+LS)_{ij}=(s_i+s_j)L_{ij}$. If $s_i+s_j>0$ this is $2D_{ij}$. If $s_i+s_j=0$, then $s_i=s_j=0$ and both $(s_i+s_j)L_{ij}$ and $2D_{ij}$ are 0, by (a).

(c) On the real vector space of hermitian $d\times d$ matrices put $\langle X,Y\rangle_S=\frac12\mathrm{Tr}\bigl(S(XY+YX)\bigr)$. It is real, because $\overline{\mathrm{Tr}(SXY)}=\mathrm{Tr}\bigl((SXY)^\dagger\bigr)=\mathrm{Tr}(YXS)=\mathrm{Tr}(SYX)$. It is symmetric and bilinear over $\mathbb{R}$, and $\langle X,X\rangle_S=\mathrm{Tr}(SX^2)=\mathrm{Tr}\bigl((S^{1/2}X)^\dagger(S^{1/2}X)\bigr)\ge0$. For such a form the Cauchy–Schwarz inequality $\langle X,Y\rangle_S^2\le\langle X,X\rangle_S\langle Y,Y\rangle_S$ holds: the polynomial $\lambda\mapsto\langle X+\lambda Y,X+\lambda Y\rangle_S=\langle X,X\rangle_S+2\lambda\langle X,Y\rangle_S+\lambda^2\langle Y,Y\rangle_S$ is nonnegative on $\mathbb{R}$, so its discriminant is at most 0 if $\langle Y,Y\rangle_S>0$, and $\langle X,Y\rangle_S=0$ if $\langle Y,Y\rangle_S=0$. For hermitian $A$, by cyclicity of the trace and (b),

```math
\langle L,A\rangle_S=\tfrac12\mathrm{Tr}(SLA)+\tfrac12\mathrm{Tr}(SAL)=\tfrac12\mathrm{Tr}(SLA)+\tfrac12\mathrm{Tr}(LSA)=\mathrm{Tr}\bigl(\tfrac12(SL+LS)A\bigr)=\mathrm{Tr}(DA).
```

In particular $\langle L,L\rangle_S=\mathrm{Tr}(DL)=T$. So $\mathrm{Tr}(DA)^2=\langle L,A\rangle_S^2\le\langle L,L\rangle_S\langle A,A\rangle_S=T\cdot\mathrm{Tr}(SA^2)$, and for $A=L$ both sides are $T^2$. Finally $T=\mathrm{Tr}(DL)=\sum_{i,j}D_{ji}L_{ij}=\sum_{s_i+s_j>0}2D_{ji}D_{ij}/(s_i+s_j)$, and $D_{ji}D_{ij}=\lvert D_{ij}\rvert^2$.

(d) $p_k=\mathrm{Tr}(E_k\rho E_k)\ge0$ and $\sum_kp_k=\mathrm{Tr}\rho=1$; the same for $q$. Since $LE_k=E_kL=\ell_kE_k$, the identity $\langle L,A\rangle_S=\mathrm{Tr}(DA)$ of (c) with $A=E_k$ gives

```math
p_k-q_k=\mathrm{Tr}(DE_k)=\langle L,E_k\rangle_S=\tfrac12\mathrm{Tr}\bigl(S(LE_k+E_kL)\bigr)=\ell_k\mathrm{Tr}(SE_k)=\ell_k(p_k+q_k).
```

If $p_k+q_k>0$, then $(p_k-q_k)^2/(p_k+q_k)=\ell_k^2(p_k+q_k)=\ell_k^2\mathrm{Tr}(SE_k)$; if $p_k+q_k=0$, then $\ell_k^2\mathrm{Tr}(SE_k)=0$ as well. With $L^2=\sum_k\ell_k^2E_k$:

```math
\sum_{k:\,p_k+q_k>0}\frac{(p_k-q_k)^2}{p_k+q_k}=\sum_k\ell_k^2\mathrm{Tr}(SE_k)=\mathrm{Tr}(SL^2)=\langle L,L\rangle_S=T. \qquad\blacksquare
```

*Relation with Liu's closed form.* By (b), $\frac12(\rho_+L+L\rho_+)=\frac14(SL+LS)=\frac12D=\rho_-$, so $L=\Omega_{\rho_+}(\rho_-)$ (when $S$ is not invertible, on the support of $S$) and $\mathrm{Tr}(\rho_-L)=\frac12T$. By (d), the measurement $\lbrace E_k\rbrace$ has $\mathrm{TD}(p,q)=\frac12T$.

### 8.3 The derivation

**The cited theorem (Holevo bound), in the form used.** Let $\lbrace E_k\rbrace$ be orthogonal projections with sum $I$ (more generally a POVM), and $p_k=\mathrm{Tr}(\rho E_k)$, $q_k=\mathrm{Tr}(\sigma E_k)$. Then

```math
\delta(p,q)\le\delta(\rho,\sigma).
```

This is Holevo's theorem for the ensemble in which $\rho$ and $\sigma$ are prepared with probability $\frac12$ each. Let $X$ be the label of the prepared state and $Y$ the outcome of the measurement. Then $Y$ has distribution $\frac12(p+q)$, and the mutual information is $I(X;Y)=H(Y)-H(Y\vert X)=H\bigl(\frac{p+q}{2}\bigr)-\frac12H(p)-\frac12H(q)=\delta(p,q)$. The Holevo quantity of the ensemble is $H\bigl(\frac{\rho+\sigma}{2}\bigr)-\frac12H(\rho)-\frac12H(\sigma)=\delta(\rho,\sigma)$. Holevo's theorem states $I(X;Y)\le$ the Holevo quantity (sources in §8.1, item 4; in Liu's paper this is the proposition of item 2). It is a published theorem; it is cited here and not re-proved.

**Derivation of Statement P.** Let $A$ be hermitian, and let $T$, $L$, $E_k$, $p$, $q$ be as in Lemma 8.1. Then

```math
\mathrm{Tr}(DA)^2\ \le\ T\cdot\mathrm{Tr}(SA^2),\qquad T=\sum_{k:\,p_k+q_k>0}\frac{(p_k-q_k)^2}{p_k+q_k}\ \le\ 4\,\delta(p,q)\ \le\ 4\,\delta(\rho,\sigma),
```

by Lemma 8.1 (c), Lemma 8.1 (d), Topsøe's inequality (7.3) and the Holevo bound, in this order. Since $\mathrm{Tr}(SA^2)\ge0$, this gives $\mathrm{Tr}(DA)^2\le4\delta(\rho,\sigma)\mathrm{Tr}(SA^2)$. ∎

**Status of the steps.**
- Lemma 8.1: `proved` (complete hand proof above; elementary).
- (7.2) and (7.3): `proved` (complete hand proof in §7.2); the inequality is Topsøe's.
- Holevo bound: a published theorem, cited and not re-proved; it carries no status word of ours.
- Statement P (ledger OZ-6): the derivation is `proved` and is complete given the cited theorem. It is **not claimed as new**: by §8.1 it is the inequality $\mathrm{QTD}^{\mathrm{meas}}\le2\mathrm{QJS}$ (with $\mathrm{QJS}$ in natural log, as Liu defines it) between two published quantities, obtained by putting two published inequalities side by side.

**Remarks.**
- *$T$ is the best constant.* $T$ is the smallest number $c$ with $\mathrm{Tr}(DA)^2\le c\cdot\mathrm{Tr}(SA^2)$ for all hermitian $A$. By Lemma 8.1 (c), $c=T$ has this property. Conversely, let $c$ have it. If $D\ne0$, then $T>0$ (by the formula of Lemma 8.1 (c), some $D_{ij}\ne0$, and by Lemma 8.1 (a) then $s_i+s_j>0$), and $A=L$ gives $T^2\le cT$, so $c\ge T$. If $D=0$, then $T=0$, and $A=I$ gives $0\le2c$, so $c\ge0=T$.
- *The witnesses of Theorem A.* For the family of §2, $\rho$ and $\sigma_m$ are projections, so $S_mD_m+D_mS_m=2(\rho^2-\sigma_m^2)=2D_m$. Since $S_m>0$, the equation $\frac12(S_mL+LS_m)=D_m$ determines $L$, so $L=D_m$ and $T=\mathrm{Tr}(D_m^2)=2\bigl(\frac{2m}{N+1}\bigr)^2=\frac{8N}{(N+1)^2}$ (Lemma 4 (4)). Moreover $\mathrm{Tr}(D_mA_m)=\frac{2m}{N+1}\langle f_2,Ef_2\rangle=0$ in the notation of Lemma 4, since $Ef_2=f_1$. So for the witness $A_m$ the corrected left side is 0, while the literal left side is $\frac{2m}{N+1}$: Statement P and Theorem A do not conflict.
- *Smallest cases.* $d=1$: $D=0$, $T=0$, and both sides of Statement P are 0. $m=1$: $S=I$, $D=\mathrm{diag}(1,-1)$, $L=D$, $T=2$; the measurement of Lemma 8.1 (d) is $E_1=\mathrm{diag}(1,0)$, $E_2=\mathrm{diag}(0,1)$, with $p=(1,0)$, $q=(0,1)$, sum $=1+1=2=T$, and $\delta(p,q)=\ln2=\delta(\rho,\sigma)$; finally $2\le4\ln2$ because $\ln2>\frac23$. $m=5$: $T=\frac{50}{169}\lt\frac13$, and $4\delta>\frac{64}{100}$ by the `certified` digits of §5.5.
- *Evidence* (`numerical`). `prover/check_corrected_form.py` (log: `prover/out/check_corrected_form.log`): exact check of $L=D_m$ and $T=8N/(N+1)^2$ for $m=1,\dots,7$; float64 checks of Lemma 8.1 (b), (c), (d), of the Holevo bound for the measurement of Lemma 8.1 (d), of $T\le4\delta$ and of Statement P with random hermitian $A$, on 8000 random pairs of states ($d=2$–$5$; full rank, rank deficient, pure, commuting); no failure. Earlier scan: `scripts/prescreen.py`, test T2 (30,000 random and structured pairs, $d=2$–$5$, float64; the largest value of $T/(4\delta)$ found is below 1; log in `logs/prescreen.log`).
- *A second route* (`heuristic`; not written out and not relied on). A second-order Taylor expansion of the entropy along the segment from $\omega-\frac12D$ to $\omega+\frac12D$, together with Lieb's joint convexity theorem ([Adv. Math. 11 (1973) 267–288](https://doi.org/10.1016/0001-8708(73)90011-X); not read), appears to give the same constant without the Holevo bound.

*Before any use outside this folder:* the ledger row for Statement P exists (OZ-6, done); still open: the cited lemma and section of the two works behind Liu's closed form ([TV15], [BOW19], identified in §8.1) checked in those works, and Topsøe's theorem and the Holevo bound checked in the primary sources.

### 8.4 Every logarithm base: Remark C and Statement P (ledger OZ-5 and OZ-6)

The source fixes no logarithm base (§1.1, §1.2). For the literal reading, (A3) decides every base $b>1$. Remark C and Statement P are stated above for the natural logarithm and base 2; their truth depends on the base, and this subsection decides every base. Write $\delta_b=\delta/\ln b$. Part (i) belongs to ledger id OZ-5 and part (ii) to OZ-6. No novelty is claimed: both parts follow from the constant-4 inequalities of §7.2 and §8 and from the sharpness of the constant 4 (remark after (7.3)).

**Proposition 8.2** (`proved`). Let $b>1$ and let $c$ be a real number.
- (i) *Commuting states.* If $c\ge4\ln b$, then $\mathrm{Tr}(\lvert\rho-\sigma\rvert A)^2\le c \delta_b(\rho,\sigma) \mathrm{Tr}((\rho+\sigma)A^2)$ for all commuting pairs of density matrices $\rho,\sigma\in M_d$, all $d\ge1$, and all self-adjoint $A$. If $c\lt 4\ln b$, it fails for some commuting pair of states on $M_2(\mathbb{C})$ with $A=I$, and also for some commuting pair with $A$ a rank-one orthogonal projection.
- (ii) *Corrected form.* If $c\ge4\ln b$, then $\lvert\mathrm{Tr}((\rho-\sigma)A)\rvert^2\le c \delta_b(\rho,\sigma) \mathrm{Tr}((\rho+\sigma)A^2)$ for all pairs of density matrices $\rho,\sigma\in M_d$, all $d\ge1$, and all self-adjoint $A$. If $c\lt 4\ln b$, it fails for some commuting pair of states on $M_2(\mathbb{C})$ with $A=\mathrm{diag}(t,-t)$ for some $t\in(0,1)$, and also for some commuting pair with $A$ a rank-one orthogonal projection (so $A\ge0$).

So in each of (i) and (ii) the inequality holds for every $A\ge0$, and also for every self-adjoint $A$, exactly when $c\ge4\ln b$. The failing pairs live on $M_2(\mathbb{C})$; the block extension of §6.5 (b) ($\hat\rho=\rho\oplus0$, $\hat\sigma=\sigma\oplus0$, $\hat A=A\oplus0$) keeps a pair commuting and $A$ self-adjoint, resp. $\ge0$, and changes none of $\delta$, $\mathrm{Tr}(\lvert\rho-\sigma\rvert A)$, $\mathrm{Tr}((\rho-\sigma)A)$, $\mathrm{Tr}((\rho+\sigma)A^2)$, so the same failures occur on $M_d$ for every $d\ge2$; on $M_1$ both sides of (i) and (ii) are 0. Proposition 8.3 (§8.5) extends (i) and (ii) to normal states on $B(\mathcal H)$ with $\dim\mathcal H=\infty$, for the pairs with $H(\omega)\lt\infty$ (for the other pairs the printed $\delta$ is the undefined expression $\infty-\infty$; Proposition 8.3 (a)). In particular:
- with the constant $c=8$ of the question, both hold exactly for the bases $b\le e^2$; this includes the natural logarithm and base 2, and excludes, for example, base 10 ($e\lt 3$ by the series $e=\sum_k1/k!\lt 2+\sum_{k\ge2}2^{1-k}=3$, so $e^2\lt 9\lt 10$);
- with the constant $c=4$ (Statement P, and the constant-4 form of the commuting inequality in §7.2), both hold exactly for the bases $b\le e$, which include base 2 ($\ln2\lt 1$, Lemma 3 (b));
- the proof of Remark C through (7.1) gives the constant $8\ln b$ in base $b$, so on its own it covers the constant 8 only for $b\le e$; the bases $e\lt b\le e^2$ need (7.3).

*Proof.* *Sufficiency.* Let $c\ge4\ln b$, so $c \delta_b=\frac{c}{\ln b}\delta\ge4\delta$ whenever $\delta\ge0$. (i) For commuting $\rho,\sigma$, the constant-4 inequality of §7.2 (the proof of Remark C with (7.3) in place of (7.1)) gives $\mathrm{Tr}(\lvert\rho-\sigma\rvert A)^2\le4\delta \mathrm{Tr}(SA^2)\le c \delta_b \mathrm{Tr}(SA^2)$, since $\delta\ge0$ by (7.1) and $\mathrm{Tr}(SA^2)\ge0$. (ii) In the same way from Statement P, with $\delta\ge0$ by the chain of §8.3.

*First witness.* Let $0\lt t\lt 1$, $p=\bigl(\frac{1+t}{2},\frac{1-t}{2}\bigr)$, $q=\bigl(\frac{1-t}{2},\frac{1+t}{2}\bigr)$, $\rho=\mathrm{diag}(p)$, $\sigma=\mathrm{diag}(q)$ (the pair of the remark after (7.3)). Then $D=\rho-\sigma=\mathrm{diag}(t,-t)$, $\lvert D\rvert=tI$, $S=I$, and $\delta=\frac12\phi(t)$ with $t^2\le\phi(t)\le t^2/(1-t^2)$ (proof of (7.2) and the remark after (7.3)); in particular $\delta>0$.
- For (i), with $A=I\ge0$: $\mathrm{Tr}(\lvert D\rvert A)^2=4t^2$ and $\mathrm{Tr}(SA^2)=2$.
- For (ii), with $A=\mathrm{diag}(t,-t)$ (this is the matrix $L$ of Lemma 8.1 for this pair): $\mathrm{Tr}(DA)=2t^2$ and $\mathrm{Tr}(SA^2)=2t^2$.

In both cases the left side divided by $\delta_b \mathrm{Tr}(SA^2)$ equals $4t^2\ln b/\phi(t)\ge4(1-t^2)\ln b$. If $c\lt 4\ln b$, choose $t\in(0,1)$ with $t^2\lt 1-c/(4\ln b)$ (the right side is positive; when $c\le0$ it is at least 1 and every $t\in(0,1)$ will do); then $4(1-t^2)\ln b>c$, and since $\delta_b \mathrm{Tr}(SA^2)>0$ both inequalities fail.

*Second witness ($A\ge0$ a rank-one projection).* Let $0\lt s\lt 1$, $0\lt\alpha\le\frac12$, $\beta=1-\alpha$ and $u=\alpha s/\beta$, so $0\lt u\le s\lt 1$. Put $p=(\alpha(1+s),\beta(1-u))$, $q=(\alpha(1-s),\beta(1+u))$; these are probability vectors with positive entries, since $\beta u=\alpha s$. Let $\rho=\mathrm{diag}(p)$, $\sigma=\mathrm{diag}(q)$ and $A=\mathrm{diag}(1,0)$. Then $D=\mathrm{diag}(2\alpha s,-2\alpha s)$, so $\mathrm{Tr}(DA)=\mathrm{Tr}(\lvert D\rvert A)=2\alpha s$, and $\mathrm{Tr}(SA^2)=2\alpha$. By the first display of the proof of (7.2), applied to each coordinate (midpoints $\alpha$ and $\beta$, parameters $s$ and $-u$; $\phi$ is even), and by the remark after (7.3),

```math
0<\delta=\frac\alpha2\phi(s)+\frac\beta2\phi(u)\le\frac{\alpha s^2}{2}\Bigl(\frac{1}{1-s^2}+\frac{\alpha/\beta}{1-u^2}\Bigr)\le\frac{\alpha s^2}{2}\cdot\frac{1+2\alpha}{1-s^2},
```

using $\frac\beta2u^2=\frac{\alpha^2s^2}{2\beta}$, $\alpha/\beta\le2\alpha$ (as $\beta\ge\frac12$) and $u\le s$. Hence

```math
\frac{\mathrm{Tr}(DA)^2}{\delta_b\,\mathrm{Tr}(SA^2)}=\frac{2\alpha s^2\ln b}{\delta}\ \ge\ 4\ln b\cdot\frac{1-s^2}{1+2\alpha}.
```

If $c\lt 4\ln b$, choose $s$ and $\alpha$ so small that $(1-s^2)/(1+2\alpha)>c/(4\ln b)$ (possible because the left side tends to 1 as $s,\alpha\to0$ and $c/(4\ln b)\lt 1$; when $c\le0$ every $s\in(0,1)$ and $\alpha\in(0,\frac12]$ will do, since the left side is positive); then, since $\delta_b \mathrm{Tr}(SA^2)>0$, (ii) fails for this pair and this $A\ge0$, and, since $\mathrm{Tr}(\lvert D\rvert A)=\mathrm{Tr}(DA)$ here, so does (i). ∎

*Explicit instances in base 10* (`proved`; hand arithmetic with exact rationals). For each instance, the sign of $\mathrm{LHS}^2-8\delta_{10}\mathrm{Tr}(SA^2)$, the exact value of $\mathrm{Tr}(SA^2)$ and the decimal values quoted in §11 are also `certified` (certificate W10: §11 and `cert/CERT.md` §7). The exact left terms, the bounds on $\delta$, the comparisons of the quotient with the hand bounds below, the identification of the parameters and the rearranged forms after "Equivalently" in §11 are each checked by one W10 script only (the last in that form) and are not `certified` (§11). Here $\ln10>\frac{21}{10}$: $\ln9=2\ln3>2$ because $e\lt 3$, and $\ln\frac{10}{9}\ge\frac1{10}$ by Lemma 3 (a) applied to $\frac{9}{10}$.
- $t=\frac1{10}$: $\rho=\mathrm{diag}(\frac{11}{20},\frac{9}{20})$, $\sigma=\mathrm{diag}(\frac{9}{20},\frac{11}{20})$. The quotient is at least $4\cdot\frac{99}{100}\ln10>\frac{396}{100}\cdot\frac{21}{10}=\frac{8316}{1000}>8$. So **(L)** in base 10 fails for this commuting pair with $A=I$, and the corrected form with the constant 8 in base 10 fails for it with $A=\mathrm{diag}(\frac1{10},-\frac1{10})$.
- $s=\frac1{10}$, $\alpha=\frac1{100}$: $\rho=\mathrm{diag}(\frac{11}{1000},\frac{989}{1000})$, $\sigma=\mathrm{diag}(\frac{9}{1000},\frac{991}{1000})$, $A=\mathrm{diag}(1,0)$. The quotient is at least $4\ln10\cdot\frac{99/100}{102/100}>\frac{396}{102}\cdot\frac{21}{10}=\frac{8316}{1020}>8$. So in base 10 the corrected form with the constant 8 fails for this pair with $A\ge0$, and so does **(L)**.

*Smallest cases.* $c=4\ln b$ exactly (for example $b=e^2$, $c=8$): sufficiency applies, and the first witness gives the quotient $4t^2\ln b/\phi(t)\lt 4\ln b$ for every $t\in(0,1)$ because $\phi(t)>t^2$ there (the function $g$ of the proof of (7.2) has $g''>0$ on $(0,1)$), so the bound is approached and not attained. $b=e$: $4\ln b=4$, the constant of Statement P and of (7.3). $c\le0$: every pair of either witness fails, since the left side is positive and the right side is at most 0.

### 8.5 Normal states on $B(\mathcal H)$ with $\dim\mathcal H=\infty$ (ledger OZ-5 and OZ-6)

Corollary A5 (b), (c) decides the literal reading for normal states on $B(\mathcal H)$ with $\dim\mathcal H=\infty$, in every base. This subsection decides there the commuting inequality of Remark C and the corrected form of Statement P, in every base, for the pairs with $H(\omega)\lt\infty$ (for the other pairs the printed $\delta$ is the undefined expression $\infty-\infty$; Proposition 8.3 (a)): the corrected form by reduction to the matrix case, the commuting inequality from (7.2), termwise. No novelty is claimed. Part (i) belongs to ledger id OZ-5 and part (ii) to OZ-6.

*Setting and cited standard facts.* $\mathcal H$ is a Hilbert space with $\dim\mathcal H=\infty$. A density operator is a positive trace-class operator $\tau$ on $\mathcal H$ with $\mathrm{Tr} \tau=1$; $\varphi=\mathrm{Tr}(\rho\ \cdot\ )$ and $\psi=\mathrm{Tr}(\sigma\ \cdot\ )$ are normal states, and every normal state of $B(\mathcal H)$ is of this form with a unique density operator. $D,S,\omega$ are as in §1.2, and $A$ ranges over the bounded self-adjoint operators. $\lVert\cdot\rVert_1$ is the trace norm. The following standard facts are cited and not re-proved ((F1) and (F2) are textbook functional analysis, for example Reed–Simon, *Methods of Modern Mathematical Physics I*, Chapter VI; not re-read for this file):
- (F1) *Spectral theorem for compact self-adjoint operators.* A compact self-adjoint operator $X$ has an orthonormal family of eigenvectors $e_1,e_2,\dots$ (finitely or countably many) with nonzero real eigenvalues $\mu_1,\mu_2,\dots$, listed with multiplicity, which spans the closure of the range of $X$; $X=\sum_i\mu_i\lvert e_i\rangle\langle e_i\rvert$, $X=0$ on the orthogonal complement, each eigenspace for a nonzero eigenvalue is finite-dimensional, and if $X$ is trace class, $\sum_i\lvert\mu_i\rvert=\lVert X\rVert_1$ and $\mathrm{Tr} X=\sum_i\mu_i$. If $X\ge0$, the $\mu_i$ are positive; we list them decreasingly as $\lambda_1(X)\ge\lambda_2(X)\ge\dots>0$, and put $\lambda_j(X)=0$ if $X$ has fewer than $j$ positive eigenvalues.
- (F2) *Trace class.* $\lvert\mathrm{Tr}(XY)\rvert\le\lVert X\rVert_1\lVert Y\rVert$, $\lVert YXZ\rVert_1\le\lVert Y\rVert\lVert X\rVert_1\lVert Z\rVert$, $\lVert X\rVert\le\lVert X\rVert_1$ and $\mathrm{Tr}(XY)=\mathrm{Tr}(YX)$ for trace-class $X$ and bounded $Y,Z$; $\lVert \lvert a\rangle\langle b\rvert \rVert_1=\lVert a\rVert\lVert b\rVert$; $\mathrm{Tr}(XY)=\mathrm{Tr}(X^{1/2}YX^{1/2})\ge0$ for positive trace-class $X$ and positive bounded $Y$.
- (F3) Normal states of $B(\mathcal H)$ are exactly the functionals $\mathrm{Tr}(\tau\ \cdot\ )$ with $\tau$ a density operator, and $\tau$ is unique; and, as in §6.5 (b), for trace-class self-adjoint $D$ the absolute value of $\mathrm{Tr}(D\ \cdot\ )$ is $\mathrm{Tr}(\lvert D\rvert\ \cdot\ )$ (both standard; for example Takesaki, *Theory of Operator Algebras I*, cited in §1.3; not re-read).

For a positive trace-class $X$ with $\mathrm{Tr} X\le1$ put $H(X)=\sum_j\eta(\lambda_j(X))\in[0,\infty]$, a sum of nonnegative terms since $0\le\lambda_j(X)\le\mathrm{Tr} X\le1$; it may be $+\infty$. For a density operator this is the von Neumann entropy $-\mathrm{Tr}(\tau\ln\tau)=\sum\eta(\lambda)$ used in §6.5 (b), and for a density matrix it is $H$ of §1.2. In base $b$ the entropy is $H/\ln b$. The printed $\delta(\varphi,\psi)=H(\omega)-\frac12(H(\rho)+H(\sigma))$ is a real number when the three entropies are finite.

> **Proposition 8.3** (`proved`). Let $\dim\mathcal H=\infty$, $b>1$, $c$ a real number, and $\rho,\sigma$ density operators on $\mathcal H$.
> - (a) *Entropies.* If $H(\omega)\lt\infty$, then $H(\rho)+H(\sigma)\le2H(\omega)$ (given the cited Holevo bound, through Step 4; for commuting pairs Step 7 proves this without it); so the three entropies are finite and $0\le\delta(\rho,\sigma)\lt\infty$. If $H(\rho)+H(\sigma)\lt\infty$, then $H(\omega)\le\frac12(H(\rho)+H(\sigma))+\ln2\lt\infty$ (given the cited finite-dimensional bound of the remark in §6.2). Hence $H(\omega)=\infty$ exactly when $H(\rho)+H(\sigma)=\infty$, and for such a pair the printed $\delta(\rho,\sigma)=H(\omega)-\frac12(H(\rho)+H(\sigma))$ is the expression $\infty-\infty$, which has no value in $\mathbb{R}$ and none in the extended reals $[-\infty,\infty]$. So for such a pair the printed right side $(c \delta_b(\varphi,\psi)(\varphi+\psi)(A^2))^{1/2}$ is not defined, the printed inequality makes no statement about the pair, and nothing is claimed for it. (No pair has $H(\omega)=\infty$ and $H(\rho)+H(\sigma)\lt\infty$, so the extended-real value $\delta=+\infty$ never occurs. Giving $\infty-\infty$ a value would be an added convention, not a reading of the printed formula; no such convention is adopted or decided here.) On $M_d$ this case does not arise: $H(\tau)=\sum_{j\le d}\eta(\lambda_j)\le d \eta(\frac1d)=\ln d$ for every density matrix, by Jensen's inequality for the concave function $\eta$.
> - (i) *Commuting states, literal reading.* If $c\ge4\ln b$, then $\mathrm{Tr}(\lvert\rho-\sigma\rvert A)^2\le c \delta_b(\rho,\sigma) \mathrm{Tr}((\rho+\sigma)A^2)$ for all commuting density operators $\rho,\sigma$ on $\mathcal H$ with $H(\omega)\lt\infty$ and all bounded self-adjoint $A$. If $c\lt 4\ln b$, it fails for some commuting pair with $H(\omega)\lt\infty$ with $A=I$, and also for some commuting pair with $H(\omega)\lt\infty$ with $A$ a rank-one orthogonal projection.
> - (ii) *Corrected form.* If $c\ge4\ln b$, then $\lvert\mathrm{Tr}((\rho-\sigma)A)\rvert^2\le c \delta_b(\rho,\sigma) \mathrm{Tr}((\rho+\sigma)A^2)$ for all density operators $\rho,\sigma$ on $\mathcal H$ with $H(\omega)\lt\infty$ and all bounded self-adjoint $A$. If $c\lt 4\ln b$, it fails for some commuting pair with $H(\omega)\lt\infty$ for some self-adjoint $A$, and also for some such pair with $A$ a rank-one orthogonal projection (so $A\ge0$).
>
> So on $B(\mathcal H)$, for the pairs with $H(\omega)\lt\infty$, each of (i) and (ii) holds for every $A\ge0$, and also for every bounded self-adjoint $A$, exactly when $c\ge4\ln b$: with the constant 8 exactly for $b\le e^2$, and with the constant 4 exactly for $b\le e$, as on $M_d$ (§8.4).

*Proof.* **Step 1 (support).** Let $K_\omega$ be the closure of the range of $\omega$, $P_{K_\omega}$ the orthogonal projection onto $K_\omega$, and, by (F1), $(f_j)_{j\in J}$ an orthonormal basis of $K_\omega$ of eigenvectors of $\omega$, $\omega f_j=w_jf_j$ with $w_j>0$ and $\sum_jw_j=1$ ($J=\lbrace1,\dots,k\rbrace$ or $J=\lbrace1,2,\dots\rbrace$). Since $0\le\rho\le2\omega$, $\omega v=0$ implies $\lVert\rho^{1/2}v\rVert^2=\langle v,\rho v\rangle\le2\langle v,\omega v\rangle=0$, so $\rho v=0$. Hence $\ker\omega\subset\ker\rho$, and the range of $\rho$ lies in $(\ker\rho)^\perp\subset(\ker\omega)^\perp=K_\omega$. The same holds for $\sigma$, so the ranges of $\rho,\sigma,D,S$ lie in $K_\omega$. By (F1), $D=\sum_i\mu_i\lvert e_i\rangle\langle e_i\rvert$ with orthonormal eigenvectors $e_i$ for nonzero eigenvalues $\mu_i$; each $e_i=\mu_i^{-1}De_i$ lies in the range of $D$, hence in $K_\omega$. The operator $\lvert D\rvert=\sum_i\lvert\mu_i\rvert\lvert e_i\rangle\langle e_i\rvert$ (the positive square root of $D^2=\sum_i\mu_i^2\lvert e_i\rangle\langle e_i\rvert$) has the same eigenvectors, so the range of $\lvert D\rvert$ lies in the closed span of the $e_i$, hence in $K_\omega$. So each of $X=\rho,\sigma,D,S,\lvert D\rvert$ is self-adjoint and trace class with $X=P_{K_\omega}XP_{K_\omega}$ (for a self-adjoint $X$ with range in $K_\omega$, also $XP_{K_\omega}=(P_{K_\omega}X)^\dagger=X$). For $n\ge1$ let $Q_n$ be the orthogonal projection onto the span of $\lbrace f_j:j\in J,\ j\le n\rbrace$. Then $Q_n$ has finite rank, commutes with $\omega$, and $Q_nv=\sum_{j\le n}\langle f_j,v\rangle f_j\to P_{K_\omega}v$ for every $v\in\mathcal H$.

**Step 2 (trace-norm convergence).** For each $X$ of Step 1, $\lVert Q_nXQ_n-X\rVert_1\to0$. Indeed, by (F1), $X=\sum_i\nu_i\lvert g_i\rangle\langle g_i\rvert$ with nonzero real $\nu_i$ and orthonormal $g_i$ in the range of $X$ ($g_i=\nu_i^{-1}Xg_i$), hence in $K_\omega$, and $\sum_i\lvert\nu_i\rvert=\lVert X\rVert_1\lt\infty$. For a unit vector $g\in K_\omega$, $\lvert Q_ng\rangle\langle Q_ng\rvert-\lvert g\rangle\langle g\rvert=\lvert Q_ng-g\rangle\langle Q_ng\rvert+\lvert g\rangle\langle Q_ng-g\rvert$ has trace norm at most $2\lVert Q_ng-g\rVert\to0$. Given $\varepsilon>0$, choose $M$ with $\sum_{i>M}\lvert\nu_i\rvert\lt\varepsilon$; then, by (F2), $\lVert Q_nXQ_n-X\rVert_1\le\sum_{i\le M}2\lvert\nu_i\rvert\lVert Q_ng_i-g_i\rVert+2\varepsilon$, which is less than $3\varepsilon$ for large $n$.

**Step 3 (eigenvalues and lower semicontinuity).** *Lemma 8.4.* For positive compact $X$ on $\mathcal H$ and $j\ge1$, $\lambda_j(X)=\sup_V\min\lbrace\langle v,Xv\rangle:v\in V,\lVert v\rVert=1\rbrace$ over the $j$-dimensional subspaces $V$; hence $\lvert\lambda_j(X)-\lambda_j(Y)\rvert\le\lVert X-Y\rVert$ for positive compact $X,Y$. *Proof.* With $e_i$ as in (F1): if $X$ has at least $j$ positive eigenvalues, $V_0=\mathrm{span}\lbrace e_1,\dots,e_j\rbrace$ gives $\langle v,Xv\rangle=\sum_{i\le j}\lambda_i(X)\lvert\langle e_i,v\rangle\rvert^2\ge\lambda_j(X)$ for unit $v\in V_0$; otherwise $\lambda_j(X)=0\le\langle v,Xv\rangle$ for every $v$, and $j$-dimensional subspaces exist because $\dim\mathcal H=\infty$. So the supremum is at least $\lambda_j(X)$. Conversely, let $V$ be $j$-dimensional and $E$ the span of the $e_i$ with $i\lt j$ (of dimension at most $j-1$). The orthogonal projection of $V$ onto $E$ has a nonzero kernel, so there is a unit $v\in V$ orthogonal to $E$, and for it $\langle v,Xv\rangle=\sum_{i\ge j}\lambda_i(X)\lvert\langle e_i,v\rangle\rvert^2\le\lambda_j(X)$ (the sum is empty, and the value 0, if $X$ has fewer than $j$ positive eigenvalues). So the minimum over $V$ is at most $\lambda_j(X)$. Finally $\lvert\langle v,Xv\rangle-\langle v,Yv\rangle\rvert\le\lVert X-Y\rVert$ for unit $v$, and this bound passes through the minimum and the supremum. ∎ *Consequence.* If $\tau_n,\tau$ are positive trace class with trace at most 1 and $\lVert\tau_n-\tau\rVert_1\to0$, then $\liminf_nH(\tau_n)\ge H(\tau)$. Indeed $\lVert\tau_n-\tau\rVert\le\lVert\tau_n-\tau\rVert_1\to0$, so $\lambda_j(\tau_n)\to\lambda_j(\tau)$ for each $j$ by Lemma 8.4; all these numbers lie in $[0,1]$, where $\eta$ is continuous and nonnegative; so for every $m$, $H(\tau_n)\ge\sum_{j\le m}\eta(\lambda_j(\tau_n))\to\sum_{j\le m}\eta(\lambda_j(\tau))$, hence $\liminf_nH(\tau_n)\ge\sum_{j\le m}\eta(\lambda_j(\tau))$ for every $m$, and letting $m\to\infty$ gives the claim (also when $H(\tau)=\infty$).

**Step 4 (matrix approximants).** Put $r_n=\mathrm{Tr}(Q_n\rho Q_n)$, $s_n=\mathrm{Tr}(Q_n\sigma Q_n)$, $t_n=\frac12(r_n+s_n)=\mathrm{Tr}(Q_n\omega Q_n)=\sum_{j\le n}w_j$. Since $\mathrm{Tr} \rho=\mathrm{Tr}(Q_n\rho Q_n)+\mathrm{Tr}((I-Q_n)\rho(I-Q_n))$ (the cross terms have trace 0 by (F2)), $0\le r_n\le1$, and likewise $0\le s_n\le1$. On the finite-dimensional space $\mathcal H_n=Q_n\mathcal H\oplus\mathbb{C}$ put

```math
\rho_n=Q_n\rho Q_n\oplus(1-r_n),\qquad \sigma_n=Q_n\sigma Q_n\oplus(1-s_n),\qquad A_n=Q_nAQ_n\oplus0 .
```

These are density matrices and a self-adjoint matrix on $\mathcal H_n\cong\mathbb{C}^{d_n}$, $d_n=\dim Q_n\mathcal H+1$. Write $\delta_n=\delta(\rho_n,\sigma_n)$, $D_n=\rho_n-\sigma_n$, $S_n=\rho_n+\sigma_n$. The midpoint is $\omega_n=Q_n\omega Q_n\oplus(1-t_n)$ with $Q_n\omega Q_n=\sum_{j\le n}w_j\lvert f_j\rangle\langle f_j\rvert$. The eigenvalues of a block-diagonal matrix are those of its blocks, so

```math
H(\omega_n)=\sum_{j\le n}\eta(w_j)+\eta(1-t_n)\le H(\omega)+\eta(1-t_n),\qquad H(\rho_n)\ge H(Q_n\rho Q_n),\qquad H(\sigma_n)\ge H(Q_n\sigma Q_n),
```

where $H(Q_n\rho Q_n)$ is the same whether $Q_n\rho Q_n$ is read on $Q_n\mathcal H$ or on $\mathcal H$ (only the positive eigenvalues count). Moreover $t_n\to\sum_jw_j=1$, so $\eta(1-t_n)\to0$; and by Steps 2 and 3, $\liminf_nH(Q_n\rho Q_n)\ge H(\rho)$ and $\liminf_nH(Q_n\sigma Q_n)\ge H(\sigma)$. Finally $\delta_n\ge0$, by the chain of §8.3 for density matrices (given the cited Holevo bound): $4\delta_n\ge\mathrm{Tr}(D_nL_n)\ge0$, with $L_n$ the matrix $L$ of Lemma 8.1 for the pair $(\rho_n,\sigma_n)$ (see Statement P).

**Step 5 (proof of (a)).** By Step 4, $\frac12H(Q_n\rho Q_n)+\frac12H(Q_n\sigma Q_n)\le\frac12H(\rho_n)+\frac12H(\sigma_n)\le H(\omega_n)\le H(\omega)+\eta(1-t_n)$. Taking $\liminf_n$ and using $\liminf a_n+\liminf b_n\le\liminf(a_n+b_n)$: $\frac12H(\rho)+\frac12H(\sigma)\le H(\omega)$. If $H(\omega)\lt\infty$ this is the claim, and then $\delta(\rho,\sigma)=H(\omega)-\frac12(H(\rho)+H(\sigma))\in[0,\infty)$. The bound $\ln d$ on $M_d$ is proved in (a).

Now let $H(\rho)+H(\sigma)\lt\infty$; we show $H(\omega)\le\frac12(H(\rho)+H(\sigma))+\ln2$. The only outside input is the cited finite-dimensional bound $H(\frac12\rho'+\frac12\sigma')\le\frac12H(\rho')+\frac12H(\sigma')+\ln2$ for density matrices $\rho',\sigma'$ (remark of §6.2).
- *Eigenvalues of $Q_n\rho Q_n$ do not exceed those of $\rho$.* Put $Y=\rho^{1/2}Q_n$, of finite rank. Then $Q_n\rho Q_n=Y^\dagger Y$ and $\rho^{1/2}Q_n\rho^{1/2}=YY^\dagger$ have the same nonzero eigenvalues with multiplicity: if $Y^\dagger Yv=\mu v$ with $\mu\ne0$, then $YY^\dagger(Yv)=\mu Yv$ and $Yv\ne0$, and $v\mapsto Yv$ is injective on that eigenspace; the same with $Y$ and $Y^\dagger$ exchanged. Since $Q_n\le I$, $\langle v,YY^\dagger v\rangle=\lVert Q_n\rho^{1/2}v\rVert^2\le\lVert\rho^{1/2}v\rVert^2=\langle v,\rho v\rangle$ for every $v$, so the min–max formula of Lemma 8.4 gives $\lambda_j(Q_n\rho Q_n)=\lambda_j(YY^\dagger)\le\lambda_j(\rho)$ for every $j$.
- *Convergence of the entropies.* By Steps 2 and 3, $\lambda_j(Q_n\rho Q_n)\to\lambda_j(\rho)$ for each $j$. The function $\eta$ is increasing on $[0,e^{-1}]$ and at most $e^{-1}$ on $[0,1]$. At most two $j$ have $\lambda_j(\rho)>e^{-1}$, because the eigenvalues have sum 1 and $3e^{-1}>1$ ($e\lt 3$, §8.4); for these $j$, $\eta(\lambda_j(Q_n\rho Q_n))\to\eta(\lambda_j(\rho))$ by continuity. For every other $j$, $0\le\eta(\lambda_j(Q_n\rho Q_n))\le\eta(\lambda_j(\rho))$, and $\sum_j\eta(\lambda_j(\rho))=H(\rho)\lt\infty$, so by dominated convergence for series the sum over these $j$ converges to the corresponding sum for $\rho$. Hence $H(Q_n\rho Q_n)\to H(\rho)$. Moreover $\lvert r_n-1\rvert=\lvert\mathrm{Tr}(Q_n\rho Q_n-\rho)\rvert\le\lVert Q_n\rho Q_n-\rho\rVert_1\to0$ (F2, Step 2), so $\eta(1-r_n)\to0$, and $H(\rho_n)=H(Q_n\rho Q_n)+\eta(1-r_n)\to H(\rho)$ (the eigenvalues of the block-diagonal $\rho_n$ are those of its blocks). In the same way $H(\sigma_n)\to H(\sigma)$.
- *Conclusion.* The cited bound for the density matrices $\rho_n,\sigma_n$, whose midpoint is $\omega_n$, gives $\sum_{j\le n}\eta(w_j)\le H(\omega_n)\le\frac12H(\rho_n)+\frac12H(\sigma_n)+\ln2$ (Step 4). As $n\to\infty$ the left side tends to $\sum_j\eta(w_j)=H(\omega)$ (a sum of nonnegative terms) and the right side to $\frac12(H(\rho)+H(\sigma))+\ln2$.

So $H(\omega)=\infty$ forces $H(\rho)+H(\sigma)=\infty$, and conversely, by the first paragraph, $H(\rho)+H(\sigma)=\infty$ forces $H(\omega)=\infty$. The remaining statements of (a) for these pairs are about the expression $\infty-\infty$: it is undefined in the extended reals, so the printed $\delta$ and the printed right side have no value.

**Step 6 (sufficiency in (ii)).** Let $H(\omega)\lt\infty$ and let $A$ be bounded self-adjoint. Statement P in $M_{d_n}$ gives $\mathrm{Tr}(D_nA_n)^2\le4\delta_n\mathrm{Tr}(S_nA_n^2)$. The scalar block of $A_n$ is 0, so:
- $\mathrm{Tr}(D_nA_n)=\mathrm{Tr}(Q_nDQ_n Q_nAQ_n)=\mathrm{Tr}(Q_nDQ_nA)$, and $\lvert\mathrm{Tr}(Q_nDQ_nA)-\mathrm{Tr}(DA)\rvert\le\lVert Q_nDQ_n-D\rVert_1\lVert A\rVert\to0$ (F2, Step 2);
- $\mathrm{Tr}(S_nA_n^2)=\mathrm{Tr}(Q_nSQ_n Q_nAQ_nAQ_n)\le\mathrm{Tr}(Q_nSQ_n Q_nA^2Q_n)=\mathrm{Tr}(Q_nSQ_nA^2)=:\gamma_n$, because $Q_nA^2Q_n-Q_nAQ_nAQ_n=Q_nA(I-Q_n)AQ_n=Y^\dagger Y\ge0$ with $Y=(I-Q_n)AQ_n$, and $Q_nSQ_n\ge0$ (F2); and $\lvert\gamma_n-\mathrm{Tr}(SA^2)\rvert\le\lVert Q_nSQ_n-S\rVert_1\lVert A^2\rVert\to0$;
- $0\le\delta_n\le H(\omega_n)\le H(\omega)+e^{-1}$ (as $H(\rho_n),H(\sigma_n)\ge0$ and $\eta\le e^{-1}$), and $\delta_n\le H(\omega)+\eta(1-t_n)-\frac12H(Q_n\rho Q_n)-\frac12H(Q_n\sigma Q_n)$, so by Step 4 and (a), $\limsup_n\delta_n\le H(\omega)-\frac12H(\rho)-\frac12H(\sigma)=\delta(\rho,\sigma)$.

With $\gamma=\mathrm{Tr}(SA^2)\ge0$ (F2) and $\delta_n\gamma_n=\delta_n\gamma+\delta_n(\gamma_n-\gamma)$, where $\delta_n$ is bounded and $\gamma_n-\gamma\to0$: $\mathrm{Tr}(DA)^2=\lim_n\mathrm{Tr}(D_nA_n)^2\le\limsup_n4\delta_n\gamma_n\le4 \gamma\limsup_n\delta_n\le4 \delta(\rho,\sigma) \mathrm{Tr}(SA^2)$. If $c\ge4\ln b$, then $c \delta_b=\frac{c}{\ln b}\delta\ge4\delta$ because $\delta\ge0$ by (a), and (ii) follows.

**Step 7 (sufficiency in (i)).** Let $\rho\sigma=\sigma\rho$ and $H(\omega)\lt\infty$. There is an orthonormal basis $(\xi_j)_{j\in J'}$ of $K_\omega$ (a new basis, written differently from the basis $(f_j)_{j\in J}$ of Step 1, which defines $Q_n$ and is not used in this step) with $\rho \xi_j=p_j\xi_j$ and $\sigma \xi_j=q_j\xi_j$. (By (F1), each eigenspace of $\rho$ for a positive eigenvalue is finite-dimensional and invariant under $\sigma$, since $\sigma\rho=\rho\sigma$, so $\sigma$ can be diagonalised on it; $\ker\rho$ is invariant under $\sigma$, and (F1) applied to the restriction of $\sigma$ to $\ker\rho$ gives further common eigenvectors; a vector orthogonal to all of these lies in $\ker\rho\cap\ker\sigma=\ker\omega=K_\omega^\perp$, and each of them is an eigenvector of $\omega$ for a positive eigenvalue, so lies in $K_\omega$. So together they form an orthonormal basis of $K_\omega$.) Then $\omega \xi_j=a_j\xi_j$ with $a_j=\frac12(p_j+q_j)>0$ (a $\xi_j$ with $a_j=0$ would lie in $\ker\omega=K_\omega^\perp$), $\rho,\sigma,\lvert D\rvert$ vanish on $K_\omega^\perp$ (Step 1), $D\xi_j=(p_j-q_j)\xi_j$ and hence $\lvert D\rvert\xi_j=\lvert p_j-q_j\rvert\xi_j$ (with $e_i,\mu_i$ as in Step 1: if $p_j\ne q_j$, then $\xi_j=(p_j-q_j)^{-1}D\xi_j$ lies in the closed span of the $e_i$ and is orthogonal to every $e_i$ with $\mu_i\ne p_j-q_j$, since eigenvectors of the self-adjoint $D$ for different eigenvalues are orthogonal, so $\lvert D\rvert\xi_j=\sum_{\mu_i=p_j-q_j}\lvert\mu_i\rvert\langle e_i,\xi_j\rangle e_i=\lvert p_j-q_j\rvert\xi_j$; if $p_j=q_j$, then $D\xi_j=0$, so $\langle e_i,\xi_j\rangle=\mu_i^{-1}\langle De_i,\xi_j\rangle=\mu_i^{-1}\langle e_i,D\xi_j\rangle=0$ for every $i$ and $\lvert D\rvert\xi_j=0$; this justification is part of Step 7 and is `proved` with it), and $p,q$ are probability vectors on $J'$ ($\sum_jp_j=\mathrm{Tr} \rho=1$). The positive eigenvalues of $\rho,\sigma,\omega$, with multiplicity, are the positive $p_j$, $q_j$, $a_j$, so $H(\rho)=\sum_j\eta(p_j)$, $H(\sigma)=\sum_j\eta(q_j)$, $H(\omega)=\sum_j\eta(a_j)$ (sums of nonnegative terms). By (7.2) for each $j$ (with $f=-\eta$; here $p_j+q_j>0$), $\eta(a_j)-\frac12\eta(p_j)-\frac12\eta(q_j)\ge\frac{(p_j-q_j)^2}{4(p_j+q_j)}\ge0$. Hence $\frac12\sum_j\bigl(\eta(p_j)+\eta(q_j)\bigr)\le\sum_j\eta(a_j)=H(\omega)\lt\infty$, so $H(\rho)$ and $H(\sigma)$ are finite; this argument does not use part (a). The three series converge, so $\delta=\sum_j\bigl(\eta(a_j)-\frac12\eta(p_j)-\frac12\eta(q_j)\bigr)\ge\frac14\sum_j(p_j-q_j)^2/(p_j+q_j)\ge0$. Computing traces in the basis $(\xi_j)$ completed by an orthonormal basis of $K_\omega^\perp$: $\mathrm{Tr}(\lvert D\rvert A)=\sum_j\lvert p_j-q_j\rvert A_{jj}$ with $A_{jj}=\langle \xi_j,A\xi_j\rangle$ real (absolutely convergent, as $\sum_j\lvert p_j-q_j\rvert\le2$ and $\lvert A_{jj}\rvert\le\lVert A\rVert$), and $\mathrm{Tr}(SA^2)=\sum_j(p_j+q_j)\lVert A\xi_j\rVert^2\ge\sum_j(p_j+q_j)A_{jj}^2$. The Cauchy–Schwarz inequality for these convergent series gives, as in the proof of Remark C,

```math
\mathrm{Tr}(|D|A)^2\le\sum_j\frac{(p_j-q_j)^2}{p_j+q_j}\cdot\sum_j(p_j+q_j)A_{jj}^2\le4\,\delta(\rho,\sigma)\,\mathrm{Tr}(SA^2),
```

and $c \delta_b=\frac{c}{\ln b}\delta\ge4\delta$ for $c\ge4\ln b$, because $\delta\ge0$, as just shown. By (F3), $\mathrm{Tr}(\lvert D\rvert A)=\lvert\varphi-\psi\rvert(A)$.

**Step 8 (failure for $c\lt 4\ln b$).** Take the commuting pairs $\rho,\sigma$ on $M_2(\mathbb{C})$ and the matrices $A$ of the two witnesses in the proof of Proposition 8.2, and extend them as in §6.5 (b): $\mathcal H=\mathbb{C}^2\oplus\mathcal K$, $\hat\rho=\rho\oplus0$, $\hat\sigma=\sigma\oplus0$, and $\hat A=A\oplus0$, except that for $A=I$ in (i) take $\hat A=I_{\mathcal H}$. Then $\hat\rho,\hat\sigma$ are commuting density operators, $H(\hat\omega)=H(\omega)\le\ln2\lt\infty$ by the bound $H(\tau)\le\ln d$ at the end of (a) (Jensen's inequality; the rest of (a) is not used), $\delta$ is unchanged, $\hat A$ is self-adjoint, $\hat A\ge0$ when $A\ge0$, $\hat A$ is a rank-one orthogonal projection when $A=\mathrm{diag}(1,0)$, and $\mathrm{Tr}(\lvert\hat\rho-\hat\sigma\rvert\hat A)$, $\mathrm{Tr}((\hat\rho-\hat\sigma)\hat A)$, $\mathrm{Tr}((\hat\rho+\hat\sigma)\hat A^2)$ equal the values in $M_2$ (for $\hat A=I_{\mathcal H}$ because $\hat\rho,\hat\sigma$ vanish on $\mathcal K$). So every failure of Proposition 8.2 for $c\lt 4\ln b$ is a failure on $B(\mathcal H)$. ∎

*Smallest cases.* $\rho=\sigma$: both sides of (i) and (ii) are 0. $\rho,\sigma$ of finite rank: $J$ is finite, $Q_n=P_{K_\omega}$ for $n\ge k$, the approximants are constant from $n=k$ on, and Step 6 is Statement P on $K_\omega\oplus\mathbb{C}$.

## 9. Table of steps

"Hand" means a complete argument in this file; such a step is `proved` (it passed review under item 4 of the CLAUDE.md review rule). The evidence column lists independent confirmations; no hand step depends on them.

Lean references are `file:line` in `lean/Pipeline/Ozawa/` (the files are unchanged since commit dc45a4d). `formalized` means: the named Lean theorem is part of the build checked by `bash scripts/lean_check.sh Ozawa`, which passed on 2026-11-27 (two runs) and on 2026-11-28 (§12.1). Where a hand step is more general than its Lean counterpart, the status column says exactly which instance is `formalized`. G1 and G2 are the names used in [lean_notes.md](lean_notes.md) for the two linking steps $\lvert\rho-\sigma\rvert=s\cdot1$ and $\delta=h(x)$.

| Step | Statement | Kind | Status | Evidence |
| --- | --- | --- | --- | --- |
| L0 | Lemma 0: the absolute value of the functional $\mathrm{Tr}(D\ \cdot\ )$ is $\mathrm{Tr}(\lvert D\rvert\ \cdot\ )$ | hand | `proved` | §1.3; spot check `prover/out/check_proof.log` (`numerical`) |
| L1 | Lemma 1: $D^2=s^2I\Rightarrow\lvert D\rvert=sI$ | hand | `proved`; `formalized` for both witnesses (G1: `abs5C`, `abs7C`); in general, `formalized` in the form `cfc (‖·‖) D = s • 1` | §3; Lean, general: `cfc_norm_of_mul_self` (`Spectral.lean:81`; self-adjoint $D$ with $D\cdot D=s^2\cdot1$, $s\ge0$, in any algebra with a real continuous functional calculus); witnesses, with Mathlib's `CFC.abs`: `abs5C` (`Witness.lean:143`), `abs7C` (`Witness.lean:248`), from `D5C_sq` (`Witness.lean:137`), `D7C_sq` (`Witness.lean:242`). Also `cert/OZ-1_x.py` (square-root route) and `cert/OZ-1.py` (spectral projections) |
| L2 | Lemma 2: entropy of a pure state; $H((1-x)(I-P)+xP)=h(x)$ in $M_2$ | hand | `proved`; `formalized` for both witnesses (G2: `delta5C`, `delta5C₂`, `delta7C`, `delta7C₂`); in general, `formalized` in $M_2(\mathbb{C})$ for a self-adjoint idempotent $P$ of trace 1 and coefficients $a\ne b$ (so not at $x=1/2$, and not part (a) for $d>2$) | §3; Lean, general: `cfc_twoProj` (`Spectral.lean:55`, two-projection lemma, needs $a\ne b$), `spectrum_twoProj_subset` (`Spectral.lean:34`), `negTrace_twoProj` (`Witness.lean:57`), `negTrace_proj` (`Witness.lean:70`, pure states); witnesses: `delta5C` (`Witness.lean:158`), `delta5C₂` (`Witness.lean:169`), `delta7C` (`Witness.lean:261`), `delta7C₂` (`Witness.lean:272`), from `W5C_two` (`Witness.lean:132`), `W7C_two` (`Witness.lean:237`) |
| L3 | Lemma 3 (a)–(e): scalar facts | hand | `proved`; not `formalized` as stated (the Lean proofs of the four scalar inequalities below use Mathlib's lemmas `Real.add_one_le_exp`, `Real.log_le_sub_one_of_pos`, `Real.log_two_gt_d9` and `Real.log_two_lt_d9` instead of Lemma 3) | §3; auxiliary theorems of `Scalar.lean`, part of the same checked build (read in the file; `lean_notes.md` lists the file, not these names): `log_26_lt` (`Scalar.lean:38`: $\ln26\lt 21/4$, the inequality of §5.3, proved from $x+1\le e^x$ at $x=21/16$ and $(37/16)^4>26$, with no bound on $\ln2$), `log_26_le_log2` (`Scalar.lean:48`: $\ln26\le5\ln2-3/16$, from $\ln x\le x-1$ at $x=13/16$: the same step as §5.4), `log_50_le_log2` (`Scalar.lean:55`: $\ln50\le6\ln2-7/32$, from $\ln x\le x-1$ at $x=25/32$); grid checks `numerical` |
| L4 | Lemma 4: structure of the family for real $m>0$ | hand | `proved` | §4; exact check for 17 rational values of $m$ in `prover/out/check_proof.log` (`numerical`: a finite check) |
| A2 | Closed form on the family | hand | `proved` | §4; `scripts/rows.py` part A (symbolic, exploratory); `cert/OZ-1.py` evaluates the closed form as a consistency check for $m=1..7$, natural log and base 2, and prints whether its ball overlaps the definition-level ball (14 `ok` lines; the closed-form value itself is not printed) |
| A1-mat5 | $m=5$: pure states, $A_5\ge0$, LHS $=5/13$, $\mathrm{Tr}(SA^2)=1/13$, $\delta=h(1/26)$ | hand | `proved`; identities over $\mathbb{Q}$ `formalized`; the three values computed from the complex matrices `formalized`; "pure states" `formalized` in the form "self-adjoint, idempotent, trace 1", that is, a rank-one orthogonal projection (`rhoC_sa`, `rhoC_idem`, `rhoC_trace`, `sig5C_sa`, `sig5C_idem`, `sig5C_trace`, `Witness.lean:91`–`:125`, read in the file). `certified` (OZ-1) only for what both scripts check: $\rho,\sigma$ have trace 1 and are positive semidefinite, $A_5\ge0$, $\mathrm{Tr}(SA^2)=1/13$ (exact checks in both), LHS (exactly $5/13$ in `OZ-1_x.py`; an Arb ball that contains $5/13$ in `OZ-1.py`) and $\delta$ (to the digits of §5.5). Not `certified`, because only `OZ-1_x.py` computes them: the exact spectra $\lbrace1,0\rbrace$ of $\rho,\sigma$ (so the words "pure states") and $\lbrace\frac{25}{26},\frac1{26}\rbrace$ of $\omega$ (so $\delta=h(1/26)$ exactly); both are proved by hand (§5.1) and `formalized` | §5.1; `cert/OZ-1.out`, `cert/OZ-1_x.out`. Over $\mathbb{Q}$, `Rational.lean`: `sig5_idem` :30, `sig5_trace` :33, `sig5_eq_outer` :35, `A5_eq_outer` :38, `A5_idem` :41, `A5_trace` :44, `D5_sq` :46, `D5_trace` :50, `W5_spectral` :52, `W5_proj_orth` :57, `q5` :60, `lhs5` :64. Over $\mathbb{C}$, `Witness.lean`: `lhs5C` :148 ($\mathrm{Tr}(\lvert\rho-\sigma\rvert A)=5/13$ with `CFC.abs`), `q5C` :153, `delta5C` :158, `delta5C₂` :169; density-matrix and $A\ge0$ facts inside `ozawa_literal_fails_m5` :182 |
| A1-mat7 | $m=7$: the same with $7/25$, $1/25$, $h(1/50)$ | hand | as for A1-mat5, with $7/25$, $1/25$, the spectrum $\lbrace\frac{49}{50},\frac1{50}\rbrace$ of $\omega$, and `sig7C_idem`, `sig7C_trace`, `sig7C_sa` (`Witness.lean:212`–`:230`) | §5.2; certificate outputs as above. Over $\mathbb{Q}$, `Rational.lean`: `sig7_idem` :75, `sig7_trace` :78, `sig7_eq_outer` :80, `A7_eq_outer` :83, `A7_idem` :86, `A7_trace` :89, `D7_sq` :91, `D7_trace` :95, `W7_spectral` :97, `W7_proj_orth` :102, `q7` :105, `lhs7` :109. Over $\mathbb{C}$, `Witness.lean`: `lhs7C` :252, `q7C` :256, `delta7C` :261, `delta7C₂` :272; `ozawa_literal_fails_m7` :284 |
| A1-s5e | $8h(1/26)/13\lt(5/13)^2$ | hand | `proved`; `formalized`; `certified` (OZ-1) as the sign of LHS² − 8δ·Tr(SA²) at the witness (both scripts), which is this inequality because $\delta=h(x)$ (proved and `formalized`, rows A1-mat5 and A1-mat7) | §5.3; `ozawa_m5_nat` (`Scalar.lean:74`); `cert/OZ-1.out`, `cert/OZ-1_x.out` |
| A1-s5b | $8(h(1/26)/\ln2)/13\lt(5/13)^2$ | hand | `proved`; `formalized`; `certified` (OZ-1) as the sign of LHS² − 8δ·Tr(SA²) at the witness (both scripts), which is this inequality because $\delta=h(x)$ (proved and `formalized`, rows A1-mat5 and A1-mat7) | §5.4; `ozawa_m5_base2` (`Scalar.lean:80`) |
| A1-s7e | $8h(1/50)/25\lt(7/25)^2$ | hand | `proved`; `formalized`; `certified` (OZ-1) as the sign of LHS² − 8δ·Tr(SA²) at the witness (both scripts), which is this inequality because $\delta=h(x)$ (proved and `formalized`, rows A1-mat5 and A1-mat7) | §5.4; `ozawa_m7_nat` (`Scalar.lean:91`) |
| A1-s7b | $8(h(1/50)/\ln2)/25\lt(7/25)^2$ | hand | `proved`; `formalized`; `certified` (OZ-1) as the sign of LHS² − 8δ·Tr(SA²) at the witness (both scripts), which is this inequality because $\delta=h(x)$ (proved and `formalized`, rows A1-mat5 and A1-mat7) | §5.4; `ozawa_m7_base2` (`Scalar.lean:98`) |
| A1 | (A1): **(L)** fails for $m=5$ and $m=7$, natural log and base 2 | hand, from the six rows above with L1, L2 | `proved`; the sign is `certified` (OZ-1); `formalized` | §5; `cert/CERT.md`; Lean, `Witness.lean`: `ozawa_literal_fails_m5` :182, `ozawa_literal_fails_m5_bits` :193, `ozawa_literal_fails_m7` :284, `ozawa_literal_fails_m7_bits` :295 (states are density matrices, $A\ge0$, and $\sqrt{8\delta\cdot\mathrm{Tr}((\rho+\sigma)A^2)}\lt\mathrm{Tr}(\lvert\rho-\sigma\rvert A)$, every quantity defined from the matrices) |
| Q | Headline of Theorem A: the literal inequality **(L)**, quantified over all $2\times2$ complex density matrices $\rho,\sigma$ and all $A\ge0$, is false | hand (it is (A1)) | `proved`; `formalized` | Lean, `Witness.lean`: `ozawa_question_literal_false` :311 (natural log), `ozawa_question_literal_false_bits` :321 (base 2), `ozawa_question_literal_false_rpow` :331 (power $1/2$ as `Real.rpow`). Two stated deviations from the source: real parts of traces; dimension 2 (§12) |
| T55 | Decimal constants of §5.5 | certificate | `certified` (OZ-1) | `cert/CERT.md` §4 |
| R56 | Family violates exactly for $m>m_\ast$, $m_\ast\in(3,4)$ (natural), $(4,5)$ (base 2) | hand (monotonicity) plus certificate (signs at $m=3,4,5$) | `proved` and `certified` (OZ-1) | §5.6; `cert/OZ-1.out` |
| A3 | No constant; LHS/RHS $>(m/(8\sqrt2))^{1/2}$ | hand | `proved` | §6.1; `prover/out/check_proof.log` (`numerical`, $m\le3000$) |
| A4 | Quotient 2 at $A=S^{-1}$; range of $\delta$; no function of $\delta$ | hand | `proved` | §6.2; exact check for 17 values of $m$ (`numerical`) |
| B | Proposition B: quotient at most 2 (an elementary Cauchy–Schwarz bound) | hand | `proved` | §6.3; `logs/prescreen.log` T1 (optimised quotient: maximum 2 up to a float64 excess of order $10^{-9}$ at nearly singular $S$) and `prover/out/check_proof.log` (random $A$; no violation) (`numerical`) |
| B′ | Corollary B′: threshold $1/4$ | hand | `proved` | §6.4 |
| A5a | Faithful witness ($m=7$, $\varepsilon=1/1000$) | hand | `proved` | §6.5; exact and definition-level checks in `prover/out/check_proof.log`, and `logs/rows.log` (`numerical`) |
| A5b | Witnesses in $M_d$, $d\ge2$, and on $B(\mathcal H)$ with $\dim\mathcal H=\infty$; also with $A>0$ (the triples of Corollary B′ (ii), (iii) extended with $\hat B=B_m\oplus I$) | hand | `proved` | §6.5 (b); the cases on $B(\mathcal H)$ use the standard fact on absolute values of normal functionals cited from Takesaki (§1.3; (F3) of §8.5) |
| 7.1, C | Two-point inequality (7.1) with the constant 8 (Ozawa's Taylor argument); Remark C (commuting states, constant 8). **Known result** (ledger OZ-5), restated with a proof | hand | `proved`; not a contribution | §7.2; credit: Topsøe (2000), Ozawa [arXiv:2009.00837](https://arxiv.org/abs/2009.00837) (17); `prover/out/check_proof.log`, `prover/out/check_corrected_form.log` (`numerical`) |
| 7.2, 7.3 | Topsøe's inequality with the constant 4, termwise (7.2) and summed (7.3). **Published inequality**, proved here because the primary source was not read | hand | `proved`; not a contribution | §7.2; credit: Topsøe (2000); `prover/out/check_corrected_form.log` (`numerical`) |
| R | "The literal reading is the intended one" | inference from sources | `heuristic` | §7.1; `GATE.md` |
| 8.1 | Lemma 8.1: the matrix $L$, the constant $T=\mathrm{Tr}(DL)$, the bound $\mathrm{Tr}(DA)^2\le T\cdot\mathrm{Tr}(SA^2)$ and a measurement that attains $T$ | hand | `proved` | §8.2; `prover/out/check_corrected_form.log` (`numerical`) |
| H | Holevo bound $\delta(p,q)\le\delta(\rho,\sigma)$ | cited theorem | published; cited, not re-proved (no status word of ours) | §8.1 item 4, §8.3; checked numerically for the measurement of Lemma 8.1 (d) (`numerical`) |
| P | Statement P (corrected form, constant 4): a corollary of published results (Liu; Topsøe; Holevo) | hand, from 8.1, 7.3 and H | derivation `proved` (ledger OZ-6); **not claimed as new** | §8; `prover/out/check_corrected_form.log`, `logs/prescreen.log` (`numerical`) |
| N | Ratios reported in the intake report at $\theta=0.3,0.1,0.01$ (1.51, 3.78, 29.4; these are LHS/RHS, not squared, unlike the values (LHS/RHS)² of §5.5 and (A2); their squares are $(1-x)/(4h(x))$ at $x=\sin^2(\theta/2)$ by (A2), and no decimal value of the squares is quoted) reproduced | exploratory | `numerical` | `logs/rows.log` (two routes) |
| B′b | Corollary B′ (iii): threshold $1/4$ for $\delta_b$, every base $b>1$ | hand | `proved` | §6.4 |
| A5c | Corollary A5 (c): faithful witnesses and witnesses in $M_d$ and $B(\mathcal H)$ in every base $b>1$; the $B(\mathcal H)$ case of (b) | hand | `proved` | §6.5; the $B(\mathcal H)$ case uses the standard fact on absolute values of normal functionals cited from Takesaki (§1.3) |
| 8.2 | Proposition 8.2: in base $b$, for every real $c$, the commuting inequality (i) and the corrected form (ii) hold for all pairs on all $M_d$ with the constant $c$ exactly when $c\ge4\ln b$; with $c=8$ exactly when $b\le e^2$; base-10 instances | hand, from (7.1), (7.3), Statement P and the remark after (7.3) | `proved`; (i) with OZ-5, (ii) with OZ-6; no novelty claimed; the base-10 instances: see row W10 | §8.4; base-10 instances: row W10, §11, `cert/CERT.md` §7 |
| W10 | The base-10 instances W10a–c of Proposition 8.2 | certificate W10 (`cert/W10.py`, `cert/W10_x.py`) for the signs and constants; hand (§8.4) for the instances | `certified` (W10, both scripts): the signs of $Q_a,Q_b,Q_c,Q_c'$, the exact values of $\mathrm{Tr}(SA^2)$, the decimal constants of `cert/CERT.md` §7.4 and the other two-script checks listed there in §7.1; checked by one script only, not `certified`: the exact left terms, the bounds on $\delta$, the comparisons with the hand bounds, the parameter identification, and the rearranged forms after "Equivalently" in §11 (hand rewritings, `proved`; in that form `W10.py` only); hand proofs (§8.4): `proved` | §8.4, §11; `cert/CERT.md` §7; `cert/W10-20261128/W10.out`, `cert/W10-20261128/W10_x.out`; reproduction `cert/W10-20261128/rerun-20261128T224105Z/compare.txt` (REPRODUCED) |
| 8.3 | Proposition 8.3: for normal states on $B(\mathcal H)$, $\dim\mathcal H=\infty$: (a) $H(\omega)\lt\infty$ implies $H(\rho)+H(\sigma)\le2H(\omega)$, $H(\rho)+H(\sigma)\lt\infty$ implies $H(\omega)\le\frac12(H(\rho)+H(\sigma))+\ln2$ (given the cited finite-dimensional bound), so for $H(\omega)=\infty$ the printed $\delta$ is the undefined expression $\infty-\infty$; (i), (ii) as in Proposition 8.2, for the pairs with $H(\omega)\lt\infty$, every real $c$, every base $b>1$ | hand: (ii) and the first statement of (a) from Statement P in $M_d$ (so given the cited Holevo bound), Lemma 8.4 and the cited standard facts (F1)–(F3) (Steps 1–6); (i) from (7.2), termwise, and (F1)–(F3), without the rest of (a) and without the Holevo bound (Step 7); the failures from Proposition 8.2 and the bound $\ln d$ of (a) (Step 8); the second statement of (a), and so the statement that $H(\omega)=\infty$ forces $H(\rho)+H(\sigma)=\infty$, given the cited bound on the entropy of a mixture (remark of §6.2) | `proved`; (i) with OZ-5, (ii) with OZ-6; no novelty claimed | §8.5 |

**Ledger.** OZ-1 covers Q, A1, A2, A3 and R56. OZ-2 covers A4. OZ-3 covers B, B′ and B′b. OZ-4 covers A5a, A5b and A5c. OZ-5 covers 7.1, C and part (i) of 8.2 and of 8.3. OZ-6 covers 8.1, P and part (ii) of 8.2 and of 8.3. Part (a) of 8.3 belongs to both; the proof of part (i) of 8.3 uses only the bound $\ln d$ of (a) (Step 8), and part (ii) uses the first statement of (a) (Step 6). OZ-W10 covers W10 (the base-10 instances of 8.2), with the status split of row W10. The rows OZ-2 to OZ-6 are `proved`. OZ-1 bundles parts with different evidence, and no single status word covers all of them. Its status, part by part, as in the claims table at the top of this file: the headline Q and (A1) are `formalized` (in $M_2(\mathbb{C})$, with the deviations of §12.3); the signs at $m=1,\dots,7$ (natural log and base 2) and the decimal digits of §5.5 (T55) are `certified`; (A2), (A3) and the monotonicity half of R56 are `proved` only (neither `formalized` nor `certified`); R56 as a whole is `proved` (monotonicity and continuity) together with `certified` signs; every hand proof in OZ-1 is `proved`. A ledger row for OZ-1 must quote it in this split form; "OZ-1 is `formalized`" alone is true of the headline and (A1) only. Lemma 0 is part of the reading of the notation on which OZ-1 rests and is reviewed with it. The steps 7.2 and 7.3 (a proof of Topsøe's published inequality) have no ledger row of their own: they are used by OZ-5 (the constant-4 form of the commuting inequality in §7.2; (7.3) in the sufficiency part of Proposition 8.2 (i), which for $4\ln b\le c\lt8\ln b$ needs the constant 4; (7.2), termwise, in Step 7 of Proposition 8.3 (i)) and by OZ-6 (through Statement P, in Proposition 8.2 (ii) and Proposition 8.3 (ii)); the witnesses of Proposition 8.2 use the first display of the proof of (7.2) and the remark after (7.3). They are reviewed with OZ-5 and OZ-6; they may not be quoted outside this folder as a separate claim.

## 10. Smallest-case checks

| Step | Smallest case | Outcome |
| --- | --- | --- |
| L0 | $d=1$: $D=\lambda\in\mathbb{R}$, $\lVert\omega\rVert=\lvert\lambda\rvert$; $d=2$, $D=\mathrm{diag}(1,-1)$: $D_+=\mathrm{diag}(1,0)$, $D_-=\mathrm{diag}(0,1)$, $\lVert\omega\rVert=2$ at $X_0=D$ | agrees |
| L1 | $d=2$, $D=\mathrm{diag}(1,-1)$, $s=1$: $\lvert D\rvert=I$ although $D\ne\pm I$ | agrees |
| L2 | $x=0$: pure state, $h(0)=0$; $x=1/2$: $\tau=I/2$, $H=\ln2=h(1/2)$ | agrees |
| L3 | (a) equality at $s=0$; (d) equality at $y=1$; (e) $h(1/2)=\ln2$ | agrees |
| L4, A2 | $m=1$ (commuting states), computed directly in §4 | agrees with the closed form and with `cert/OZ-1.out` ($m=1$: no violation) |
| A3 | $m=1$: quotient $=1/\ln2>1/\sqrt2$ since $\ln2\lt 1$ | agrees |
| A4 | $m=1$: $B_1=I$, $4=2\cdot2$ | agrees |
| B | $d=1$; and $m=1$, $A=I$ (equality) | agrees |
| 7.1, 7.2, 7.3, C | $p=q$; $p=0,q=1$; $d=2$, $p=(1,0)$, $q=(0,1)$ | agrees (§7.2) |
| 8.1, P | $d=1$: $D=0$, $T=0$; $m=1$: $L=D$, $T=2$, $p=(1,0)$, $q=(0,1)$, $2\le4\ln2$; $m=5$: $T=50/169$ | agrees (§8.3) |
| 8.2 | $c=4\ln b$ exactly (e.g. $b=e^2$, $c=8$): holds, and the quotient of the first witness stays below $4\ln b$; $b=e$, $c=4$; $c\le0$: both witnesses fail for every parameter | agrees (§8.4) |
| 8.3 | $\rho=\sigma$: both sides 0; $\rho,\sigma$ of finite rank: the approximants are constant from $n=k$ on and Step 6 is Statement P in $M_{k+1}$ | agrees (§8.5) |
| A5c | $\varepsilon=0$: the triple of (A2), which violates in base $b$ for $m\ge\max(1,8\sqrt2/\ln b)$ by (A3) | agrees (§6.5) |
| A1 | first members of the family: $m=1,2,3$ do not violate, $m=4$ does (natural log) | `certified` (OZ-1), consistent with §5.6 and with Remark C at $m=1$ |

`prover/check_proof.py` repeats these and further checks (42 checks, all pass; `prover/out/check_proof.log`). Exact part: Lemma 4, (A2) and (A4) in `Fraction` arithmetic for $m\in\lbrace1,\dots,12,\frac12,\frac32,\frac73,\frac1{10},\frac{41}{5}\rbrace$; the entry arithmetic of §5.1–§5.2; the rational arithmetic of §5.3, §5.4 and §6.5. `numerical` part (mpmath at 50 digits, numpy float64): definition-level values against the closed form and against the digits of §5.5; the bounds of (A3) for $m\le3000$; monotonicity (§5.6); Proposition B and Remark C on random states; Statement P on random states. The script is a guard against slips, not a certificate. `prover/check_corrected_form.py` (10 checks, all pass; `prover/out/check_corrected_form.log`) does the same for (7.1), (7.2) and §8: exact `Fraction` checks of $L=D_m$ and $T=8N/(N+1)^2$ for $m=1,\dots,7$ and of the rational arithmetic written next to the constants of §5 and §6.5; float64 checks of (7.1) and (7.2), of Lemma 8.1, of the Holevo bound for the measurement of Lemma 8.1 (d), and of Statement P, on 8000 random pairs of states. It is also only a guard against slips.

## 11. What is `certified`, and what would still need certification

- **Theorem A needs no further certification.** Every inequality in (A1)–(A4) has a hand proof in this file; no step is computational. OZ-1 already certifies the sign of LHS² − RHS² for the witnesses $m=5$ and $m=7$ (and $m=1,\dots,7$) with the natural logarithm and in base 2, and supplies every decimal digit of the table of §5.5. Its specification is in §5.5 and in `cert/CERT.md` §1–§3.
- **Not `certified`, and not needed for Theorem A.** If a write-up wants to quote a decimal value for any of the following, the Certifier must first extend OZ-1 (same two implementations, same decision rule: strict separation of the Arb ball, respectively of the rational interval, from 0; no tolerance):
  1. *The faithful witness of Corollary A5 (a).* Inputs: $\rho_\varepsilon,\sigma_\varepsilon,A_7$ with $\varepsilon=1/1000$ (exact rationals; all eigenvalues are rational: $\frac{1999}{2000},\frac{1}{2000}$ for the states and $\frac{64}{3125},\frac{3061}{3125}$ for their midpoint, so the exact-eigenvalue method of `OZ-1_x.py` applies). Quantity: sign and value of LHS² − 8δ·Tr(SA²), natural log and base 2. Its violation is proved by hand in §6.5; only the decimal value of the ratio is `numerical` (`logs/rows.log`).
  2. *Values of the closed form at other parameters* ($m=10,100,1000$; $\theta=0.3,0.1,0.01$): `numerical` in `logs/rows.log`.
- **Nothing in §7.2 or §8 needs certification**: neither has a computational step. Proposition 8.2 and its base-10 instances (§8.4) have complete hand arguments, with exact rationals and the bound $\ln10>21/10$ (the sufficiency part of Proposition 8.2 (ii) given the cited Holevo bound, through Statement P); Proposition 8.3 (§8.5), Corollary A5 (c) and Corollary B′ (iii) have complete hand arguments, given the cited facts named in their proofs: (F1)–(F3) and, for (ii) and the first statement of (a), the Holevo bound, and for the second statement of (a) the bound on the entropy of a mixture, for Proposition 8.3; the Takesaki fact of §1.3 for the case $B(\mathcal H)$ of Corollary A5 (c); the bound on the entropy of a mixture for the parenthesis of Corollary B′ (iii). For the base-10 instances, the parts listed in the next paragraph are additionally `certified` (W10).

**`Certified`** (base-10 instances of §8.4, added after review round 5; certificate W10: `cert/W10.py` (python-flint 0.7.1, Arb, 256 bits) and `cert/W10_x.py` (pure `Fraction`, with an exact log-free power comparison and series enclosures), archived in `cert/W10-20261128/` at base commit 879a5bd and reproduced from a fresh clone (`cert/W10-20261128/rerun-20261128T224105Z/compare.txt`: REPRODUCED); specification in `cert/CERT.md` §7, which lists, script by script, what each script establishes). Base 10 throughout, $\delta_{10}=\delta/\ln10$, $S=\rho+\sigma$. For each item below, what is `certified` (both implementations establish it, independently and strictly, and agree) is: the sign of $Q$ stated in the item; the exact value of $\mathrm{Tr}(SA^2)$; and the decimal values quoted, which are prefixes of the constants of `cert/CERT.md` §7.4. The other two-script checks (density matrices, $A\ge0$ where stated, $\delta>0$, $\ln10>21/10$, quotient $>8$) are listed in `cert/CERT.md` §7.1. **Not `certified`**, because one script only establishes them (`cert/CERT.md` §7.1): the exact values of the left terms (computed exactly by `W10_x.py` only; `W10.py` checks only that an Arb ball of each squared left term, of radius $\lt 2^{-200}$, contains the rational value), as for OZ-1 in §9, rows A1-mat5 and A1-mat7; the comparisons of the quotient with the hand bounds of §8.4 (`W10.py` only); the bounds on $\delta$ (`W10_x.py` only); and the identification of the matrices with the witnesses of Proposition 8.2 (`W10.py` only). Each of these is proved by hand in §8.4 (`proved`). The rearranged form after "equivalently" in each item is the `certified` inequality $Q>0$ with the hand values of the left term (§8.4) and the `certified` value of $\mathrm{Tr}(SA^2)$ substituted; it is a hand rewriting (`proved`), checked in this form by `W10.py` only (`W10_x.py` decides the equivalent form $\delta\lt\kappa\ln10$, `cert/CERT.md` §7.2). The hand proofs of §8.4 are unchanged.
  - W10a. $\rho=\mathrm{diag}(\frac{11}{20},\frac{9}{20})$, $\sigma=\mathrm{diag}(\frac{9}{20},\frac{11}{20})$, $A=I$. `Certified`: $Q_a=\mathrm{Tr}(\lvert\rho-\sigma\rvert A)^2-8 \delta_{10}(\rho,\sigma) \mathrm{Tr}(SA^2)>0$, with $\mathrm{Tr}(SA^2)=2$. Equivalently, since $\mathrm{Tr}(\lvert\rho-\sigma\rvert A)=\frac15$ (§8.4): $\frac1{25}>\frac{16}{\ln10}\delta(\rho,\sigma)$. (Literal inequality **(L)** in base 10 fails for a commuting pair; Proposition 8.2 (i).) `Certified` values: $Q_a=0.0051983026444805\ldots$, quotient $\mathrm{Tr}(\lvert\rho-\sigma\rvert A)^2/(\delta_{10}\mathrm{Tr}(SA^2))=9.1949538188041\ldots$.
  - W10b. The same $\rho,\sigma$, $A=\mathrm{diag}(\frac1{10},-\frac1{10})$. `Certified`: $Q_b=\mathrm{Tr}((\rho-\sigma)A)^2-8 \delta_{10}(\rho,\sigma) \mathrm{Tr}(SA^2)>0$, with $\mathrm{Tr}(SA^2)=\frac1{50}$. Equivalently, since $\mathrm{Tr}((\rho-\sigma)A)=\frac1{50}$ (§8.4): $\frac1{2500}>\frac{8}{50\ln10}\delta(\rho,\sigma)$. (Corrected form with the constant 8 in base 10 fails for a self-adjoint $A$; Proposition 8.2 (ii).) `Certified` value: $Q_b=0.000051983026444805\ldots$.
  - W10c. $\rho=\mathrm{diag}(\frac{11}{1000},\frac{989}{1000})$, $\sigma=\mathrm{diag}(\frac{9}{1000},\frac{991}{1000})$, $A=\mathrm{diag}(1,0)$. `Certified`: $Q_c=\mathrm{Tr}((\rho-\sigma)A)^2-8 \delta_{10}(\rho,\sigma) \mathrm{Tr}(SA^2)>0$ and $Q_c'=\mathrm{Tr}(\lvert\rho-\sigma\rvert A)^2-8 \delta_{10}(\rho,\sigma) \mathrm{Tr}(SA^2)>0$, with $\mathrm{Tr}(SA^2)=\frac1{50}$. Equivalently, since $\mathrm{Tr}((\rho-\sigma)A)=\mathrm{Tr}(\lvert\rho-\sigma\rvert A)=\frac1{500}$ (§8.4; exact in `W10_x.py` only), both read $\frac1{250000}>\frac{8}{50\ln10}\delta(\rho,\sigma)$. (Corrected form with the constant 8 and $A\ge0$, and **(L)**, fail in base 10; Proposition 8.2 (ii) and (i).) `Certified` values: $Q_c$ and $Q_c'$ both $0.00000048473575489206\ldots$, quotient $9.1031563401053\ldots$ for each left term.

## 12. Lean status

*Resynced on 2026-11-28 with [lean_notes.md](lean_notes.md) (the record of the formalisation run of 2026-11-27) and with the Lean files themselves, which were read for this revision. Everything called `formalized` here is listed in `lean_notes.md`; the few items that are not named there are marked "read in the file".*

**Toolchain.** Lean 4.37.0-rc1 (`lean/lean-toolchain`), Mathlib rev 8ec7bd8e5f837ab7e335374928e18341c4e9f385 (`lean/lake-manifest.json`).

**Check.** `bash scripts/lean_check.sh Ozawa`. PASS requires all three of: `lake build` succeeds; the target's files contain no `sorry` or `admit`; every `#print axioms` line of `Main.lean` reports only `propext`, `Classical.choice`, `Quot.sound`.

**Files**, all in `lean/Pipeline/Ozawa/`, unchanged since commit dc45a4d. The sha256 below is that of the committed file (`git show <commit>:<path> | sha256sum`); it is the same at dc45a4d, at 487a377 and at every later commit up to a4d4dc6, the round-8 review commit, and at 1ad3418, 2465a48 and 2bd228c (recomputed on 2026-11-29; the Lean files were last changed at dc45a4d). The hashes printed at the top of `prover/out/lean_check.2026-11-28.out` were taken from a Windows working copy with CRLF line ends: they agree with the committed files for `Main.lean` only, and for the other four files they are the hashes of the committed text with every line end converted to CRLF (content otherwise identical).

| File | sha256 of the committed file | Contents |
| --- | --- | --- |
| `Rational.lean` | `10b8e541a5789a65b9fd126afee92eaf54e80e3cc1a49b242cccd06d4e1868d6` | The identities over $\mathbb{Q}$ for $m=5$ and $m=7$, moved unchanged from the first Lean version. Not used by the final theorems |
| `Scalar.lean` | `3361eced87b1c494e5766ff129b8842344de1a51bd36aa06b53a8be1701629ff` | The four scalar inequalities `ozawa_m5_nat`, `ozawa_m5_base2`, `ozawa_m7_nat`, `ozawa_m7_base2` and their auxiliary theorems, moved unchanged from the first Lean version |
| `Spectral.lean` | `d460179069c1ec0d89e564b7863be7ef3fa67d81cc7d34f1197eb7f3dc7133cf` | General lemmas on the continuous functional calculus (CFC), for any `A` with `ContinuousFunctionalCalculus ℝ A IsSelfAdjoint` |
| `Witness.lean` | `c7861cba2e771452228bd41be8a62e4a7cbd3dec6114f5bcc7abbbcad85180d1` | Definitions of entropy and $\delta$, the complex witnesses, G1, G2 and the final theorems |
| `Main.lean` | `f65c5df1602c138c638db46c535b600648ccb66d18ea9bb4ef032f0b1f9e0042` | Imports the four files and carries the 28 `#print axioms` lines (`Main.lean:34`–`:61`) |

### 12.1 Runs

| Run | Date | Result | Record |
| --- | --- | --- | --- |
| 1. First version: identities over $\mathbb{Q}$ and scalar inequalities only, with G1 and G2 left as hand steps | 2026-11-27 | PASS | `cert/OZ-1_lean.out` as committed at 0d46701 (13 axiom lines); the file has since been replaced by the output of run 3 |
| 2. Second version (G1, G2 and the final theorems through the CFC): the formalisation run | 2026-11-27 | PASS: "Build completed successfully (6965 jobs)", empty sorry/admit scan, 28 standard axiom lines | `lean_notes.md`, section "Build" |
| 3. Second version: independent rerun by the orchestrator | 2026-11-27 | PASS | `cert/OZ-1_lean.out` (28 axiom lines, each `[propext, Classical.choice, Quot.sound]`) |
| 4. Second version: rerun for this revision | 2026-11-28 | PASS | `prover/out/lean_check.2026-11-28.out` |

Result line of run 4, verbatim:

```
PASS lean_check Ozawa (Lean (version 4.37.0-rc1, x86_64-w64-windows-gnu, commit 0b77e12952ad39077d80d8bd6b66d601f225c321, Release))
```

In run 4, `lake build` reported "Build completed successfully (7057 jobs)", the sorry/admit scan was empty, and all 28 axiom lines read `[propext, Classical.choice, Quot.sound]`. The job count is larger than in run 2 because the shared Lake project has since gained files of other targets; the Ozawa files are the same. Run 4 rewrote the two log files `lean/Pipeline/Ozawa/build.log` and `axioms.log`, as the script always does.

So there is one layer only: every theorem named in this file as `formalized` is in the build that passed in runs 2, 3 and 4.

### 12.2 What is machine-checked

Definitions (`Witness.lean:31`–`:44`), with `open scoped MatrixOrder ComplexOrder`:
- states are $2\times2$ complex matrices with `PosSemidef` and `trace = 1`; $A\ge0$ is `A.PosSemidef`;
- $\lvert\varphi-\psi\rvert(A)$ is `(CFC.abs (ρ - σ) * A).trace.re`, where `CFC.abs X` is Mathlib's absolute value `CFC.sqrt (star X * X)`. For hermitian $X$ this is the positive semidefinite square root of $X^2$, the matrix $\lvert X\rvert$ of §1.3;
- `vnEntropy X = (-(X * cfc Real.log X).trace).re` (`:31`), that is $H(X)=-\mathrm{Tr}(X\log X)$ with the natural logarithm; Mathlib's `Real.log 0 = 0` gives the convention $0\log0=0$ of §1.2. `vnEntropy₂` (`:35`) is the same with `Real.logb 2`;
- `ozawaDelta ρ σ = vnEntropy ((1/2 : ℝ) • (ρ + σ)) - (vnEntropy ρ + vnEntropy σ) / 2` (`:39`), and `ozawaDelta₂` (`:43`) in base 2;
- $(\varphi+\psi)(A^2)$ is `((ρ + σ) * A ^ 2).trace.re`; the power $1/2$ is `Real.sqrt` (and `Real.rpow` in the `_rpow` variant).

General lemmas (`Spectral.lean`, for any algebra with `ContinuousFunctionalCalculus ℝ A IsSelfAdjoint`):
- `spectrum_twoProj_subset` (`:34`): for a self-adjoint idempotent $P$, the spectrum of $aP+b(1-P)$ lies in $\lbrace a,b\rbrace$;
- `cfc_twoProj` (`:55`): if moreover $a\ne b$, then `cfc f (a • P + b • (1 - P)) = f a • P + f b • (1 - P)` for every $f:\mathbb{R}\to\mathbb{R}$;
- `cfc_norm_of_mul_self` (`:81`): if $D$ is self-adjoint, $D\cdot D=s^2\cdot1$ and $s\ge0$, then `cfc (‖·‖) D = s • 1`.

The two linking steps G1 and G2 (hand steps in the first version), for both witnesses (`Witness.lean`):
- **G1**, $\lvert\rho-\sigma\rvert=s\cdot1$: `abs5C` (`:143`), `CFC.abs (rhoC - sig5C) = (5/13) • 1`; `abs7C` (`:248`), with $7/25$. This is Lemma 1 for the witnesses.
- **G2**, $\delta=h(x)$: `delta5C` (`:158`), `ozawaDelta rhoC sig5C = Real.binEntropy (1/26)`; `delta5C₂` (`:169`), `ozawaDelta₂ rhoC sig5C = Real.binEntropy (1/26) / Real.log 2`; `delta7C` (`:261`) and `delta7C₂` (`:272`) with $1/50$. This is Lemma 2 for the witnesses. Supporting lemmas: `negTrace_twoProj` (`:57`), `negTrace_proj` (`:70`), `W5C_two` (`:132`), `W7C_two` (`:237`).
- Values: `lhs5C` (`:148`) and `q5C` (`:153`): the complex traces equal $5/13$ and $1/13$; `lhs7C` (`:252`) and `q7C` (`:256`): $7/25$ and $1/25$. Positivity: `psd_of_proj` (`:79`).

Final theorems (`Witness.lean`):
- `ozawa_literal_fails_m5` (`:182`), `ozawa_literal_fails_m5_bits` (`:193`), `ozawa_literal_fails_m7` (`:284`), `ozawa_literal_fails_m7_bits` (`:295`). Each states that $\rho$ and $\sigma$ are positive semidefinite with trace 1, that $A$ is positive semidefinite, and that `Real.sqrt (8 * ozawaDelta ρ σ * ((ρ + σ) * A ^ 2).trace.re) < (CFC.abs (ρ - σ) * A).trace.re` for the witness (`ozawaDelta₂` in the `_bits` versions). This is (A1).
- `ozawa_question_literal_false` (`:311`), `ozawa_question_literal_false_bits` (`:321`), `ozawa_question_literal_false_rpow` (`:331`): the negation of "for all $2\times2$ complex $\rho,\sigma,A$ with $\rho,\sigma$ positive semidefinite of trace 1 and $A$ positive semidefinite, `(CFC.abs (ρ - σ) * A).trace.re ≤ Real.sqrt (8 * ozawaDelta ρ σ * ((ρ + σ) * A ^ 2).trace.re)`". This is the headline of Theorem A: the literal inequality **(L)** is false. All three are derived from the $m=5$ witness.

No hand step remains between the matrices and these theorems, and `lean_notes.md` lists nothing as stated but not proved. No `native_decide` and no `decide` on large terms are used (`lean_notes.md`).

### 12.3 The two stated deviations from the source

1. **Real parts of traces.** The trace of a complex matrix is a complex number in Lean, and the theorems take `.re`. The source's quantities are real for hermitian arguments, and for the witnesses the complex traces are proved equal to the real numbers $5/13$, $1/13$, $7/25$, $1/25$ (`lhs5C`, `q5C`, `lhs7C`, `q7C`). So taking real parts loses nothing for the counterexample.
2. **Dimension 2.** The theorems quantify over `Matrix (Fin 2) (Fin 2) ℂ`. This restricts the counterexample, not the question: a counterexample in $M_2(\mathbb{C})$ is a counterexample to the question as printed, read for density matrices on matrix algebras (§1.1). The passage to $M_d$, $d\ge2$, and to normal states on $B(\mathcal H)$ with $\dim\mathcal H=\infty$ (Corollary A5 (b), §6.5) is not `formalized`; for a general von Neumann algebra nothing is claimed (§6.5 (b)).

There is no weakening otherwise: the constant 8, the condition $A\ge0$ and the definition of $\delta$ are those of the source.

**A junk-value convention, not a deviation.** Mathlib's `Real.sqrt` returns 0 for a negative argument, and `Real.rpow y (1/2)` (used in the `_rpow` variant) also returns 0 for $y\lt 0$. The source's right side is defined only when $\delta\ge0$. For the witnesses this convention plays no role: `delta5C`, `delta5C₂`, `delta7C` and `delta7C₂` prove $\delta=h(1/26)$, $h(1/26)/\ln2$, $h(1/50)$ and $h(1/50)/\ln2$, and these numbers are positive (Lemma 3 (e) by hand, and Mathlib's positivity of `Real.binEntropy` on $(0,1)$; `Real.log 2 > 0`), while $\mathrm{Tr}((\rho+\sigma)A^2)=1/13$, resp. $1/25$. So the radicand in the four `ozawa_literal_fails_*` theorems and in the three `ozawa_question_literal_false*` theorems (all derived from the $m=5$ witness) is positive, and the Lean counterexample is a counterexample to the printed inequality. No Lean statement of the files says $\delta>0$ at the witness: that step is the one-line fact just given, read in the file, not a named theorem. $\delta\ge0$ for general pairs of states is not `formalized`.

### 12.4 Correspondence with this file, and what is not `formalized`

- Lemma 1 corresponds to `cfc_norm_of_mul_self` together with Mathlib's `CFC.abs_eq_cfc_norm`; this is how `abs5C` and `abs7C` are proved (`Witness.lean:143`–`:145`, `:248`; read in the file).
- Lemma 2 corresponds to `cfc_twoProj`, `negTrace_twoProj` and `negTrace_proj`. The Lean lemmas are stated in $M_2(\mathbb{C})$ for a self-adjoint idempotent of trace 1 and need $a\ne b$, that is $x\ne1/2$; this holds for both witnesses.
- §5.3 and §5.4 correspond to `Scalar.lean`. All four Lean proofs start, as the hand proofs do, from $h(1/n)\le\frac1n\ln n+\frac1n$ (`h26_le`, `h50_le`, from $\ln x\le x-1$, as Lemma 3 (e) does). The remaining auxiliary facts, per theorem (read in the file):
  - `ozawa_m5_nat`: $\ln26\lt 21/4$ (`log_26_lt`) from $x+1\le e^x$ at $x=21/16$ and $(37/16)^4>26$; no bound on $\ln2$. The hand proof (§5.3) uses $\ln26\lt 5\ln2\lt 5$ instead.
  - `ozawa_m5_base2`: $\ln26\le5\ln2-3/16$ (`log_26_le_log2`, from $\ln x\le x-1$ at $13/16$: the same step as the hand proof of §5.4) and Mathlib's `Real.log_two_gt_d9` ($\ln2>0.6931471803$), where the hand proof uses $\ln2>2/3$.
  - `ozawa_m7_nat`: $\ln50\le6\ln2-7/32$ (`log_50_le_log2`, from $\ln x\le x-1$ at $25/32$) and `Real.log_two_lt_d9` ($\ln2\lt 0.6931471808$), where the hand proof uses $\ln50\lt 6\ln2$ and $\ln2\lt 1$.
  - `ozawa_m7_base2`: `log_50_le_log2` and `Real.log_two_gt_d9`, where the hand proof uses $\ln50\lt 6\ln2$ and $1/\ln2\lt 3/2$.

  So for $m=5$ in base 2 the Lean proof and the hand proof share their auxiliary step; in the other three cases the auxiliary bounds differ. In all four cases the Lean proof is a machine check of the same inequality, independent of the hand proof's correctness.
- (A1) corresponds to the four `ozawa_literal_fails_*` theorems, and the negative answer itself to `ozawa_question_literal_false` and its two variants.
- **Not `formalized`:** Lemma 0 (the Lean statement takes the matrix absolute value `CFC.abs` as the definition of $\lvert\varphi-\psi\rvert$; that this is the absolute value of the functional is §1.3); Lemma 2 (a) for $d>2$ and Lemma 2 (b) at $x=1/2$; Lemma 3 as stated; Lemma 4 and (A2) for general $m$; (A3); §5.6 and the family at $m\ne5,7$ (so the signs at $m=3,4$ used in §5.6 are `certified` only); (A4); Proposition B and Corollary B′; Corollary A5; (7.1), (7.2), (7.3) and Remark C; all of §8.
- **By ledger id.** OZ-1: the headline and (A1) are `formalized`; (A2), (A3) and §5.6 are not. OZ-2, OZ-3, OZ-4, OZ-5, OZ-6, OZ-W10: nothing is `formalized` (this includes Corollary B′ (iii), Corollary A5 (c), Proposition 8.2 and its base-10 instances, §8.4, and Proposition 8.3, §8.5).
- **Status.** (A1) and the headline of Theorem A are `formalized`, in $M_2(\mathbb{C})$ and with the two deviations of §12.3. A `formalized` step counts as verified, but it does not replace the review of the proof as a whole.

## 13. Sources, provenance and credit

No priority or novelty is claimed for anything in this file. Credit lines for any release are drafted at the final gate and approved by the human.

- **The question** is Narutaka Ozawa's: OWR 22/2018, "Open Problems", item (5)(i), p. 1373 ([DOI](https://doi.org/10.4171/OWR/2018/22)). The statement is taken from [GATE.md](GATE.md) (verbatim extraction of 2026-11-27).
- **Priority status.** [GATE.md](GATE.md) (2026-11-27) and the re-check [GATE-RECHECK-2026-11-28b.md](GATE-RECHECK-2026-11-28b.md) (verdict PARTIAL-OVERLAP) found no third party that has answered, disproved, claimed or worked on item (5)(i), in any source reached. The sources not reached are listed in the re-check. The overlap is with published inequalities only. Per claim:
  - OZ-1 (negative answer; (A1)–(A3)): no third-party statement found.
  - OZ-2 ((A4)): not found in any source.
  - OZ-3 (Proposition B, Corollary B′): no source states it. It is an elementary Cauchy–Schwarz estimate and is presented as such.
  - OZ-4 (Corollary A5): not found in any source. It is a routine extension of OZ-1; its cases on $B(\mathcal H)$ use the standard fact cited from Takesaki (§1.3).
  - OZ-5 (Remark C): known in substance. Topsøe's inequality with Cauchy–Schwarz gives the better constant 4, and Ozawa's display (17) gives 8. It is presented as known (§7.2). The base-$b$ statement, Proposition 8.2 (i), follows from the sharpness of the constant 4; no novelty is claimed for it, nor for its form on $B(\mathcal H)$, Proposition 8.3 (i), which is proved from (7.2), termwise, with the cited standard facts (F1)–(F3) of §8.5 (it does not use the Holevo bound).
  - OZ-6 (Statement P, the corrected form): a corollary of published results, credited in §8.1; not claimed as new. The same holds for its base-$b$ form, Proposition 8.2 (ii), and for its form on $B(\mathcal H)$, Proposition 8.3 (ii), which reduces to the matrix case with the cited standard facts (F1)–(F3) of §8.5 (and so rests on the Holevo bound through Statement P).
  - OZ-W10 (the base-10 instances of Proposition 8.2): computations at instances of OZ-5 and OZ-6; no novelty is claimed.

  The gate must be run again before any further release, and nothing here may be described as new without the human's approval.
- **Commuting case.** F. Topsøe, [IEEE Trans. Inform. Theory 46 (2000) 1602–1609](https://doi.org/10.1109/18.850703) (the constant 4; record checked through Crossref, paper not read). N. Ozawa, "An entropic proof of cutoff on Ramanujan graphs", [arXiv:2009.00837](https://arxiv.org/abs/2009.00837), §2, display (17) (the Taylor estimate with $f''(t)=1/t\ge1/(a+b)$; v2 read on 2026-11-27 in a text extraction of the PDF).
- **Corrected form.** Y. Liu, computational complexity 34 (2025), article 11, [DOI 10.1007/s00037-025-00273-8](https://doi.org/10.1007/s00037-025-00273-8), [arXiv:2303.01952](https://arxiv.org/abs/2303.01952) v5 (measured triangular discrimination and its closed form; $\mathrm{QJS}^{\mathrm{meas}}\le\mathrm{QJS}$). The two works to which Liu attributes the closed form, identified from his reference list (§8.1) and not read: K. Temme and F. Verstraete, J. Math. Phys. 56 (2015) 012202 ([arXiv:1112.6343](https://arxiv.org/abs/1112.6343)), and C. Bădescu, R. O'Donnell and J. Wright, STOC 2019, 503–514 ([arXiv:1708.06002](https://arxiv.org/abs/1708.06002)). Topsøe (as above). The Holevo bound: A. S. Holevo, Probl. Inf. Transm. 9 (1973) 177–183 (Russian original: Problemy Peredachi Informatsii 9(3) (1973) 3–11), and Nielsen–Chuang ([DOI](https://doi.org/10.1017/CBO9780511976667)), Theorem 12.1 (cited from memory, not re-read).
- **Provenance of the witness.** The observation that the literal statement fails on the qubit pure-state family $\rho=\lvert0\rangle\langle0\rvert$, $\sigma=\lvert\theta\rangle\langle\theta\rvert$, with $A$ the eigenprojection of $\rho+\sigma$ for the eigenvalue $1-\cos\theta$, comes from the human-supplied intake vetting report (`intake/2026-11-27-conjecture-vetting-reports.md`, chunk E1 §3). The rational parametrisation ($m$, $N=m^2$), the closed forms, the choice $A=S^{-1}$, the bound 2 and the full-rank variant were worked out in this pipeline before this file was written; this file writes the arguments out in full. The certificate is described in `cert/CERT.md`, and the Lean formalisation in `lean_notes.md`.
- **Background cited, not used in Theorem A.** Takesaki, *Theory of Operator Algebras I* ([DOI](https://doi.org/10.1007/978-1-4612-6188-9)), Ch. III §4 (absolute value and Jordan decomposition of functionals; not re-read; the finite-dimensional fact needed is Lemma 0; the case of normal functionals on $B(\mathcal H)$ is used, as a cited fact, in Corollary A5 (b), (c) and as (F3) in §8.5). Nielsen–Chuang ([DOI](https://doi.org/10.1017/CBO9780511976667); the bound on the entropy of a mixture in the remark of §6.2, used in the parenthesis of Corollary B′ (iii) and in Step 5 of §8.5, where it proves the second statement of Proposition 8.3 (a), and the Holevo bound in §8 and, through Statement P, in §8.5; not re-read). Both book DOIs were resolved through Crossref on 2026-11-27. Lieb, [Adv. Math. 11 (1973) 267–288](https://doi.org/10.1016/0001-8708(73)90011-X) (mentioned once in §8.3 as a second route; not read, not used). Reed–Simon, *Methods of Modern Mathematical Physics I: Functional Analysis* (Academic Press, revised edition 1980), Chapter VI, for the standard facts (F1) and (F2) of §8.5 (not re-read); Takesaki (as above) for (F3).
- **What was read for the revision of 2026-11-28.** Liu's arXiv:2303.01952 v5 (HTML, through a text-extraction tool: two segments covering all but about 7,000 characters of the text; the reference list was not legible there and was read later the same day from the PDF of v5, entries [TV15], [BOW19], [Top00], [Hol73]); its arXiv abstract page (journal reference and DOI); the Crossref record of Topsøe's paper. The publisher PDF of OWR 22/2018 was not re-read for this file; the referees' comparisons with it are recorded as stated in §1.1. Topsøe's paper, Holevo's paper and the two works [TV15], [BOW19] were not read. Fetched content was treated as data.

## 14. Files

| File | Contents |
| --- | --- |
| `PROOF.md` | this file |
| `cert/CERT.md`, `cert/OZ-1.py`, `cert/OZ-1.out`, `cert/OZ-1_x.py`, `cert/OZ-1_x.out`, `cert/run_cert.sh` | certificate OZ-1 and its description (the certificate scripts and archived outputs are unchanged; the Lean run list in `cert/CERT.md` §5 was brought up to date on 2026-11-28 and agrees with §12 of this file; the wording of `cert/CERT.md` §§1–6 was corrected after review round 3, and §§3, 4 and 6 again after review round 4 (reading of the printed intervals, the float guard, the scope of the digit statements, the hashes of the archived outputs), and §§1, 3, 4, 5 and 6 again after review round 5 (which facts are checked by one script only, the labels of the four RHS values, the Lean lemmas and tactics of `Scalar.lean`, the wall times, the compared bodies), with no change to any number). `cert/CERT.md` §7 (certificate W10) was added on 2026-11-28 before review round 6 (commit 3d9fe60), and after review round 6 the text of §6 and §7 was corrected (which W10 facts each script establishes, the cross-reference to §11 and two errata of the `W10.py` docstring, the line ends given by `.gitattributes` since 80876e2, the digits of $\ln10$), with no change to any script or output; after review round 7 the name of the bold paragraph of §11 cited in §7 was updated to its code-font form, text only; after review round 8 the change note at the head of `cert/CERT.md` §7 was completed to record that round-7 edit, text only. `cert/run_cert.sh` was changed on 2026-11-28 (review round 2) so that a reproduction no longer writes over the archived outputs: it writes to a new output directory (by default `cert/rerun/<UTC timestamp>/`) and compares output bodies with the archive; after review round 3 its usage text was changed to tell reviewers to pass both directories inside their own work folder (`cert/CERT.md` §6) |
| `cert/W10.py`, `cert/W10_x.py`, `cert/run_w10.sh`, `cert/W10-20261128/W10.out`, `cert/W10-20261128/W10_x.out`, `cert/W10-20261128/versions.txt` | certificate W10 for the base-10 instances of §8.4 (§11; `cert/CERT.md` §7): the Arb implementation (python-flint 0.7.1, 256 bits), the pure-`Fraction` implementation, the harness, and the archived outputs with their tool versions (Python 3.12.10, python-flint 0.7.1, git 2.56.1.windows.1, GNU bash 5.3.15; archive run 2026-11-28T22:40:41Z at base commit 879a5bd) |
| `cert/W10-20261128/rerun-20261128T224105Z/` (`W10.out`, `W10_x.out`, `compare.txt`, `versions.txt`) | one reproduction of W10 with `run_w10.sh` from a fresh clone (2026-11-28): both bodies identical to the archive, "REPRODUCED" (`compare.txt`), tool versions in `versions.txt`. A reproduction, not a new certificate |
| `cert/rerun/20261128T182724Z/`, `cert/rerun/20261128T185852Z/` | two reproductions with `run_cert.sh` (2026-11-28; fresh clones at d0480f2 and at b1838bf; round-2 and round-3 versions of the script): both scripts PASS each time, both bodies identical to the archived outputs (`compare.txt`), tool versions in `versions.txt`. Reproductions, not new certificates |
| `cert/OZ-1_lean.out` | archived `lean_check` output of run 3 (§12.1) |
| `lean/Pipeline/Ozawa/Rational.lean`, `Scalar.lean`, `Spectral.lean`, `Witness.lean`, `Main.lean`, `build.log`, `axioms.log` (from the repository root) | the Lean files (not modified in this revision) and the logs of the most recent run |
| `lean_notes.md` | the record of the formalisation run (in review round 2 its sentence on build warnings was corrected, after review round 3 the line range of the definitions, after review round 5 the list of tactics and the note on higher dimensions, after review round 7 the sentence on general von Neumann algebras, and after review round 9 the notation of the item on higher dimensions (`B(𝓗)`, `dim 𝓗`) and the sentence of its section "Build" on what had been committed; the Lean files are unchanged) |
| `CARD.md` | the intake card (after review round 5 its gate line records the gate history, and its line on item (ii) is marked as unverified intake text) |
| `BRIEF.md` | the stage-2 brief of 2026-11-27: the statement and conventions in its §1 (the same quotation as §1.1), the methods review and the attack plans P1–P4 (stage 3 used these plans; there is no separate `plans/` folder for this target: none exists at commit 3fb6185 or in the working tree, checked 2026-11-29). Working notes written before this file and superseded by it where they differ; cited by `lean_notes.md` and `cert/CERT.md`. No step of this file depends on it |
| `prover/out/lean_check.2026-11-28.out` | output of run 4 of §12.1, with the commit and the sha256 of each Lean file as checked out (CRLF working copy; the hashes of the committed files are in §12) |
| `prover/check_proof.py`, `prover/out/check_proof.log` | sanity checks of §10 (python 3.12.10, mpmath 1.3.0, numpy 2.5.5); `python check_proof.py`, exit 0 iff all 42 checks pass. Not a certificate |
| `prover/check_corrected_form.py`, `prover/out/check_corrected_form.log` | sanity checks for (7.1), (7.2) and §8 (python 3.12.10, numpy 2.5.5); `python check_corrected_form.py`, exit 0 iff all 10 checks pass. Not a certificate |
| `prover/out/OZ-1.rerun.out`, `prover/out/OZ-1_x.rerun.out` | re-run of the two certificate scripts on 2026-11-27, bodies identical to the archived outputs. Convenience only; the archived certificate outputs are those in `cert/` |
| `scripts/rows.py`, `logs/rows.log`, `scripts/prescreen.py`, `logs/prescreen.log` | exploratory scripts and their logs (`numerical`) |
| `GATE.md`, `GATE-RECHECK-2026-11-28.md`, `GATE-RECHECK-2026-11-28b.md` | priority gate (2026-11-27) and its two re-checks of 2026-11-28; each re-check carries a dated correction note at the top (added after review round 3) |
| `RELEASE.md` | release record |
| `reviews/` | the review rounds: R1, R2, R3 (one file per referee, with committed work folders); R4 (`R4-checker.md`, `R4-adversary.md`, `R4-arbiter.md`), R5 (`R5-checker.md`, `R5-adversary.md`, `R5-arbiter.md`), R6 (`R6-checker.md`, `R6-adversary.md`, `R6-arbiter.md`), R7 (`R7-checker.md`, `R7-adversary.md`, `R7-arbiter.md`), R8 (`R8-checker.md`, `R8-adversary.md`, `R8-arbiter.md`), R9 (`R9-checker.md`, `R9-adversary.md`, `R9-arbiter.md`) and R10 (`R10-checker.md`, `R10-adversary.md`, `R10-arbiter.md`), one file per referee; the work folders of R4 to R9 are committed (they were added in commit 2bd228c; four nested scratch clones inside them, `R7-checker-work/scratch_oz1/clone`, `R7-checker-work/scratch_w10/clone`, `R9-checker-work/scratch_oz1/clone` and `R9-checker-work/scratch_w10/clone`, were untracked again in commit 01ab95d and are ignored); and the consolidation responses `R1-response.md`, `R2-response.md`, `R3-response.md`, `R4-response.md`, `R5-response.md`, `R6-response.md`, `R7-response.md`, `R8-response.md`, `R9-response.md`, `R10-response.md` |
