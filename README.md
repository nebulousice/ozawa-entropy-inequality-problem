# Ozawa's questions (5)(i) and (5)(ii) from Oberwolfach Report 22/2018

Sukhraj Sachdeva, 2026-11-29. Paper: [paper.pdf](paper.pdf) (source [paper.tex](paper.tex)); reproduction: [REPRODUCE.md](REPRODUCE.md).

Disclosure: Human researcher assisted by AI systems during search, proof drafting, and verification. Internally audited and computationally verified, externally unrefereed.

**Expert verification required.** Verified so far with:
- **Lean 4 (v4.37.0-rc1) + Mathlib (rev `8ec7bd8e5f837ab7e335374928e18341c4e9f385`).** Question (5)(i): the negative answer under the literal reading and its two rational witnesses, in 2×2 complex matrices, natural logarithm and base 2. Question (5)(ii): in dimension 2 under the formula convention, the 15 negative verdicts, the witness for reading R6-ln and the R6-ln inequality for the replacement channel; the thresholds of the depolarizing channel under reading R2 for every dimension; the closed forms of the depolarizing family. Nothing else is formalized (see "What is not formalized" below).
- **Independent certificates** (each a pair of implementations: Arb ball arithmetic in python-flint 0.7.1 against exact rational arithmetic): for (5)(i) the witness certificate and the base-10 certificate; for (5)(ii) the reading-table, supplementary-witness and two variant certificates. All were rerun from this folder on 2026-11-29 and agreed with the archive.
- **AI referees** (Anthropic Claude models, blind, full package each round): line-by-line referee (Opus), adversarial referee (Fable), third referee (Sonnet).
  - (5)(i): 10 rounds, 2026-11-28 to 2026-11-29. Major issues only in round 6 (line-by-line referee 1, adversarial referee 1), resolved. Round 10: third referee ACCEPT with 0 issues, line-by-line referee 1 minor, adversarial referee 4 minor, 0 major, no mathematical error.
  - (5)(ii), version 1: 6 rounds, 2026-11-28 to 2026-11-29. Major issues in rounds 1, 2, 3 and 5, resolved. Round 6: line-by-line referee 1 minor, third referee 1 minor, adversarial referee 3 minor, 0 major, no mathematical error.
  - In both, the last round's minor items were fixed and the fixes checked item by item (review rule: a round with no major issue passes once its fixes are verified).

DOI: [10.5281/zenodo.24636172](https://doi.org/10.5281/zenodo.24636172)

## Summary

At the 2018 Oberwolfach workshop *Interactions between Operator Space Theory and Quantum Probability with Applications to Quantum Information*, Narutaka Ozawa posed two questions, items (5)(i) and (5)(ii) of the report's section "Open Problems" ([Oberwolfach Rep. 15 (2018), p. 1373](https://doi.org/10.4171/OWR/2018/22)). This paper decides both, taking each exactly as printed. Question (5)(i), read literally, has a negative answer, with explicit rational 2×2 witnesses; no constant in place of 8 repairs it, it holds whenever the divergence is at least 1/4, and the commuting case and the other reading follow from published results of Topsøe, Ozawa, Liu and Holevo (credited below). Question (5)(ii) leaves three trace normalizations and the logarithm base free; under 15 of the 16 resulting readings (with the entropy evaluated by its formula) it has a negative answer already for a 2×2 replacement channel, and under the sixteenth the answer depends on whether trace-preserving maps between different matrix sizes are admitted. Other conventions, other bases, the spectral norm and some infinite-dimensional cases are decided as well, and the cases left open are listed.

## The questions (verbatim)

(i) Let $H(\varphi)$ denote the von Neumann entropy of $\varphi$ and

```math
\delta(\varphi,\psi)=H\bigl((\varphi+\psi)/2\bigr)-\bigl(H(\varphi)+H(\psi)\bigr)/2 .
```

Is it true that

```math
|\varphi-\psi|(A)\le\bigl(8\delta(\varphi,\psi)(\varphi+\psi)(A^2)\bigr)^{1/2}
```

for every $A\ge 0$?

(ii) Let $T$ be a CPTP map. Is it true that

```math
1-\lVert T(\varphi^{1/2})\rVert_2^2\le 4\bigl(H(T(\varphi))-H(\varphi)\bigr)
```

for every density matrix $\varphi$?

## Main results

**Question (5)(i), literal reading** ($|\varphi-\psi|$ is the absolute value of the functional, so $|\varphi-\psi|(A)=\mathrm{Tr}(|\rho-\sigma|A)$). The answer is negative. With

```math
\rho=\begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad
\sigma=\frac{1}{169}\begin{pmatrix}144&60\\60&25\end{pmatrix},\qquad
A=\frac{1}{26}\begin{pmatrix}1&-5\\-5&25\end{pmatrix},
```

one has $\mathrm{Tr}(|\rho-\sigma|A)=5/13$, $\mathrm{Tr}((\rho+\sigma)A^2)=1/13$ and $\delta(\rho,\sigma)=h(1/26)$, where $h(x)=-x\ln x-(1-x)\ln(1-x)$ is the binary entropy with the natural logarithm, and the inequality fails because

```math
h(1/26) < \frac{25}{104}
```

(natural logarithm; the base-2 form $h(1/26)/\ln 2<25/104$ holds too). A second witness uses $m=7$ (exact data in the paper).

**Question (5)(ii).** With the unnormalized trace (Tr) or the normalized trace (τ) for the density, the norm and the entropy, and the bases $e$ and 2, there are 16 readings R1-ln, …, R8-log2. With the entropy evaluated by its formula (convention F), the replacement channel $X\mapsto \mathrm{Tr}(X)E_{00}$ on 2×2 matrices at $\varphi=s_2 I_2/2$ violates the printed inequality under every reading except R6-ln. Under R1 (Tr everywhere) its two sides are

```math
\mathrm{LHS}=-1,\qquad \mathrm{RHS}=-4\ln 2\ \ (\text{natural log}),\qquad \mathrm{RHS}=-4\ \ (\text{base }2).
```

Under R6-ln the answer is negative if and only if trace-preserving maps between matrix algebras of different sizes are admitted (witness: the trace map from 2×2 matrices to $\mathbb{C}$ at $\varphi=I_2$, with $D=3-8\ln 2<0$).

For every CPTP map $T$ between matrix algebras and every density matrix $\rho$ (unnormalized trace, natural logarithm), a chain of known inequalities gives

```math
1-\lVert T(\rho^{1/2})\rVert_2^2\ \le\ H(T\rho)-H(\rho).
```

## Status (from the review record, 2026-11-29; condensed)

| Claim | Status |
| --- | --- |
| (5)(i): the literal inequality fails for two explicit pure-state qubit witnesses ($m=5$, $m=7$), natural log and base 2; so the literal question has a negative answer | **formalized** (2×2 complex matrices; real parts of traces; square root of a positive radicand at the witness); **certified**: the signs for $m=1,\dots,7$ in both bases and the decimal values; **proved**: the hand proof |
| (5)(i): closed form on the qubit family; no constant in place of 8 repairs the inequality, in any base | **proved** (hand proof only) |
| (5)(i): no function of the divergence that is somewhere below 2 repairs it | **proved** |
| (5)(i): $\mathrm{Tr}(\lvert\rho-\sigma\rvert A)^2\le 2\mathrm{Tr}((\rho+\sigma)A^2)$; so the literal inequality holds whenever the divergence is at least 1/4, and fails at every value below 1/4 | **proved** (elementary Cauchy–Schwarz bound, not a contribution; on matrix algebras only) |
| (5)(i): faithful states, every dimension $d\ge2$, normal states on $B(\mathcal H)$, every base, and $A>0$ | **proved** (the $B(\mathcal H)$ cases given a cited standard fact; nothing claimed for general von Neumann algebras) |
| (5)(i): commuting states, literal reading: holds for every base $b\le e^2$ (natural log and base 2 included), fails for some commuting pair when $b>e^2$ | **proved**; **known** (Topsøe with Cauchy–Schwarz gives the constant 4; Ozawa's display (17) gives 8); not claimed as new |
| (5)(i): the other reading, with $\lvert(\varphi-\psi)(A)\rvert$: constant 4 for natural log (every base $b\le e$); constant 8 exactly for $b\le e^2$ | **proved** given the cited Holevo bound; **numerical** float check; a corollary of published results (Liu; Topsøe; Holevo), **not claimed as new** |
| (5)(i): base-10 instances where both readings fail with the constant 8 | **certified** (signs and decimals, both implementations; some exact terms by one implementation only); hand proofs **proved** |
| (5)(i): the literal reading is the intended one | **heuristic** (no claim) |
| (5)(ii): under 15 of the 16 readings (convention F) the replacement channel on 2×2 matrices is a counterexample, for every class of maps | **formalized** at $d=2$ under convention F; **certified** |
| (5)(ii): under R6-ln (convention F) the answer is negative if and only if trace-preserving maps between different sizes are admitted | witness **formalized** and **certified**; positive half (square and τ-preserving maps) **proved** |
| (5)(ii): the 16 readings under the other conventions (A, A⁺, N) and variant entropy definitions (B, B′, B″, B‴) | negative entries **certified** (under A and A⁺: witness values certified, identification proved); positive verdicts **proved** |
| (5)(ii): the chain $1-x^2\le-\ln x^2\le-2\ln y\le$ gain for every channel | **proved**; **known in substance** (Tomamichel; Petz; Cauchy–Schwarz, as in Ozawa's step (19)); **numerical** support; not claimed as new |
| (5)(ii): nonnegative entropy gain (unital maps, pure inputs): the printed inequality holds under R1 in both bases, with 1 in place of 4 in natural-log units | **proved** (the doubly stochastic case with constant 2 is **known in substance** (Ozawa), not claimed) |
| (5)(ii): under R2 the depolarizing channel at $P_{d-1}/(d-1)$ fails exactly for $d\ge5$ (natural log), $d\ge7$ (base 2) | **formalized** for every $d$ for this pair; **certified** for $d=2,\dots,12$; general-base criterion **proved** |
| (5)(ii): the unital variant under each reading; R2 in fixed dimension | **proved**; failures under R2 **formalized**; R2, base 2, $d=6$: **open** |
| (5)(ii): free constant $c$ in place of 4 (square maps, Tr, natural log): holds for all dimensions iff $c=1$ (not a verdict on the printed question) | **proved**; closed forms **formalized**; **numerical** cross-check |
| (5)(ii): fixed dimension: lower endpoint $c^-(d)=1$ for every $d\ge2$; upper endpoint | $c^-(d)=1$ **proved**; $d=3$ optimizer value **numerical**; $c^+(3)$ equal to the depolarizing ratio **heuristic**; $c^+(d)$ **open** |
| (5)(ii): other dimensions; fixed-dimension cells under variant B″ | **proved** ($d=2$ certified and formalized); B″ integer comparisons checked by one implementation only (not certified); B″, base 2, $d=6$: **open** |
| (5)(ii): readings outside the 16: other bases (every cell decided), spectral norm, infinite dimension | **proved**, finite witnesses **certified**; spectral norm in bases $e$ and 2 **certified**; listed cells **open** (spectral norm with τ-densities for $e^2\le b<e^4$ and others; some infinite-dimensional cells) |

## What is not formalized

Everything of question (5)(i) beyond the headline and the two witnesses; for question (5)(ii), the chain inequality, the free-constant theorem as a whole, every positive verdict, every statement in general dimension except the depolarizing pair, and every statement outside the 16 readings. These are hand proofs (status **proved**) or certified computations, as the table says.

## Known results (credited)

- Commuting case of (5)(i): F. Topsøe, [IEEE Trans. Inform. Theory 46 (2000) 1602–1609](https://doi.org/10.1109/18.850703); N. Ozawa, [arXiv:2009.00837](https://arxiv.org/abs/2009.00837), display (17).
- Other reading of (5)(i): Y. Liu, [arXiv:2303.01952](https://arxiv.org/abs/2303.01952) ([Comput. Complexity 34 (2025)](https://doi.org/10.1007/s00037-025-00273-8)); K. Temme and F. Verstraete, [arXiv:1112.6343](https://arxiv.org/abs/1112.6343); C. Bădescu, R. O'Donnell and J. Wright, [arXiv:1708.06002](https://arxiv.org/abs/1708.06002); the Holevo bound (A. S. Holevo, Probl. Inf. Transm. 9 (1973) 177–183).
- Chain inequality of (5)(ii): M. Tomamichel, [arXiv:1504.00233](https://arxiv.org/abs/1504.00233) v5; D. Petz, [Rep. Math. Phys. 23 (1986) 57–65](https://doi.org/10.1016/0034-4877(86)90067-4); dephasing case: H. Zhu, M. Hayashi and L. Chen, [arXiv:1706.00390](https://arxiv.org/abs/1706.00390) v2; doubly stochastic case: Ozawa, arXiv:2009.00837 ([Electron. Commun. Probab. 25 (2020)](https://doi.org/10.1214/20-ECP358)), proof of Lemma 2, stated there for the transition matrix of a regular graph; the extension to every doubly stochastic matrix by Birkhoff's theorem is not stated there.


## Credit lines

Theorem numbers refer to `paper.pdf`.

1. **The questions.** Narutaka Ozawa, items (5)(i) and (5)(ii) of the section "Open Problems" (reporter Xumin Wang), in Oberwolfach Report 22/2018, *Interactions between Operator Space Theory and Quantum Probability with Applications to Quantum Information* (workshop of 6–12 May 2018; editors U. Franz, M. Junge, G. Pisier, Q. Xu), Oberwolfach Rep. 15 (2018), no. 2, 1293–1379, p. 1373. [DOI 10.4171/OWR/2018/22](https://doi.org/10.4171/OWR/2018/22).
2. **Work done for this paper, 2026-11-27 to 2026-11-29.** The results listed below and their proofs are by the author (GitHub account nebulousice), with AI assistance as disclosed in item 6. Anthropic Claude models, run as separate agents, carried out the search for prior work, planning, exploration, proof writing, certification, formalization, review and revision under the author's direction. The work comprises:
   - for item (5)(i): the rational witnesses (m = 5 and m = 7), the closed form on the family, the statements that no constant and no function of δ below 2 rescues the inequality, the bound with constant 2 and its consequence at δ ≥ 1/4, the full-rank and higher-dimensional variants, and the statements for every logarithm base and for normal states on B(𝓗) (Theorem 6.1, Proposition 5.2, Theorems 7.1 and 7.2, Proposition 7.4, Corollaries 7.5 and 7.6, Propositions 10.1 and 11.1; proof package [proof/PROOF-part-I.md](proof/PROOF-part-I.md));
   - for item (5)(ii): the enumeration of the readings of the printed question and the verdict under each (Theorem 15.3; Propositions 16.4, 16.2, 16.3, 15.6, 17.1, 20.2, 20.4, 20.3 and 20.6), the chain of Theorem 14.3 and its corollary for maps with nonnegative entropy gain (Corollary 14.5), and the statements on a free constant in place of 4 (Theorem 18.1, Proposition 18.3) (proof package [proof/PROOF-part-II.md](proof/PROOF-part-II.md); first committed on 2026-11-28 in the development repository, commit `2ca1294`);
   - pairs of independent rigorous computations for the witnesses (paper, Section 22): for item (5)(i), one with Arb ball arithmetic (python-flint 0.7.1) and one with exact Python fractions, archived on 2026-11-27 (witness certificate) and 2026-11-28 (base-10 certificate) ([part-i/cert/](part-i/cert/)); for item (5)(ii), Arb ball arithmetic in python-flint 0.7.1 against exact fractions or sympy 1.14.0, archived on 2026-11-28 at 20:15, 21:25 and 22:52 UTC, and one single-implementation exact check, 2026-11-29 (not a certificate) ([part-ii/cert/](part-ii/cert/));
   - a Lean 4 formalization (Lean 4.37.0-rc1, Mathlib rev `8ec7bd8`; paper, Section 23): for item (5)(i), of the negative answer and of the two witnesses in 2×2 complex matrices, 2026-11-27 ([lean/Pipeline/Ozawa/](lean/Pipeline/Ozawa/)); for item (5)(ii), of the negative answer in 2×2 matrices under the unnormalized-trace reading in both bases, of the table of the 16 readings for the replacement channel and for the trace map M₂ → M₁, and of the depolarizing-channel thresholds d ≥ 5 and d ≥ 7 under reading R2, 2026-11-28 ([lean/Pipeline/Ozawa2/](lean/Pipeline/Ozawa2/));
   - internal review by AI referees on three different models, 2026-11-28 to 2026-11-29: ten rounds for item (5)(i) and six rounds for item (5)(ii) (paper, Section 24). Round 10 of item (5)(i) (commit `2bd228c`) and round 6 of item (5)(ii) (commit `7b5a4e6`) had no major issue; the five minor items of each were fixed, at `c80d61e` and `e92a1fd` respectively, and the fixes were checked item by item by the AI agent that coordinated the work. The argument for Proposition 18.3 was sketched by the round-1 adversarial referee and then written out.
3. **Known results, credited to their authors.**
   - Commuting states in item (5)(i): F. Topsøe, [IEEE Trans. Inform. Theory 46 (2000) 1602–1609](https://doi.org/10.1109/18.850703) (with the Cauchy–Schwarz inequality this gives the constant 4); N. Ozawa, "An entropic proof of cutoff on Ramanujan graphs", [arXiv:2009.00837](https://arxiv.org/abs/2009.00837) (v1 2020-09-02, v2 2020-11-06; [Electron. Commun. Probab. 25 (2020)](https://doi.org/10.1214/20-ECP358)), §2, display (17) (constant 8).
   - The other reading of item (5)(i) (Proposition 9.1): Y. Liu, computational complexity 34 (2025), article 11, [DOI 10.1007/s00037-025-00273-8](https://doi.org/10.1007/s00037-025-00273-8), [arXiv:2303.01952](https://arxiv.org/abs/2303.01952); the two works Liu cites for the closed form, K. Temme and F. Verstraete, J. Math. Phys. 56 (2015) 012202 ([arXiv:1112.6343](https://arxiv.org/abs/1112.6343)), and C. Bădescu, R. O'Donnell and J. Wright, STOC 2019, 503–514 ([arXiv:1708.06002](https://arxiv.org/abs/1708.06002)); Topsøe as above; the Holevo bound (A. S. Holevo, Probl. Inf. Transm. 9 (1973) 177–183).
   - Background for item (5)(i): M. Takesaki, *Theory of Operator Algebras I*, Ch. III §4 ([DOI](https://doi.org/10.1007/978-1-4612-6188-9)).
   - The bound with constant 2 (Proposition 7.4) is an elementary Cauchy–Schwarz estimate and is presented as such. The base-10 instances (Example 10.2) are computations at instances of known inequalities.
   - The commutative, doubly stochastic case of item (5)(ii) with constant 2 follows from steps (18)–(19) in the proof of Lemma 2 of N. Ozawa, [arXiv:2009.00837](https://arxiv.org/abs/2009.00837) (the paper does not state this consequence).
   - Theorem 14.3 is an application of known inequalities to the Stinespring state: the identity for the conditional entropy, the monotonicity in α of the Petz–Rényi divergence, and the closed form at α = 1/2, in M. Tomamichel, *Quantum Information Processing with Finite Resources*, [arXiv:1504.00233](https://arxiv.org/abs/1504.00233) v5 (eqs. (5.9)–(5.12), Definition 4.19, Corollary 4.21, Definition 5.2, Lemma 5.3 eq. (5.28)); D. Petz, Rep. Math. Phys. 23 (1986) 57–65, [DOI 10.1016/0034-4877(86)90067-4](https://doi.org/10.1016/0034-4877(86)90067-4) (bibliographic record only; the article was not read); the Cauchy–Schwarz inequality.
   - The complete-dephasing case follows from H. Zhu, M. Hayashi and L. Chen, [arXiv:1706.00390](https://arxiv.org/abs/1706.00390) v2, Proposition 5, eq. (58) (attributed there to E. Chitambar and G. Gour, [Phys. Rev. A 94 (2016) 052336](https://doi.org/10.1103/PhysRevA.94.052336), which was not read).
   - Nonnegative entropy gain for unital maps: P. M. Alberti and A. Uhlmann, *Stochasticity and Partial Order* (1982); T. Ando, [Linear Algebra Appl. 118 (1989) 163–248](https://doi.org/10.1016/0024-3795(89)90580-6) (cited for attribution, not re-read).
   - Background on entropy gain, read for the search and not the source of any step: F. Buscemi, S. Das and M. M. Wilde, [arXiv:1601.01207](https://arxiv.org/abs/1601.01207); S. Das, S. Khatri, G. Siopsis and M. M. Wilde, [arXiv:1707.06584](https://arxiv.org/abs/1707.06584); A. S. Holevo, [arXiv:1003.5765](https://arxiv.org/abs/1003.5765).
4. **Search record.** Searches on 2026-11-27, 2026-11-28 and 2026-11-29 found no published answer to item (5)(i) or to item (5)(ii), and no other work on them. In the sources read, the composite bound of Theorem 14.3 stated through T(φ^{1/2}), its corollary for unital maps (Corollary 14.5), and the statement on the constant (Theorem 18.1) were not found. This is a statement about those sources only. Some sources were not reached; they are listed in the search records, which are not distributed with this repository.
5. **Public record.** An earlier text of the work on item (5)(i), written before the internal review, was public at https://github.com/nebulousice/ozawa-entropy-inequality-problem from 2026-11-27 (commit `5ecb9e8`, pushed 2026-11-27T19:08:59Z). This combined paper, including item (5)(ii), replaced it there on 2026-11-29.
6. **Disclosure.** "Disclosure: Human researcher assisted by AI systems during search, proof drafting, and verification. Internally audited and computationally verified, externally unrefereed."
7. **Review status.** **Expert verification required.** Verified so far with Lean 4 and Mathlib, with the independent certificates, and with internal review by AI referees, as listed at the top of this README and in Section 24 of the paper. Lean checks the negative answer to item (5)(i) and its two witnesses, and, for item (5)(ii), the negative verdicts at d = 2 under convention F and the depolarizing thresholds under R2. Theorem 14.3, Theorem 18.1, the positive cells and the general-dimension statements are hand proofs that passed the internal review; they are not formalized. On 2026-11-29 the 81-page build of that date was cross-checked by AI models other than the Anthropic Claude models above (Google Gemini and OpenAI ChatGPT). Neither reported a mathematical error; their minor items were checked against the source, and one wording change was made.

## Files

| Path | Content |
| --- | --- |
| `paper.tex`, `paper.pdf` | the combined paper (81 pages) |
| `REPRODUCE.md` | exact commands, versions, runtimes and expected output |
| `proof/PROOF-part-I.md`, `proof/PROOF-part-II.md` | the reviewed proof packages (version 1 for (5)(ii)); in this public copy they, the two `CERT.md` files and the two Lean notes are edited for wording only (no mathematical change), and the reviewed versions are archived privately; their internal links refer to the development repository layout |
| `proof/lean_notes-part-I.md`, `proof/lean_notes-part-II.md` | formalization notes |
| `part-i/cert/` | certificates for (5)(i): scripts, archived outputs, reruns (`CERT.md` describes them; the archived outputs are omitted from the public copy, see below) |
| `part-ii/cert/` | certificates for (5)(ii) and the one-implementation exact check `r3/` (not a certificate) |
| `part-i/lean_logs/20261129T035632Z/` | archived Lean build and axiom logs for (5)(i) (build of the (5)(i) module only) |
| `part-ii/lean_logs/` | archived Lean build and axiom logs for (5)(ii) |
| `lean/` | standalone Lake project: `Pipeline/Ozawa/` (5)(i), `Pipeline/Ozawa2/` (5)(ii) |
| `scripts/lean_check.sh` | Lean check (build of the whole project, sorry scan, axioms) |
| `scripts/lean_check_target.sh` | the same three checks with the build restricted to one part's module |
| `reruns/20261129T031245Z/` | all certificates rerun from this folder on 2026-11-29 |

Archived outputs omitted from the public copy of this folder: the certificate outputs for (5)(i) (`part-i/cert/OZ-1.out`, `part-i/cert/OZ-1_x.out`, `part-i/cert/W10-20261128/`, `part-i/cert/rerun/`), the direct reruns `reruns/20261129T031245Z/p1/`, and the version records of the certificate runs and of the Lean run for (5)(ii) (`versions*.txt`, `reproduce_prev.txt`). The scripts that produce them are included. SHA-256 of the four certified outputs for (5)(i):

```text
e2ea17e4fdd0808f22d2f5d2a845e92ebccd43736f32cd94e3264ea4d88943df *part-i/cert/OZ-1.out
1d4d2d1faa106a824f0c1919eabae3b4dbdb1f53de9b7df263eae8d88d38cf3b *part-i/cert/OZ-1_x.out
4ff95c5da3d5d8801a40b2b5d9d58dbfc2e607d50b2bc8f4a1bc35cadd4d3f9f *part-i/cert/W10-20261128/W10.out
129811834818b0496788b32725328ca8b89825b41f20e36ed126e1c93e6ee56f *part-i/cert/W10-20261128/W10_x.out
```
