# Certificates OZ-1 (§§1–6) and W10 (§7)


*Certificate run of 2026-11-27: both computational certificates PASS and agree, so the signs and digits are `certified`. The Lean status, added later, is in §5. Only the certified constants of §4 are quoted elsewhere (not the single-implementation RHS values at the end of §4). The text was corrected after review rounds 2 to 6 (2026-11-28); no certificate script, no archived output, no number and no decision was changed. The revision notes refer to the development record and are omitted from this public copy, which is edited for wording only (no mathematical change); the reviewed version is archived privately. Paths written `<dev>/...` and relative links such as `../PROOF.md` or `../reviews/` refer to the development repository, which is not distributed; in this copy the certificate folder is `part-i/cert/`.*

## 1. What is certified

Question (OWR 22/2018, item (5)(i), verbatim in [../GATE.md](../GATE.md)), read literally: is

```math
\mathrm{Tr}\bigl(|\rho-\sigma|A\bigr)\le\Bigl(8\,\delta(\rho,\sigma)\,\mathrm{Tr}\bigl((\rho+\sigma)A^2\bigr)\Bigr)^{1/2}\quad\text{for every }A\ge0,
```

with $\delta(\rho,\sigma)=H((\rho+\sigma)/2)-(H(\rho)+H(\sigma))/2$ and $H(\rho)=-\mathrm{Tr}(\rho\log\rho)$?

**Certified (two independent implementations, §3):** for the witnesses below, LHS² − RHS² > 0 strictly, with the natural logarithm and with log base 2. So the answer to the literal question is negative.

### Witness m = 7 (primary)

```math
\rho=\begin{pmatrix}1&0\\0&0\end{pmatrix},\quad
\sigma=\frac{1}{625}\begin{pmatrix}576&168\\168&49\end{pmatrix}=vv^{T},\ v=\Bigl(\frac{24}{25},\frac{7}{25}\Bigr),\quad
A=\frac{1}{50}\begin{pmatrix}1&-7\\-7&49\end{pmatrix}=\frac{1}{50}uu^{T},\ u=(1,-7).
```

Exact facts, and which script checks them (corrected 2026-11-28, review round 3; this line said before that both certificates check all of them):
- `OZ-1.py` (exact `fmpq` checks): $\rho,\sigma$ have trace 1 and are positive semidefinite; $A$ is positive semidefinite. It does not check $(\rho-\sigma)^2=s^2I$ or an exact spectrum: it builds $\lvert\rho-\sigma\rvert$ from the spectral projections and gets the eigenvalues as Arb balls; an eigenvalue is treated as exactly 0 only through the exact flag `det == 0`.
- `OZ-1_x.py` (exact `Fraction` checks): $\rho,\sigma$ have trace 1 and are positive semidefinite; $A$ is positive semidefinite; $\mathrm{Tr}(\rho-\sigma)=0$ and $(\rho-\sigma)^2=(-\det(\rho-\sigma))I=(7/25)^2I$, so $|\rho-\sigma|=\tfrac{7}{25}I$ (checked to be positive semidefinite with square $(\rho-\sigma)^2$); the spectra $\{1,0\}$ of $\rho$ and $\sigma$ and $\{49/50, 1/50\}$ of $(\rho+\sigma)/2$ are computed as exact rationals, verified in the characteristic polynomial, and printed.
- Neither script checks $A^2=A$ or $\mathrm{Tr}A=1$. That $\rho,\sigma$ have rank one is not checked as a separate condition by either script; it follows from the exact spectra $\{1,0\}$ that `OZ-1_x.py` computes and prints, so it rests on one implementation only and is not `certified`. (`OZ-1.py` decides exactly that an eigenvalue is 0, through `det == 0`, but prints no spectrum and no rank.) In the same way the exact values $|\rho-\sigma|=\tfrac{7}{25}I$, LHS $=7/25$ and the exact spectrum of $(\rho+\sigma)/2$ (so $\delta=h(1/50)$ exactly) are computed by `OZ-1_x.py` only; `OZ-1.py` gives Arb balls of LHS (containing $7/25$, as it prints) and of $\delta$. All of these are proved by hand (PROOF.md Lemma 4, §5.2) and in Lean (`sig7_idem`, `A7_idem`, `A7_trace` in `Rational.lean`; `rhoC_idem`, `sig7C_idem`, `A7C_idem`, `A7C_trace`, `abs7C`, `lhs7C`, `delta7C` in `Witness.lean`). The same holds for m = 5 with 5/13 and $h(1/26)$. (Corrected 2026-11-28, review round 5; this line said before that neither script checks rank one.)

```math
\mathrm{LHS}=\frac{7}{25},\qquad \mathrm{Tr}\bigl((\rho+\sigma)A^2\bigr)=\frac{1}{25},\qquad
\delta=h\Bigl(\frac{1}{50}\Bigr)=\ln 50-\frac{49}{50}\ln 49,\qquad \mathrm{RHS}=\Bigl(\frac{8\delta}{25}\Bigr)^{1/2}.
```

Violation is equivalent to $\delta<49/200$ (natural log), resp. $\delta/\ln2<49/200$ (base 2).

### Witness m = 5 (by hand)

```math
\rho=\begin{pmatrix}1&0\\0&0\end{pmatrix},\quad
\sigma=\frac{1}{169}\begin{pmatrix}144&60\\60&25\end{pmatrix}=vv^{T},\ v=\Bigl(\frac{12}{13},\frac{5}{13}\Bigr),\quad
A=\frac{1}{26}\begin{pmatrix}1&-5\\-5&25\end{pmatrix}=\frac{1}{26}uu^{T},\ u=(1,-5).
```

$(\rho-\sigma)^2=(5/13)^2I$, $|\rho-\sigma|=\tfrac{5}{13}I$, $\mathrm{spec}((\rho+\sigma)/2)=\{25/26,1/26\}$, $\mathrm{LHS}=5/13$, $\mathrm{Tr}((\rho+\sigma)A^2)=1/13$, $\delta=h(1/26)=\ln26-\tfrac{25}{26}\ln25$. Violation $\iff\delta<25/104$. By hand: $h(1/26)=\tfrac{1}{26}\ln26+\tfrac{25}{26}\ln\tfrac{26}{25}<\tfrac{1+\ln26}{26}$, and $\tfrac{1+\ln 26}{26}<\tfrac{25}{104}\iff\ln26<\tfrac{21}{4}$, which holds since $e^5>2^5=32>26$. In base 2 the margin is small ($(\mathrm{LHS}/\mathrm{RHS}_2)^2\approx1.0221$) and the by-hand bound $\ln 26<21/4$ is **not** enough; it needs $\ln26\le5\ln2-3/16$ together with a lower bound on $\ln2$, and this route works exactly when $\ln2>13/20$ (since $5+(13/16)/\ln2<25/4\iff\ln2>13/20$). The hand proof (PROOF.md §5.4) uses $\ln2>2/3$; the Lean proof `ozawa_m5_base2` (`Scalar.lean:80`) uses `log_26_le_log2` (`Scalar.lean:48`) and Mathlib's `Real.log_two_gt_d9` ($\ln2>0.6931471803$). The number 13/20 is used in neither; it is only the least bound this route needs. (Corrected 2026-11-28, review round 3; the sentence said before that 13/20 is used in the Lean file.)

### Also certified (same scripts): the whole family for m = 1..7

Family: $N=m^2$, $v=((N-1)/(N+1),2m/(N+1))$, $A=\frac{1}{N+1}\begin{pmatrix}1&-m\\-m&N\end{pmatrix}$. Sign of LHS² − RHS² certified for every m = 1..7:

| m | natural log | base 2 |
| --- | --- | --- |
| 1, 2, 3 | no violation | no violation |
| 4 | violation | no violation |
| 5, 6, 7 | violation | violation |

So in this family the first violating m is 4 (natural log) and 5 (base 2), as the exploration notes stated for the natural log.

## 2. Hand steps that the scripts do not replace

Both scripts compute from the definitions for 2×2 real symmetric matrices. Points a referee should check:
- $|\rho-\sigma|$: OZ-1.py builds it from the spectral projections; OZ-1_x.py from $(\rho-\sigma)^2=s^2I$ (with $s^2=-\det(\rho-\sigma)$ a rational square) and uniqueness of the positive square root. Both are standard. (Corrected 2026-11-28, review round 3 sweep: this line read $(\rho-\sigma)^2=sI$.)
- $0\log0=0$ is used only for eigenvalues that are exactly zero (decided in exact rational arithmetic).
- The question requires $A\ge0$; both scripts check $A$ PSD exactly (diagonal ≥ 0 and det ≥ 0). $A$ is the rank-one projection onto $u/|u|$.
- The states are real symmetric; as complex Hermitian density matrices nothing changes.

## 3. The two implementations

| | OZ-1.py (primary) | OZ-1_x.py (cross-check) |
| --- | --- | --- |
| Library | python-flint 0.7.1 (Arb balls, 256 bits; fmpq exact) | Python standard library only (`fractions`, `math.isqrt`); runtime check (`OZ-1_x.py:348`, at the end of the run; a failing check makes the script print FAIL and exit 1) that flint, mpmath, numpy, sympy, gmpy2, scipy are not loaded |
| Matrices | generated from the family formula | typed in literally for m = 5, 7 (as in §1) and compared with the family formula |
| Eigenvalues | $(\mathrm{tr}\pm\sqrt{\mathrm{disc}})/2$ as Arb balls | exact rationals: discriminant must be a rational square (isqrt), roots verified in the characteristic polynomial |
| $\lvert\rho-\sigma\rvert$ | $\lvert\lambda_+\rvert P_++\lvert\lambda_-\rvert P_-$, projections as arb_mat | $\mathrm{tr}=0$, $(\rho-\sigma)^2=(-\det)I$ exactly, so $\lvert\rho-\sigma\rvert=\sqrt{-\det} I$ (rational) |
| Logarithms | Arb `log` | own enclosures: $x=2^ky$, $3/4\le y<3/2$, $\ln y=2 \mathrm{atanh}((y-1)/(y+1))$, 60 terms, tail bounded by $\lvert z\rvert^{2K+1}/((2K+1)(1-z^2))$; $\ln2=2 \mathrm{atanh}(1/3)$ |
| Decision | Arb ball of LHS² − 8δ·Tr(SA²) strictly > 0 or < 0 | rational interval: LHS² > 8·q·δ_hi or LHS² < 8·q·δ_lo |
| Floats | none in decision path | none, by inspection of the code (no float literal, no `float()` call, every `/` has a `Fraction` or interval operand, and the only `math` function used is `isqrt`). There is no effective runtime guard: the type assertion in `I.__init__` cannot detect a float (see the known erratum below). (Corrected 2026-11-28, review round 4; this cell said before "every interval endpoint asserted to be a `Fraction`".) |

The closed form $(\mathrm{LHS}/\mathrm{RHS})^2=N/(4((N+1)\ln(N+1)-N\ln N))$ is not used by either decision; OZ-1.py evaluates it as a consistency check and prints, for every m and both bases (natural log and base 2), only whether its ball overlaps the definition-level ball (14 `ok` lines, all true); the closed-form value is not printed.

**Agreement.** Every verdict (14 per script) agrees. The decisions of `OZ-1_x.py` compare exact `Fraction` endpoints (LHS² > 8·q·δ_hi or LHS² < 8·q·δ_lo); nothing printed enters them. The constants of §4 other than the four RHS values are quoted to no more digits than both outputs support (25 decimals for δ, 23 for the ratios and margins), and to those digits they agree. The four RHS values of §4 are printed by `OZ-1.out` only (see the end of §4, where they are labelled as not `certified`). (Corrected 2026-11-28, review round 4 sweep: this sentence covered all constants of §4, including the RHS values.)

**How to read the printed intervals of `OZ-1_x.out`** (added 2026-11-28, review round 3). `OZ-1_x.py` prints each exact rational endpoint with its routine `fdec`, which writes the sign and then the first 25 decimals of the absolute value, cut off. So every printed endpoint is truncated **toward zero**, not rounded outward, and a printed interval is not an enclosure. For every printed quantity except three, the exact lower and upper endpoints agree to 25 decimals, so the printed interval reads $[t,t]$, the same string twice; this includes every quantity in the "Certified constants" block (m = 5, 7). The three exceptions are the base-2 lines at m = 1 (`OZ-1_x.out` lines 26–28): $\delta_2$ printed as [0.9999999999999999999999999, 1.0000000000000000000000000], the margin LHS² − RHS² printed as [-7.0000000000000000000000000, -6.9999999999999999999999999], and the ratio (LHS/RHS)² printed as [0.1249999999999999999999999, 0.1250000000000000000000000]. Their exact values $1$, $-7$ and $1/8$ have at most 25 decimals, the exact rational interval contains each of them, and so its two endpoints truncate to different strings. Of the 54 intervals printed by `fdec` in `OZ-1_x.out`, these three are the only ones whose two strings differ. (Corrected 2026-11-28, review round 4; this sentence said before that every printed interval reads $[t,t]$.) What the printed strings do prove (the two rules below hold for the three exceptions as well, with the lower and the upper printed string in place of $t$):
- for a **positive** quantity printed as $[t,t]$, the exact interval $[\mathrm{lo},\mathrm{hi}]$ satisfies $\mathrm{lo}\ge t$ and $\mathrm{hi}<t+10^{-25}$, so the value lies in $[t,t+10^{-25})$: the printed lower endpoint is a valid lower bound, and the truncation does not make the printed upper endpoint an upper bound of the exact interval (for the two positive exceptions at m = 1, $\delta_2$ and the ratio, the printed upper string happens to equal the exact value, $1$ resp. $1/8$);
- for a **negative** quantity (the margins LHS² − RHS² at m = 1, 2, 3, and at m = 4 in base 2) the printed upper endpoint is a valid upper bound, and the truncation does not make the printed lower endpoint a lower bound of the exact interval (for the negative exception, the margin at m = 1 in base 2, the printed lower string happens to equal the exact value $-7$). For example, the m = 1 natural-log margin is printed as [-4.5451774444795624753378569, -4.5451774444795624753378569], and the true value lies below both strings. Negative values enter only through the exact decisions; none is quoted.

*Known erratum, not corrected in the script.* The docstring of `fdec` in `OZ-1_x.py` (line 123) says "truncated toward -inf", and the header printed before the constants (line 335) says "rational enclosures, 25 decimals, truncated". Both are inaccurate in the way just described: the truncation is toward zero, and the printed pair is a truncation of the enclosure, not an enclosure. The script and its archived output are left unchanged (rule 4: certificate code and output are never edited by hand, and a docstring change would change the certified script's sha256). The defect is in display only: no decision and no quoted constant depends on it.

*Known erratum, not corrected in the script (added 2026-11-28, review round 4): the float guard is vacuous.* In `I.__init__` (`OZ-1_x.py` lines 75–76) the endpoints are first converted, `lo, hi = F(lo), F(hi)`, and only then asserted to be of type `Fraction`; since `Fraction` accepts a float (for example `Fraction(0.1)` is a `Fraction`), this assertion cannot fail on a float. The same holds for the assertion at line 301 (`assert type(delta.lo) is F and type(delta.hi) is F`), whose operands are produced by `I`. The output line "ok    no float used: every interval endpoint is a Fraction (enforced in I.__init__)" (`OZ-1_x.out` line 148) is printed by `check(..., True)` at line 349, a check whose condition is the constant `True`, so it cannot fail either. The module docstring (lines 4–5) makes the same claim ("asserted at runtime: … every interval endpoint must be a Fraction"). The property itself holds, by inspection of the code (§3 table, row "Floats"); it is not enforced at run time. The script and its archived output are left unchanged, for the reason given in the previous paragraph. No decision and no quoted constant depends on this.

## 4. Certified constants (copy exactly)

From `OZ-1.out` (Arb) and `OZ-1_x.out` (rational enclosures). The rational values are exact: Tr((ρ+σ)A²) in both scripts; LHS in `OZ-1_x.py`, while `OZ-1.py` prints an Arb ball of LHS and states that it contains 5/13, resp. 7/25 (so the exact equality rests on `OZ-1_x.py`, with the hand proof and Lean, and the value is confirmed by both to the width of the Arb ball).

| m | LHS | Tr((ρ+σ)A²) | δ (natural log) | (LHS/RHS)² natural | δ (base 2) | (LHS/RHS)² base 2 |
| --- | --- | --- | --- | --- | --- | --- |
| 5 | 5/13 | 1/13 | 0.1630236294943659404692593… | 1.47453848334865481700577… | 0.2351933818192414914154291… | 1.02207219236025795050724… |
| 7 | 7/25 | 1/25 | 0.0980391132797319806122594… | 2.49900261032501436705753… | 0.1414405425418206451543789… | 1.73217661355872738185832… |

(Revised 2026-11-28, text only: the four δ entries were quoted to 26 decimals before; the 26th decimal is printed only in `OZ-1.out`, so it was dropped. No output was rerun or edited.)

Strict margins: m = 7: LHS² − RHS² = 0.04702748375048576620407… (natural), 0.03313902638661739355059… (base 2). m = 5: 0.04760676054784581178223… (natural), 0.00319460527099931889228… (base 2).

Digits are truncated, not rounded. For each quoted string $t$ with $k$ decimals in the table and in the margins above, the value lies in $[t,t+10^{-k})$, and each output proves this on its own: the Arb ball in the "Certified constants" block of `OZ-1.out` is contained in $[t,t+10^{-k})$; and `OZ-1_x.out` prints the two exact endpoints of its rational interval truncated to 25 decimals, the two strings coincide and begin with $t$, and every quantity in the table and every margin above is positive, so by §3 ("How to read the printed intervals") the exact interval lies in $[t,t+10^{-k})$. (Corrected 2026-11-28, review round 3: this sentence said before that each quoted value lies in the Arb ball and in the rational interval; the truncated string itself lies in neither, the value it names lies in both.)

**Not certified: single-implementation values** (moved out of the certified constants on 2026-11-28, review round 5). The four values of RHS are printed by `OZ-1.out` only (`OZ-1_x.out` does not print RHS), so they have no independent second implementation and are not `certified`. They must not be copied as certified constants, and they are not used in PROOF.md. Truncated from the Arb balls of the "Certified constants" block of `OZ-1.out` (each ball lies in $[t,t+10^{-k})$ for the quoted string $t$): RHS (m = 7) = 0.17712288460138129140406… (natural), 0.21274626580361547311677… (base 2); RHS (m = 5) = 0.31673685218962826729773… (natural), 0.38043973085344400946996… (base 2).

## 5. Lean

*This section was resynced on 2026-11-27 after the formalization run, commit dc45a4d, and its run list updated on 2026-11-28; see [../lean_notes.md](../lean_notes.md). The computational certificate (§§1–4) is unchanged. Line numbers refer to the files at dc45a4d.*

**Check: `bash scripts/lean_check.sh Ozawa`** (Lean 4.37.0-rc1, Mathlib rev 8ec7bd8e5f837ab7e335374928e18341c4e9f385 from `lean/lake-manifest.json`). PASS means: `lake build` succeeds, no `sorry` or `admit`, and every `#print axioms` line reports only `propext`, `Classical.choice`, `Quot.sound`. Files, in `lean/Pipeline/Ozawa/`: `Rational.lean` (Part 1), `Scalar.lean` (Part 2), `Spectral.lean` and `Witness.lean` (Parts 3 and 4), and `Main.lean` (entry point: imports the four files and carries the 28 `#print axioms` lines, 34–61). One import line in `lean/Pipeline.lean`.

**Runs.**
- *First version (this Certificate run, 2026-11-27):* a single file `Main.lean` containing Parts 1 and 2. **PASS**, output archived in `OZ-1_lean.out` as committed at 0d46701 (13 axiom lines; retrieve with `git show 0d46701:<dev>/cert/OZ-1_lean.out`). The file in the tree has since been replaced by the output of the independent rerun below (run 3).
- *Second version (formalization run, 2026-11-27):* Parts 1 and 2 moved unchanged to `Rational.lean` and `Scalar.lean`; Parts 3 and 4 added. PASS reported in `../lean_notes.md` ("Build completed successfully (6965 jobs)", no `sorry`, 28 standard axiom lines).
- *Independent confirming rerun (2026-11-27):* independent rerun of `bash scripts/lean_check.sh Ozawa`: **PASS** (build completed, no `sorry`, all 28 `#print axioms` lines for `Main.lean:34`–`:61` report only `[propext, Classical.choice, Quot.sound]`). `OZ-1_lean.out` was regenerated from the script's own output after this rerun (never edited by hand).
- *Rerun (2026-11-28):* **PASS** again (Lean 4.37.0-rc1, 7057 build jobs, no `sorry`, 28/28 standard axiom lines); output archived in `../prover/out/lean_check.2026-11-28.out`.

Machine-checked:
- **Part 1, matrix layer over ℚ, for m = 5 and m = 7 (`Rational.lean`):** `ρ² = ρ`, `σ² = σ`, `Tr ρ = Tr σ = 1`, `σ = v vᵀ`; `A = c·u uᵀ` (so `A ≥ 0`), `A² = A`, `Tr A = 1`; `Tr(ρ−σ) = 0`, `(ρ−σ)² = s²·1` (s = 5/13, 7/25); `(ρ+σ)/2 = (1−x)(1−A) + x·A` (x = 1/26, 1/50) with `(1−A)A = 0`; `Tr((ρ+σ)A²) = 1/13, 1/25`; `Tr((s·1)A) = s`. (Theorems `D5_sq` :46, `W5_spectral` :52, `q5` :60, `lhs5` :64, `D7_sq` :91, `W7_spectral` :97, `q7` :105, `lhs7` :109, and the others of that file. Since the second version these are no longer used by the final theorems, which re-prove the identities over ℂ in `Witness.lean`.)
- **Part 2, scalar layer over ℝ with Mathlib's `Real.log` and `Real.binEntropy` (`Scalar.lean`):** `log 26 < 21/4` (`log_26_lt` :38); `8·binEntropy(1/26)·(1/13) < (5/13)²` (`ozawa_m5_nat` :74); `8·(binEntropy(1/26)/log 2)·(1/13) < (5/13)²` (`ozawa_m5_base2` :80); `8·binEntropy(1/50)·(1/25) < (7/25)²` (`ozawa_m7_nat` :91); `8·(binEntropy(1/50)/log 2)·(1/25) < (7/25)²` (`ozawa_m7_base2` :98). The analytic inputs of these proofs are only `log x ≤ x − 1` (`Real.log_le_sub_one_of_pos`), `x + 1 ≤ exp x` (`Real.add_one_le_exp`) and Mathlib's `log 2 ∈ (0.6931471803, 0.6931471808)` (`Real.log_two_gt_d9`, `Real.log_two_lt_d9`); the rest is identities and order lemmas (`Real.log_lt_iff_lt_exp`, `Real.exp_nat_mul`, `Real.log_mul`, `Real.log_pow`, `div_pos`, `div_sub_one`, `inv_div`, `one_div`, `inv_inv`, `div_lt_iff₀`, the definition of `Real.binEntropy`, and the file's own `binEntropy_inv`, `log_ratio_le`, `h26_le`, `h50_le`) with the tactics `norm_num`, `linarith`, `nlinarith` (the closing step of `ozawa_m5_nat` and `ozawa_m7_nat`, `Scalar.lean:77`, `:95`), `gcongr`, `field_simp`, `ring`, `positivity` and `push_cast`, and `simp only`, `rw`, `congr`, `apply`, `calc` and `have` for rewriting and structure (read in the file; corrected 2026-11-28, review round 5: this clause listed before only `Real.log_lt_iff_lt_exp`, `Real.exp_nat_mul`, `binEntropy_inv`, `norm_num` and `linarith`).
- **Part 3, the two spectral steps that join the layers (formerly the Lean gap; confirmed by the independent rerun, PASS 2026-11-27, cert/OZ-1_lean.out).** Both are now proved through Mathlib's continuous functional calculus on `Matrix (Fin 2) (Fin 2) ℂ`:
  - **G1, `|ρ−σ| = s·1`:** `abs5C` (`Witness.lean:143`): `CFC.abs (rhoC - sig5C) = (5/13) • 1`; `abs7C` (`Witness.lean:248`) with 7/25. General lemma: `cfc_norm_of_mul_self` (`Spectral.lean:81`): if `D` is self-adjoint, `D * D = s² • 1` and `s ≥ 0`, then `cfc (‖·‖) D = s • 1`.
  - **G2, `δ(ρ,σ) = binEntropy(x)`:** `delta5C` (`Witness.lean:158`): `ozawaDelta rhoC sig5C = Real.binEntropy (1/26)`; `delta5C₂` (`Witness.lean:169`): `ozawaDelta₂ rhoC sig5C = Real.binEntropy (1/26) / Real.log 2`; `delta7C` (`Witness.lean:261`) and `delta7C₂` (`Witness.lean:272`) with 1/50. General lemma: `cfc_twoProj` (`Spectral.lean:55`): if `P` is a self-adjoint idempotent and `a ≠ b`, then `cfc f (a • P + b • (1 − P)) = f a • P + f b • (1 − P)` for every `f`; with `spectrum_twoProj_subset` (`Spectral.lean:34`), `negTrace_twoProj` (`Witness.lean:57`) and `negTrace_proj` (`Witness.lean:70`).
  - Definitions (`Witness.lean:31`–`:44`): `vnEntropy X = (−(X * cfc Real.log X).trace).re`, `vnEntropy₂` with `Real.logb 2`, `ozawaDelta ρ σ = vnEntropy ((1/2) • (ρ + σ)) − (vnEntropy ρ + vnEntropy σ)/2`, `ozawaDelta₂`. `|φ−ψ|(A)` is `(CFC.abs (ρ − σ) * A).trace.re`, with Mathlib's `CFC.abs`; `(φ+ψ)(A²)` is `((ρ + σ) * A ^ 2).trace.re`. Values for the witnesses: `lhs5C` (`:148`), `q5C` (`:153`), `lhs7C` (`:252`), `q7C` (`:256`).
- **Part 4, the final theorems (`Witness.lean`; confirmed by the independent rerun, PASS 2026-11-27, cert/OZ-1_lean.out).** Every quantity is defined from the matrices; no hand step remains.
  - `ozawa_literal_fails_m5` (`:182`), `ozawa_literal_fails_m5_bits` (`:193`), `ozawa_literal_fails_m7` (`:284`), `ozawa_literal_fails_m7_bits` (`:295`): `ρ`, `σ` are `PosSemidef` with trace 1, `A` is `PosSemidef`, and `Real.sqrt (8 * ozawaDelta ρ σ * ((ρ + σ) * A ^ 2).trace.re) < (CFC.abs (ρ − σ) * A).trace.re` (`ozawaDelta₂` in the `_bits` versions).
  - `ozawa_question_literal_false` (`:311`, natural log), `ozawa_question_literal_false_bits` (`:321`, base 2), `ozawa_question_literal_false_rpow` (`:331`, the power 1/2 as `Real.rpow`): the literal inequality, quantified over all 2×2 complex density matrices `ρ`, `σ` and all `A ≥ 0`, is false.

**Stated deviations of the Lean statements from the source (from `../lean_notes.md`):**
1. *Real parts of traces.* The Lean theorems take `.trace.re`. The source's quantities are real for Hermitian arguments, and for the witnesses the complex traces are proved equal to the real numbers 5/13, 1/13, 7/25, 1/25 (`lhs5C`, `q5C`, `lhs7C`, `q7C`).
2. *Dimension 2.* The theorems are stated for `Matrix (Fin 2) (Fin 2) ℂ`. This restricts the counterexample, not the question.

The constant 8, the condition `A ≥ 0` and the definition of δ are those of the source.

*Junk-value convention (not a deviation; added 2026-11-28, review round 2):* `Real.sqrt` returns 0 for a negative argument, and so does `Real.rpow · (1/2)` in the `_rpow` variant. At both witnesses the radicand is positive: δ = h(1/26) or h(1/50) (divided by log 2 in base 2) by `delta5C`, `delta5C₂`, `delta7C`, `delta7C₂`, and these are positive, so the Lean counterexample is a counterexample to the printed inequality. That δ > 0 at the witness is not a named Lean theorem; δ ≥ 0 for general pairs is not formalized. See PROOF.md §12.3. The auxiliary facts used by each of the four scalar proofs are listed per theorem in PROOF.md §12.4.

**Not machine-checked in Lean:** the rows m = 1, 2, 3, 4, 6 of the family table in §1 (each would need its own scalar inequality) and the decimal digits of §4. The family rows and the certified constants of §4 are certified by the two scripts of §3 only; the four RHS values at the end of §4 are single-implementation values of `OZ-1.py` and are not `certified`. For m = 5 and m = 7 no hand step remains between the matrices and the final theorems.

So the Lean status of OZ-1 is: matrix identities over ℚ and scalar inequalities `formalized` (PASS of the first version, archived at commit 0d46701, and again in every later run); the two linking steps G1 and G2 and the final theorems, including `ozawa_question_literal_false`, `formalized` (confirmed by the independent rerun of 2026-11-27 and again on 2026-11-28). The quantities of these two steps, $|\rho-\sigma|$ and $\delta$, are also computed from the matrices, independently of Lean, by both certificate scripts (§2): as exact identities ($|\rho-\sigma|=sI$, exact spectra) by `OZ-1_x.py`, and as Arb enclosures (spectral projections, Arb eigenvalues) by `OZ-1.py`. (Corrected 2026-11-28, review round 5 sweep: this sentence said before that both scripts do the same two steps.)

## 6. Files and reproduction

| File | Contents |
| --- | --- |
| `OZ-1.py`, `OZ-1.out` | primary certificate (Arb) and its archived output |
| `OZ-1_x.py`, `OZ-1_x.out` | independent cross-check (pure Fractions) and its archived output |
| `run_cert.sh` | clones the repo at HEAD into a scratch directory, runs both scripts there, and writes the outputs to a new output directory (by default `rerun/<UTC timestamp>/`; never the archived `.out` files); then compares the output bodies with the archived `OZ-1.out` and `OZ-1_x.out`. Revised 2026-11-28 (review round 2: output directory and body comparison); its usage text was revised again on 2026-11-28 (review round 3: reviewers must pass both directories inside their own work folder; no change to what the script does). The archived runs below were made with the earliest version |
| `rerun/20261128T182724Z/` | reproduction with the round-2 version of `run_cert.sh`: `OZ-1.out`, `OZ-1_x.out`, `versions.txt`, `compare.txt` (see the end of this section) |
| `rerun/20261128T185852Z/` | reproduction with the round-3 version of `run_cert.sh` (usage text revised): the same four files (see the end of this section) |
| `../../../lean/Pipeline/Ozawa/Rational.lean`, `Scalar.lean`, `Spectral.lean`, `Witness.lean`, `Main.lean` | Lean files (§5): Part 1, Part 2, Parts 3–4, and the entry point |
| `OZ-1_lean.out` | archived `lean_check` output of the independent rerun of the second Lean version (run 3, 2026-11-27; 28 axiom lines). The first version's output is at commit 0d46701 (§5) |

Archived runs (2026-11-27, fresh clone at commit 0c620bdc478c629d7338ab4281fd9cfefb363667; the cert scripts were not yet committed and were copied into the clone; their sha256 in the `.out` files is OZ-1.py `0d288d00…5b64`, OZ-1_x.py `9c06901d…1923`).

**Hashes of the committed files** (`git show <commit>:<path> | sha256sum`; for `OZ-1.py` and `OZ-1_x.py` the same at 487a377 and at every later commit; for `run_cert.sh` see its row):

| File | sha256 of the committed file | sha256 recorded in the archived output |
| --- | --- | --- |
| `OZ-1.py` | `0d288d0018cd185699e7ba3cacd996614f062dce2aaf81255678d135fead5b64` | the same |
| `OZ-1_x.py` | `5b5d38f76d5c5c23e38e9707abdad884ef199024c85f4fbd30e0b29d1c8afd64` | `9c06901db65be765aba0aa2c5da9260cee59669fc23d89d60a6f7e8b38461923` |
| `run_cert.sh` | three versions: `d98c2bf44c598c85f8fd861c8cf194a4ab9ec18a8c813e0f8f4f507b615daad8` (the version that made the archived runs, committed up to d0480f2); `5f7314e9cf25ce1bb11461aa1917fd768f93bf163045615ca9bddf978a72695e` (round-2 revision, committed at 4c4b5df and unchanged up to b1838bf; hash of the committed file confirmed with `git show 4c4b5df:<dev>/cert/run_cert.sh \| sha256sum`); `6e4cdc2662a491aec3a8240bda8b22435c0c220d74e835460750318706eefabe` (round-3 revision of the usage text, 2026-11-28, committed with `../reviews/R3-response.md`; computed on the LF file written in the revision, and since `.gitattributes` sets `*.sh text eol=lf` the committed file has the same bytes, so `git show <that commit>:<dev>/cert/run_cert.sh` gives this hash) | not recorded |
| `OZ-1.out` | `95c26de8de4d36fce2f589a0e46520b47c01b3de4a5aa0d2980d41720d1c2a35` (the same at f698c7f and at 21bea5e) | not applicable (an output does not record its own hash) |
| `OZ-1_x.out` | `40e1a22e4cfa43cfc4d427bce69dcc707dbb805279a53877146f1503727c744a` (the same at f698c7f and at 21bea5e) | not applicable |

*Hashes of the archived outputs* (added 2026-11-28, review round 4). The two rows above are the hashes of the committed files, recomputed with `git show <commit>:<dev>/cert/<file> | sha256sum`; this command gives them on every platform. The pair `e2ea17e4fdd0808f22d2f5d2a845e92ebccd43736f32cd94e3264ea4d88943df` (`OZ-1.out`) and `1d4d2d1faa106a824f0c1919eabae3b4dbdb1f53de9b7df263eae8d88d38cf3b` (`OZ-1_x.out`), which both reproduction records below quote (in `compare.txt`), are the hashes of the **working-copy files** on the machine that ran the reproductions. Those files have mixed line ends (`git ls-files --eol`: `i/lf w/mixed`): in `OZ-1.out` 127 of 130 lines end in CRLF and the three `run_cert.sh:` lines end in LF (9904 bytes against 9777 committed); in `OZ-1_x.out` 148 of 151 lines end in CRLF, the three `run_cert.sh:` lines in LF (10787 bytes against 10639). No checkout of the commit reproduces this pair. Up to commit 3d9fe60 (the parent of 80876e2), `.gitattributes` gave the `.out` files no `eol` attribute, so in a fresh clone of those commits their line ends depend on git's `core.autocrlf`: with `false` or `input` the checked-out files are the committed bytes and give the committed hashes above; with `true` (the setting, in `C:/Program Files/Git/etc/gitconfig`, of the machine that ran the reproductions) every line ends in CRLF and the files give `4da8d1abb90cd0839fe1e419f091d484e89cd18aa424b527300760f2a60e3ff8` (`OZ-1.out`) and `c52d21ee276b2deb0bb6addfac0fa06442c00fcf44aff29e8fb1073c79924ec1` (`OZ-1_x.out`). **From commit 80876e2 on**, `.gitattributes` contains the line `<dev>/cert/** text eol=lf` (`git check-attr --source=80876e2 eol` reports `eol: lf` for `OZ-1.out`, `OZ-1_x.out` and the W10 files; `git check-attr --source=3d9fe60 eol` reports `eol: unspecified` for `OZ-1.out`). So a fresh clone of 80876e2 or of any later commit checks every file of this folder out with LF, whatever `core.autocrlf` is, and the checked-out `OZ-1.out` and `OZ-1_x.out` give the committed hashes above. A working copy checked out before 80876e2 keeps its line ends until git rewrites the files: on the machine that ran the reproductions, `git ls-files --eol` still reports `w/mixed` for `OZ-1.out` and `OZ-1_x.out` at commit 8562826, and `run_cert.sh` run from that working copy records the working-copy pair above in `compare.txt`. The body comparison removes CR, so it gives the same result for all these forms. The archived outputs were not changed. (Corrected 2026-11-28, review round 6: this paragraph said before, with no restriction to commits before 80876e2, that the `.out` files have no `eol` attribute.)

The recorded hash of `OZ-1_x.py` is that of a Windows working copy with CRLF line ends: converting every line end of the committed file to CRLF (`git show HEAD:<dev>/cert/OZ-1_x.py | sed 's/$/\r/' | sha256sum`) reproduces `9c06901d…1923` exactly, so the script text is the same apart from line ends. The recorded hash of `OZ-1.py` is that of the committed (LF) file. The archived outputs themselves were not changed. The hashes of the committed Lean files are listed in PROOF.md §12. Python 3.12.10, python-flint 0.7.1. Wall time 27.74 s (OZ-1) and 449.63 s (OZ-1_x), as the last line of each archived output records. The two recorded reproductions below took 1.6 s and 1.53 s (round 2) and 2.02 s and 1.47 s (round 3), as the last lines of their outputs record. (Corrected 2026-11-28, review round 5: this sentence gave before unsourced unloaded times of about 1 s and 5 s.)

Reproduce: `bash <dev>/cert/run_cert.sh <empty scratch dir> [<out dir>]` (needs `pip install python-flint==0.7.1` for OZ-1.py only). **Anyone other than the certificate author recording a reproduction must pass both arguments, each a new directory inside their own work folder**, so that nothing is written under `cert/`. The output goes to `<out dir>`, by default the new directory `cert/rerun/<UTC timestamp>/` (reserved for recorded reproductions); the script refuses an existing directory, so it never writes over the archived `OZ-1.out`, `OZ-1_x.out` or an earlier rerun, and it checks that the archived outputs have the same sha256 before and after the run (the sha256 of the working-copy files, which need not be the committed-file hashes; see *Hashes of the archived outputs* above). Each `.out` records command, date, commit, script sha256, Python and library versions, and ends with the PASS/FAIL line and exit code; `versions.txt` records the date, commit and tool versions. **The reproduction test** is the body comparison in `compare.txt`: the text with CR removed and the run-specific lines removed (lines starting `run_cert.sh:`, `command :`, `cwd     :`, `date    :`, `commit  :`, `script  :`, `python  :`, `flint   :`), so that what is compared runs from the blank line that ends the header (followed by "Witness family …" in OZ-1 and by the first `ok` line in OZ-1_x) to the end of the PASS/FAIL message (two lines in a passing run). (Corrected 2026-11-28, review round 5: this sentence said before that the OZ-1 body starts at "Witness family …" and that both bodies end at the PASS/FAIL line.) The script exits 0 iff both scripts exit 0, both bodies are identical to the archived bodies, and the archive is unchanged. Lean: `bash scripts/lean_check.sh Ozawa`.

**Reproduction of 2026-11-28 (review round 2), with the revised script.** `bash <dev>/cert/run_cert.sh <scratch>/ozrerun`, fresh clone at commit d0480f25d05e12454f2f23dc000dce5d35cb42b5, output in `rerun/20261128T182724Z/`. Tool versions (`versions.txt`): Python 3.12.10 (Windows-11-10.0.26200-SP0), python-flint 0.7.1, git 2.56.1.windows.1, GNU bash 5.3.15. Result (`compare.txt`): OZ-1 exit 0, body (120 lines) identical to the archived `OZ-1.out`; OZ-1_x exit 0, body (142 lines) identical to the archived `OZ-1_x.out`; archived outputs unchanged (working-copy sha256 before = after; `compare.txt` lists the working-copy pair `e2ea17e4…43df`, `1d4d2d1f…cf3b`, with mixed line ends, not the committed-file hashes `95c26de8…2a35`, `40e1a22e…744a`); "REPRODUCED". Wall times 1.6 s (OZ-1) and 1.53 s (OZ-1_x). The scripts that ran have the sha256 `3d4fd63b…f8b7` (OZ-1.py) and `9c06901d…1923` (OZ-1_x.py): git's CRLF checkout of the committed files (for OZ-1.py, `git show HEAD:<dev>/cert/OZ-1.py | sed 's/$/\r/' | sha256sum` gives `3d4fd63b39e61cac2cbb3f2433bcde06737164f970dd59bf8c182c02d336f8b7`), so the script text is the archived one apart from line ends. This is a reproduction, not a new certificate; the archived certificate outputs remain `OZ-1.out` and `OZ-1_x.out`.

**Reproduction of 2026-11-28 (review round 3), with the round-3 script** (usage text revised; the commands run are those of the round-2 version). `bash <dev>/cert/run_cert.sh <scratch>/ozrerun3` (scratch outside the repository; default output directory), run once during the revision from the working copy of `run_cert.sh` with sha256 `6e4cdc26…efabe`; fresh clone at commit b1838bf4e4f51e35cfef53f5a1171f93ffced351 (a later commit than the reviewed 4c4b5df, which changes nothing in this folder except review files and leaves `OZ-1.py`, `OZ-1_x.py` and the archived outputs as they are), output in `rerun/20261128T185852Z/`. Tool versions (`versions.txt`): Python 3.12.10 (Windows-11-10.0.26200-SP0), python-flint 0.7.1, git 2.56.1.windows.1, GNU bash 5.3.15. The scripts that ran have the sha256 of the committed (LF) files, `0d288d00…5b64` (OZ-1.py) and `5b5d38f7…fd64` (OZ-1_x.py), since `.gitattributes` now checks `*/cert/*.py` out with LF. Result (`compare.txt`): OZ-1 exit 0, body (120 lines) identical to the archived `OZ-1.out`; OZ-1_x exit 0, body (142 lines) identical to the archived `OZ-1_x.out`; archived outputs unchanged (sha256 of the working-copy files, with mixed line ends, before = after: `e2ea17e4…43df`, `1d4d2d1f…cf3b`; not reproducible from a clone; the committed-file hashes are `95c26de8…2a35`, `40e1a22e…744a`, see *Hashes of the archived outputs* above); "REPRODUCED". Wall times 2.02 s and 1.47 s. A reproduction, not a new certificate; the archived certificate outputs remain `OZ-1.out` and `OZ-1_x.out`.

## 7. W10a–W10c: the base-10 witnesses of Proposition 8.2 (added 2026-11-28, before review round 6)

*Certificate run 2026-11-28, base commit 879a5bda2ccb562209c101890269bc92a0df6514. New scripts and new outputs only; §§1–6, `OZ-1.py`, `OZ-1_x.py`, `run_cert.sh` and every earlier output are unchanged. Nothing was committed by the certificate run. The text of §§7.1, 7.3, 7.4 and 7.5 was corrected on 2026-11-28 after review round 6 (`../reviews/R6-response.md`); no script, output or number was changed, and one constant ($\ln10$) is now quoted to one decimal fewer. The text of §7.1 was corrected again on 2026-11-29 after review round 7 (`../reviews/R7-response.md`): the bold paragraph of PROOF.md §11 is now named in its code-font form "**`Certified`**", in two places (the sentence at the head of §7.1 that states where the statements come from, and erratum (1) at the end of §7.1); text only, no script, output or number was changed. That round-7 edit was recorded only in PROOF.md §14 until this note was added on 2026-11-29 after review round 8 (`../reviews/R8-response.md`); §§1–6 were not changed in rounds 7 and 8.*

### 7.1 What is certified, and what one script checks alone

Base 10 throughout: $\delta_{10}=\delta/\ln10$, with $\delta(\rho,\sigma)=H(\omega)-\tfrac12(H(\rho)+H(\sigma))$, $\omega=\tfrac12(\rho+\sigma)$, $H(\tau)=-\mathrm{Tr}(\tau\ln\tau)$ (natural log), and $S=\rho+\sigma$. The statements are those of [../PROOF.md](../PROOF.md) §11, bold paragraph "**`Certified`**", items W10a–W10c (when the scripts were written that paragraph had another title; see the errata at the end of this subsection), checked against §8.4 (Proposition 8.2, explicit instances in base 10):

| Item | $\rho$ | $\sigma$ | $A$ | Certified strictly positive |
| --- | --- | --- | --- | --- |
| W10a | diag(11/20, 9/20) | diag(9/20, 11/20) | $I$ ($\ge0$) | $Q_a=\mathrm{Tr}(\lvert\rho-\sigma\rvert A)^2-8\delta_{10}\mathrm{Tr}(SA^2)$ |
| W10b | diag(11/20, 9/20) | diag(9/20, 11/20) | diag(1/10, −1/10) (self-adjoint, not $\ge0$) | $Q_b=\mathrm{Tr}((\rho-\sigma)A)^2-8\delta_{10}\mathrm{Tr}(SA^2)$ |
| W10c | diag(11/1000, 989/1000) | diag(9/1000, 991/1000) | diag(1, 0) ($\ge0$) | $Q_c=\mathrm{Tr}((\rho-\sigma)A)^2-8\delta_{10}\mathrm{Tr}(SA^2)$ and $Q_c'=\mathrm{Tr}(\lvert\rho-\sigma\rvert A)^2-8\delta_{10}\mathrm{Tr}(SA^2)$ |

**What each script establishes** (read from the scripts and the archived outputs; line numbers of the scripts, see also §7.3).
- `W10.py` (Arb), for each item: exact (`fmpq`) checks that $\rho,\sigma$ are density matrices (symmetric, trace 1, PSD), that $A$ is symmetric and, for W10a and W10c, that $A\ge0$ (lines 150–154); $\mathrm{Tr}(SA^2)=2$, $\frac1{50}$, $\frac1{50}$ by exact equality (158–160); $\delta>0$ (Arb ball, 173); each left term as an Arb ball ($\lvert\rho-\sigma\rvert$ from Arb spectral projections; $\mathrm{Tr}((\rho-\sigma)A)$ as the Arb ball of an exact `fmpq` trace), with the only check on it that the ball of its square contains the quoted rational ($\frac1{25}$, $\frac1{2500}$, $\frac1{250000}$) and has radius $\lt 2^{-200}$ (178–179); $Q>0$ (Arb ball strictly positive, 184); quotient $\mathrm{LHS}^2/(\delta_{10}\mathrm{Tr}(SA^2))>8$ (185); quotient $>\frac{396}{100}\ln10$, resp. $>\frac{396}{102}\ln10$ (186); quotient $>\frac{8316}{1000}$, resp. $>\frac{8316}{1020}$, with the exact check that these rationals exceed 8 (187–188); the rearranged form $\mathrm{LHS}^2>\frac{8\mathrm{Tr}(SA^2)}{\ln10}\delta$ with the quoted rational in place of $\mathrm{LHS}^2$ (191–193). Once: $\ln10>\frac{21}{10}$ (201); the exact identities $\rho=\mathrm{diag}(\frac{1+t}2,\frac{1-t}2)$, $\sigma=\mathrm{diag}(\frac{1-t}2,\frac{1+t}2)$ at $t=\frac1{10}$ (W10a/b) and $\rho=\mathrm{diag}(\alpha(1+s),\beta(1-u))$, $\sigma=\mathrm{diag}(\alpha(1-s),\beta(1+u))$ at $s=\frac1{10}$, $\alpha=\frac1{100}$ (W10c) (214–222).
- `W10_x.py` (`Fraction`), for each item: exact checks that $\rho,\sigma$ are symmetric with trace 1 and eigenvalues $\ge0$, that $A$ is symmetric and, for W10a and W10c, that $A\ge0$; $\mathrm{Tr}(SA^2)$ by exact equality (230–232); $\mathrm{tr}D=0$, $D^2=(-\det D)I$ and $\lvert D\rvert=sI$ with $s=\frac1{10},\frac1{10},\frac1{500}$, exactly (233–240); the left terms exactly, $\mathrm{Tr}(\lvert\rho-\sigma\rvert A)=\frac15$ (W10a), $\mathrm{Tr}((\rho-\sigma)A)=\frac1{50}$ (W10b), $\mathrm{Tr}((\rho-\sigma)A)=\mathrm{Tr}(\lvert\rho-\sigma\rvert A)=\frac1{500}$ (W10c), with squares equal to the quoted rationals (276–277); $\delta>0$ exactly and by the enclosure (270–272); $Q>0$ exactly, in the equivalent form $\delta\lt\kappa\ln10$ with $\kappa=\mathrm{LHS}^2/(8\mathrm{Tr}(SA^2))=\frac1{400},\frac1{400},\frac1{40000}$ computed from its exact left term (294), and by the enclosure (302), the two decisions agreeing (303); quotient $>8$ (lower end of the enclosure, 304). Once: $\ln10>\frac{21}{10}$ (322); the rational products $\frac{396}{100}\cdot\frac{21}{10}=\frac{8316}{1000}>8$ and $\frac{396}{102}\cdot\frac{21}{10}=\frac{8316}{1020}>8$ (exact, 323–325; no comparison with the quotient); $\frac{t^2}2\lt\delta\lt\frac{t^2}{2(1-t^2)}$ at $t=\frac1{10}$ and $0\lt\delta\le\frac{\alpha s^2}{2}\cdot\frac{1+2\alpha}{1-s^2}$ at $s=\frac1{10}$, $\alpha=\frac1{100}$ (enclosure, 340–345).

**Certified** (both scripts establish it, each by its own method, and they agree):
- the signs $Q_a>0$, $Q_b>0$, $Q_c>0$, $Q_c'>0$;
- the exact values $\mathrm{Tr}(SA^2)=2$ (W10a), $\frac1{50}$ (W10b), $\frac1{50}$ (W10c);
- the decimal constants of §7.4 (for each, the Arb ball of `W10.out` and the rational interval of `W10_x.out` both lie in $[t,t+10^{-k})$, with $t$ the quoted truncation to $k$ decimals);
- the other two-script checks: $\rho,\sigma$ are density matrices, and $A\ge0$ where the item says so (exact in both); $\delta>0$ for both pairs; $\ln10>\frac{21}{10}$; quotient $>8$ for every item and left term.

**Not `certified`** (each is established by one script only, or in the stated form by one script only; each is proved by hand in PROOF.md §8.4):
- the exact values of the left terms, $\mathrm{Tr}(\lvert\rho-\sigma\rvert A)=\frac15$ (W10a), $\mathrm{Tr}((\rho-\sigma)A)=\frac1{50}$ (W10b), $\mathrm{Tr}((\rho-\sigma)A)=\mathrm{Tr}(\lvert\rho-\sigma\rvert A)=\frac1{500}$ (W10c), and their squares $\frac1{25}$, $\frac1{2500}$, $\frac1{250000}$: `W10_x.py` only (`W10.py` checks only that an Arb ball of each square, of radius $\lt 2^{-200}$, contains the rational);
- the comparisons of the quotient with the hand bounds $\frac{396}{100}\ln10$, $\frac{396}{102}\ln10$ and with $\frac{8316}{1000}$, $\frac{8316}{1020}$: `W10.py` only (`W10_x.py` checks quotient $>8$ and the bare rational products);
- the bounds on $\delta$, $\frac{t^2}2\lt\delta\lt\frac{t^2}{2(1-t^2)}$ ($t=\frac1{10}$) and $\delta\le\frac{\alpha s^2}{2}\cdot\frac{1+2\alpha}{1-s^2}$ ($s=\frac1{10}$, $\alpha=\frac1{100}$): `W10_x.py` only;
- the identification of the matrices with the witnesses of Proposition 8.2 at these parameters: `W10.py` only;
- the rearranged forms quoted in PROOF.md §11, $\frac1{25}>\frac{16}{\ln10}\delta$, $\frac1{2500}>\frac{8}{50\ln10}\delta$, $\frac1{250000}>\frac{8}{50\ln10}\delta$: in this form `W10.py` only. `W10_x.py` decides $\delta\lt\kappa\ln10$, which is equivalent to the rearranged form after multiplication by a positive number, with $\kappa$ obtained from its exact left term. Since a statement is called `certified` here only when each script establishes it as stated, these forms are not called `certified`; PROOF.md §11 treats them as hand rewritings of the certified signs.

W10a and W10b reduce to the same scalar inequality $\delta\lt\frac{\ln10}{400}$ (both quotients equal $4t^2\ln10/\varphi(t)$, as PROOF.md §8.4 states; both scripts print the same quotient for W10a and W10b).

*Known errata in the frozen script `W10.py`, not corrected in the script* (certificate outputs and scripts are never edited by hand; their hashes are in §7.5). (1) Its docstring, lines 2–3, refers to a paragraph of PROOF.md §11 by its former title ("For the certifier"); that paragraph is now the bold paragraph "**`Certified`**" of §11. (2) Its docstring, lines 26–28, lists under "Also certified:" $\delta>0$, "the exact rational values of the left terms and of Tr(S A^2)" and "the hand bounds of section 8.4" ($\ln10>\frac{21}{10}$, the quotient against $4(1-t^2)\ln10$, resp. $4\ln10\frac{1-s^2}{1+2\alpha}$, and quotient $>8$). In the sense of the status words, of these only $\delta>0$, the exact values of $\mathrm{Tr}(SA^2)$, $\ln10>\frac{21}{10}$ and quotient $>8$ are `certified` (both scripts); the exact left terms and the comparisons with the hand bounds are not, as listed above, and `W10.py` checks the left terms only by containment. The docstring of `W10_x.py` refers to PROOF.md "section 11" only, which still exists.

### 7.2 The two implementations

| | `W10.py` (primary) | `W10_x.py` (cross-check) |
| --- | --- | --- |
| Library | python-flint 0.7.1, Arb balls, 256 bits | standard library only (`fractions`, `math.isqrt`); asserts that flint, mpmath, numpy, sympy, gmpy2 are not loaded |
| Matrices | `fmpq_mat`, treated as general symmetric 2×2 matrices | typed in literally as lists of `Fraction` |
| Spectrum | exact trace, determinant, discriminant; eigenvalues as Arb balls; spectral projections | exact eigenvalues from $x^2-\mathrm{tr} x+\det$ (discriminant a rational square, `isqrt` test; Vieta check) |
| $\lvert\rho-\sigma\rvert$ | $\lvert\lambda_+\rvert P_++\lvert\lambda_-\rvert P_-$ (`arb_mat`) | Cayley–Hamilton: $\mathrm{tr}D=0$, $D^2=(-\det D)I$ multiplied out, $\lvert D\rvert=sI$ with $s=\sqrt{-\det D}$ rational |
| Logarithms | Arb `log`; every eigenvalue ball certified $>0$ first; $\ln10$ = Arb `log(10)` | (1) none: exact power comparison; (2) series $\ln y=-\sum(1-y)^n/n$ for $y=x/2^k\in[\frac12,1]$ and $\ln2=\sum1/(n2^n)$, 400 terms, one-sided tail bounds (a different series from the atanh series of `OZ-1_x.py`) |
| Decision | Arb ball of each $Q$ strictly $>0$ | (1) **exact**: with $\delta=\sum_jc_j\ln\lambda_j$ and $\kappa=\mathrm{LHS}^2/(8\mathrm{Tr}(SA^2))$, $N$ the lcm of the denominators of all $c_j$ and of $\kappa$: $Q>0\iff\prod_j\lambda_j^{Nc_j}<10^{N\kappa}$, decided in integers (W10a/b: $\kappa=1/400$, $N=400$, integers of about 1.7 kbit; W10c: $\kappa=1/40000$, $N=40000$, integers of about 661 kbit); (2) lower end of the rational interval of $Q$ strictly $>0$; (1) and (2) must agree |
| Floats | none in any decision (Arb balls, fmpq) | none (Fraction and int only) |

No code is shared between the two scripts, nor with `OZ-1.py` or `OZ-1_x.py`.

### 7.3 Item map (script lines → archived output lines)

Line numbers refer to `W10.py` and `W10_x.py` as archived (hashes in §7.5) and to `W10-20261128/W10.out` and `W10-20261128/W10_x.out`.

| Item | `W10.py` | `W10.out` | `W10_x.py` | `W10_x.out` |
| --- | --- | --- | --- | --- |
| $\ln10>21/10$ | 201 | 11–12 | 322 | 10–12 |
| hand rational products $\frac{396}{100}\cdot\frac{21}{10}=\frac{8316}{1000}>8$, $\frac{396}{102}\cdot\frac{21}{10}=\frac{8316}{1020}>8$ | not computed (`W10.py` checks only $\frac{8316}{1000}>8$, $\frac{8316}{1020}>8$, inside the quotient tests 187–188) | — | 323–325 | 13 |
| W10a, $Q_a>0$ | call 205; ball test 184; quotient tests 185–188; reformulation 191–193 | 14–32 (decision 28) | call 334; exact 294; enclosure 302; agreement 303 | 15–35 (exact 30, enclosure 33, agree 34) |
| W10b, $Q_b>0$ | call 207; same tests | 34–51 (decision 47) | call 335; same tests | 37–56 (exact 51, enclosure 54, agree 55) |
| W10c, $Q_c>0$ | call 212; same tests | 53–70 (decision 67) | call 336; same tests | 58–78 (exact 73, enclosure 76, agree 77) |
| W10c, $Q_c'>0$ | same call, second left term | 71–78 (decision 74) | same call, second left term | 79–85 (exact 80, enclosure 83, agree 84) |
| $\delta>0$ | 173 | 24, 43, 63 | 271 (exact), 272 (enclosure) | 27–28, 48–49, 70–71 |
| witness parameters (`W10.py` only) / hand bounds on $\delta$ (`W10_x.py` only) | 214–222 | 80–81 | 340–345 | 87–88 |
| PASS | — | 83–84 | — | 92–93 |

### 7.4 Agreement and certified constants (copy exactly)

Both scripts PASS, every decision is strict, and the two scripts agree on every sign. The printed values agree: `W10.out` gives Arb balls (midpoint ± radius), `W10_x.out` gives rational intervals printed to 30 decimal places truncated toward −∞ (both ends print identically; the intervals of δ and ln 10 have width < 10⁻¹⁰⁰). Constants, digits common to both outputs, truncated. For each row, with $t$ the quoted value cut to $k$ decimals, the Arb ball of `W10.out` and the rational interval of `W10_x.out` both lie in $[t,t+10^{-k})$ (checked row by row on 2026-11-28 with exact rational arithmetic). (Corrected 2026-11-28, review round 6: $\ln10$ was quoted to 29 decimals, `2.30258509299404568401799145468…`; the ball `[2.30258509299404568401799145468 +/- 4.37e-30]` of `W10.out` reaches below that string, so it fixes 28 decimals only.)

| Constant | Value |
| --- | --- |
| $\ln10$ | 2.3025850929940456840179914546… |
| $\delta$ (W10a, W10b) | 0.00500836684635683747179822642… |
| $\delta_{10}$ (W10a, W10b) | 0.00217510608471996597813509711… |
| $Q_a$ | 0.00519830264448054434983844618… |
| $Q_b$ | 0.0000519830264448054434983844… |
| quotient $\mathrm{LHS}^2/(\delta_{10}\mathrm{Tr}(SA^2))$ (W10a, W10b) | 9.19495381880415267135891185… |
| $\delta$ (W10c) | 0.0000505887190545030941637272… |
| $\delta_{10}$ (W10c) | 0.0000219704015319245849372394… |
| $Q_c=Q_c'$ | 0.000000484735754892066410041683… |
| quotient (W10c) | 9.10315634010536913598670798… |

Wall times: archive run 3.19 s (W10) and 2.69 s (W10_x); fresh-clone rerun 2.99 s and 3.56 s (last line of each output).

### 7.5 Files, hashes and reproduction

| File | sha256 (LF; every file was written with LF) | git blob |
| --- | --- | --- |
| `W10.py` | `ea4c60a1964a98b5bb45562e1c6c045be35aa04b098b36b2ff8af4042c978356` | `9c4f852c5611fa08c8abdb4d298ffe744b4c0036` |
| `W10_x.py` | `851334db36c1af94cfe5f3c2b32df6998d82fe1d84f9c9ada98113e87520e57f` | `2b435f91880a595a3ff9c343d78b613d56895fa0` |
| `run_w10.sh` | `90a8973c14775b5dfdb51dd2bed6729f16dd338cdb42ad96e23e354313d02078` | `e12c7295c98efe3e0fb7525921657941efb0fc6d` |
| `W10-20261128/W10.out` (archive) | `4ff95c5da3d5d8801a40b2b5d9d58dbfc2e607d50b2bc8f4a1bc35cadd4d3f9f` | `68677f3690f99bc015eb7061ca9c8429f91e80f2` |
| `W10-20261128/W10_x.out` (archive) | `129811834818b0496788b32725328ca8b89825b41f20e36ed126e1c93e6ee56f` | `4b8d3d661730ff0dab8af1815c89cd49ef04c96e` |
| `W10-20261128/versions.txt` | `3a6632e0bd0015231be823c88fd18af17705be16c1c8ef6876ab4f533052aee6` | `f96338981145a3d2c3194fa37922bf73d7e00a21` |
| `W10-20261128/rerun-20261128T224105Z/W10.out` | `ac975c1b4b6e8441b4972c1243bd80f47cffc012fb34c8b84225cc1871de3bf1` | `94317b8708e268d5ab0460d70b06b14a02382409` |
| `W10-20261128/rerun-20261128T224105Z/W10_x.out` | `e8a7dbabf9a37f26b8e9559fd94e6ed3e81283d2fce61661e6646bb51f4fa190` | `58f55945678746f18e4ca6a2b88b280512d067f6` |
| `W10-20261128/rerun-20261128T224105Z/compare.txt` | `30e4cdb181f308e1fef8670a845105e3f0c9b1d369d2e667f53f194d1ff0105b` | `2ea92e388c2db15d69b250ce63e17d6c9284045f` |
| `W10-20261128/rerun-20261128T224105Z/versions.txt` | `897e3637b1806631d71beb34d59be972b8be80f1b760398c0d1b66caed6b05d3` | `6ffd6107bdf561ef7d3e81cfcf5a06c1eeec726b` |

Each script prints its own sha256, the sha256 of its LF form and its git blob in its `script  :` header line; the values in the archived and the rerun outputs equal the table, and `versions.txt` repeats them (computed there with `sha256sum` and `git hash-object --stdin`). `git show <commit>:<path> | sha256sum` gives the LF hashes above on every platform. Up to commit 3d9fe60, `.gitattributes` checked `*/cert/*.py` and `*.sh` out with LF and gave the `.out` and `.txt` files no `eol` attribute, so a checkout of those commits with `core.autocrlf=true` changed the working-copy sha256 of the `.out` and `.txt` files (not the body comparison, which removes CR). From commit 80876e2 on, `.gitattributes` contains `<dev>/cert/** text eol=lf` (`git check-attr --source=80876e2 eol` reports `eol: lf` for every file of this folder), so a fresh clone of 80876e2 or later checks every file of the table out with LF and its working-copy sha256 equals the table, whatever `core.autocrlf` is. (Corrected 2026-11-28, review round 6: this sentence said before, with no restriction to commits before 80876e2, that the `.out` and `.txt` files have no `eol` attribute.)

Archive: `bash <dev>/cert/run_w10.sh archive` (2026-11-28T22:40:41Z; working copy at base commit 879a5bd, W10 scripts uncommitted). Python 3.12.10 (Windows-11-10.0.26200-SP0), python-flint 0.7.1, git 2.56.1.windows.1, GNU bash 5.3.15 (`W10-20261128/versions.txt`).

Reproduction: `bash <dev>/cert/run_w10.sh rerun <scratch>/w10clone` (2026-11-28T22:41:10Z): fresh `git clone` of the repo at 879a5bd with `W10.py` and `W10_x.py` copied in (same sha256 as above), output in `W10-20261128/rerun-20261128T224105Z/`. Result (`compare.txt`): W10 exit 0, body (75 lines) identical to the archived `W10.out`; W10_x exit 0, body (85 lines) identical to the archived `W10_x.out`; archived outputs unchanged (sha256 before = after); "REPRODUCED". **Reviewers:** `bash <dev>/cert/run_w10.sh rerun <your-work>/scratch <your-work>/rerun` (pass both directories inside your own work folder; the script refuses an existing output directory and never writes the archive).

Status: `certified` (exact and Arb arithmetic, independent second implementation, archived): exactly the items of the list "Certified" in §7.1, that is, the signs of $Q_a$, $Q_b$, $Q_c$, $Q_c'$, the exact values of $\mathrm{Tr}(SA^2)$, the constants of §7.4 and the other two-script checks listed there. Not `certified`: the items of the list "Not `certified`" in §7.1 (exact left terms, bounds on $\delta$, comparisons with the hand bounds, parameter identification, rearranged forms). The hand proofs in PROOF.md §8.4 keep their own label (`proposed`).
