# Ozawa's question (ii), Oberwolfach Report 22/2018, Open Problems, item (5)(ii): proof

*Proof package, written 2026-11-28 and revised after each of six rounds of internal review by AI referees (2026-11-28 to 2026-11-29). The revision notes refer to the development record and are omitted from this public copy, which is edited for wording only (no mathematical change); the reviewed version is archived privately. To our knowledge the negative answers to question (5)(ii) proved here are the first published answers; we claim priority and credit for them, and known results are credited where they are used. Status words are those of the paper and of `PROOF-part-I.md`; every step carries one, and §8 lists them all. Hand arguments written in this file are `proved`: they passed review (round R6 at `7b5a4e6`, no major issue; the minor fixes were verified item by item at `e92a1fd`). Lemma 2.3 (§2.5) is cited in claim OZ2-10. Steps checked by Lean carry `formalized`, with file and line.*

2026-11-29: status words synced with the review record after the final review pass; no mathematical change.

*The object of this file is the question **exactly as printed**. Nothing here assumes what the author meant. Restrictions of the question (unital channels, nonnegative entropy gain) appear only in §5, labelled as a variant.*

## 0. Results at a glance

| Result | Statement in one line | Status | Claim id |
| --- | --- | --- | --- |
| Theorem A | The printed question, under each of the 16 enumerated readings, at $d=2$, with the formula convention F for $H$ (§2.2: $H$ is evaluated by its formula also when $T(\varphi)$ is not a density matrix of the reading): the inequality fails for an explicit square CPTP map under 15 readings, whatever class of maps is admitted; under the sixteenth (R6 with natural logarithm) it fails if and only if $\mathrm{Tr}$-preserving maps between different matrix sizes (class (S-Tr)) are admitted | the 15 negative verdicts, the R6 witness $M_2\to M_1$ and the R6 inequality for `repl`: `formalized` (§10; the Lean entropy is convention F) and `certified`; the positive half of the R6 case: `proved` | OZ2-1; positive half OZ2-10 |
| Proposition 3.4 | The other conventions for $H$ at a matrix that is not a density matrix of the reading (§2.2): (A) $H$ defined on density matrices of the reading only; (A⁺) the strict form of A, in which a map with an undefined term counts as a counterexample; (N) the reading's own entropy of the state $X/\mathrm{Tr}X$. All three agree with F on density matrices of the reading. And four labelled **variant definitions** of $H$, the entropy of the state $X/\mathrm{Tr}X$ in one fixed normalization whatever the label: B ($\mathrm{Tr}$-density, $\mathrm{Tr}$-entropy), B″ ($\mathrm{Tr}$-density, $\tau$-entropy), B‴ ($\tau$-density, $\mathrm{Tr}$-entropy), B′ ($\tau$-density, $\tau$-entropy); each agrees with F on density matrices only for the two labels with that (density, entropy) pair. Under A⁺: the verdicts of F at all 16 readings. Under A and N: the 15 readings of Theorem A negative for every class; R6-ln positive for every class under A, and (S-sq) positive, (S-Tr) negative, (S-τ) positive under N. Under B, B′: the 14 labels other than R5-ln, R6-ln negative for every class; R5-ln and R6-ln become one inequality: (S-sq) positive under both; (S-Tr) positive, (S-τ) negative under B; (S-Tr) negative, (S-τ) positive under B′. Under B″: the 12 labels R1–R4, R7, R8 (both bases) negative for every class; R5 and R6 (each base) become one inequality: (S-sq) positive, (S-Tr) and (S-τ) negative. Under B‴: all 16 labels negative for every class | negative verdicts: under B and B′ `certified` (`cert/CERT.md` §2b, pair N48); under N, B″ and B‴, with their witness values, `certified` (`cert/CERT.md` §8, pair N9, items N9 (a)–(c)); under A and A⁺ the witness values are `certified` (Table A, pair P1) and the identification of the convention's value with them is `proved`; positive verdicts: `proved`, resting on Theorem B | OZ2-1; positive parts OZ2-10 |
| Under every convention and variant definition (F, A, A⁺, N, B, B′, B″, B‴) | The 12 labels R1–R4, R7, R8 in both bases: negative for every class (square witness `repl`). R5-log2 and R6-log2: negative for every class, except (S-sq) under B″ (positive). R5-ln: negative for every class under F, A, A⁺, N, B‴; (S-sq) positive under B, B′, B″. R6-ln: (S-sq) positive under F, A, A⁺, N, B, B′, B″ (given Theorem B) and negative under B‴. So the verdicts at R5 and R6 depend on the choice: at R6-ln on the convention (A against F) and on the variant definition, at R5-ln, R5-log2 and R6-log2 only on the variant definition (corrected after review round R5: this sentence said "depend on the convention") | as in the two rows above | OZ2-1, OZ2-10 |
| Proposition A′ | Convention F (equally A, A⁺, N, B, B′; under B‴ with other values): under R1 and R8 the inequality fails in every dimension $d\ge2$. Under R3 and R4 it fails for the identity map in every $d\ge2$, under every choice. Under variant B″ the R1, R8 statement is false at $d=4$ (natural log, given Theorem B), `open` at $d=6$ (base 2), and true in every other cell (base, $d$): natural log for $d=2,3$ and $d\ge5$; base 2 for $d=2,\dots,5$ and $d\ge7$ (§3.6) | `proved` ($d=2$ `formalized`, `certified`); the B″ cells `proved`, their integer comparisons checked exactly by one implementation (`cert/r3/20261129T005235Z/r3_exact_check.out`; not certified); B″, base 2, $d=6$: `open` | OZ2-9 |
| Proposition 4.1 | Under R2 the inequality fails for the pair (unital depolarizing channel $T_d$, $\varphi=P_{d-1}/(d-1)$) exactly when $d\ge5$ (natural log) or $d\ge7$ (base 2) | `formalized` for every $d\ge2$, for this pair only (§10); also `certified` for $d\le12$. Whether other inputs make $T_d$ fail for smaller $d$ is not claimed here (Proposition 5.7 covers $d\le4$, resp. $d\le5$, as `proved`; base 2, $d=6$ is `open`) | OZ2-6 |
| Theorem B | For every CPTP map between matrix algebras: $1-x^2\le-\ln x^2\le-2\ln y\le H(T\rho)-H(\rho)$ | `proved`; known in substance (§5.6) | OZ2-4 |
| Lemma 5.3, Corollary B1 | Variant: if the entropy gain is $\ge0$ (in particular for unital $T$) the printed inequality holds under reading R1 ($\mathrm{Tr}$-density, $\mathrm{Tr}$-norm, $\mathrm{Tr}$-entropy) in either base, and in natural-log units with 1 in place of 4 | `proved` | OZ2-11 |
| Corollary B2 | Under R6 with natural log and convention F (equally A, A⁺, N and B′) the printed inequality holds for all square CPTP maps and all $\tau$-preserving CP maps | `proved` | OZ2-10 |
| Proposition 3.5 | Under variant B, with $\tau$-densities, $\mathrm{Tr}$-norm and natural log (R5-ln = R6-ln), the printed inequality holds for all $\mathrm{Tr}$-preserving CP maps of any sizes | `proved` | OZ2-10 |
| Proposition 5.7 | The unital variant under each of the 16 readings; in fixed dimension under R2: natural log true for each $d\le4$, false for $d\ge5$; base 2 true for each $d\le5$, false for $d\ge7$ | `proved`; the failures under R2 are `formalized`; R2, base 2, $d=6$: `open` | OZ2-11 |
| Theorem C | $c=1$ is the only constant for which $1-x^2\le c(H(T\rho)-H(\rho))$ holds for all CPTP maps in all dimensions (a variant: a free constant $c$ in place of the printed 4, for square maps, unnormalized trace and natural log; not a verdict on the printed question; U(4) is the printed inequality under R1-ln restricted to square maps) | `proved` | OZ2-5 |
| Remarks 6.1, 6.2 | (Same scope as Theorem C: a free constant $c$ in place of the printed 4; not a verdict on the printed question.) Fixed dimension: $c^{-}(d)=1$ for every $d\ge2$ (amplitude damping, limit argument); $c^{+}(d)$ is `open`; findings at $d=3$ | $c^{-}(d)=1$: `proved` (OZ2-7); $d=3$ findings `numerical`, `heuristic` (OZ2-7); Remark 6.2 `proved` (OZ2-8) | OZ2-7, OZ2-8 |
| Propositions 2.2, 7.1–7.3, 7.2′, Lemma 7.4 | What the list of readings covers; readings outside it: other logarithm bases with the two Hilbert–Schmidt norms (every cell of the 8 normalizations × 3 classes × every base $b>1$ decided under convention F, Proposition 7.1, and under A, A⁺, N, B, B′, B″, B‴, Proposition 7.3); the spectral norm: for the bases $e$ and 2 decided, negative for every class, under every convention and variant definition (Proposition 7.2); for every other base $b>1$ decided except the cells that Proposition 7.2′ (4) lists as not decided in this version ($\tau$-densities, $e^2\le b<e^4$, under F, A, A⁺, N with $\tau$-entropy and under B, B′; and under B the class (S-Tr) for $e^2\le b\le2^{16/3}$); some decided cells are positive (at $b=e^4$). Infinite dimension (§2.4 item 4 (a)): with both sides infinite-dimensional, of the eight Hilbert–Schmidt normalizations only R1 exists, and of the spectral-norm readings only S($\mathrm{Tr}$, $\mathrm{Tr}$, $b$); with one infinite-dimensional side also R3 (infinite source) or R5 and S($\tau$, $\mathrm{Tr}$, $b$) (infinite target); the decided cells are listed there. Also not decided here (`open`): R1 with an infinite-dimensional side at $b=e^4$ (under F, A, N, B, and with source $M_n$ also under A⁺); with source $M_n$ and an infinite-dimensional target, R5 for $2^{8/3}\le b\le2^8$ under F and for $2^{4/3}\le b\le2^8$ under B, and S($\tau$, $\mathrm{Tr}$, $b$) under B for $e^2\le b\le2^{16/3}$; with an infinite-dimensional source, every verdict under F, A, N, B in the map-level treatment of undefined terms; and the meanings that §2.4 items 3 (a), 3 (b), 4 (c), 4 (d) and 7 leave undecided | Propositions 2.2, 7.1, 7.3, 7.2′, Lemma 7.4: `proved` (the scalar facts of Proposition 7.2′ checked exactly by one implementation, `cert/r3/20261129T005235Z/r3_exact_check.out`, not certified); the cells of Proposition 7.2′ (4): `open` (not decided in this version); the items of §2.4 named in the previous column: `open`; the decided cells of §2.4 item 4 (a) (infinite dimension, both sides or one side): `proved`; the finite witnesses of Proposition 7.1 items 1, 4–6 that pair N48 checks: `certified` (`cert/CERT.md` §2b; item 5 (S-Tr) for $n=2,\dots,5$ only); the finite witnesses of Proposition 7.1 added after R2: `certified` (pair N9, `cert/CERT.md` §8; item 5 (S-τ) for $T_3$, $T_4$ only, item 6 (S-τ) for $n=2,4,16$ only; the general families `proved`); the finite witnesses of Proposition 7.3: `certified` (pair N9, items N9 (a), (b), (g) and the supplementary rows of `cert/CERT.md` §8 (g)); Proposition 7.2 under F: `certified` (`cert/out/oz2_n12.out`, `cert/out/oz2_n12_x.out`; `cert/CERT.md` §2a); its square witnesses under N, B, B′, B″, B‴: `certified` (pair N9, item N9 (f)); under A and A⁺ the values are those of F (`certified`, pair N12), the identification `proved` | OZ2-12 |
| Remark 3.2 | Under R6 with natural log and convention F, a second non-square witness, with target $M_2$ ($T(\varphi)$ is not a density matrix of the reading; under A, N, B, B′, B″, B‴ it is not a witness; under A⁺ the map counts as a counterexample because $H(T\varphi)$ is undefined, not through a value of $D$) | `certified` for convention F (`cert/out/oz2_n12.out`, `cert/out/oz2_n12_x.out`; `cert/CERT.md` §2a); values under B and B′: `certified` (pair N48); under B″ ($G=0$, $D=2$) and B‴ ($G=3\ln3-2\ln2$, $D=2-8\ln2+12\ln3$): `certified` (pair N9, optional item; `cert/CERT.md` §8); under A, A⁺ and N: `proved`; `numerical` (`prover/sanity.log` (4a)) | OZ2-13 |

## 1. The printed statement

Source: Oberwolfach Report 22/2018, *Interactions between Operator Space Theory and Quantum Probability with Applications to Quantum Information*, Oberwolfach Rep. 15 (2018), no. 2, section "Open Problems", item (5), part (ii), N. Ozawa, printed p. 1373 ([DOI 10.4171/OWR/2018/22](https://doi.org/10.4171/OWR/2018/22), [EMS PDF](https://ems.press/content/serial-article-files/46743)). The text below is the glyph-level reading recorded in [GATE.md](GATE.md), row 1 (2026-11-28); there is one printed version. It was confirmed at glyph level, from the page content stream of the same PDF, by the review of round R5 (2026-11-29; `reviews/R5-adversary.md`, "Checks run", item "Quotation"; dated note in [GATE.md](GATE.md)).

> (ii) Let $T$ be a CPTP map. Is it true that
>
> ```math
> 1-\lVert T(\varphi^{1/2})\rVert_2^2\le 4\bigl(H(T(\varphi))-H(\varphi)\bigr)
> ```
>
> for every density matrix $\varphi$?

$H$ is "the von Neumann entropy", introduced in part (i) of the same item. The source prints the TeX `\phi` glyph; we write $\varphi$. The source fixes nothing else: no logarithm base, no normalization of the trace, no matrix sizes.

Status of this transcription: it is a reading of the source, not a computation ([GATE.md](GATE.md) row 1).

## 2. Conventions and readings

### 2.1 Notation

- $M_k$ is the algebra of $k\times k$ complex matrices, $I_k$ its unit, $E_{ij}$ its matrix units (indices from 0). $\mathrm{Tr}$ is the unnormalized trace and $\tau_k=\mathrm{Tr}/k$ the normalized trace on $M_k$. $M_1=\mathbb C$.
- $P_r=E_{00}+\dots+E_{r-1,r-1}$ is a projection of rank $r$ in $M_d$ ($1\le r\le d$).
- For $X\ge0$ with spectral decomposition $X=\sum_i\lambda_i\lvert v_i\rangle\langle v_i\rvert$ and a function $f$ on $[0,\infty)$, $f(X)=\sum_if(\lambda_i)\lvert v_i\rangle\langle v_i\rvert$. $X^{1/2}$ is the positive square root.
- $\ln$ is the natural logarithm. $\eta(t)=-t\ln t$ for $t>0$ and $\eta(0)=0$; $\eta$ is continuous and concave on $[0,\infty)$.
- A linear map $T:M_n\to M_m$ is **completely positive (CP)** if $T\otimes\mathrm{id}_{M_k}$ is positive for every $k$; equivalently $T(X)=\sum_iK_iXK_i^{\ast}$ for finitely many $m\times n$ matrices $K_i$ (Kraus form; e.g. [Tomamichel, arXiv:1504.00233v5](https://arxiv.org/abs/1504.00233), §2.6.4). $T$ is **$\mathrm{Tr}$-preserving** if $\mathrm{Tr} T(X)=\mathrm{Tr}X$ for all $X$, i.e. $\sum_iK_i^{\ast}K_i=I_n$; **$\tau$-preserving** if $\tau_m(T(X))=\tau_n(X)$ for all $X$; **unital** if $n=m$ and $T(I)=I$. For $n=m$ the two notions of trace preservation coincide.
- For a density matrix in the usual sense ($\rho\ge0$, $\mathrm{Tr}\rho=1$) we write $H(\rho)=\mathrm{Tr} \eta(\rho)$.
- *Names (added after review round R4).* F, A, A⁺ and N are **conventions** for the value of $H$ at a matrix that is not a density matrix of the reading; B, B′, B″, B‴ are **variant definitions** of $H$ (§2.2). "Proposition A′" (§3.4) is a numbered statement, not a convention; the strict convention was called A′ before review round R4 and is now A⁺. The letter S occurs in two unrelated names: (S-sq), (S-Tr), (S-τ) are the classes of maps of §2.3, and S(density, entropy, $b$) is a spectral-norm reading (§7.2; the notation of `cert/CERT.md` §8 and of the archived N9 outputs, which are not renamed). The statement of Theorem C is called U($c$); it was called S($c$) before review round R4 (corrected after review round R5: this sentence printed U($c$) twice).

### 2.2 The printed symbols and the 16 readings

The printed sentence contains five terms that need a definition. Each has a textbook definition with a free convention: which trace is used, and for the entropy also the base of the logarithm. The entropy has one more free choice: how $H$ is evaluated at $T(\varphi)$, which need not be a density matrix of the reading. It is fixed at the end of this subsection (conventions F, A, A⁺, N, and the variant definitions B, B′, B″, B‴).

| Printed term | Definition used | Free convention | Parameter |
| --- | --- | --- | --- |
| "density matrix" $\varphi$ in $M_n$ | $\varphi\ge0$ with trace one | the trace: $\mathrm{Tr}\varphi=1$, or $\tau_n(\varphi)=1$ (that is, $\mathrm{Tr}\varphi=n$) | $s_n\in\lbrace1,n\rbrace$, $\mathrm{Tr}\varphi=s_n$ |
| $\varphi^{1/2}$ | positive square root | none | — |
| $\lVert Y\rVert_2$ for $Y\in M_m$ | $(\mathrm{trace}(Y^{\ast}Y))^{1/2}$ | the trace: $\mathrm{Tr}$ or $\tau_m$ | $\kappa_m\in\lbrace1,1/m\rbrace$, $\lVert Y\rVert_2^2=\kappa_m\mathrm{Tr}(Y^{\ast}Y)$ |
| $H(X)$ for $X\ge0$ in $M_k$ | $-\mathrm{trace}(X\log X)$ | the trace ($\mathrm{Tr}$ or $\tau_k$, the same type at both occurrences of $H$), and the base $b$ of the logarithm | $\theta_k\in\lbrace1,1/k\rbrace$, $b\in\lbrace e,2\rbrace$, $H(X)=\theta_k\mathrm{Tr} \eta(X)/\ln b$ |
| "CPTP map" $T$ | completely positive and trace preserving, $T:M_n\to M_m$ | whether $n\ne m$ is admitted, and which trace is preserved when $n\ne m$ | §2.3 |

The eight choices of (density, norm, entropy) are named as follows.

| Reading | density | norm | entropy |
| --- | --- | --- | --- |
| R1 | $\mathrm{Tr}$ | $\mathrm{Tr}$ | $\mathrm{Tr}$ |
| R2 | $\mathrm{Tr}$ | $\mathrm{Tr}$ | $\tau$ |
| R3 | $\mathrm{Tr}$ | $\tau$ | $\mathrm{Tr}$ |
| R4 | $\mathrm{Tr}$ | $\tau$ | $\tau$ |
| R5 | $\tau$ | $\mathrm{Tr}$ | $\mathrm{Tr}$ |
| R6 | $\tau$ | $\mathrm{Tr}$ | $\tau$ |
| R7 | $\tau$ | $\tau$ | $\mathrm{Tr}$ |
| R8 | $\tau$ | $\tau$ | $\tau$ |

A **reading** is a pair (R$j$, $b$) with $j\in\lbrace1,\dots,8\rbrace$ and $b\in\lbrace e,2\rbrace$; we write R$j$-ln and R$j$-log2. There are 16. R1 uses the unnormalized trace throughout and R8 the normalized trace throughout; the other six mix them.

**Definition 2.1 (the quantities of a reading).** Fix a reading, a positive linear map $T:M_n\to M_m$, and $\varphi\ge0$ in $M_n$ with $\mathrm{Tr}\varphi=s_n$. Since $T$ is positive, $T(\varphi^{1/2})$ and $T(\varphi)$ are positive semidefinite. Put

```math
\mathrm{LHS}=1-\kappa_m\mathrm{Tr}\bigl[T(\varphi^{1/2})^2\bigr],\qquad
G=\theta_m\mathrm{Tr}\,\eta(T(\varphi))-\theta_n\mathrm{Tr}\,\eta(\varphi),\qquad
\mathrm{RHS}=\frac{4G}{\ln b},\qquad D=\mathrm{RHS}-\mathrm{LHS}.
```

$G$ is the entropy gain of the reading in natural-log units. The printed inequality for $(T,\varphi)$ under the reading is $D\ge0$. The printed question **has a negative answer under the reading** if some admitted $T$ and some density matrix $\varphi$ have $D<0$, and a **positive answer** if $D\ge0$ for all of them.

**The value of $H$ at $T(\varphi)$.** If $T$ preserves the trace of the reading's densities, $T(\varphi)$ is a density matrix of the reading. Otherwise it is not: for instance, if $T:M_n\to M_m$ preserves $\mathrm{Tr}$, $n\ne m$, and $\tau_n(\varphi)=1$, then $\tau_m(T\varphi)=n/m\ne1$. The source introduces $H(\varphi)$ in part (i) as "the von Neumann entropy of $\varphi$" and gives no formula. Write $\omega_X=X/\mathrm{Tr}X$ for $X\ge0$, $X\ne0$, and $H_1(\omega)=\mathrm{Tr} \eta(\omega)$ for the von Neumann entropy (natural log) of a density matrix $\omega$ in the usual sense.

*Conventions for the value of $H$ at a matrix that is not a density matrix of the reading.* These four agree with the reading's formula $\theta_k\mathrm{Tr} \eta(X)/\ln b$ whenever $X$ is a density matrix of the reading.

- **F (formula).** $H(X)=\theta_k\mathrm{Tr} \eta(X)/\ln b$ for every $X\ge0$. This is Definition 2.1, and it is the convention of Theorem A, of §§4–7 unless stated otherwise, of the certificate and of the Lean files.
- **A (domain).** $H$ is defined only on density matrices of the reading, by the same formula. A map is admitted only if $T(\varphi)$ is a density matrix of the reading for every density matrix $\varphi$ of the reading; for any other map of the class some instance of the printed inequality contains an undefined term, and the map is not an instance of the question. Lemma 3.3 identifies the admitted maps.
- **A⁺ (the strict form of A; called A′ before review round R4, renamed so that it is not confused with Proposition A′).** $H$ is defined as in A, but a map for which some instance of the printed inequality contains an undefined term is not set aside: that instance is not a true inequality, so the map is a counterexample. Hence every class that contains a map not preserving the reading's density normalization is negative under A⁺, and on the maps that A admits A⁺ equals A, hence F. (Added after review round R3, line-by-line referee item 2; decided in §3.6 and §7.)
- **N (the reading's entropy of the represented state).** $H(X)=\theta_k\mathrm{Tr} \eta(s_k\omega_X)/\ln b$ on $M_k$: the reading's formula applied to the density matrix of the reading, $s_k\omega_X$, that represents the same state as $X$. By the scaling identity of Lemma 2.3, $\theta_k\mathrm{Tr} \eta(s_k\omega)=\theta_ks_k\bigl(H_1(\omega)-\ln s_k\bigr)$.

*Variant definitions of $H$.* Each of the following assigns to $X$ the entropy of the state $\omega_X$ in **one fixed** (density, entropy) normalization, whatever the label of the reading. Each agrees with the reading's formula on density matrices of the reading only for the two labels whose (density, entropy) columns are that pair; for the other six labels it changes $H$ also at density matrices, so it is a different definition of $H$, not a rule for non-densities. They are labelled variants, decided in §3.6.

| Variant | $H(X)$ on $M_k$, times $\ln b$ | (density, entropy) | agrees with the reading's formula on all its density matrices (all $k$) exactly for | equals N for |
| --- | --- | --- | --- | --- |
| B | $\mathrm{Tr} \eta(\omega_X)=H_1(\omega_X)$ | ($\mathrm{Tr}$, $\mathrm{Tr}$) | R1, R3 | R1, R3 |
| B″ | $\tfrac1k\mathrm{Tr} \eta(\omega_X)=\tfrac1kH_1(\omega_X)$ | ($\mathrm{Tr}$, $\tau$) | R2, R4 | R2, R4 |
| B‴ | $\mathrm{Tr} \eta(k\omega_X)=k\bigl(H_1(\omega_X)-\ln k\bigr)$ | ($\tau$, $\mathrm{Tr}$) | R5, R7 | R5, R7 |
| B′ | $\tfrac1k\mathrm{Tr} \eta(k\omega_X)=H_1(\omega_X)-\ln k$ | ($\tau$, $\tau$) | R6, R8 | R6, R8 |

For example, under R2 at $X=I_2/2$ (a density matrix of the reading) the reading's formula gives $\tfrac12\ln2/\ln b$ and B gives $\ln2/\ln b$. Under each variant the entropy column of the table above plays no role, so R1 and R2, R3 and R4, R5 and R6, R7 and R8 give the same inequality. N is the rule that, label by label, picks the variant of the matching row. Since the verdict at a label depends only on which of the four variants is used there, the four variants also decide every other rule that assigns one of them to each label. (Before review round R2 this paragraph said that B and B′ agree with F on density matrices of the reading; that is false except at the labels in the fourth column, and N was missing.)

In each case $T(\varphi)\ne0$, because $T$ preserves $\mathrm{Tr}$ or $\tau$ and $\mathrm{Tr}\varphi>0$. The quantities LHS and $D=4G/\ln b-\mathrm{LHS}$ are as in Definition 2.1, with $G$ the difference of the two values of $H$ (in natural-log units). Convention F is the default; §3.6 decides the printed question under A, A⁺, N, B, B′, B″ and B‴.

### 2.3 Maps between different sizes

The printed sentence does not say that $T$ maps a matrix algebra to itself. Three classes of maps are considered.

- **(S-sq)** square maps only: $T:M_d\to M_d$, CP and trace preserving.
- **(S-Tr)** $T:M_n\to M_m$ with any $n,m\ge1$, CP and $\mathrm{Tr}$-preserving.
- **(S-τ)** $T:M_n\to M_m$ with any $n,m\ge1$, CP and $\tau$-preserving.

(S-sq) is contained in both others. A verdict "negative" obtained with a square witness holds for all three classes.

### 2.4 What the list covers

**Proposition 2.2 (coverage; `proved`; claim OZ2-12).** Give each printed term the definition in the second column of the first table of §2.2, with every occurrence of "trace" equal to $\mathrm{Tr}$ or to the normalized trace $\tau$ of the algebra concerned (the same type for both entropies), the logarithm natural or to base 2, $H$ evaluated at $T(\varphi)$ by convention F, and the admitted maps one of (S-sq), (S-Tr), (S-τ). Then the printed inequality is the inequality $D\ge0$ of exactly one of the 16 readings. With convention A, A⁺ or N, or with one of the variant definitions B, B′, B″, B‴, in place of F, the same 16 labels apply, with the inequality of §2.2 for that choice.

*Proof.* The density normalization, the norm and the entropy each offer the two choices of trace, independently, and the logarithm two bases: $2\cdot2\cdot2\cdot2=16$ combinations, which are the pairs (R$j$, $b$) by the two tables of §2.2. Definition 2.1 writes out the inequality for each under F, and the end of §2.2 under A, A⁺, N, B, B′, B″, B‴. ∎

This is a statement of what the enumeration covers. It is not a claim that no other meaning can be given to the printed symbols. The following are **outside** the list of 16 readings with convention F.

1. Logarithm bases other than $e$ and 2, with the two Hilbert–Schmidt norms of §2.2. Decided in §7.1 for every base, every normalization and every class: under convention F by Proposition 7.1, and under A, A⁺, N, B, B′, B″, B‴ by Proposition 7.3. No cell is left open for maps between matrix algebras. (Other bases with the spectral norm are item 2; infinite dimension is item 4 (a).)
2. $\lVert\cdot\rVert_2$ read as the spectral norm (largest singular value), a notation used in numerical linear algebra; the readings are S(density, entropy, $b$) (§7.2). For the bases $e$ and 2: decided in §7.2 by Proposition 7.2, negative for every class under convention F (`certified`) and under A, A⁺, N, B, B′, B″, B‴ (the square witnesses under N, B, B′, B″, B‴: `certified`, pair N9, §9 item N9 (f); under A and A⁺ the values are those of F, the identification `proved`). For every other base $b>1$: Proposition 7.2′ (`proved`). It decides every cell except those listed in its item 4, which are **not decided in this version** (`open`): with $\tau$-densities and $e^2\le b<e^4$, S($\tau$, $\tau$, $b$) under F, A, A⁺, N and S($\tau$, ·, $b$) under B, B′ (the classes listed there), and under B the class (S-Tr) for $e^2\le b\le2^{16/3}$. Some decided cells are positive (given Theorem B), for example S($\tau$, $\tau$, $e^4$) under F, A, A⁺, N for (S-sq) and (S-τ); Proposition 7.2′ gives every cell.
3. (a) Traces with normalizations other than $\mathrm{Tr}$ and $\tau$ (other positive multiples of $\mathrm{Tr}$ on $M_k$). The definitions of density matrix, Hilbert–Schmidt norm and von Neumann entropy in the sources we use (Tomamichel, arXiv:1504.00233v5, and the operator-algebra convention of a tracial state) use $\mathrm{Tr}$ or $\tau$; we know of no source that uses another multiple for these terms. They are therefore not counted as readings. This is a statement about the sources we know, not about the author's intent, and nothing is decided for them (`open`: not decided here). (b) Different types of trace for $H(T\varphi)$ and $H(\varphi)$. $H$ is printed as one symbol, so one rule must give both values. A rule that chooses the trace by the position of the argument (output or input) is not one function: for a square map it would give two values to the same matrix of the same algebra. A rule that chooses by the algebra must name a trace for every $M_k$; the two uniform rules ($\mathrm{Tr}$ on every $M_k$, $\tau$ on every $M_k$) are the readings, and a rule that changes type with $k$ is excluded by (a)'s reason (no source uses it). Not counted as readings; nothing is decided for them (`open`: not decided here).
4. Algebras other than full matrix algebras $M_n$. (a) Infinite dimension, $B(\mathcal H)$ with $\dim\mathcal H=\infty$: there is no normalized trace (write $\mathcal H=\mathcal H_1\oplus\mathcal H_2$ with both summands of the same dimension as $\mathcal H$, and let $P$, $Q$ be the projections onto them, so $I=P+Q$; then $P=VV^{\ast}$ and $Q=WW^{\ast}$ for isometries $V$, $W$ of $\mathcal H$ onto $\mathcal H_1$, $\mathcal H_2$, with $V^{\ast}V=W^{\ast}W=I$, so a tracial state $\tau$ would satisfy $\tau(I)=\tau(P)+\tau(Q)=\tau(V^{\ast}V)+\tau(W^{\ast}W)=2\tau(I)$, which is impossible as $\tau(I)=1$), so, when the source and the target of $T$ are both infinite-dimensional, of the 16 readings of §2.2 only the $\mathrm{Tr}$ readings R1-ln and R1-log2 exist (maps with one infinite-dimensional side: end of this item). Both are negative (`proved`): $T(X)=\mathrm{Tr}(X)\lvert e_0\rangle\langle e_0\rvert$ on trace-class operators (Kraus operators $\lvert e_0\rangle\langle e_j\rvert$, $j\ge0$; $\sum_j\lvert e_j\rangle\langle e_0\vert e_0\rangle\langle e_j\rvert=I$ strongly) at $\varphi=P/2$, $P$ a rank-two projection onto $\mathrm{span}(e_0,e_1)$, gives the numbers of Proposition A′ (1): $\mathrm{LHS}=-1$, $G=-\ln2$, $D=1-4\ln2$, resp. $-3$; the computation takes place in $\mathrm{span}(e_0,e_1)$. *Other bases and the spectral norm (added after review round R3).* In infinite dimension $\mathrm{Tr}$-preserving maps send density matrices to density matrices, so on the instances whose terms are all defined (see below) F, A, A⁺, N and B coincide at R1, and B′, B″, B‴ (which use $\tau_k$ or $\ln k$) are not defined. For a base $b\ne e^4$, R1 is negative (`proved`): the square witnesses of Proposition 7.1 item 4 (Theorem C items 2 and 3 on $M_d$) extend to $\mathcal H$ as $X\mapsto T_d(PXP)+\mathrm{Tr}((I-P)X)\lvert e_0\rangle\langle e_0\rvert$, with $P$ the projection onto $\mathrm{span}(e_0,\dots,e_{d-1})$ and $T_d$ the witness on $M_d$ (Kraus operators $K_iP$ and $\lvert e_0\rangle\langle e_j\rvert$, $j\ge d$; $\mathrm{Tr}$-preserving), and give the same values at inputs supported in $P\mathcal H$. *Undefined terms (added after review round R4, adversarial referee item 4).* In infinite dimension two terms of the printed inequality can be undefined for a density matrix $\varphi$: the gain $H(T\varphi)-H(\varphi)$ when both entropies are $+\infty$, and $T(\varphi^{1/2})$ when $\varphi^{1/2}$ is not trace class and $T$ is given on trace-class operators only. Example: let $\varphi$ be diagonal with eigenvalues $p_k=C/(k(\ln k)^2)$, $k\ge2$, where $C$ normalizes ($\sum_k1/(k(\ln k)^2)<\infty$ by comparison with $\int dx/(x(\ln x)^2)=-1/\ln x$). Then $H(\varphi)=\sum_kp_k(\ln k+2\ln\ln k-\ln C)=+\infty$: $\sum_kp_k\ln k=C\sum_k1/(k\ln k)=\infty$ (comparison with $\int dx/(x\ln x)=\ln\ln x$), $\ln\ln k>0$ for $k\ge3$ ($\ln3>1$ by F1), and the other terms are finite. So for $T=\mathrm{id}$ the gain is $\infty-\infty$. Also $\mathrm{Tr} \varphi^{1/2}=\infty$ (as $-t\ln t\le\tfrac2et^{1/2}$ on $(0,1]$, a finite $\sum_kp_k^{1/2}$ would give a finite $H(\varphi)$), so $T(\varphi^{1/2})$ is not defined for the map $T(X)=\mathrm{Tr}(X)\lvert e_0\rangle\langle e_0\rvert$ above. These instances are read as follows. Under A⁺, by its definition in §2.2, an instance with an undefined term is not a true inequality, so the map is a counterexample: under A⁺, R1 with both sides infinite-dimensional is **negative for every base $b>1$**, including $b=e^4$ (the identity at this $\varphi$; `proved`). Under F, A, N and B two treatments of such an instance are possible (both named after review round R5, line-by-line referee item 1). *Instance-level treatment:* the instance has no truth value and is set aside, and the statement is read on the instances in which every term is defined (an infinite but defined value, such as $H(T\varphi)=+\infty$ with $H(\varphi)<\infty$, is read in the extended reals). *Map-level treatment:* a map is set aside when some instance of the printed inequality contains an undefined term; this is the principle that §2.2 states in the definition of A ("for any other map of the class some instance of the printed inequality contains an undefined term, and the map is not an instance of the question"). Every negative witness of part (a) has all its terms finite at the input used, so its verdict holds under A⁺ and under the instance-level treatment. Under the map-level treatment, the verdicts of part (a) under F, A, N and B for maps with an infinite-dimensional source are **not decided here** (`open`): each witness with an infinite-dimensional source has an instance with an undefined term at the $\varphi$ above (the identity: gain $\infty-\infty$; $X\mapsto\mathrm{Tr}(X)\lvert e_0\rangle\langle e_0\rvert$, $X\mapsto T_d(PXP)+\mathrm{Tr}((I-P)X)\lvert e_0\rangle\langle e_0\rvert$ and the maps into $M_m$ below: $T(\varphi^{1/2})$ undefined, since $\mathrm{Tr}((I-P)\varphi^{1/2})=\mathrm{Tr} \varphi^{1/2}-\mathrm{Tr}(P\varphi^{1/2})=\infty$). The rest of part (a) uses the instance-level treatment for F, A, N and B unless it says otherwise. At $b=e^4$, R1 with both sides infinite-dimensional under F, A, N and B is **not decided here** (`open`): the positive argument of Proposition 7.1 item 4 is Theorem B, which is proved here for matrix algebras only. The spectral-norm reading S($\mathrm{Tr}$, $\mathrm{Tr}$, $b$) is negative for every $b>1$ (`proved`): the identity at $\varphi=P/2$ has $\mathrm{LHS}=1-\lVert P/2^{1/2}\rVert_{\mathrm{op}}^2=\tfrac12$ and gain 0. *One infinite-dimensional side (added after review round R5, adversarial referee item 1).* For $T$ from the trace-class operators on $\mathcal H$ to $M_m$, or from $M_n$ to the trace-class operators on $\mathcal K$ ($\dim\mathcal H=\dim\mathcal K=\infty$), the normalized trace exists on the finite side only. So the entropy uses $\mathrm{Tr}$ (one type at both occurrences), the maps are $\mathrm{Tr}$-preserving (there are no square maps, and $\tau$-preservation is not defined), and N, B′, B″, B‴ are not defined wherever they need $\tau$ or $\ln k$ on the infinite side. The witnesses are maps of §3–§7: with an infinite source, composed with the compression $X\mapsto PXP$ onto $B(P\mathcal H)=M_d$ plus $\mathrm{Tr}((I-P)X)E_{00}$, as above; with an infinite target, viewed as maps into the trace-class operators on $\mathcal K$ through $M_d=B(P\mathcal K)$, $P$ the projection onto $\mathrm{span}(e_0,\dots,e_{d-1})$. At inputs supported in $P\mathcal H$ their values are those of the cited finite pairs. All cells below are `proved` unless labelled `open`.
   - *Infinite source, target $M_m$.* Densities use $\mathrm{Tr}$, and the norm $\mathrm{Tr}$ or $\tau_m$: the readings R1 and R3 (every base $b>1$) and S($\mathrm{Tr}$, $\mathrm{Tr}$, $b$). $T$ preserves $\mathrm{Tr}$, so $T(\varphi)$ is a density matrix of the reading, and F, A, N, B coincide on the instances whose terms are all defined. R3: negative for every $b>1$ ($X\mapsto\mathrm{Tr}(X)E_{00}$ into $M_2$ at $\varphi=P/2$, $P$ of rank two: the values of the `repl` row R3 of Table A, $\mathrm{LHS}=0$, $G=-\ln2$, $D_b=-4\ln2/\ln b$). R1: negative for every $b\ne e^4$ (the square witnesses of Proposition 7.1 item 4, extended as above with target $M_d$); at $b=e^4$ **not decided here** (`open`), for the reason given above. S($\mathrm{Tr}$, $\mathrm{Tr}$, $b$): negative for every $b>1$ ($X\mapsto PXP+\mathrm{Tr}((I-P)X)E_{00}$ into $M_2$, $P$ of rank two, at $\varphi=P/2$: the values of Proposition 7.2′ item 1, $D_b=-\tfrac12$). Under A⁺ every reading here is negative for every base ($X\mapsto\mathrm{Tr}(X)E_{00}$ at the $\varphi$ of the paragraph on undefined terms, where $T(\varphi^{1/2})$ is undefined). Under the map-level treatment these cells are not decided here (`open`, as stated above).
   - *Source $M_n$, infinite target.* The norm uses $\mathrm{Tr}$, and densities $\mathrm{Tr}$ (R1, S($\mathrm{Tr}$, $\mathrm{Tr}$, $b$)) or $\tau_n$ (R5, S($\tau$, $\mathrm{Tr}$, $b$)). Each witness below has a finite-dimensional source and range, so none of its instances has an undefined term, and its verdict holds under both treatments. R1: negative for every $b\ne e^4$ under F, A, A⁺, N, B (the square witnesses of Proposition 7.1 item 4, which map density matrices of the reading to density matrices of the reading); at $b=e^4$ **not decided here** (`open`) under each of these choices. S($\mathrm{Tr}$, $\mathrm{Tr}$, $b$): negative for every $b>1$ under F, A, A⁺, N, B (the identity on $M_2$ at $I_2/2$, Proposition 7.2′ item 1). R5 and S($\tau$, $\mathrm{Tr}$, $b$): $T(\varphi)$ has trace $n$ and the target has no normalized trace, so $H(T\varphi)$ has no value under A; under A no map is admitted, and by Definition 2.1 read exactly the answer is positive only vacuously (no inequality is checked); under A⁺ the answer is negative for every base; N, B′, B″, B‴ are not defined. Under F: R5 is negative for $b<2^{8/3}$ (`repl` at $I_2$, the values of Table A, R5: $D_b=3-8\ln2/\ln b$) and for $b>2^8$ ($T(1)=I_2/2$ at $\varphi=1$, Proposition 7.1 item 6: $D_b=4\ln2/\ln b-\tfrac12$), and **not decided here** (`open`) for $2^{8/3}\le b\le2^8$, because the positive argument of Proposition 7.1 item 6 is Theorem B, proved here for matrix algebras only; S($\tau$, $\mathrm{Tr}$, $b$) is negative for every $b>1$ (the replacement channels $R_d$ of Proposition 7.2′ item 2 (a)). Under B: R5 is negative for $b<2^{4/3}$ (`repl` at $I_2$ under B, §3.6: $\mathrm{LHS}=-3$, $G=-\ln2$, $D_b=3-4\ln2/\ln b$) and for $b>2^8$ ($T(1)=I_2/2$, B gain $\ln2$), and **not decided here** (`open`) for $2^{4/3}\le b\le2^8$; S($\tau$, $\mathrm{Tr}$, $b$) is negative for $b<e^2$ (the replacement channels onto $P_k/k$ of Proposition 7.2′ item 3 (a)) and for $b>2^{16/3}$ ($T(1)=I_2/2$, Proposition 7.2′ item 3 (c)), and **not decided here** (`open`) for $e^2\le b\le2^{16/3}$.

   (b) Finite direct sums $\mathcal A=\bigoplus_iM_{k_i}\subset M_K$ ($K=\sum_ik_i$) with the canonical trace (the restriction of $\mathrm{Tr}$ on $M_K$) and its normalization (the restriction of $\tau_K$): every verdict of Theorem A, of §3.6 and of §7 (Propositions 7.1, 7.2, 7.2′, 7.3) is unchanged, and the cells left undecided there stay undecided in the same way (`proved`). The negative witnesses live on full matrix algebras $M_k$ (for Theorem A on $M_1$ and $M_2$), which are admitted. For a positive verdict, let $T:\mathcal A\to\mathcal B\subset M_L$ be in the class and $E:M_K\to\mathcal A$ the pinching onto the diagonal blocks (CP, unital, $\mathrm{Tr}$- and $\tau$-preserving); $T\circ E:M_K\to M_L$ is in the same class, and for $\varphi\in\mathcal A$ it has the same $T(\varphi^{1/2})$, $T(\varphi)$, densities, norms and entropies, because these are computed by the same traces and eigenvalues in $\mathcal A$ and in $M_K$. So the positive verdict for maps between full matrix algebras gives it for $(T,\varphi)$. The argument uses only $T(\varphi^{1/2})$, $T(\varphi)$ and the traces, so it applies to every base and to the spectral norm. Conversely a witness among direct sums gives, through $T\circ E$, a witness among full matrix algebras with the same values; so a cell undecided for full matrix algebras is undecided in the same way for direct sums. (c) Direct sums with other weighted traces: not counted as readings, since "density matrix" names an element of a full matrix algebra; nothing is decided (`open`: not decided here). (d) *(Added after review round R4, third referee item 2.)* General finite von Neumann algebras with a faithful normal tracial state (for example II$_1$ factors, or $L^\infty$ of a probability space), and non-tracial settings (algebras without a tracial state, or a non-tracial reference state in place of the trace): not counted as readings, for the reason of (c); nothing is decided (`open`: not decided here). A finite probability space with the uniform measure is the case $k_i=1$ of (b); with other weights it falls under (c). The list (a)–(d) is not claimed to be complete; any other algebra is likewise not decided here.
5. Restrictions on $T$ beyond "CPTP" (for instance unital maps). These change the question; they are the variant of §5.
6. The conventions A, A⁺ and N for the value of $H$ at a non-density, and the variant definitions B, B′, B″, B‴ of $H$ (§2.2). Decided in §3.6 (Proposition 3.4), in §7.1 for other bases (Proposition 7.3) and in §7.2 for the spectral norm (Proposition 7.2 for the bases $e$ and 2; Proposition 7.2′ for the other bases, with the cells not decided in this version listed in its item 4).
7. *The quantifier over $T$ (added after review round R4, third referee item 1).* The printed sentence is "Let $T$ be a CPTP map. Is it true that [the inequality] for every density matrix $\varphi$?". Definition 2.1 reads it as a question about every admitted $T$ and every $\varphi$: the answer is negative if some admitted $T$ and some $\varphi$ have $D<0$. Read per map, it asks, for each fixed $T$, whether $D\ge0$ for every $\varphi$; the answer is then a property of $T$. Under that reading this file decides particular maps and classes only: the answer is negative for each witness named here (for example `repl` under the 15 readings of Theorem A (a)); it is positive for every unital CPTP map on $M_d$ under R1 in both bases (Corollary B1) and under the other readings where Proposition 5.7 says the unital variant is true; and it is positive for every map of a class in each positive cell of §3.6 and §7 (for example every square and every $\tau$-preserving map under R6-ln with convention F, Corollary B2). Which maps have a positive answer in general is **not decided here** (`open`). The per-map answer is not a verdict in the sense of Definition 2.1.

### 2.5 Scaling for square maps

**Lemma 2.3 (`proved`).** Let $T:M_d\to M_d$ be positive and $\mathrm{Tr}$-preserving, let $\rho\ge0$ with $\mathrm{Tr}\rho=1$, and put

```math
x^2=\mathrm{Tr}\bigl[T(\rho^{1/2})^2\bigr],\qquad g=H(T\rho)-H(\rho).
```

Under the reading with parameters $s=s_d$, $\kappa=\kappa_d$, $\theta=\theta_d$, $b$, and $\varphi=s\rho$:

```math
\mathrm{LHS}=1-\kappa s x^2,\qquad G=\theta s g,\qquad D=\frac{4\theta s}{\ln b}g-\bigl(1-\kappa sx^2\bigr).
```

*Proof.* $\varphi^{1/2}=s^{1/2}\rho^{1/2}$, so $\kappa\mathrm{Tr}[T(\varphi^{1/2})^2]=\kappa sx^2$. For $X\ge0$ and $s>0$, $\eta(sX)=s\eta(X)-(s\ln s)X$ by the functional calculus, so $\mathrm{Tr} \eta(sX)=s\mathrm{Tr} \eta(X)-s\ln s \mathrm{Tr}X$. Hence $G=\theta s\bigl[\mathrm{Tr} \eta(T\rho)-\mathrm{Tr} \eta(\rho)\bigr]-\theta s\ln s\bigl[\mathrm{Tr} T\rho-\mathrm{Tr}\rho\bigr]=\theta sg$, because $T$ preserves the trace. ∎

The values of $(\kappa s,\ \theta s)$ are: R1 $(1,1)$; R2 $(1,1/d)$; R3 $(1/d,1)$; R4 $(1/d,1/d)$; R5 $(d,d)$; R6 $(d,1)$; R7 $(1,d)$; R8 $(1,1)$. In particular R1 and R8 give the same inequality for square maps.

*Check at the smallest case.* $T=\mathrm{id}$ on $M_2$: $x^2=1$, $g=0$, so $\mathrm{LHS}=1-\kappa s$, which is $0,0,\tfrac12,\tfrac12,-1,-1,0,0$ for R1–R8. These are the values in the archived output (`cert/out/oz2_p1.out`, rows `id_M2`).

### 2.6 Scalar facts used

Each is used by name below. All are `proved` (elementary); where a fact is also a decision of the archived certificate this is noted.

- **F1.** $8/3<e<3$. *Proof.* $e=\sum_{k\ge0}1/k!>1+1+\tfrac12+\tfrac16=\tfrac83$. For $k\ge2$, $1/k!\le2^{-(k-1)}$ with strict inequality for $k\ge3$, so $e<2+\sum_{k\ge2}2^{-(k-1)}=3$. ∎
- **F2.** $1/2<\ln2<3/4$. *Proof.* $\ln2>1/2$ iff $e<4$, true by F1. $\ln2<3/4$ iff $16<e^3$; by F1, $e^3>(8/3)^3=512/27>16$ since $16\cdot27=432$. ∎ (Certificate B uses the bounds $2/3\le\ln2\le25/36$, proved in `cert/CERT.md` §3.)
- **F3.** $\ln u\le u-1$ for all $u>0$, with equality only at $u=1$. *Proof.* $h(u)=u-1-\ln u$ has $h'(u)=1-1/u$, negative on $(0,1)$ and positive on $(1,\infty)$, and $h(1)=0$. ∎
- **F4.** $t/(1+t)<\ln(1+t)<t$ for all $t>0$. *Proof.* F3 at $u=1+t$ gives the upper bound; F3 at $u=1/(1+t)$ gives $-\ln(1+t)<1/(1+t)-1=-t/(1+t)$. ∎
- **F5.** $(5/4)^4=625/256<e<256/81=(4/3)^4$ and $(7/6)^4=2401/1296<2<1296/625=(6/5)^4$. *Proof.* $625/256<640/256=5/2<8/3<e<3=243/81<256/81$ by F1. $2401<2592=2\cdot1296$ and $1250=2\cdot625<1296$. ∎ (These are also decisions of the certificate: `cert/out/oz2_p1_x.out`, "Threshold form" and the facts $\ln(5/4)<1/4$, $\ln(4/3)>1/4$.)
- **F6.** $\ln3>1$ and $\ln(3/2)>5/16$. *Proof.* $3>e$ by F1. $(3/2)^{16}=43046721/65536>243=3^5>e^5$ since $243\cdot65536=15925248$. ∎
- **F7** (used only in Proposition 7.1). $\ln2>2/3$, and $\ln(9/4)<5/6$. *Proof.* For $k\ge5$, $k!/120=6\cdot7\cdots k\ge6^{k-5}$, so $e<1+1+\tfrac12+\tfrac16+\tfrac1{24}+\tfrac1{120}\sum_{j\ge0}6^{-j}=\tfrac{65}{24}+\tfrac1{100}=\tfrac{6524}{2400}<\tfrac{6600}{2400}=\tfrac{11}4$. Then $e^2<\tfrac{121}{16}<8$, i.e. $\ln2>\tfrac23$. For the second claim, $(9/4)^6=531441/4096<130$ (as $4096\cdot130=532480$) and $e^5>(8/3)^5=32768/243>134$ (as $243\cdot134=32562$) by F1, so $(9/4)^6<e^5$. ∎

## 3. Theorem A: the printed question under the 16 readings

### 3.1 Witnesses

All at $d=2$. For a reading with density parameter $s=s_2\in\lbrace1,2\rbrace$ the input is $\varphi=sI_2/2$: this is $I_2/2$ for $\mathrm{Tr}$-densities (R1–R4) and $I_2$ for $\tau$-densities (R5–R8).

| Key | Map | Kraus operators | $\mathrm{Tr}$-preserving | $\tau$-preserving | Unital |
| --- | --- | --- | --- | --- | --- |
| `repl` | $T(X)=\mathrm{Tr}(X)E_{00}$ on $M_2$ | $E_{00}$, $E_{01}$ | yes | yes | no ($T(I)=2E_{00}$) |
| `Tr` | $T(X)=\mathrm{Tr}(X)$, $M_2\to M_1$ | the rows $(1,0)$ and $(0,1)$ | yes | no | — |
| `id_M2` | identity on $M_2$ | $I_2$ | yes | yes | yes |

*Verification by hand.* `repl`: $E_{00}XE_{00}+E_{01}XE_{10}=(X_{00}+X_{11})E_{00}$ and $E_{00}E_{00}+E_{10}E_{01}=E_{00}+E_{11}=I_2$. `Tr`: with $K_1=(1,0)$, $K_2=(0,1)$, $K_1XK_1^{\ast}+K_2XK_2^{\ast}=X_{00}+X_{11}$ and $K_1^{\ast}K_1+K_2^{\ast}K_2=I_2$; $\tau_1(\mathrm{Tr}X)=\mathrm{Tr}X\ne\tau_2(X)$ for $X=I_2$, so `Tr` is not $\tau$-preserving. The certificate checks complete positivity and $\mathrm{Tr}$- and $\tau$-preservation exactly, by two methods (Kraus form in implementation A; positive semidefinite Choi matrix and $\mathrm{Tr} T(E_{ij})=\delta_{ij}$ in implementation B): header lines "Channel checks" of `cert/out/oz2_p1.out` and `cert/out/oz2_p1_x.out`. In the pair P1, unitality of these maps is printed by implementation A only (`oz2_p1.out`, line 11 for `repl`), and implementation B checks unitality only for the depolarizing family of Part 2; the pair N48 checks the unitality of all five maps in both implementations (item N8: `cert/out/oz2_n48.out`, `cert/out/oz2_n48_x.out`, output lines 26–36; `cert/CERT.md` §2b). In Lean the three maps are defined by these Kraus operators, and complete positivity and $\mathrm{Tr}$-preservation are proved from them (`formalized`: `lean/Pipeline/Ozawa2/Channels.lean:138` for `repl`, `:161` for `Tr`, `:113` for the identity, using the general lemmas at `:92` and `:100`; the formulas $T(X)=\mathrm{Tr}(X)E_{00}$ and $T(X)=\mathrm{Tr}(X)$ are `:140` and `:163`). That `Tr` is not $\tau$-preserving is `certified` (both implementations), not `formalized`. That `repl` is not unital is `certified` (N8, both implementations; hand line $T(I_2)=\mathrm{Tr}(I_2)E_{00}=2E_{00}\ne I_2$). No verdict uses it.

Two more maps are in the archived run of the pair P1 and are used for no verdict of Theorem A under convention F: `tau2` ($X\mapsto\mathrm{Tr}(X)/2$, $M_2\to M_1$, $\tau$-preserving and not $\mathrm{Tr}$-preserving) and `id_M1`. `tau2` is a witness elsewhere, in §3.6 and §7, where it is `certified` by the pairs N48 and N9 (§9). (Scope corrected after review round R5, third referee item 2: this sentence said "used for no verdict".)

### 3.2 The witness values

**Lemma 3.1 (convention F; `formalized` through its ingredients, the squared norm for every $s\ge0$ and the two entropies for every logarithm function, the output entropy of `repl` for $s\ne0$: `lean/Pipeline/Ozawa2/Witness.lean:70`, `:81`, `:87`, `:107`, `:118`, `:130`; assembled for every reading in `Readings.lean:122` (`repl_ineq_iff`, for `repl`), `:132` (`not_question_of_trace`, for `Tr`) and `:147` (`not_question_of_id`, for the identity); `certified`: `cert/out/oz2_p1.out`, `cert/out/oz2_p1_x.out`; hand derivation below as a third route).** With $s=s_2$, $\kappa=\kappa_2$, $\theta=\theta_2$ and $\varphi=sI_2/2$:

| Witness | $T(\varphi^{1/2})$ | LHS | $G$ |
| --- | --- | --- | --- |
| `repl` | $(2s)^{1/2}E_{00}$ | $1-2s\kappa$ | $-\theta s\ln2$ |
| `Tr` | $(2s)^{1/2}$ | $1-2s$ | $-\theta\ln2$ if $s=1$; $-2\ln2$ if $s=2$ |
| `id_M2` | $(s/2)^{1/2}I_2$ | $1-\kappa s$ | $0$ |

*Proof.* $\varphi^{1/2}=(s/2)^{1/2}I_2$ and $\mathrm{Tr}\varphi^{1/2}=(2s)^{1/2}$.

`repl`: $T(\varphi^{1/2})=(2s)^{1/2}E_{00}$, so $\kappa\mathrm{Tr}[T(\varphi^{1/2})^2]=2s\kappa$. $T(\varphi)=sE_{00}$ has eigenvalues $s,0$, so $\mathrm{Tr} \eta(T\varphi)=-s\ln s$; $\varphi$ has eigenvalues $s/2,s/2$, so $\mathrm{Tr} \eta(\varphi)=-s\ln(s/2)=-s\ln s+s\ln2$. Both matrices are in $M_2$, so $G=\theta(-s\ln s+s\ln s-s\ln2)=-\theta s\ln2$.

`Tr`: the target is $M_1$, where $\kappa_1=\theta_1=1$ for either choice of trace. $T(\varphi^{1/2})=(2s)^{1/2}$, so $\mathrm{LHS}=1-2s$. $T(\varphi)=s$ and $\eta(s)=-s\ln s$, so $G=-s\ln s-\theta(-s\ln s+s\ln2)$. For $s=1$ this is $-\theta\ln2$; for $s=2$ it is $-2\ln2+\theta(2\ln2-2\ln2)=-2\ln2$.

`id_M2`: $\mathrm{Tr}[\varphi]=s$ and the gain is 0. ∎

### 3.3 Statement and table

**Theorem A.** Consider the 16 readings of §2.2 with convention F for the value of $H$ (Definition 2.1). Under conventions A, A⁺ and N and under the variant definitions B, B′, B″, B‴ the verdicts are those of Proposition 3.4 (§3.6); under A⁺ and under N they are the ones below at all 16 labels; under A and under B‴ they differ only at R6-ln; under B′ only at R5-ln; under B only at R5-ln and R6-ln; under B″ only at R5 and R6, in both bases (a verdict here is the answer for each of the three classes of maps; Proposition 3.4 gives each cell). Lean references in this section are to files in `lean/Pipeline/Ozawa2/`; §10 says exactly what each Lean statement asserts and how its definitions relate to the printed symbols. A `formalized` tag on an item below means that the verdict of the item (the negation of the universal statement, or for (c2) the strict inequality) is a Lean theorem; the exact values of Table A are `certified`, and `formalized` only where §10.2 says so.

**(a) (`formalized`: `Readings.lean:171`, and for R1 `Standard.lean:76`, `:85`; `certified`)** Under each of the 15 readings other than R6-ln, the map `repl` (a square CPTP map on $M_2$, hence admitted in each of (S-sq), (S-Tr), (S-τ)) and the density matrix $\varphi=s_2I_2/2$ have $D<0$, with the exact values of Table A. So the printed question has a negative answer under each of these 15 readings, for each of the three classes of maps.

**(b) (`formalized`: `Readings.lean:222`; `certified`)** Under R3 and R4, in both bases, the identity map on $M_2$ at $\varphi=I_2/2$ has $\mathrm{LHS}=\tfrac12$, $G=0$ and $D=-\tfrac12$.

**(c) (reading R6-ln)** Under R6 with the natural logarithm the printed inequality for $T:M_n\to M_m$ and $\varphi\ge0$ with $\mathrm{Tr}\varphi=n$ reads

```math
1-\mathrm{Tr}\bigl[T(\varphi^{1/2})^2\bigr]\ \le\ 4\Bigl(\tfrac1m\mathrm{Tr}\,\eta(T\varphi)-\tfrac1n\mathrm{Tr}\,\eta(\varphi)\Bigr).
```

- **(c1) (`formalized`: `Readings.lean:206`; `certified`)** For `Tr` $:M_2\to M_1$ and $\varphi=I_2$: $\mathrm{LHS}=-3$, $G=-2\ln2$, $D=3-8\ln2<0$. This map is CP and $\mathrm{Tr}$-preserving and is not $\tau$-preserving. Here $T(\varphi)=2\in M_1$ is not a density matrix of the reading ($\tau_1(2)=2$), and convention F evaluates $H$ at it by the formula. So under convention F the answer is negative for the class (S-Tr).
- **(c2) (`formalized` for `repl`: `Readings.lean:188`; `certified` for all four maps)** For `repl` and $\varphi=I_2$: $\mathrm{LHS}=-3$, $G=-\ln2$, $D=3-4\ln2>0$; the inequality holds for this pair. It also holds for `id_M2` ($D=1$), `tau2` ($D=0$) and `id_M1` ($D=0$). No map in the archived run that is square or $\tau$-preserving violates it.
- **(c3) (`proved`; Corollary B2 in §5.4; claim OZ2-10)** For every CP $\tau$-preserving $T:M_n\to M_m$, in particular for every CPTP map $T:M_d\to M_d$, and every $\varphi\ge0$ with $\mathrm{Tr}\varphi=n$: $D\ge0$, and $D\ge3-4\ln2>0$ when $m\ge2$. So under convention F the answer is positive for the classes (S-sq) and (S-τ). (For these maps $T(\varphi)$ is a density matrix of the reading, so F, A, A⁺ and N agree here.)

Hence under R6-ln **with convention F** the answer to the printed question is negative if and only if $\mathrm{Tr}$-preserving maps between different matrix sizes (class (S-Tr)) are admitted. The "if" part is `formalized` and `certified`. The "only if" part is `proved` and rests on Theorem B; without Theorem B, R6-ln for the classes (S-sq) and (S-τ) would be `open`. Every R6-ln violation found under F evaluates $H$ at a matrix that is not a density matrix of the reading. Under the other choices (Proposition 3.4): A gives a positive answer for every class; A⁺ gives the verdicts of F; N and B′ give a negative answer exactly for (S-Tr); B gives a negative answer exactly for (S-τ); B″ gives a negative answer exactly for (S-Tr) and (S-τ); B‴ gives a negative answer for every class. R6-ln has a positive answer for square maps (given Theorem B) under F, A, A⁺, N, B, B′ and B″, and a negative one under B‴.

**(d) (`formalized`: `Readings.lean:206`, and for R1 with natural log `Standard.lean:96`; `certified`)** Under convention F, the map `Tr` $:M_2\to M_1$ at $\varphi=s_2I_2/2$ has $D<0$ under all 16 readings (Table A, last columns). So for the class (S-Tr) the answer is negative under all 16 readings with convention F. For R1–R4, $T(\varphi)=1$ is a density matrix of the reading. For R5–R8, $T(\varphi)=2$ is not ($\tau_1(2)=2$), and $H$ is evaluated at it by the formula. Under A, `Tr` is not admitted for R5–R8; under A⁺ it counts as a counterexample for R5–R8 because $H(T\varphi)$ is undefined. Under N, B′, B″ and B‴ it is not a witness for R5–R8 in either base: there $\mathrm{LHS}=-3$ and $G=0$ (N, B′, B‴) or $G=-\tfrac12\ln2$ (B″), so $D=3$, resp. $D=3-2\ln2/\ln b>0$. Under B it is not a witness for R5–R8 with natural log ($G=-\ln2$, $D=3-4\ln2$). Status of these values of `Tr` at $I_2$: under N `certified` (§9 item N9 (a)); under B, B′, B″ and B‴ hand computations, `proved` (in no certificate and not in Lean). No verdict rests on them; they only show that `Tr` is not a witness there (added after review round R5, adversarial referee item 7). §3.6 gives the witnesses under these choices.

**Table A.** Exact values from the archived run of 2026-11-28 (`cert/out/oz2_p1.out` for LHS, $G$ and the base-2 values of $D$, which are exact rationals; `cert/out/oz2_p1_x.out` for the rational fact that decides each natural-log sign). "ln" and "log2" are the values of $D$ in the two bases. Every entry agrees with Lemma 3.1. Lean proves the verdict that each sign implies: the negation of the universal statement for the 15 readings with a negative `repl` entry and for all 16 readings with `Tr`, and the strict inequality for `repl` under R6-ln. For R1 it also proves the exact values of LHS and of the two entropies (`Standard.lean:36`, `:57`). The other exact values of $D$ are `certified`, not `formalized`.

| Reading | `repl`: LHS | $G$ | $D$, ln | fact used | $D$, log2 | `Tr`: LHS | $G$ | $D$, ln | $D$, log2 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | $-1$ | $-\ln2$ | $1-4\ln2<0$ | $\ln2>1/4$ | $-3$ | $-1$ | $-\ln2$ | $1-4\ln2<0$ | $-3$ |
| R2 | $-1$ | $-\tfrac12\ln2$ | $1-2\ln2<0$ | $\ln2>1/2$ | $-1$ | $-1$ | $-\tfrac12\ln2$ | $1-2\ln2<0$ | $-1$ |
| R3 | $0$ | $-\ln2$ | $-4\ln2<0$ | none ($\ln2>0$) | $-4$ | $-1$ | $-\ln2$ | $1-4\ln2<0$ | $-3$ |
| R4 | $0$ | $-\tfrac12\ln2$ | $-2\ln2<0$ | none ($\ln2>0$) | $-2$ | $-1$ | $-\tfrac12\ln2$ | $1-2\ln2<0$ | $-1$ |
| R5 | $-3$ | $-2\ln2$ | $3-8\ln2<0$ | $\ln4>3/4$ | $-5$ | $-3$ | $-2\ln2$ | $3-8\ln2<0$ | $-5$ |
| R6 | $-3$ | $-\ln2$ | $3-4\ln2>0$ (**holds**) | $\ln2<3/4$ | $-1$ | $-3$ | $-2\ln2$ | $3-8\ln2<0$ | $-5$ |
| R7 | $-1$ | $-2\ln2$ | $1-8\ln2<0$ | $\ln4>1/4$ | $-7$ | $-3$ | $-2\ln2$ | $3-8\ln2<0$ | $-5$ |
| R8 | $-1$ | $-\ln2$ | $1-4\ln2<0$ | $\ln2>1/4$ | $-3$ | $-3$ | $-2\ln2$ | $3-8\ln2<0$ | $-5$ |

*Proof of Theorem A (a), (b), (c1), (c2), (d).* The entries of Table A follow from Lemma 3.1 by substituting $(s,\kappa,\theta)$ and $D=4G/\ln b-\mathrm{LHS}$; for $b=2$ the factor $\ln2$ cancels and $D$ is rational. All natural-log signs follow from F2: $1-4\ln2$, $1-2\ln2$, $3-8\ln2$ and $1-8\ln2$ (the `repl` entries of R1, R2, R5, R7, R8 and every `Tr` entry, including `Tr` under R6) are negative because $\ln2>1/2$; $-4\ln2$ and $-2\ln2$ (the `repl` entries of R3 and R4) are negative because $\ln2>0$; and $3-4\ln2$ is positive because $\ln2<3/4$. The certificate decides each of the 80 signs of its Part 1 independently by two implementations, which agree (`cert/out/compare.txt`). The Lean theorems `table_repl`, `table_trace`, `table_id` and `repl_R6_ln_holds` prove the same signs from the definitions (§10), independently of the certificate. Part (c3) is Corollary B2. ∎

**Remark 3.2 (a second witness for (c1), with target $M_2$; `certified`: `cert/out/oz2_n12.out`, `cert/out/oz2_n12_x.out`, `cert/CERT.md` §2a; claim OZ2-13).** If one wishes the target of the non-square witness to be a matrix algebra of size at least 2: let $T:M_3\to M_2$, $T(X)=\mathrm{Tr}(X)E_{00}$ (CP with Kraus operators $E_{0j}$, $j=0,1,2$, as $2\times3$ matrix units; $\mathrm{Tr}$-preserving; not $\tau$-preserving), and $\varphi=3E_{00}\in M_3$, so $\tau_3(\varphi)=1$. Then $T(\varphi^{1/2})=3^{1/2}E_{00}$, $\mathrm{LHS}=1-3=-2$; $\tfrac12\mathrm{Tr} \eta(T\varphi)=-\tfrac32\ln3$ and $\tfrac13\mathrm{Tr} \eta(\varphi)=-\ln3$, so $G=-\tfrac12\ln3$ and $D=2-2\ln3<0$ by F6. Theorem A does not use this remark. This is a witness with a value $D<0$ under convention F only: $T(\varphi)=3E_{00}$ has $\tau_2(T\varphi)=\tfrac32$, so it is not a density matrix of the reading. Under A the map is not admitted (Lemma 3.3); under A⁺ it counts as a counterexample because $H(T\varphi)$ is undefined (no value of $D$ is involved). Under B, $T\varphi/\mathrm{Tr}T\varphi=E_{00}$ and $\varphi/\mathrm{Tr}\varphi=E_{00}$, so $G=0$ and $D=2>0$. Under B′, $G=(0-\ln2)-(0-\ln3)=\ln\tfrac32$ and $D=4\ln\tfrac32+2>0$ (the B and B′ values are `certified`, optional spot check of pair N48, `cert/CERT.md` §2b). Under N the values are those of B′, since N equals B′ at R6. Under B″, $G=\tfrac12\cdot0-\tfrac13\cdot0=0$ and $D=2$; under B‴, $G=2(0-\ln2)-3(0-\ln3)=3\ln3-2\ln2>0$ and $D>2$ (the B″ and B‴ values, with $D=2-8\ln2+12\ln3$ under B‴, are `certified`, optional item of pair N9, `cert/CERT.md` §8). The statements under A, A⁺ and N are `proved`.

### 3.4 Other dimensions

**Proposition A′ (`proved`; claim OZ2-9; $d=2$ is Theorem A, `formalized` and `certified`).** Let $d\ge2$.

1. Under R1 and under R8, in both bases, the CPTP map $T(X)=\mathrm{Tr}(X)E_{00}$ on $M_d$ and the density matrix $\varphi=s_dP_2/2$ have $\mathrm{LHS}=-1$, $G=-\ln2$, and $D=1-4\ln2<0$ (natural log), $D=-3$ (base 2).
2. Under R3 and R4, in both bases, the identity on $M_d$ and any density matrix have $\mathrm{LHS}=1-1/d>0$ and $G=0$, so $D=-(1-1/d)<0$.

*Proof.* (1) $T$ is CP with Kraus operators $E_{0j}$, $j=0,\dots,d-1$: $\sum_jE_{0j}XE_{j0}=\mathrm{Tr}(X)E_{00}$ and $\sum_jE_{j0}E_{0j}=I_d$. With $\rho=P_2/2$: $\rho^{1/2}=P_2/2^{1/2}$, $\mathrm{Tr}\rho^{1/2}=2^{1/2}$, $T(\rho^{1/2})=2^{1/2}E_{00}$, so $x^2=2$; $H(T\rho)=H(E_{00})=0$ and $H(\rho)=\ln2$, so $g=-\ln2$. Lemma 2.3 with $(\kappa s,\theta s)=(1,1)$ for both R1 and R8 gives the values. (2) Lemma 2.3 with $x^2=1$, $g=0$ and $\kappa s=1/d$. ∎

*Check at the smallest case.* $d=2$: $P_2=I_2$, and (1), (2) are the `repl` rows of R1, R8 and the `id_M2` rows of R3, R4 in the archived output.

### 3.5 What the certificate covers (specification)

- **Inputs.** The five maps of §3.1 given by Kraus operators (A) and by the images of the matrix units (B); $\varphi=s_2I_2/2$ (and $\varphi=1$ on $M_1$); the parameters $(s,\kappa,\theta,b)$ of the 16 readings.
- **Checked exactly.** Complete positivity, $\mathrm{Tr}$- and $\tau$-preservation (both implementations); unitality (implementation A for the five maps of Part 1; A and B for the depolarizing family of Part 2); LHS as an exact rational; $G$ as an exact rational combination of logarithms of primes (A) or as $\tfrac1N\ln R$ with $R$ rational (B).
- **Decision.** The sign of $D$, one of `fails` ($D<0$), `holds-strict`, `holds-equal`. Base 2: exact rational comparison. Natural log: an Arb ball at 256 bits that excludes 0 (A); a rational lower or upper bound for $\ln R$ from the series of $\mathrm{artanh}$ with explicit remainder (B). No tolerance is used.
- **Count and agreement.** 80 decisions in Part 1 (16 readings, 5 maps) and 22 in Part 2 (§4); 102 of 102 agree between A and B (`cert/out/compare.txt`). Versions and script hashes: `cert/out/versions.txt` (run of 2026-11-28T20:15:09Z). The later pair N48 (§9) adds 81 of 81 DECISION lines and 204 of 204 compared lines, identical in A and B (`cert/out/compare_n48.txt`; run of 2026-11-28T21:25Z). The pair N9 (§9) adds 164 of 164 DECISION lines and 383 of 383 compared lines, identical in A and B (`cert/out/compare_n9.txt`; run of 2026-11-28T22:52Z at `8a4ded8`).
- **Archive.** The run of the pairs P1 and N12 is in `cert/out/` (`oz2_p1.out`, `oz2_p1_x.out`, `oz2_n12.out`, `oz2_n12_x.out`, `compare.txt`, `versions.txt`, `reproduce_prev.txt`). The earlier run of 2026-11-28T19:33:53Z is kept unchanged in `cert/out/20261128T193353Z/`, and `cert/out/reproduce_prev.txt` records that the current P1 outputs reproduce it. The pair N48 is in `cert/out/` (`oz2_n48.out`, `oz2_n48_x.out`, `compare_n48.txt`, `versions_n48.txt`), with a fresh-clone reproduction in `cert/rerun/fresh_clone_20261128T212544Z/`. The pair N9 is in `cert/out/` (`oz2_n9.out`, `oz2_n9_x.out`, `compare_n9.txt`, `versions_n9.txt`), with a fresh-clone reproduction in `cert/rerun/fresh_clone_20261128T225349Z/`.
- **Not covered by the certificate.** Proposition A′ for $d\ge3$ and §6; the universal statement (c3). Remark 3.2 and Proposition 7.2 under F are covered by the pair N12 (§9). The values under B and B′ (§3.6), the witnesses of Proposition 3.4 under B and B′, and the finite witnesses of Proposition 7.1 items 1 and 4–6 are covered by the pair N48 (§9; item 5 (S-Tr) for $n=2,\dots,5$ only). The values under N, B″, B‴ and the finite witnesses added after review round R2 (Propositions 3.4, 7.1, 7.2, 7.3) are covered by the pair N9 (§9, item N9; `cert/CERT.md` §8; Proposition 7.1 item 6 (S-τ) for $n=2,4,16$ only and item 5 (S-τ) for $T_3$, $T_4$ only). The general families and every universal statement of Propositions 7.1 and 7.3 are not covered. Proposition 7.2′ and the B″ fixed-dimension cells of §3.6 (added after review round R3) are not covered by any certificate; their scalar facts and integer and rational comparisons, and the arithmetic of the small-$d$ closed forms of LHS in Proposition 7.2′ (from spectra entered by hand in the script, not computed from the maps), are checked exactly by one implementation (`cert/r3/r3_exact_check.py`, output `cert/r3/20261129T005235Z/r3_exact_check.out`, run of 2026-11-29T00:52:36Z; the earlier run of 2026-11-28T23:55:55Z in `cert/r3/r3_exact_check.out` is superseded and kept unchanged), which is not a certificate.

### 3.6 The value of $H$ at $T(\varphi)$: conventions A, A⁺, N and the variant definitions B, B′, B″, B‴

**Lemma 3.3 (admitted maps under convention A; `proved`).** Let $T:M_n\to M_m$ be positive. $T$ sends every density matrix of the reading on $M_n$ to a density matrix of the reading on $M_m$ if and only if $T$ is $\mathrm{Tr}$-preserving (readings R1–R4, $\mathrm{Tr}$-densities), respectively $\tau$-preserving (readings R5–R8, $\tau$-densities). A map that is both $\mathrm{Tr}$-preserving and $\tau$-preserving has $n=m$.

*Proof.* Positivity of $T$ gives $T(\varphi)\ge0$. Every matrix is a complex combination of Hermitian matrices, and every Hermitian matrix is a real combination of rank-one projections $\lvert v\rangle\langle v\rvert$ (spectral theorem). For $\mathrm{Tr}$-densities, each $\lvert v\rangle\langle v\rvert$ is a density matrix; if $\mathrm{Tr}T(\lvert v\rangle\langle v\rvert)=1=\mathrm{Tr}\lvert v\rangle\langle v\rvert$ for all unit vectors $v$, then $\mathrm{Tr}\circ T=\mathrm{Tr}$ by linearity. The converse is immediate. For $\tau$-densities the same argument with $n\lvert v\rangle\langle v\rvert$ and $\tau$. If $T$ preserves both, $n=\mathrm{Tr}T(I_n)=m \tau_m(T(I_n))=m \tau_n(I_n)=m$. ∎

So under A: for R1–R4 the admitted maps are the $\mathrm{Tr}$-preserving maps of the class ((S-sq) and (S-Tr) entirely; in (S-τ) only the square maps); for R5–R8 they are the $\tau$-preserving maps of the class ((S-sq) and (S-τ) entirely; in (S-Tr) only the square maps). Square CPTP maps are admitted under every reading, and on them A and F agree.

**Values under B and B′ at the witnesses (`certified`: §9 item N4, `cert/out/oz2_n48.out`, `cert/out/oz2_n48_x.out`, `cert/out/compare_n48.txt`, `cert/CERT.md` §2b; the hand computation below is a second route).** Write $\omega_X=X/\mathrm{Tr}X$. For a square CPTP map, $\omega_{T\varphi}=T(\omega_\varphi)$ and the two terms $\ln k$ of B′ cancel, so under both B and B′ the gain is $G=g=H(T\rho)-H(\rho)$ with $\rho=\omega_\varphi$, whatever the entropy label. For `repl` at $\varphi=s_2I_2/2$: $\omega_{T\varphi}=E_{00}$, $\omega_\varphi=I_2/2$, $G=-\ln2$, and LHS $=1-2s\kappa_2$ as in Lemma 3.1. Hence:

| density, norm (labels) | LHS | $G$ (B and B′) | $D$, ln | $D$, log2 |
| --- | --- | --- | --- | --- |
| $\mathrm{Tr}$, $\mathrm{Tr}$ (R1, R2) | $-1$ | $-\ln2$ | $1-4\ln2<0$ | $-3$ |
| $\mathrm{Tr}$, $\tau$ (R3, R4) | $0$ | $-\ln2$ | $-4\ln2<0$ | $-4$ |
| $\tau$, $\mathrm{Tr}$ (R5, R6) | $-3$ | $-\ln2$ | $3-4\ln2>0$ (**holds**) | $-1$ |
| $\tau$, $\tau$ (R7, R8) | $-1$ | $-\ln2$ | $1-4\ln2<0$ | $-3$ |

The signs use F2 ($\ln2>1/4$ for the first and last rows, $\ln2>0$ for the second, $\ln2<3/4$ for the third).

**Values under B″ and B‴ at `repl` (`certified`: §9 items N9 (b), (c), pair N9, `cert/out/oz2_n9.out`, `cert/out/oz2_n9_x.out`, `cert/out/compare_n9.txt`, `cert/CERT.md` §8; the hand computation below is a second route).** For a square CPTP map on $M_d$, $\omega_{T\varphi}=T(\omega_\varphi)$, so the gain is $g/d$ under B″ and $d\bigl((H_1(T\rho)-\ln d)-(H_1(\rho)-\ln d)\bigr)=dg$ under B‴, whatever the label. For `repl` at $s_2I_2/2$ ($d=2$, $g=-\ln2$): $G=-\tfrac12\ln2$ under B″ and $G=-2\ln2$ under B‴, with LHS as above.

| density, norm (labels) | LHS | B″: $D$, ln | B″: $D$, log2 | B‴: $D$, ln | B‴: $D$, log2 |
| --- | --- | --- | --- | --- | --- |
| $\mathrm{Tr}$, $\mathrm{Tr}$ (R1, R2) | $-1$ | $1-2\ln2<0$ | $-1$ | $1-8\ln2<0$ | $-7$ |
| $\mathrm{Tr}$, $\tau$ (R3, R4) | $0$ | $-2\ln2<0$ | $-2$ | $-8\ln2<0$ | $-8$ |
| $\tau$, $\mathrm{Tr}$ (R5, R6) | $-3$ | $3-2\ln2>0$ (**holds**) | $1$ (**holds**) | $3-8\ln2<0$ | $-5$ |
| $\tau$, $\tau$ (R7, R8) | $-1$ | $1-2\ln2<0$ | $-1$ | $1-8\ln2<0$ | $-7$ |

The natural-log signs use F2 ($\tfrac12<\ln2<\tfrac34$, so $\ln2>\tfrac38$ and $2\ln2<3$).

**Values under A and N at `repl`.** `repl` is square, so $T(\varphi)$ is a density matrix of the reading; A and A⁺ admit it, and A, A⁺ and N give it the values of F (Table A, `certified`; the convention-N values, computed from the definition of N, are also `certified` directly, §9 item N9 (a)).

**Proposition 3.4 (the printed question under conventions A, A⁺, N and the variant definitions B, B′, B″, B‴; `proved`; the negative entries under B and B′ are `certified`, pair N48; the negative entries under N, B″ and B‴, with their witness values, are `certified`, pair N9, items N9 (a)–(c)).** "12 labels" means R1–R4, R7, R8 in both bases.

| Choice | the 12 labels | R5-log2, R6-log2 | R5-ln | R6-ln |
| --- | --- | --- | --- | --- |
| F (Theorem A) | negative, every class (`repl`) | negative, every class (`repl`, $D=-5$, $-1$) | negative, every class (`repl`, $D=3-8\ln2$) | (S-sq) positive; (S-Tr) negative; (S-τ) positive |
| A | negative, every class (`repl`) | negative, every class (`repl`) | negative, every class (`repl`, $D=3-8\ln2$) | positive, every class |
| A⁺ | negative, every class (`repl`) | negative, every class (`repl`) | negative, every class (`repl`, $D=3-8\ln2$) | (S-sq) positive; (S-Tr) negative (`Tr` $:M_2\to M_1$ is not $\tau$-preserving); (S-τ) positive |
| N | negative, every class (`repl`) | negative, every class (`repl`) | negative, every class (`repl`, $D=3-8\ln2$) | (S-sq) positive; (S-Tr) negative ($T(1)=E_{00}$, $D=-4\ln2$); (S-τ) positive |
| B | negative, every class (`repl`) | negative, every class (`repl`, $D=-1$) | the same inequality as R6-ln: (S-sq) positive; (S-Tr) positive; (S-τ) negative | (S-sq) positive; (S-Tr) positive; (S-τ) negative |
| B′ | negative, every class (`repl`) | negative, every class (`repl`, $D=-1$) | the same inequality as R6-ln: (S-sq) positive; (S-Tr) negative; (S-τ) positive | (S-sq) positive; (S-Tr) negative; (S-τ) positive |
| B″ | negative, every class (`repl`) | (S-sq) positive; (S-Tr) negative; (S-τ) negative | (S-sq) positive; (S-Tr) negative; (S-τ) negative | as R5-ln |
| B‴ | negative, every class (`repl`) | negative, every class (`repl`, $D=-5$) | negative, every class (`repl`, $D=3-8\ln2$) | negative, every class (`repl`, $D=3-8\ln2$) |

Every "positive" entry rests on Theorem B (Corollary B2, Proposition 3.5, or Proposition 3.6 below); without Theorem B, those entries would be `open`. The negative entries are explicit pairs, below.

**What holds under every choice (F, A, A⁺, N, B, B′, B″, B‴).** The 12 labels are negative for every class, with the square witness `repl`. R5-log2 and R6-log2 are negative for every class except (S-sq) under B″, where they are positive. At R5-ln and R6-ln no class has the same verdict under all eight choices; in particular R6-ln is positive for square maps under F, A, A⁺, N, B, B′, B″ and negative under B‴.

*Proof.* *Every entry with witness `repl`.* `repl` is a square CPTP map, so it belongs to every class and is admitted under A and A⁺. Under F, A, A⁺ and N its values are those of Table A, negative except at R6-ln. Under B and B′ they are those of the first table above, negative except at R5-ln and R6-ln; under B″ and B‴ those of the second table, negative except at R5 and R6 under B″ (both bases).

*N, R6-ln.* N equals B′ at the label R6 (§2.2). The two results used for B′ below are about B′ at the label R6, so N has the verdicts of B′ at R6-ln, with the same witness and the same proofs. (Equivalently: on square maps and on $\tau$-preserving maps $T(\varphi)$ is a density matrix of the reading, N equals F there, and Corollary B2 applies.)

*A, R6-ln.* By Lemma 3.3 the admitted maps are CP and $\tau$-preserving, and for them Corollary B2 gives $D\ge0$.

*A⁺.* On the maps that A admits, A⁺ equals A and hence F; `repl` is admitted, so every `repl` entry is as under F. At R6-ln, (S-Tr) contains `Tr` $:M_2\to M_1$, which is not $\tau$-preserving (`certified`, §3.1), so $H(T\varphi)$ is undefined for it and (S-Tr) is negative; (S-sq) and (S-τ) contain only $\tau$-preserving maps (Lemma 3.3), so they are positive by Corollary B2.

*B, R5-ln = R6-ln.* (S-sq) and (S-Tr): Proposition 3.5. (S-τ): two CP $\tau$-preserving maps violate the inequality.
- `tau2` $:M_2\to M_1$, $X\mapsto\mathrm{Tr}(X)/2$ (Kraus operators $2^{-1/2}(1,0)$, $2^{-1/2}(0,1)$; $\tau_1(\mathrm{Tr}(X)/2)=\tau_2(X)$), at $\varphi=I_2$: $T(\varphi^{1/2})=1$, so $\mathrm{LHS}=1-1=0$; $\omega_{T\varphi}=1$ has entropy 0 and $\omega_\varphi=I_2/2$ has entropy $\ln2$, so $G=-\ln2$ and $D=-4\ln2<0$.
- $T=\mathrm{id}_{M_2}\otimes\tau_2:M_4=M_2\otimes M_2\to M_2$, $X\otimes Y\mapsto\tau_2(Y)X$ (Kraus operators $2^{-1/2}(I_2\otimes\langle j\rvert)$, $j=0,1$; $\tau_2(T(X\otimes Y))=\tau_2(X)\tau_2(Y)=\tau_4(X\otimes Y)$; not $\mathrm{Tr}$-preserving), at $\varphi=I_4$: $T(\varphi^{1/2})=T(I_4)=I_2$, so $\mathrm{LHS}=1-\mathrm{Tr}I_2=-1$; $\omega_{T\varphi}=I_2/2$ and $\omega_\varphi=I_4/4$, so $G=\ln2-2\ln2=-\ln2$ and $D=1-4\ln2<0$ by F2.

Under convention F these two pairs give $D=0$ and $D=1$ (`tau2` is in the archived run, row `R6-ln:tau2`, `holds-equal`).

*B′, R5-ln = R6-ln.* (S-sq): for square maps B′ and B give the same gain, so this is the square case of Proposition 3.5 (equivalently Corollary B2 with $n=m$). (S-τ): for a $\tau$-preserving $T:M_n\to M_m$ and a $\tau$-density $\varphi$, $\omega_{T\varphi}=T\varphi/m$ and $\omega_\varphi=\varphi/n$; as in the proof of Lemma 2.3, $\mathrm{Tr} \eta(T\varphi/m)-\ln m=\tfrac1m\mathrm{Tr} \eta(T\varphi)$ and likewise for $\varphi$, so the B′ gain equals the gain of R6 under F, and Corollary B2 applies. (S-Tr): $T:M_1\to M_2$, $T(1)=E_{00}$ (Kraus operator the column $e_0$; $\mathrm{Tr}$-preserving; not $\tau$-preserving, since $\tau_2(E_{00})=\tfrac12$), at $\varphi=1$ (a $\tau$-density of $M_1$): $T(\varphi^{1/2})=E_{00}$, $\mathrm{LHS}=1-\mathrm{Tr}E_{00}=0$; the B′ entropy of $T\varphi=E_{00}\in M_2$ is $0-\ln2$ and that of $\varphi=1\in M_1$ is $0$, so $G=-\ln2$ and $D=-4\ln2<0$. (Under F this pair has $G=\tfrac12\mathrm{Tr} \eta(E_{00})-\eta(1)=0$ and $D=0$.)

*B″, R5 and R6 ($\tau$-density, $\mathrm{Tr}$-norm), each base $b\in\lbrace e,2\rbrace$; $c=4/\ln b$.* (S-sq): Proposition 3.6 below. (S-τ): `tau2` at $\varphi=I_2$: $\mathrm{LHS}=0$ as above; the B″ entropy of $T\varphi=1\in M_1$ is $0$ and that of $I_2$ is $\tfrac12H_1(I_2/2)=\tfrac12\ln2$, so $G=-\tfrac12\ln2$ and $D=-2\ln2/\ln b$: $-2\ln2$ (ln), $-2$ (log2). (S-Tr): $T:M_1\to M_m$, $T(1)=I_m/m$ (Kraus operators $m^{-1/2}e_j$, the columns; $\mathrm{Tr}$-preserving; not $\tau$-preserving for $m\ge2$), at $\varphi=1$. $T(\varphi^{1/2})=I_m/m$, so $\mathrm{LHS}=1-\tfrac1m$; $G=\tfrac1mH_1(I_m/m)-0=\tfrac1m\ln m$; $D=\bigl(4\ln m/\ln b-(m-1)\bigr)/m$. Natural log, $m=11$: $D<0$ iff $\ln11<\tfrac52$ iff $121<e^5$, true since $e^5>(8/3)^5=32768/243$ (F1) and $121\cdot243=29403<32768$. Base 2, $m=18$: $D<0$ iff $18^4<2^{17}$, i.e. $104976<131072$. So both classes are negative under B″ in both bases.

*B‴.* Every entry is a `repl` entry. ∎

**Proposition 3.5 (variant B, $\tau$-densities, $\mathrm{Tr}$-norm, natural log, $\mathrm{Tr}$-preserving maps; `proved`; rests on Theorem B; claim OZ2-10).** Let $T:M_n\to M_m$ be CP and $\mathrm{Tr}$-preserving, any $n,m\ge1$, and $\varphi\ge0$ with $\mathrm{Tr}\varphi=n$. Under variant B with $\tau$-densities, $\mathrm{Tr}$-norm and natural log (labels R5-ln and R6-ln),

```math
D=4\bigl(H(\omega_{T\varphi})-H(\omega_\varphi)\bigr)-\bigl(1-\mathrm{Tr}[T(\varphi^{1/2})^2]\bigr)\ \ge\ 0,
```

and $D\ge3-4\ln2>0$ if $n\ge2$.

*Proof.* Put $\rho=\varphi/n$. Then $\omega_\varphi=\rho$, and $\omega_{T\varphi}=T(\rho)$ because $T$ preserves $\mathrm{Tr}$; so the gain is $g=H(T\rho)-H(\rho)$ of Theorem B. Also $T(\varphi^{1/2})=n^{1/2}T(\rho^{1/2})$, so $\mathrm{Tr}[T(\varphi^{1/2})^2]=nv$ with $v=x^2$ of Theorem B; $v>0$ because $0<y\le x$. By Theorem B, $g\ge-\ln v$, so $D\ge-4\ln v-1+nv=:f_n(v)$.

*Case $n\ge2$.* $f_n$ is convex on $(0,\infty)$ with minimum at $v=4/n$, where $f_n(4/n)=3+4\ln(n/4)\ge3+4\ln\tfrac12=3-4\ln2>0$ by F2.

*Case $n=1$.* $\rho=1$ and $v=\mathrm{Tr}[T(1)^2]\le(\mathrm{Tr}T(1))^2=1$, since $T(1)\ge0$ has nonnegative eigenvalues summing to 1. By F3, $f_1(v)=-4\ln v-1+v\ge-\ln v-(1-v)\ge0$ on $(0,1]$. ∎

*Check at the smallest cases.* `Tr` $:M_2\to M_1$ at $\varphi=I_2$: $v=2=4/n$, $g=-\ln2=-\ln v$, $D=3-4\ln2$, equality in the bound. Remark 3.2's pair: $D=2$ (computed there).

**Proposition 3.6 (B″, $\tau$-density, $\mathrm{Tr}$-norm, square maps; `proved`; rests on Theorem B; claim OZ2-10).** Let $T$ be CPTP on $M_d$, $\varphi\ge0$ with $\mathrm{Tr}\varphi=d$, and $c=4/\ln b$ with $0<c\le6/\ln2$ (that is, $b\ge2^{2/3}$; this includes $b=e$, $c=4$, and $b=2$, $c=4/\ln2$). Under B″ with $\tau$-densities and $\mathrm{Tr}$-norm (labels R5, R6), $D\ge0$. For $b<2^{2/3}$, `repl` gives $D=3-2\ln2/\ln b<0$.

*Proof.* $d=1$: $T=\mathrm{id}$, $D=0$. Let $d\ge2$, $\rho=\varphi/d$, $x^2$ and $g$ as in Theorem B, and $a=c/d$. As in Lemma 2.3, $\mathrm{LHS}=1-dx^2$, and the B″ gain is $g/d$; by Theorem B, $g\ge-\ln x^2$, so $D=ag-1+dx^2\ge-a\ln x^2-1+dx^2$. By the bounds $1/d\le x^2\le d$ (proof of Proposition 7.1, item 5), $w=dx^2\in[1,d^2]$, and $-a\ln x^2=a\ln d-a\ln w$, so $D\ge\psi(w):=a\ln d-a\ln w-1+w$.
- $a\le1$: by F3, $\ln w\le w-1$, so $\psi(w)\ge a\ln d+(1-a)(w-1)\ge a\ln d>0$, as $w\ge1$.
- $1<a\le4$: $\psi$ has its minimum over $(0,\infty)$ at $w=a$, so $\psi(w)\ge a(1+\ln d-\ln a)-1\ge k(a):=a(1+\ln2-\ln a)-1$. $k$ is concave, $k(1)=\ln2>0$ and $k(4)=3-4\ln2>0$ (F2), so $k>0$ on $[1,4]$.
- $a>4$: then $d=2$, since for $d\ge3$, $a\le c/3\le2/\ln2<4$ (F2). For $d=2$, $w\le4<a$, and $\psi$ decreases on $(0,a]$, so $\psi(w)\ge\psi(4)=3-a\ln2=3-\tfrac c2\ln2\ge0$ because $c\le6/\ln2$.

For $b<2^{2/3}$: `repl` has $\mathrm{LHS}=-3$ and B″ gain $-\tfrac12\ln2$, so $D=3-2\ln2/\ln b$, negative iff $\ln b<\tfrac23\ln2$. ∎

*Check at the smallest case.* `repl` at $\varphi=I_2$: $x^2=2$, $w=4$, $g=-\ln2$, $a=c/2$; natural log: $D=3-2\ln2$, and the bound of the case $1<a\le4$ gives $k(2)=1$, consistent ($3-2\ln2>1$).

**Other statements under A, A⁺, N and the variants (`proved`).** Theorem C is a statement about $\mathrm{Tr} \eta$ on density matrices in the usual sense and square maps; it does not depend on the choice. On square maps A, A⁺ and N coincide with F, so Proposition A′, Proposition 4.1 and Proposition 5.7 hold verbatim under A, A⁺ and N. On square maps the gain is $g$ under B and B′, $g/d$ under B″ and $dg$ under B‴, whatever the entropy label; so on square maps, in the notation $(\kappa s,\theta s)$ of Lemma 2.3, every label behaves under B and B′ as one of R1, R3, R6, R8 under F, under B″ as R2 ($\mathrm{Tr}$, $\mathrm{Tr}$ and $\tau$, $\tau$), R4 ($\mathrm{Tr}$, $\tau$) or $(d,1/d)$ ($\tau$, $\mathrm{Tr}$), and under B‴ as R7 ($\mathrm{Tr}$, $\mathrm{Tr}$ and $\tau$, $\tau$), $(1/d,d)$ ($\mathrm{Tr}$, $\tau$) or R5 ($\tau$, $\mathrm{Tr}$).
- Proposition A′ holds under B and B′ (it uses R1, R3, R4, R8, and R3, R4 only through the identity, with gain 0). Under B‴ it holds with $G=-d\ln2$ in item 1 ($D=1-4d\ln2<0$, resp. $1-4d$). Under B″, item 2 holds (gain 0). Item 1 under B″ (`proved`; every integer and rational comparison below is checked exactly in `cert/r3/20261129T005235Z/r3_exact_check.out`, one implementation, not certified): on square maps the labels R1 and R8 (equally R2, R7) under B″ give the inequality $1-x^2\le\tfrac{4}{d\ln b}g$, the inequality of R2 under F. The pair named in item 1 has $G=-\tfrac{\ln2}d$ and $D=1-\tfrac{4\ln2}{d\ln b}$. It is a witness only for $d=2$ (both bases: $D=1-2\ln2$, resp. $-1$) and for $d=3$ (base 2: $D=-\tfrac13$); for $d=4$ in base 2, $D=0$, and in every other case $D>0$ (natural log, $d\ge3$: $\ln2<\tfrac34\le\tfrac d4$ by F2). The conclusion of item 1, "the inequality fails for some CPTP map on $M_d$", is decided as follows.
  - Natural log. It holds for $d=2$ (the item-1 pair), for $d=3$ (the pair of Theorem C item 3 on $M_3$, $1-x^2=-\tfrac12$, $g=-\ln\tfrac32$: $D=\tfrac12-\tfrac43\ln\tfrac32<0$, since $(3/2)^8=\tfrac{6561}{256}>\tfrac{1331}{64}=(\tfrac{11}4)^3>e^3$ by F7) and for every $d\ge5$ (the pair of Proposition 4.1). It is **false** for $d=4$: there $4/(d\ln b)=1$, the inequality is $1-x^2\le g$, and Theorem B proves it for every CPTP map on $M_4$.
  - Base 2. It holds for $d=2,3$ (the item-1 pair), for $d=4$ and $d=5$ (the pair of Theorem C item 3: $D=\tfrac13-\log_2\tfrac43<0$ as $(4/3)^3=\tfrac{64}{27}>2$; $D=\tfrac14-\tfrac45\log_2\tfrac54<0$ as $5^{16}=152587890625>2^{37}=137438953472$) and for every $d\ge7$ (Proposition 4.1). For $d=6$ it is `open`: the coefficient is $c'=\tfrac2{3\ln2}$; pairs with $g\le0$ satisfy the inequality by Theorem B ($c'g\ge g\ge1-x^2$), so the question is whether $c^{+}(6)\le c'$, and the known bounds $\rho^{+}(6)\le c^{+}(6)\le1$ (Remark 6.1) do not decide it, because $\rho^{+}(6)<c'<1$ (as $(6/5)^4=\tfrac{1296}{625}>2$ and $\ln2>\tfrac23$ by F7). The pair of Theorem C item 3 is not a witness at $d=6$ ($(6/5)^{20}<2^6$), and the pair of Proposition 4.1 satisfies the inequality there.

  So under B″ the statement "under R1 and R8 the inequality fails in every dimension $d\ge2$" is false (natural log, at $d=4$, given Theorem B) and `open` (base 2, at $d=6$); it holds in every other cell (base, $d$): natural log for $d=2,3$ and $d\ge5$; base 2 for $d=2,\dots,5$ and $d\ge7$. The same cells, with the same witnesses, decide R2 under F on square maps in fixed dimension, for all CPTP maps (Proposition 5.7 is about unital maps). This is a statement about fixed dimensions, not a verdict of the printed question, which is decided at $d=2$. (Before review round R3 this bullet labelled the cells $d=3,4$ (natural log) and $d=3,\dots,6$ (base 2) `open` and said that item 1 holds by Proposition 4.1 for $d\ge5$, resp. $d\ge7$. Both were wrong: item 1 names one pair with stated values, which is not a witness there, and five of those six cells are decided above.)
- Proposition 4.1 holds verbatim under N and B″ (both equal F at R2 on square maps, since B″ equals N at R2). Under B, B′ and B‴ its conclusion fails (the map is still CPTP and unital, with $\mathrm{LHS}=1/d$): R2 on square maps behaves as R1 (B, B′), resp. R7 (B‴), and for the pair of Proposition 4.1 $D=\tfrac4{\ln b}\ln\tfrac d{d-1}-\tfrac1d$ under B and B′ and $D=\tfrac{4d}{\ln b}\ln\tfrac d{d-1}-\tfrac1d$ under B‴; both are $>0$ for every $d\ge2$ and $b\in\lbrace e,2\rbrace$, since $\ln\tfrac d{d-1}>\tfrac1d$ (F4) and $4/\ln b\ge1$. The unital variant then holds there (Proposition 5.7, next bullet). (Before review round R4 this bullet said "it does not hold"; R4 line-by-line referee item 6.)
- Proposition 5.7 (the unital variant) under B and B′ reads: true for R1, R2, R5, R6, R7, R8; false for R3, R4. Under B‴: the same. Under B″: true for R5, R6 (Proposition 3.6 covers all square maps); false for R1, R2, R7, R8 (each behaves as R2 under F on square maps, Proposition 4.1) and for R3, R4 (the identity).

*Proof of the B‴ and B″ lines for Proposition 5.7.* For unital $T$, $g\ge0$ and $1-x^2\le g$ (Lemma 5.3, Theorem B). Under B‴, $D=c dg-(1-\kappa sx^2)$ with $\kappa s\in\lbrace1,d\rbrace$ except for ($\mathrm{Tr}$, $\tau$), and $cd\ge1$ for $b\in\lbrace e,2\rbrace$; so $1-\kappa sx^2\le1-x^2\le g\le cdg$. Under B″, ($\mathrm{Tr}$, $\mathrm{Tr}$) and ($\tau$, $\tau$) have $\mathrm{LHS}=1-x^2$ and gain $g/d$, which are the quantities of R2 under F on square maps; ($\tau$, $\mathrm{Tr}$) is Proposition 3.6. The identity has gain 0 and $\mathrm{LHS}=1-1/d>0$ under ($\mathrm{Tr}$, $\tau$). ∎

## 4. Reading R2 and the unital depolarizing channel (OZ2-6)

**Proposition 4.1.** Let $d\ge2$, let $T(X)=\mathrm{Tr}(X)I_d/d$ on $M_d$ (the completely depolarizing channel) and $\varphi=P_{d-1}/(d-1)$. Then $T$ is CP, trace preserving and unital, and under R2 with base $b$:

```math
\mathrm{LHS}=\frac1d,\qquad G=\frac1d\ln\frac d{d-1},\qquad D=\frac1d\Bigl(\frac{4}{\ln b}\ln\frac d{d-1}-1\Bigr),
```

so $D<0$ if and only if $(d/(d-1))^4<b$. Consequently:

- natural log: $D>0$ for $d=2,3,4$ and $D<0$ for every $d\ge5$;
- base 2: $D>0$ for $d=2,\dots,6$ and $D<0$ for every $d\ge7$.

Status (Lean references are to `lean/Pipeline/Ozawa2/Depolarizing.lean`; details in §10):

- `formalized` for every $d\ge2$: $T(X)=\mathrm{Tr}(X)I_d/d$ (`:43`), $T$ is CPTP (`:79`) and unital (`:82`); $\mathrm{LHS}=1/d$ (`:127`), $-\mathrm{Tr}[T\varphi\ln T\varphi]=\ln d$ (`:143`) and $-\mathrm{Tr}[\varphi\ln\varphi]=\ln(d-1)$ (`:151`), the last two for either logarithm; the R2 inequality holds for this pair if and only if $d\le4$ (natural log, `:250`), respectively $d\le6$ (base 2, `:256`); for every $d\ge5$, respectively $d\ge7$, it is not true that every unital CPTP map on $M_d$ and every density matrix satisfy the R2 inequality (`:263`, `:279`); the four threshold instances (`:296`).
- `certified` for $d=2,\dots,12$: the closed forms and the signs, including the strict sign $D>0$ for $d\le4$, respectively $d\le6$ (`cert/out/oz2_p1.out` and `cert/out/oz2_p1_x.out`, Part 2; 22 decisions, all agreeing). The Lean statements give $D\ge0$ there, not $D>0$.
- `proved`: the criterion $D<0\iff(d/(d-1))^4<b$ for a general base $b$ (proof below); it is used only in Proposition 7.1.

*Proof (by hand; the Lean proof does not depend on it).* $T(X)=\tfrac1d\sum_{i,j}E_{ij}XE_{ji}$, since $\sum_{i,j}E_{ij}XE_{ji}=\sum_{i,j}X_{jj}E_{ii}=\mathrm{Tr}(X)I_d$; so $T$ is CP with Kraus operators $d^{-1/2}E_{ij}$. $\mathrm{Tr} T(X)=\mathrm{Tr}X$ and $T(I_d)=I_d$.

$\varphi^{1/2}=P_{d-1}/(d-1)^{1/2}$ has trace $(d-1)^{1/2}$, so $T(\varphi^{1/2})=(d-1)^{1/2}I_d/d$ and $\mathrm{Tr}[T(\varphi^{1/2})^2]=(d-1)/d$; with $\kappa=1$, $\mathrm{LHS}=1/d$. $T(\varphi)=I_d/d$ has $\mathrm{Tr} \eta=\ln d$, and $\varphi$ has $d-1$ eigenvalues $1/(d-1)$ and one eigenvalue 0, so $\mathrm{Tr} \eta(\varphi)=\ln(d-1)$; with $\theta=1/d$, $G=\tfrac1d\ln\tfrac d{d-1}$. Then $D=4G/\ln b-\mathrm{LHS}$ is as stated, and $D<0$ iff $4\ln\tfrac d{d-1}<\ln b$ iff $(d/(d-1))^4<b$.

The sequence $d/(d-1)=1+1/(d-1)$ is strictly decreasing in $d\ge2$. By F5, $(5/4)^4<e<(4/3)^4$: so $(d/(d-1))^4<e$ for all $d\ge5$ and $(d/(d-1))^4>e$ for $d\le4$. By F5, $(7/6)^4<2<(6/5)^4$: so $(d/(d-1))^4<2$ for all $d\ge7$ and $(d/(d-1))^4>2$ for $d\le6$. ∎

*Check at the smallest case.* $d=2$: $\varphi=E_{00}$, $\mathrm{LHS}=\tfrac12$, $G=\tfrac12\ln2$; base 2 gives $D=2-\tfrac12=\tfrac32$, which is the archived value ("exact rational D = 3/2").

**Remark 4.2.** $T$ is unital, so under R2 the inequality fails even within the unital variant (§5.5).

## 5. The variant: nonnegative entropy gain, in particular unital channels

**This section does not concern the printed question.** It concerns the restricted statements obtained by adding a hypothesis on $T$ (or on the pair $(T,\varphi)$) that the printed sentence does not contain. The two facts that bear on the relation between the variant and the source are: the printed hypothesis is "CPTP map"; and the commutative model in Ozawa's [arXiv:2009.00837](https://arxiv.org/abs/2009.00837) (proof of Lemma 2) uses a doubly stochastic matrix. Nothing more is asserted about that relation.

Throughout §5.1–5.3, densities are normalized by $\mathrm{Tr}$, the norm and entropy use $\mathrm{Tr}$, and the logarithm is natural (reading R1-ln); other readings are treated in §5.4–5.5.

### 5.1 The dilation

**Lemma 5.1 (`proved`; standard, see §5.6).** Let $T(X)=\sum_{i=1}^kK_iXK_i^{\ast}$ be CP and $\mathrm{Tr}$-preserving from $M_n$ to $M_m$, and define $V:\mathbb C^n\to\mathbb C^m\otimes\mathbb C^k$ by $V\xi=\sum_iK_i\xi\otimes e_i$, with $(e_i)$ the standard basis of $\mathbb C^k$. Then:

- (a) $V^{\ast}V=I_n$, and $\mathrm{Tr}[(Z\otimes I_k)VXV^{\ast}]=\mathrm{Tr}[Z T(X)]$ for all $Z\in M_m$, $X\in M_n$.
- (b) For $\rho\ge0$ in $M_n$ and every $f:[0,\infty)\to\mathbb R$ with $f(0)=0$: $f(V\rho V^{\ast})=Vf(\rho)V^{\ast}$. In particular $(V\rho V^{\ast})^{1/2}=V\rho^{1/2}V^{\ast}$ and $\mathrm{Tr} \eta(V\rho V^{\ast})=\mathrm{Tr} \eta(\rho)$.
- (c) For $\rho\ge0$ in $M_n$, the support of $V\rho V^{\ast}$ is contained in $\mathrm{supp}(T(\rho))\otimes\mathbb C^k$.

*Proof.* (a) $V^{\ast}(\zeta\otimes e_i)=K_i^{\ast}\zeta$, so $V^{\ast}V=\sum_iK_i^{\ast}K_i=I_n$ and $VXV^{\ast}=\sum_{i,j}K_iXK_j^{\ast}\otimes\lvert e_i\rangle\langle e_j\rvert$. Multiplying by $Z\otimes I_k$ and taking the trace leaves the terms $i=j$: $\sum_i\mathrm{Tr}[ZK_iXK_i^{\ast}]=\mathrm{Tr}[Z T(X)]$.

(b) Write $\rho=\sum_ar_a\lvert a\rangle\langle a\rvert$ in an orthonormal eigenbasis. The vectors $V\lvert a\rangle$ are orthonormal because $V$ is an isometry, so $V\rho V^{\ast}=\sum_ar_a\lvert Va\rangle\langle Va\rvert$ is a spectral decomposition on the range of $V$, and $V\rho V^{\ast}$ vanishes on the orthogonal complement of that range. Hence $f(V\rho V^{\ast})=\sum_af(r_a)\lvert Va\rangle\langle Va\rvert+f(0)(I-VV^{\ast})=Vf(\rho)V^{\ast}$. The last claim follows from $\mathrm{Tr}[V\eta(\rho)V^{\ast}]=\mathrm{Tr}[\eta(\rho)V^{\ast}V]$.

(c) Let $Q$ be the projection onto the kernel of $T(\rho)$. By (a), $\mathrm{Tr}[(Q\otimes I_k)V\rho V^{\ast}]=\mathrm{Tr}[Q T(\rho)]=0$. For positive semidefinite $A,B$, $\mathrm{Tr}[AB]=\mathrm{Tr}[(A^{1/2}B^{1/2})^{\ast}(A^{1/2}B^{1/2})]$, so $\mathrm{Tr}[AB]=0$ forces $A^{1/2}B^{1/2}=0$ and then $AB=0$. Hence $(Q\otimes I_k)V\rho V^{\ast}=0$, i.e. the range of $V\rho V^{\ast}$ lies in the range of $(I_m-Q)\otimes I_k$. ∎

### 5.2 The Rényi-1/2 bound

For $\hat\rho\ge0$ and $\sigma\ge0$ on the same space with $\mathrm{supp}(\hat\rho)\subseteq\mathrm{supp}(\sigma)$, let $\ln\sigma=\sum_c\ln(s_c)\lvert c\rangle\langle c\rvert$, the sum over an orthonormal family of eigenvectors of $\sigma$ with eigenvalues $s_c>0$, and

```math
D(\hat\rho\Vert\sigma)=-\mathrm{Tr}\,\eta(\hat\rho)-\mathrm{Tr}[\hat\rho\ln\sigma].
```

$\sigma$ is not required to have trace one.

**Lemma 5.2 (`proved`; known: Petz; Tomamichel Corollary 4.21, see §5.6).** Let $\hat\rho\ge0$ with $\mathrm{Tr}\hat\rho=1$ and $\sigma\ge0$ with $\mathrm{supp}(\hat\rho)\subseteq\mathrm{supp}(\sigma)$. Then $\mathrm{Tr}[\hat\rho^{1/2}\sigma^{1/2}]>0$ and

```math
D(\hat\rho\Vert\sigma)\ \ge\ -2\ln\mathrm{Tr}\bigl[\hat\rho^{1/2}\sigma^{1/2}\bigr].
```

*Proof.* Let $\hat\rho=\sum_{a\in A}r_a\lvert a\rangle\langle a\rvert$ and $\sigma=\sum_{c\in C}s_c\lvert c\rangle\langle c\rvert$ with $r_a>0$, $s_c>0$ and orthonormal families $(\lvert a\rangle)_{a\in A}$, $(\lvert c\rangle)_{c\in C}$ spanning the two supports. Put $w_{ac}=\lvert\langle a\vert c\rangle\rvert^2\ge0$. For each $a\in A$ the vector $\lvert a\rangle$ lies in the support of $\sigma$, so $\sum_{c\in C}w_{ac}=1$. Define, for real $\alpha$,

```math
F(\alpha)=\sum_{a\in A,\ c\in C}w_{ac}\,r_a^{\alpha}s_c^{1-\alpha}.
```

Then $F(\tfrac12)=\mathrm{Tr}[\hat\rho^{1/2}\sigma^{1/2}]$, and $F(1)=\sum_ar_a\sum_cw_{ac}=\sum_ar_a=1$. Since $\sum_{a,c}w_{ac}=\lvert A\rvert\ge1$, some $w_{ac}$ is positive, so $F(\alpha)>0$ for every $\alpha$; in particular $F(\tfrac12)>0$.

$F(\alpha)=\sum_jc_je^{\alpha t_j}$ over the pairs $j=(a,c)$ with $w_{ac}>0$, where $c_j=w_{ac}s_c>0$ and $t_j=\ln r_a-\ln s_c$. For real $\alpha,\beta$ and $\lambda\in(0,1)$, Hölder's inequality with exponents $1/\lambda$, $1/(1-\lambda)$ gives

```math
F(\lambda\alpha+(1-\lambda)\beta)=\sum_j\bigl(c_je^{\alpha t_j}\bigr)^{\lambda}\bigl(c_je^{\beta t_j}\bigr)^{1-\lambda}\le F(\alpha)^{\lambda}F(\beta)^{1-\lambda},
```

so $f=\ln F$ is convex on $\mathbb R$; it is differentiable. A differentiable convex function lies above its tangents: $f(\tfrac12)\ge f(1)-\tfrac12f'(1)$. Here $f(1)=0$ and

```math
f'(1)=F'(1)=\sum_{a,c}w_{ac}r_a(\ln r_a-\ln s_c)=\sum_ar_a\ln r_a-\sum_{a,c}w_{ac}r_a\ln s_c=-\mathrm{Tr}\,\eta(\hat\rho)-\mathrm{Tr}[\hat\rho\ln\sigma]=D(\hat\rho\Vert\sigma),
```

using $\sum_cw_{ac}=1$ in the first sum. Hence $\ln F(\tfrac12)\ge-\tfrac12D(\hat\rho\Vert\sigma)$. ∎

*Check at the smallest case.* Dimension 1: $\hat\rho=1$, $\sigma=s>0$: $D=-\ln s$ and $-2\ln s^{1/2}=-\ln s$; equality.

### 5.3 Theorem B and the variant

**Theorem B (`proved`; an application of known inequalities, §5.6; claim OZ2-4).** Let $n,m\ge1$, let $T:M_n\to M_m$ be completely positive and $\mathrm{Tr}$-preserving, and let $\rho\in M_n$ with $\rho\ge0$, $\mathrm{Tr}\rho=1$. Put

```math
x^2=\mathrm{Tr}\bigl[T(\rho^{1/2})^2\bigr]=\lVert T(\rho^{1/2})\rVert_2^2,\qquad
y=\mathrm{Tr}\bigl[T(\rho^{1/2})\,T(\rho)^{1/2}\bigr],\qquad
g=H(T\rho)-H(\rho).
```

Then $0<y\le x$ and

```math
1-x^2\ \le\ -\ln x^2\ \le\ -2\ln y\ \le\ g.
```

*Proof.* Take a Kraus form of $T$ and the isometry $V$ of Lemma 5.1. Put $\hat\rho=V\rho V^{\ast}$ and $\sigma=T(\rho)\otimes I_k$. Then $\hat\rho\ge0$, $\mathrm{Tr}\hat\rho=\mathrm{Tr}[\rho V^{\ast}V]=1$, $\sigma\ne0$ because $\mathrm{Tr} T(\rho)=1$, and $\mathrm{supp}(\hat\rho)\subseteq\mathrm{supp}(\sigma)$ by Lemma 5.1(c).

*Step 1: $g=D(\hat\rho\Vert\sigma)$.* By Lemma 5.1(b), $\mathrm{Tr} \eta(\hat\rho)=H(\rho)$. The positive eigenvalues of $\sigma$ are those of $T(\rho)$, with eigenvectors $\lvert c\rangle\otimes e_i$, so $\ln\sigma=(\ln T(\rho))\otimes I_k$ with $\ln T(\rho)$ defined on the support of $T(\rho)$ as in §5.2. By Lemma 5.1(a) with $Z=\ln T(\rho)$, $\mathrm{Tr}[\hat\rho\ln\sigma]=\mathrm{Tr}[\ln T(\rho) T(\rho)]=-H(T\rho)$. So $D(\hat\rho\Vert\sigma)=-H(\rho)+H(T\rho)=g$.

*Step 2: $\mathrm{Tr}[\hat\rho^{1/2}\sigma^{1/2}]=y$.* $\hat\rho^{1/2}=V\rho^{1/2}V^{\ast}$ by Lemma 5.1(b) and $\sigma^{1/2}=T(\rho)^{1/2}\otimes I_k$. Lemma 5.1(a) with $Z=T(\rho)^{1/2}$, $X=\rho^{1/2}$ gives $\mathrm{Tr}[\hat\rho^{1/2}\sigma^{1/2}]=\mathrm{Tr}[T(\rho)^{1/2}T(\rho^{1/2})]=y$.

*Step 3.* Lemma 5.2 gives $y>0$ and $g\ge-2\ln y$.

*Step 4: $y\le x$.* $T(\rho^{1/2})$ and $T(\rho)^{1/2}$ are Hermitian. By the Cauchy–Schwarz inequality for the inner product $\langle A,B\rangle=\mathrm{Tr}[A^{\ast}B]$, $y\le(\mathrm{Tr}[T(\rho^{1/2})^2])^{1/2}(\mathrm{Tr}[T(\rho)])^{1/2}=x$. So $0<y\le x$ and $-2\ln y\ge-2\ln x=-\ln x^2$.

*Step 5.* F3 at $u=x^2>0$: $1-x^2\le-\ln x^2$. ∎

*Checks at the smallest cases.* (i) $n=m=1$, $T=\mathrm{id}$: $x=y=1$, $g=0$; the chain is $0\le0\le0\le0$. (ii) `repl` on $M_2$ at $\rho=I_2/2$ (Lemma 3.1 with $s=\kappa=\theta=1$): $x^2=2$, $y=\mathrm{Tr}[2^{1/2}E_{00}E_{00}]=2^{1/2}$, $g=-\ln2$; the chain is $-1\le-\ln2\le-\ln2\le-\ln2$, true by F2, with equality in the last two links. (iii) Depolarizing on $M_2$ at a pure state: $x^2=\tfrac12$, $y=2^{-1/2}$, $g=\ln2$; the chain is $\tfrac12\le\ln2\le\ln2\le\ln2$.

*Numerical support (`numerical`; exploration only; none of it is a proof or a certificate).*
- exploratory run of 2026-11-28 (the exploration notes `LAB.md` (development repository), section "Results: P2", with its logs; an implementation independent of `scripts/rows.py`): 12,000 random instances for $d=2,\dots,5$ and 13 rectangular size pairs, 150 adversarial optima, 20,000 stand-alone instances of Lemma 5.2, and 220 worst cases re-checked at 50 and 80 digits. No link of the chain and neither identity (Steps 1 and 2) was violated; every negative margin is at rounding level and sits at an exact-equality instance.
- `prover/sanity.py` part (1): 126 random instances with sizes $(n,m)$ from $(1,1)$ to $(4,4)$, including rank-deficient inputs; every link holds up to rounding at 40 digits (log in `prover/sanity.log`).
- `scripts/rows.py` Part B: 156 instances (`logs/rows.log`).

**Lemma 5.3 (`proved`; known; claim OZ2-11).** Let $T:M_n\to M_m$ be positive and $\mathrm{Tr}$-preserving with $T(I_n)\le I_m$. Then $H(T\rho)\ge H(\rho)$ for every density matrix $\rho\in M_n$. For $n=m$ the hypothesis $T(I)\le I$ is equivalent to $T(I)=I$.

*Proof.* Write $\rho=\sum_{a=1}^nr_a\lvert a\rangle\langle a\rvert$ and $T(\rho)=\sum_{c=1}^mq_c\lvert c\rangle\langle c\rvert$ in orthonormal eigenbases, and put $S_{ca}=\langle c\vert T(\lvert a\rangle\langle a\rvert)\vert c\rangle\ge0$. Then $q_c=\sum_aS_{ca}r_a$; $\sum_cS_{ca}=\mathrm{Tr} T(\lvert a\rangle\langle a\rvert)=1$; and $t_c=\sum_aS_{ca}=\langle c\vert T(I_n)\vert c\rangle\le1$. So $q_c$ is the convex combination of $r_1,\dots,r_n$ and $0$ with weights $S_{c1},\dots,S_{cn}$ and $1-t_c$. As $\eta$ is concave with $\eta(0)=0$, $\eta(q_c)\ge\sum_aS_{ca}\eta(r_a)$. Summing over $c$: $H(T\rho)\ge\sum_a\bigl(\sum_cS_{ca}\bigr)\eta(r_a)=H(\rho)$. If $n=m$ and $T(I)\le I$, then $I-T(I)\ge0$ has trace $n-n=0$, so $T(I)=I$. ∎

*Check at the smallest case.* $n=1$: $T(1)=\omega$ with $\omega\le I_m$ automatically, and the claim is $H(\omega)\ge0$.

**Corollary B1 (the variant; `proved`; claim OZ2-11).** Let $T:M_n\to M_m$ be CP and $\mathrm{Tr}$-preserving and $\rho$ a density matrix with $g=H(T\rho)-H(\rho)\ge0$. Then

```math
1-\lVert T(\rho^{1/2})\rVert_2^2\ \le\ H(T\rho)-H(\rho)\ \le\ 4\bigl(H(T\rho)-H(\rho)\bigr),
```

and the same with the entropies taken to base 2 (the right side is then $4g/\ln2\ge g$). The hypothesis $g\ge0$ holds in each of these cases:

1. $T(I_n)\le I_m$; in particular every unital CPTP map on $M_d$ (Lemma 5.3);
2. $\rho$ pure (then $H(\rho)=0\le H(T\rho)$), for every CPTP map $T$.

So the inequality printed in the question, with reading R1 in either base, holds for every unital CPTP map and every density matrix, and it holds with the constant 4 replaced by 1 in natural-log units.

*Proof.* Theorem B gives $1-x^2\le g$; $g\le4g\le4g/\ln2$ because $g\ge0$ and $0<\ln2<1$. ∎

### 5.4 Reading R6 with natural logarithm, for square and $\tau$-preserving maps

**Corollary B2 (`proved`; claim OZ2-10; this is Theorem A (c3)).** Let $T:M_n\to M_m$ be CP and $\tau$-preserving ($\tau_m\circ T=\tau_n$; for $n=m$: any CPTP map), and let $\varphi\ge0$ in $M_n$ with $\tau_n(\varphi)=1$. Under R6-ln,

```math
D=4\Bigl(\tfrac1m\mathrm{Tr}\,\eta(T\varphi)-\tfrac1n\mathrm{Tr}\,\eta(\varphi)\Bigr)-\Bigl(1-\mathrm{Tr}\bigl[T(\varphi^{1/2})^2\bigr]\Bigr)\ \ge\ 0,
```

and $D\ge3-4\ln2>0$ if $m\ge2$.

*Proof.* Put $T'=(n/m)T$ and $\rho=\varphi/n$. $T'$ is CP, and $\mathrm{Tr} T'(X)=(n/m)\cdot m \tau_m(T(X))=n \tau_n(X)=\mathrm{Tr}X$, so $T'$ is $\mathrm{Tr}$-preserving; $\mathrm{Tr}\rho=1$. Let $x'^2$ and $g'$ be the quantities of Theorem B for $(T',\rho)$, and $\rho'=T'(\rho)$, a density matrix in $M_m$.

$T(\varphi)=n\cdot(m/n)T'(\rho)=m\rho'$. As in the proof of Lemma 2.3, $\tfrac1m\mathrm{Tr} \eta(m\rho')=H(\rho')-\ln m$ and $\tfrac1n\mathrm{Tr} \eta(n\rho)=H(\rho)-\ln n$, so the gain of the reading is $G=g'+\ln(n/m)$. Also $T(\varphi^{1/2})=n^{1/2}(m/n)T'(\rho^{1/2})$, so $\mathrm{Tr}[T(\varphi^{1/2})^2]=(m^2/n)x'^2$.

Put $u=mx'^2/n>0$. By Theorem B, $g'\ge-\ln x'^2$, hence $4G\ge-4\ln x'^2+4\ln(n/m)=-4\ln u$, and

```math
D\ \ge\ -4\ln u-1+mu=:f_m(u).
```

*Case $m\ge2$.* $f_m$ is convex on $(0,\infty)$ with $f_m'(u)=-4/u+m$, so its minimum is at $u=4/m$: $f_m(4/m)=3+4\ln(m/4)\ge3+4\ln(2/4)=3-4\ln2>0$ by F2.

*Case $m=1$.* Then $T'(X)=\mathrm{Tr}X$ and $x'^2=(\mathrm{Tr}\rho^{1/2})^2\le\mathrm{Tr}[I_n]\mathrm{Tr}[\rho]=n$ by Cauchy–Schwarz, so $u=x'^2/n\le1$ and $\ln u\le0$. By F3, $1-u\le-\ln u\le-4\ln u$, i.e. $f_1(u)\ge0$. ∎

*Checks at the smallest cases.* (i) $n=m=1$: $u=1$, $D=0$ (archived: `id_M1`, R6-ln, $D=0$). (ii) `repl` on $M_2$ at $\varphi=I_2$: $x'^2=2$, $u=2=4/m$, $g'=-\ln2=-\ln x'^2$, so both inequalities of the proof are equalities and $D=3-4\ln2$, the archived value (Table A, R6). The bound of the corollary is therefore attained at $d=2$. (iii) `id_M2`: $u=1$, $f_2(1)=1$, archived $D=1$. (iv) `tau2`: $m=1$, $u=1$, $D=0$, archived $D=0$.

*Numerical support (`numerical`; exploration only).* `prover/sanity.py` part (3): 141 instances, square and non-square, the smallest $D$ found being the `repl` value.

### 5.5 The unital variant under each reading

**Proposition 5.7 (`proved`; claim OZ2-11; the failures under R2 are `formalized`).** Consider the statement V: "for every $d\ge1$, every unital CPTP map $T$ on $M_d$ and every density matrix $\varphi$, the printed inequality holds". Under the 16 readings:

| Reading | V, natural log | V, base 2 | Reason |
| --- | --- | --- | --- |
| R1, R8 | true | true | Corollary B1 and Lemma 2.3 |
| R5, R6, R7 | true | true | below |
| R2 | false: fails for $d\ge5$; true for each $d\le4$ | false: fails for $d\ge7$; true for each $d\le5$; $d=6$: `open` | Proposition 4.1 (`formalized`: `lean/Pipeline/Ozawa2/Depolarizing.lean:263`, `:279`); below |
| R3, R4 | false: fails for $T=\mathrm{id}$, every $d\ge2$ | the same | Proposition A′ (2). At $d=2$ the Lean theorem `lean/Pipeline/Ozawa2/Readings.lean:222` has the identity as the witness in its proof, but its statement is not restricted to unital maps |

*Proof.* Let $T$ be unital CPTP on $M_d$ and $\varphi=s\rho$. By Lemma 2.3 the inequality is $1-\kappa sx^2\le(4\theta s/\ln b)g$, and by Lemma 5.3 and Theorem B, $g\ge0$ and $1-x^2\le g$. For R1, R5, R6, R7, R8 the coefficient $\kappa s$ is $1$ or $d$, so $1-\kappa sx^2\le1-x^2\le g$; and $4\theta s/\ln b$ is $4/\ln b$ or $4d/\ln b$, which is $\ge1$ for $b\in\lbrace e,2\rbrace$, so $g\le(4\theta s/\ln b)g$. For R2 the inequality is $1-x^2\le\tfrac{4}{d\ln b}g$, which follows from $1-x^2\le g$ whenever $4/(d\ln b)\ge1$: that is $d\le4$ for $b=e$, and $d\le5$ for $b=2$ (as $5\ln2<4$ by F2). The failures are Proposition 4.1 and Proposition A′ (2). For $b=2$, $d=6$ neither argument applies. ∎

### 5.6 Relation to known results (no novelty is claimed)

Theorem B is an application of known inequalities to the state $\hat\rho=V\rho V^{\ast}$ on $B\otimes E$ (output and environment). It is not presented as a new inequality. The sources below were read on 2026-11-28 unless marked otherwise.

- **Step 1** is the standard identity $H(E\vert B)_{\hat\rho}=-D(\hat\rho\Vert\hat\rho_B\otimes I_E)$ ([Tomamichel, arXiv:1504.00233v5](https://arxiv.org/abs/1504.00233), eqs. (5.9)–(5.12)) with $\hat\rho_B=T(\rho)$ and the invariance $H(V\rho V^{\ast})=H(\rho)$: the entropy gain equals $-H(E\vert B)_{\hat\rho}$. The dilation is the Stinespring form (the same book, §2.6.4, eq. (2.67)). According to [GATE-RECHECK-L1-2026-11-28.md](GATE-RECHECK-L1-2026-11-28.md) (rows 5a, 5b; not re-read here), neither Buscemi–Das–Wilde ([arXiv:1601.01207v3](https://arxiv.org/abs/1601.01207)) nor Das–Khatri–Siopsis–Wilde ([arXiv:1707.06584v2](https://arxiv.org/abs/1707.06584)) states or uses this identity for the entropy gain; their bound $H(N\rho)-H(\rho)\ge D(\rho\Vert N^{\dagger}N\rho)$ is proved differently. The identity is therefore not credited to them.
- **Lemma 5.2** is the monotonicity in $\alpha$ of the Petz–Rényi divergence between $\alpha=\tfrac12$ and $\alpha=1$: D. Petz, *Quasi-entropies for finite quantum systems*, Rep. Math. Phys. 23 (1986) 57–65 ([DOI 10.1016/0034-4877(86)90067-4](https://doi.org/10.1016/0034-4877(86)90067-4); bibliographic record checked through Crossref); Tomamichel, Definition 4.19 (eq. (4.86)) and Corollary 4.21 (convexity of $\alpha\mapsto\log\bar Q_\alpha$ and monotone increase of $\alpha\mapsto\bar D_\alpha$), where the second argument is any positive semidefinite operator. In entropic form it is $H(E\vert B)\le\bar H^{\downarrow}_{1/2}(E\vert B)$ (Tomamichel, Definition 5.2, eq. (5.16), and the paragraph after it, which states that these conditional entropies decrease in $\alpha$), with $\bar H^{\downarrow}_{1/2}(E\vert B)_{\hat\rho}=2\ln y$.
- **Step 4** is the Cauchy–Schwarz inequality. In the commutative, doubly stochastic case it is step (19) of Ozawa's [arXiv:2009.00837](https://arxiv.org/abs/2009.00837) (as recorded in [GATE.md](GATE.md) row 1; not re-read here). In entropic form it is $\bar H^{\downarrow}_{1/2}(E\vert B)\le\bar H^{\uparrow}_{1/2}(E\vert B)$, immediate from Tomamichel, Definition 5.2, eqs. (5.16)–(5.17) (a supremum is at least its value at $\sigma_B=\hat\rho_B$).
- **Steps 3 and 4 together** are $H(E\vert B)\le\bar H^{\uparrow}_{1/2}(E\vert B)$, and Tomamichel, Lemma 5.3, eq. (5.28), at $\alpha=\tfrac12$ gives $\bar H^{\uparrow}_{1/2}(E\vert B)_{\hat\rho}=\ln\mathrm{Tr}[(\mathrm{Tr}_E\hat\rho^{1/2})^2]=\ln x^2$, since $\mathrm{Tr}_E[V\rho^{1/2}V^{\ast}]=T(\rho^{1/2})$. So the middle of Theorem B, $g\ge-\ln\lVert T(\rho^{1/2})\rVert_2^2$, is a textbook inequality evaluated on the Stinespring state.
- **Complete dephasing** $\Delta(X)=\sum_iE_{ii}XE_{ii}$: the gain is the relative entropy of coherence $C_r(\rho)$, and $-\ln x^2=-\ln\sum_i\langle i\vert\rho^{1/2}\vert i\rangle^2$. Zhu–Hayashi–Chen, [arXiv:1706.00390v2](https://arxiv.org/abs/1706.00390), Proposition 5, eq. (58), give $C_{r,\alpha}(\rho)=\frac1{\alpha-1}\ln\lVert(\rho^{\alpha})^{\mathrm{diag}}\rVert_{1/\alpha}$ (attributed there to their reference [18], Chitambar–Gour, Phys. Rev. A 94 (2016) 052336, which was not read), and state that $C_{r,\alpha}$ is monotonically increasing in $\alpha$ (their §2.3, before eq. (55)). At $\alpha=\tfrac12$ the formula is $-\ln\sum_i\langle i\vert\rho^{1/2}\vert i\rangle^2$ (our substitution). So for dephasing, $g\ge-\ln x^2$ follows from a published statement.
- **Lemma 5.3** (gain $\ge0$ for unital maps) is classical: $T\rho$ is majorized by $\rho$ (Alberti–Uhlmann, *Stochasticity and Partial Order*, 1982; Ando, [Linear Algebra Appl. 118 (1989) 163–248](https://doi.org/10.1016/0024-3795(89)90580-6); cited for attribution, not re-read). The proof given above is self-contained.
- **Earlier partial cases in this work.** OZ2-2 (commutative doubly stochastic case with constant 2, from Ozawa's (18)–(19)) and OZ2-3 (pure inputs; mixed-unitary channels) are contained in Corollary B1. A doubly stochastic matrix $P$ acts as the unital CPTP map $X\mapsto\sum_{i,j}P_{ij}X_{jj}E_{ii}$ on $M_d$, and on diagonal $\varphi$ this reproduces the commutative statement, now with constant 1.

According to the priority re-check of 2026-11-28, the composite statement in terms of $T(\varphi^{1/2})$ for general channels, and the general unital corollary, were not found in the sources read there. "Not found" is a statement about those sources only.

## 6. Theorem C: the only universal constant is 1 (OZ2-5)

*Scope.* Theorem C and Remarks 6.1–6.2 concern the inequality with a free constant $c$ in place of the printed 4, for square maps, unnormalized trace and natural log; they are not a verdict on the printed question. U(4) is the printed inequality under reading R1-ln restricted to square maps. In §7.1 the pairs of Theorem C items 2 and 3 enter as witnesses, and item 4 as their consequence. No status word of this section changes.

**Theorem C (`proved`; claim OZ2-5).** For a real number $c$ let U($c$) be the statement: for every $d\ge1$, every CPTP map $T$ on $M_d$ and every density matrix $\rho\in M_d$ ($\mathrm{Tr}\rho=1$),

```math
1-\lVert T(\rho^{1/2})\rVert_2^2\ \le\ c\,\bigl(H(T\rho)-H(\rho)\bigr)\qquad(\text{unnormalized trace, natural logarithm}).
```

Then U($c$) holds if and only if $c=1$. More precisely, for $d\ge2$:

1. U(1) holds (Theorem B).
2. For the completely depolarizing channel $T_d(X)=\mathrm{Tr}(X)I_d/d$ (unital) and $\rho_d=P_{d-1}/(d-1)$: $1-x^2=1/d$ and $g=\ln\tfrac d{d-1}>0$, and the ratio satisfies
```math
1-\frac1d\ <\ \rho^{+}(d):=\frac{1/d}{\ln\frac d{d-1}}\ <\ 1 .
```
3. For the replacement channel $R_d(X)=\mathrm{Tr}(X)\omega_d$ with $\omega_d=P_{d-1}/(d-1)$, and $\rho=I_d/d$: $1-x^2=-\tfrac1{d-1}$ and $g=-\ln\tfrac d{d-1}<0$, and
```math
1\ <\ \rho^{-}(d):=\frac{1/(d-1)}{\ln\frac d{d-1}}\ <\ \frac d{d-1} .
```
4. U($c$) implies $\rho^{+}(d)\le c\le\rho^{-}(d)$ for every $d\ge2$, hence $c=1$.

In particular the constant 1 in Corollary B1 cannot be lowered, even for unital channels (item 2).

*Proof.* (2) $T_d$ is CPTP and unital, and $x^2=(d-1)/d$, $H(T_d\rho_d)=\ln d$, $H(\rho_d)=\ln(d-1)$ by the computation in the proof of Proposition 4.1 (which uses $\kappa=1$; here also $\theta=1$). With $u=1/d\in(0,\tfrac12]$, $\ln\tfrac d{d-1}=-\ln(1-u)$. F4 with $t=u/(1-u)$ (so that $1+t=1/(1-u)$ and $t/(1+t)=u$) gives $u<-\ln(1-u)<u/(1-u)$, hence $1-u<u/(-\ln(1-u))<1$.

(3) $R_d(X)=\sum_{i,j}K_{ij}XK_{ij}^{\ast}$ with $K_{ij}=\omega_d^{1/2}E_{ij}$, because $\sum_{i,j}E_{ij}XE_{ji}=\mathrm{Tr}(X)I_d$; and $\mathrm{Tr} R_d(X)=\mathrm{Tr}X$. So $R_d$ is CPTP. $\rho^{1/2}=I_d/d^{1/2}$ has trace $d^{1/2}$, so $R_d(\rho^{1/2})=d^{1/2}\omega_d$ and $x^2=d \mathrm{Tr} \omega_d^2=d/(d-1)$; $1-x^2=-1/(d-1)$. $H(R_d\rho)=H(\omega_d)=\ln(d-1)$ and $H(\rho)=\ln d$. With $t=1/(d-1)\in(0,1]$, $\ln\tfrac d{d-1}=\ln(1+t)$, and F4 gives $t/(1+t)<\ln(1+t)<t$, hence $1<t/\ln(1+t)<1+t=d/(d-1)$.

(4) Assume U($c$). Item 2 gives $1/d\le c\ln\tfrac d{d-1}$, i.e. $c\ge\rho^{+}(d)>1-1/d$ for all $d\ge2$, so $c\ge1$. Item 3 gives $-\tfrac1{d-1}\le-c\ln\tfrac d{d-1}$, i.e. $c\le\rho^{-}(d)<d/(d-1)$ for all $d\ge2$, so $c\le1$. With item 1, U($c$) holds iff $c=1$. ∎

*Checks at the smallest case.* $d=2$: item 3 is `repl` at $I_2/2$ ($1-x^2=-1$, $g=-\ln2$; archived, Table A row R1), and $\rho^{-}(2)=1/\ln2\in(1,2)$ by F2. Item 2 at $d=2$: $1-x^2=\tfrac12$, $g=\ln2$ (archived as R2 Part 2, $d=2$, where $G=\tfrac12g$), and $\rho^{+}(2)=1/(2\ln2)\in(\tfrac12,1)$ by F2.

*Lean.* The closed forms of item 2 ($1-x^2=1/d$, $H(T_d\rho_d)=\ln d$, $H(\rho_d)=\ln(d-1)$) are `formalized` for every $d\ge2$ (`lean/Pipeline/Ozawa2/Depolarizing.lean:127`, `:143`, `:151`). The bounds on $\rho^{\pm}(d)$, item 3 and item 4 are not formalized.

*Numerical support (`numerical`; exploration only).* The closed forms of items 2 and 3 for $d=2,\dots,6$ were reproduced by three routes in the exploratory run of 2026-11-28 (exact symbolic, Arb enclosure, and evaluation from the definitions; the exploration notes `LAB.md` (development repository), section "Results: P3", log `plans/P2P3/logs/p3_sharp.log`). That run is not a certificate; it is a candidate for one once the certificate run reruns it (§9, item N3). `prover/sanity.py` part (5) evaluates the same closed forms at definition level for $d=2,\dots,6$.

**Remark 6.1 (fixed dimension; $c^{-}(d)=1$ `proved`, $c^{+}(d)$ `open`).** For fixed $d\ge2$ the constants $c$ valid for all CPTP maps on $M_d$ form a closed interval $[c^{+}(d),c^{-}(d)]$: $c^{+}(d)$ is the supremum of $(1-x^2)/g$ over pairs with $g>0$ and $c^{-}(d)$ the infimum over pairs with $g<0$ (pairs with $g=0$ impose nothing, since then $1-x^2\le0$ by Theorem B). By Theorem B and items 2, 3,

```math
\rho^{+}(d)\ \le\ c^{+}(d)\ \le\ 1\ \le\ c^{-}(d)\ \le\ \rho^{-}(d),
```

and $c^{-}(d)=1$ by Proposition 6.1a below, so the last inequality is strict.

**Proposition 6.1a ($c^{-}(d)=1$ for every $d\ge2$; `proved`; claim OZ2-7; the argument was sketched by the R1 adversarial referee and is written out here).** For $0<\gamma<1$ let $T_\gamma$ on $M_d$ have Kraus operators $K_0=\mathrm{diag}(1,(1-\gamma)^{1/2},1,\dots,1)$ and $K_1=\gamma^{1/2}E_{01}$ (amplitude damping on $\mathrm{span}(e_0,e_1)$, the identity on the other basis vectors). Let $\rho=\mathrm{diag}(p,q,0,\dots,0)$ with $p>q>0$, $p+q=1$, and $t=(p/q)^{1/2}>1$. Then $g(\gamma)<0$ for small $\gamma>0$, and $(1-x^2)/g\to(t-1)/\ln t$ as $\gamma\to0^{+}$. Hence $c^{-}(d)=1$.

*Proof.* $K_0^{\ast}K_0+K_1^{\ast}K_1=\mathrm{diag}(1,1-\gamma,1,\dots,1)+\gamma E_{11}=I_d$, so $T_\gamma$ is CPTP. For a diagonal $X=\mathrm{diag}(a,c,0,\dots,0)$: $K_0XK_0^{\ast}=\mathrm{diag}(a,(1-\gamma)c,0,\dots)$ and $K_1XK_1^{\ast}=\gamma cE_{00}$, so $T_\gamma(X)=\mathrm{diag}(a+\gamma c,(1-\gamma)c,0,\dots,0)$. With $X=\rho^{1/2}$: $x^2=(p^{1/2}+\gamma q^{1/2})^2+(1-\gamma)^2q=1+2\gamma\bigl((pq)^{1/2}-q\bigr)+2\gamma^2q$. With $X=\rho$: $g(\gamma)=\eta(p+\gamma q)+\eta((1-\gamma)q)-\eta(p)-\eta(q)$, smooth on $[0,1)$ since both arguments stay positive, with $g(0)=0$ and $g'(0)=q\eta'(p)-q\eta'(q)=q\ln(q/p)<0$. Also $1-x^2$ vanishes at $\gamma=0$ with derivative $-2((pq)^{1/2}-q)=-2q^{1/2}(p^{1/2}-q^{1/2})$. So $g<0$ for small $\gamma>0$, and by the quotient of derivatives at $\gamma=0$ (both functions are smooth and the denominator's derivative is nonzero),

```math
\frac{1-x^2}{g}\ \longrightarrow\ \frac{2q^{1/2}(p^{1/2}-q^{1/2})}{q\ln(p/q)}=\frac{2(t-1)}{2\ln t}=\frac{t-1}{\ln t}.
```

So $c^{-}(d)\le(t-1)/\ln t$ for every $t>1$. With $t=1+u$, F4 gives $u/(1+u)<\ln(1+u)<u$, so $1<(t-1)/\ln t<1+u$, which tends to 1 as $u\to0^{+}$. Hence $c^{-}(d)\le1$, and $c^{-}(d)\ge1$ because every pair with $g<0$ has $1-x^2\le g<0$ by Theorem B, i.e. $(1-x^2)/g\ge1$. ∎

The endpoint $c^{+}(d)$ is not determined here. What the exploratory run of 2026-11-28 found at $d=3$ (the exploration notes `LAB.md` (development repository), section "Results: P3"), with its status words:

- **Claim OZ2-7 (`numerical`).** A CPTP map on $M_3$ and an input near $I_3/3$ with $g<0$ and ratio about $1.0154$ (a floating-point value from exploration, not a certified number; optimizer point, re-checked at 50 digits; `plans/P2P3/logs/p3_mpbest_cptp.log`). By Proposition 6.1a, $c^{-}(3)=1<\rho^{-}(3)$ (Theorem C item 3), so the right-hand bound above is not sharp; the optimizer value $1.0154$ (`numerical`) is consistent with this. (Before review round R1, $c^{-}(3)=1$ was recorded here as `heuristic`.)
- **`numerical`.** Over unital channels on $M_3$, and in a lighter scan over all CPTP maps, no ratio with $g>0$ above $\rho^{+}(3)$ was found; the best value agrees with $\rho^{+}(3)$ to 15 digits. That $c^{+}(3)=\rho^{+}(3)$ is `heuristic`.

None of this is used in Theorem C, which needs only the two explicit families.

**Remark 6.2 (flat inputs; `proved`; claim OZ2-8).** Let $T$ be CPTP on $M_d$ and $\rho=P_r/r$. Then $\rho^{1/2}=r^{1/2}\rho$, so $T(\rho^{1/2})=r^{1/2}T(\rho)$ and

```math
1-x^2=1-r\,\mathrm{Tr}\bigl[T(\rho)^2\bigr],\qquad g=H(T\rho)-\ln r ;
```

both depend only on the spectrum of $T(\rho)$. In particular every CPTP map with $T(P_r/r)=I_d/d$ has $1-x^2=1-r/d$ and $g=\ln(d/r)$, the values of the depolarizing channel at this input. For $d=3$, $r=2$: every unital $T$ with $T(P_2/2)=I_3/3$ has ratio $\rho^{+}(3)$. One such channel other than the depolarizing channel is $T(X)=\tfrac13\sum_{k=0}^{2}C^kXC^{-k}$ with $C$ the cyclic shift $e_i\mapsto e_{i+1}$ (indices mod 3): it is a mixture of unitary conjugations, $\sum_kC^k(E_{00}+E_{11})C^{-k}=2I_3$ gives $T(P_2/2)=I_3/3$, and $T(E_{01})=\tfrac13(E_{01}+E_{12}+E_{20})\ne0$ while the depolarizing channel sends $E_{01}$ to 0. So the unital channels attaining the value $\rho^{+}(3)$ are not unique. (The exploratory run found this value attained by channels of several Kraus ranks; `numerical`, `plans/P2P3/logs/p3_mpbest_unital.log`.)

*Check at the smallest case.* $d=2$, $r=1$, depolarizing: $1-x^2=\tfrac12$, $g=\ln2$, as in the check after Theorem C.

**Remark 6.3.** An earlier figure in `CARD.md` for the largest ratio over unital channels came from random sampling that missed rank-deficient inputs; item 2 of Theorem C shows that the supremum over all dimensions is 1.

## 7. Readings outside the list

These are not among the 16 readings and are not part of Theorem A. They are recorded so that the limits of §2.4 are exact. Propositions 7.1, 7.3 and Lemma 7.4 are `proved`, with the finite witnesses of Proposition 7.1 items 1, 4–6 and of Proposition 7.3 `certified` where §9 says so (pairs N48 and N9; the general families stay `proved`); Proposition 7.2 (spectral norm, bases $e$ and 2) is `certified` under convention F (pair N12), its square witnesses under N, B, B′, B″, B‴ are `certified` (pair N9, item N9 (f)), and under A and A⁺ its values are those of F with the identification `proved`. Proposition 7.2′ (spectral norm, every other base) is `proved`; the cells it lists as not decided in this version are `open`.

### 7.1 Other logarithm bases

**Proposition 7.1 (`proved`; claim OZ2-12).** Let $b>1$ be any base, and keep the eight normalizations R1–R8.

1. From the exact values of Table A (`certified` LHS and $G$), $D_b=4G/\ln b-\mathrm{LHS}$ is negative for the $d=2$ witness exactly in these ranges: `repl` under R1 and R8: $b<16$; R2: $b<4$; R5: $b<2^{8/3}$; R6: $b<2^{4/3}$; R7: $b<256$; R3, R4: every $b>1$ (and `id_M2` has $D_b=-\tfrac12$ for every $b$). `Tr` under R6: $b<2^{8/3}$.
2. R2: negative for every $b>1$, with a unital witness (Proposition 4.1: choose $d$ with $(d/(d-1))^4<b$).
3. R7: negative for every $b>1$ (the pair of Theorem C item 3 with $d\ge2$ and $d\ge1+\tfrac14\ln b$).
4. R1 and R8: negative for every $b\ne e^4$, for every class (square witnesses). At $b=e^4$:
   - R1: positive for (S-sq) and (S-Tr); negative for (S-τ): `tau2` at $\varphi=I_2/2$ has $\mathrm{LHS}=\tfrac12$, $G=-\tfrac12\ln2$, $D_b=-2\ln2/\ln b-\tfrac12<0$ for every $b>1$.
   - R8: positive for (S-sq) and (S-τ); negative for (S-Tr): $T:M_1\to M_2$, $T(1)=E_{00}$, at $\varphi=1$ has $\mathrm{LHS}=1-\tau_2(E_{00})=\tfrac12$, $G=\tau_2(\eta(E_{00}))-\eta(1)=0$, $D_b=-\tfrac12$ for every $b$.
5. R6:
   - (S-Tr): negative for every $b>1$. $T=\mathrm{Tr}:M_n\to M_1$ at $\varphi=nE_{00}$ (so $\tau_n(\varphi)=1$) has $\mathrm{LHS}=1-n$, $G=-(n-1)\ln n$ and $D_b=(n-1)\bigl(1-4\ln n/\ln b\bigr)$, which is negative as soon as $n^4>b$.
   - (S-sq): positive if and only if $b\ge2^{4/3}$.
   - (S-τ): positive if and only if $2^{4/3}\le b\le e^4$. Negative for $b<2^{4/3}$ (`repl`, item 1) and for every $b>e^4$: for integers $n\ge2$, $T_n=\mathrm{Tr}(\cdot)/n:M_n\to M_1$ at $\varphi=nP_{n-1}/(n-1)$ has $\mathrm{LHS}=\tfrac1n$, $G=\ln\tfrac n{n-1}$, and $D_b<0$ if and only if $b>(n/(n-1))^{4n}$; these thresholds decrease to $e^4$. Exact instance: $n=3$ at $b=2^8$ ($D_b=\ln\tfrac32/(2\ln2)-\tfrac13<0$, i.e. $(3/2)^3<4$). The case $n=2$ is `tau2` at $\varphi=2E_{00}$ ($D_b=4\ln2/\ln b-\tfrac12$, negative iff $b>2^8$).
6. R5:
   - (S-sq): positive if and only if $b\ge2^{8/3}$ (`repl` negative for $b<2^{8/3}$, item 1).
   - (S-Tr): positive if and only if $2^{8/3}\le b\le2^8$. Negative for $b<2^{8/3}$ (`repl`) and for $b>2^8$ ($T:M_1\to M_2$, $T(1)=I_2/2$, at $\varphi=1$: $\mathrm{LHS}=1-\mathrm{Tr}(I_2/4)=\tfrac12$, $G=\mathrm{Tr} \eta(I_2/2)-\eta(1)=\ln2$, $D_b=4\ln2/\ln b-\tfrac12$). The positive part rests on Theorem B and Lemma 7.4.
   - (S-τ): negative for every $b>1$. For $n\ge2$, $T:M_n\to M_{2n}$, $X\mapsto X\otimes I_2$, at $\varphi=nE_{00}$ has $\mathrm{LHS}=1-2n$, $G=-n\ln n$, $D_b=2n-1-4n\ln n/\ln b$, and $D_b\le-1$ whenever $n^2\ge b$. Exact instances: $n=4$, $b=16$ and $n=16$, $b=2^8$, both $D_b=-1$. (The earlier witness `tau2` at $\varphi=2E_{00}$, $D_b=8\ln2/\ln b-\tfrac12$, covers only $b>2^{16}$.)

Items 1–6 are under convention F; the readings R2, R3, R4, R7 are negative for every base and every class by items 1–3. Every cell of the 8 normalizations × 3 classes × all bases $b>1$ is decided; none is left open (this concerns the two Hilbert–Schmidt norms; the spectral norm at other bases is Proposition 7.2′). (Before review round R2, three ranges were left open: R6 (S-τ) for $e^4<b\le2^8$, R5 (S-Tr) for $2^{8/3}\le b\le2^8$, R5 (S-τ) for $2^{8/3}\le b\le2^{16}$.)

*Proof.* (1) With $\mathrm{LHS}=-L$ and $G=-q\ln2$ ($L,q>0$): $D_b<0$ iff $\ln b<4q\ln2/L$ iff $b<2^{4q/L}$; Table A gives $(q,L)=(1,1),(\tfrac12,1),(2,3),(1,3),(2,1),(1,1)$ for `repl` under R1, R2, R5, R6, R7, R8, and $(2,3)$ for `Tr` under R6. Under R3 and R4, $\mathrm{LHS}=0$ and $G<0$ for `repl`. (2) $(d/(d-1))^4\to1$. (3) By Lemma 2.3 the inequality under R7 is $1-x^2\le(4d/\ln b)g$. For the pair of Theorem C item 3, with $t=1/(d-1)$: $D_b=-(4d/\ln b)\ln(1+t)+t$, and $\ln(1+t)>t/(1+t)=1/d$ by F4, so $D_b<-4/\ln b+1/(d-1)\le0$ when $d-1\ge\tfrac14\ln b$. (4) By Lemma 2.3 the inequality is U($c$) of Theorem C with $c=4/\ln b$, for square maps; by Theorem C it fails for some $d$ unless $c=1$. For $c=1$ ($b=e^4$): R1 is Theorem B for every $\mathrm{Tr}$-preserving CP map of any sizes, hence (S-sq) and (S-Tr); R8 on square maps is R1 by Lemma 2.3. R8, (S-τ): with $T'=(n/m)T$, $\rho=\varphi/n$, $x'^2$, $g'$ as in the proof of Corollary B2, the $\tau$-entropy gain is $G=g'+\ln(n/m)$ and $\tau_m[T(\varphi^{1/2})^2]=\tfrac1m\cdot\tfrac{m^2}nx'^2=u$ with $u=mx'^2/n$; Theorem B gives $G\ge-\ln x'^2+\ln(n/m)=-\ln u\ge1-u=\mathrm{LHS}$ by F3. The two negative pairs: `tau2` is CP and $\tau$-preserving; at $\varphi=I_2/2$, $\varphi^{1/2}=2^{-1/2}I_2$, $T(\varphi^{1/2})=2^{-1/2}$, $\mathrm{LHS}=\tfrac12$; $T\varphi=\tfrac12$, $\eta(\tfrac12)=\tfrac12\ln2$, $\mathrm{Tr} \eta(\varphi)=\ln2$, $G=-\tfrac12\ln2$ (archived for $b=e,2$: rows `R1-ln:tau2`, `R1-log2:tau2`, `fails`). $T:M_1\to M_2$, $T(1)=E_{00}$, has Kraus operator the column $e_0$, is $\mathrm{Tr}$-preserving and not $\tau$-preserving; the values are as stated.

(5) (S-Tr): $\mathrm{Tr}:M_n\to M_1$ is CP and $\mathrm{Tr}$-preserving (Kraus operators the rows $e_j^{\ast}$). $\varphi^{1/2}=n^{1/2}E_{00}$, $T(\varphi^{1/2})=n^{1/2}$, $\mathrm{LHS}=1-n$. $T\varphi=n$ with $\theta_1=1$: $\eta(n)=-n\ln n$; $\tfrac1n\mathrm{Tr} \eta(nE_{00})=-\ln n$; $G=-(n-1)\ln n$. Then $D_b=-4(n-1)\ln n/\ln b+(n-1)$, negative iff $\ln b<4\ln n$.

(S-sq), and (S-τ) in the range $2^{4/3}\le b\le e^4$. Put $c=4/\ln b$. *Bounds on $x^2$.* For $T:M_d\to M_d$ positive and $\mathrm{Tr}$-preserving and $\rho$ a density matrix with eigenvalues $r_a\in[0,1]$, $Y=T(\rho^{1/2})\ge0$ has $\mathrm{Tr}Y=\sum_ar_a^{1/2}\in[1,d^{1/2}]$ ($r_a^{1/2}\ge r_a$; Cauchy–Schwarz), and $(\mathrm{Tr}Y)^2/d\le\mathrm{Tr}Y^2\le(\mathrm{Tr}Y)^2$; so $1/d\le x^2\le d$. *Square maps.* By Lemma 2.3 ($\kappa s=d$, $\theta s=1$) and Theorem B, $D=cg-1+dx^2\ge h(v):=-c\ln v-1+dv$ with $v=x^2\in[1/d,d]$. $d=1$: $T=\mathrm{id}$ and $D=0$. $h$ is convex with minimum over $(0,\infty)$ at $v^{\ast}=c/d$. Write $c_{\max}=3/\ln2$, the value of $c$ at $b=2^{4/3}$; by F2, $4<c_{\max}<6$. Let $b\ge2^{4/3}$, i.e. $0<c\le c_{\max}$.
- $c<1$: $v^{\ast}<1/d$, so $h\ge h(1/d)=c\ln d>0$.
- $d=2$, $1\le c\le4$: $v^{\ast}\in[\tfrac12,2]$, $\min h=k(c):=c(1+\ln2-\ln c)-1$, which is concave in $c$ with $k(1)=\ln2>0$ and $k(4)=3-4\ln2>0$, hence positive on $[1,4]$.
- $d=2$, $4<c\le c_{\max}$: $v^{\ast}>2$, so $h\ge h(2)=3-c\ln2\ge3-c_{\max}\ln2=0$.
- $d\ge3$, $1\le c\le c_{\max}$: $v^{\ast}=c/d<2<d$ and $v^{\ast}\ge1/d$, so $\min h=k_d(c):=c(1+\ln d-\ln c)-1$, concave in $c$, with $k_d(1)=\ln d>0$ and $k_d(c_{\max})\ge c_{\max}(1+\ln3-\ln6)-1=c_{\max}(1-\ln2)-1>4\cdot\tfrac14-1=0$ (F2).

So $D\ge0$ for every square CPTP map when $b\ge2^{4/3}$; for $b<2^{4/3}$, `repl` is negative by item 1. *$\tau$-preserving maps, $2^{4/3}\le b\le e^4$*, i.e. $1\le c\le c_{\max}$. As in the proof of Corollary B2, $D=cG-1+mu\ge-c\ln u-1+mu$ with $u=mx'^2/n$, and $u\le m$ because $x'^2\le(\mathrm{Tr}\rho^{1/2})^2\le n$. For $m\ge2$ the case analysis just given, with $d$ replaced by $m$ and only the upper bound $u\le m$ used, gives $D\ge0$ (the cases $c<1$ do not occur). For $m=1$, $u=x'^2/n\le1$ (Corollary B2), and $-c\ln u-1+u\ge-\ln u-(1-u)\ge0$ by F3, since $c\ge1$ and $\ln u\le0$. *The pair `tau2` at $\varphi=2E_{00}$*: $\tau_2(\varphi)=1$; $T(\varphi^{1/2})=2^{1/2}/2$, $\mathrm{LHS}=1-\tfrac12$; $T\varphi=1$, $\eta(1)=0$, $\tfrac12\mathrm{Tr} \eta(2E_{00})=-\ln2$, so $G=\ln2$; $D_b<0$ iff $\ln b>8\ln2$.

(6) *Square maps, $b\ge2^{8/3}$.* By Lemma 2.3 ($\kappa s=\theta s=d$) and Theorem B, $D=cdg-1+dx^2\ge h(v):=-cd\ln v-1+dv$, $v\in[1/d,d]$, with minimum over $(0,\infty)$ at $v^{\ast}=c$. Write $c_5=3/(2\ln2)$, the value of $c$ at $b=2^{8/3}$; by F2 and F7, $2<c_5<\tfrac94$. Let $0<c\le c_5$. $d=1$: $D=0$.
- $c<1/d$: $h\ge h(1/d)=cd\ln d>0$.
- $d=2$, $\tfrac12\le c\le2$: $\min h=2c(1-\ln c)-1$, concave in $c$, equal to $\ln2$ at $c=\tfrac12$ and to $3-4\ln2$ at $c=2$, hence positive.
- $d=2$, $2<c\le c_5$: $h\ge h(2)=3-2c\ln2\ge3-2c_5\ln2=0$.
- $d\ge3$, $1/d\le c\le c_5$ (so $v^{\ast}\le c_5<d$): $\min h=cd(1-\ln c)-1$, concave in $c$, equal to $\ln d>0$ at $c=1/d$, and at $c=c_5$ at least $3\cdot2\cdot(1-\ln\tfrac94)-1>6\cdot\tfrac16-1=0$ by F7.

*The non-square pairs.* $T:M_1\to M_2$, $T(1)=I_2/2$: Kraus operators $2^{-1/2}e_0$, $2^{-1/2}e_1$ (columns); $\mathrm{Tr}$-preserving, not $\tau$-preserving ($\tau_2(I_2/2)=\tfrac12$); the values are as stated, and $D_b<0$ iff $\ln b>8\ln2$. `tau2` at $\varphi=2E_{00}$ under R5: $\mathrm{LHS}=\tfrac12$ as in (5); $G=\eta(1)-\mathrm{Tr} \eta(2E_{00})=2\ln2$; $D_b<0$ iff $\ln b>16\ln2$.

*Item 5, (S-τ), $b>e^4$.* $T_n(X)=\mathrm{Tr}(X)/n$ has Kraus operators $n^{-1/2}e_j^{\ast}$ (rows) and $\tau_1(T_nX)=\mathrm{Tr}X/n=\tau_n(X)$, so it is CP and $\tau$-preserving. $\varphi=nP_{n-1}/(n-1)$ has $\tau_n(\varphi)=1$; $\varphi^{1/2}=(n/(n-1))^{1/2}P_{n-1}$ has trace $(n(n-1))^{1/2}$, so $T_n(\varphi^{1/2})=((n-1)/n)^{1/2}$ and $\mathrm{LHS}=1-\tfrac{n-1}n=\tfrac1n$. $T_n\varphi=1$ and $\eta(1)=0$; $\tfrac1n\mathrm{Tr} \eta(\varphi)=\tfrac1n(n-1)\eta\bigl(\tfrac n{n-1}\bigr)=-\ln\tfrac n{n-1}$; so $G=\ln\tfrac n{n-1}$ and $D_b=\tfrac4{\ln b}\ln\tfrac n{n-1}-\tfrac1n$, negative iff $\ln b>4n\ln\tfrac n{n-1}=:4f(n)$. With $u=1/n\in(0,\tfrac12]$, $f(n)=-\tfrac1u\ln(1-u)=\sum_{k\ge1}u^{k-1}/k$, so $1<f(n)\le1+\tfrac12\sum_{k\ge2}u^{k-1}=1+\tfrac1{2(n-1)}$. Hence for every $b>e^4$ the choice $n-1>2/(\ln b-4)$ gives $D_b<0$. At $n=3$, $b=2^8$: $D_b<0$ iff $12\ln\tfrac32<8\ln2$ iff $(3/2)^3<2^2$, true as $27<32$. (Since $f(n)>1$, this family has $D_b>0$ for $b\le e^4$, as the positive part requires.)

*Item 6, (S-τ).* $X\mapsto X\otimes I_2$ has Kraus operators $I_n\otimes e_j$ ($2n\times n$, $j=0,1$), and $\tau_{2n}(X\otimes I_2)=2\mathrm{Tr}X/(2n)=\tau_n(X)$: CP, $\tau$-preserving, not $\mathrm{Tr}$-preserving. $\varphi=nE_{00}$ has $\tau_n(\varphi)=1$ and $\varphi^{1/2}=n^{1/2}E_{00}$; $T(\varphi^{1/2})=n^{1/2}E_{00}\otimes I_2$, so $\mathrm{Tr}[T(\varphi^{1/2})^2]=2n$ and $\mathrm{LHS}=1-2n$. $T\varphi=nE_{00}\otimes I_2$ has eigenvalues $n,n$ and zeros, so (R5: $\theta=1$) $G=-2n\ln n+n\ln n=-n\ln n$. If $n\ge2$ and $\ln b\le2\ln n$, then $4n\ln n/\ln b\ge2n$ and $D_b\le-1$.

*Item 6, (S-Tr), $2^{8/3}\le b\le2^8$*, i.e. $\tfrac1{2\ln2}\le c\le c_5$. Let $T:M_n\to M_m$ be CP and $\mathrm{Tr}$-preserving, $\rho=\varphi/n$, and $x^2$, $g$ as in Theorem B. As in Lemma 2.3 (which uses only $\mathrm{Tr}$-preservation), $\mathrm{LHS}=1-nx^2$ and $G=ng$, so $D=cng-1+nx^2\ge h(v):=-cn\ln v-1+nv$ with $v=x^2\le(\mathrm{Tr}\rho^{1/2})^2\le n$ (Theorem B; the bound as in the proof of item 5). $h$ is convex with minimum over $(0,\infty)$ at $v=c$.
- $n=1$: $T(1)=\omega$ is a density matrix, $v=\mathrm{Tr} \omega^2$ and $g=H_1(\omega)$, so $D=cH_1(\omega)-(1-\mathrm{Tr} \omega^2)\ge\bigl(\tfrac1{2\ln2}\bigr)H_1(\omega)-(1-\mathrm{Tr} \omega^2)\ge0$ by Lemma 7.4.
- $n=2$, $\tfrac12\le c\le2$: $h\ge h(c)=2c(1-\ln c)-1$, concave in $c$, equal to $\ln2$ at $c=\tfrac12$ and to $3-4\ln2$ at $c=2$, hence positive. (Note $\tfrac1{2\ln2}>\tfrac12$ by F2.)
- $n=2$, $2<c\le c_5$: $v\le2<c$, so $h(v)\ge h(2)=3-2c\ln2\ge3-2c_5\ln2=0$.
- $n\ge3$, $\tfrac12\le c\le c_5$: $h\ge h(c)=cn(1-\ln c)-1$, concave in $c$; at $c=\tfrac12$ it is $\tfrac n2(1+\ln2)-1>0$, and at $c=c_5\in(2,\tfrac94)$ it exceeds $6(1-\ln\tfrac94)-1>0$ by F7, as in the square case.

So $D\ge0$ for every $\mathrm{Tr}$-preserving CP map when $2^{8/3}\le b\le2^8$. ∎

**Lemma 7.4 (`proved`).** For every density matrix $\omega$ (in the usual sense), $H_1(\omega)\ge2\ln2 (1-\mathrm{Tr} \omega^2)$, with equality for pure states and for $\omega=P/2$, $P$ a rank-two projection.

*Proof.* Let $p_1,\dots,p_k>0$ be the positive eigenvalues, $\sum_ip_i=1$. Then $H_1(\omega)-2\ln2(1-\mathrm{Tr} \omega^2)=\sum_ip_i\phi(p_i)$ with $\phi(t)=-\ln t-2\ln2 (1-t)$. On $(0,\tfrac12]$, $\phi'(t)=2\ln2-1/t<0$ (as $1/t\ge2>2\ln2$) and $\phi(\tfrac12)=0$, so $\phi$ is decreasing and nonnegative there. If every $p_i\le\tfrac12$ the sum is $\ge0$. Otherwise exactly one eigenvalue, say $p_1=t$, exceeds $\tfrac12$. If $t=1$, $\omega$ is pure and the sum is $1\cdot\phi(1)=0$. So let $\tfrac12<t<1$; the others are at most $1-t<\tfrac12$, so $\phi(p_i)\ge\phi(1-t)$ for $i\ge2$ and $\sum_{i\ge2}p_i\phi(p_i)\ge(1-t)\phi(1-t)$. The sum is therefore at least $t\phi(t)+(1-t)\phi(1-t)=\psi(t):=h(t)-4\ln2 t(1-t)$, with $h(t)=\eta(t)+\eta(1-t)$. It remains to show $\psi\ge0$ on $[0,1]$; $\psi$ is symmetric about $\tfrac12$, $\psi(0)=\psi(\tfrac12)=0$. On $(0,\tfrac12]$: $\psi'(t)=\ln\tfrac{1-t}t-4\ln2 (1-2t)$ and $\psi''(t)=8\ln2-\tfrac1{t(1-t)}$, which is increasing (as $t(1-t)$ increases), tends to $-\infty$ at $0^{+}$, and equals $8\ln2-4>0$ at $\tfrac12$ (F2). So for some $t_0\in(0,\tfrac12)$, $\psi$ is concave on $(0,t_0]$ and strictly convex on $[t_0,\tfrac12]$. Since $\psi'(\tfrac12)=0$ and $\psi'$ increases on $[t_0,\tfrac12]$, $\psi'<0$ on $[t_0,\tfrac12)$; since $\psi'\to+\infty$ at $0^{+}$ and $\psi'$ decreases on $(0,t_0]$, it has exactly one zero $t_1\in(0,t_0)$. So $\psi$ increases on $[0,t_1]$ and decreases on $[t_1,\tfrac12]$, and its minimum on $[0,\tfrac12]$ is $\min(\psi(0),\psi(\tfrac12))=0$. ∎

So the answer depends on the base in general, and the list of §2.2 cannot be extended to all bases with one verdict. Items 4–6 were completed after review round R1. Their finite witnesses of that round (item N7: `tau2` at $I_2/2$ under R1; $\mathrm{Tr}:M_n\to M_1$ for $n=2,\dots,5$; `tau2` at $2E_{00}$ under R6 and R5; $T(1)=I_2/2$ under R5; the item-1 thresholds) and F7 are `certified` (pair N48, `cert/out/oz2_n48.out`, `cert/out/oz2_n48_x.out`, `cert/out/compare_n48.txt`, `cert/CERT.md` §2b); "(S-Tr) negative for every $b$" in item 5 needs $\mathrm{Tr}:M_n\to M_1$ for every $n$ and is `certified` for $n=2,\dots,5$ only, the general $n$ being the hand computation. The finite witnesses added after review round R2 are `certified` (pair N9, §9 item N9 (d), (e), `cert/out/oz2_n9.out`, `cert/out/oz2_n9_x.out`, `cert/out/compare_n9.txt`, `cert/CERT.md` §8): $T_3$ at $\tfrac32P_2$ (`fails` at $b=2^8$, `holds-strict` at $b=2^7$) and $T_4$ at $\tfrac43P_3$ (`fails` at $b=100$) for item 5; $X\mapsto X\otimes I_2$ at $nE_{00}$ for $n=2$ ($b=e$, $2$), $n=4$ ($b=16$) and $n=16$ ($b=2^8$) for item 6. The families themselves ("for every $b>e^4$" in item 5, "$D_b\le-1$ whenever $n^2\ge b$" for general $n$ in item 6) are hand computations and stay `proved`. All positive statements are universal and stay `proved`.

**Proposition 7.3 (other bases under A, A⁺, N and the variant definitions; `proved`; its explicit finite witnesses `certified`: convention N by §9 item N9 (a), B″ ($\tau$, $\mathrm{Tr}$) at $m=11$ (ln), $m=18$ (log2) and `tau2` by item N9 (b), B, B′, B‴ by item N9 (g) and its supplementary rows, `cert/CERT.md` §8; the families $T(1)=I_m/m$ for general $m$, $T_n$ and $X\mapsto X\otimes I_2$ for general $n$, the identity witness of ($\mathrm{Tr}$, $\tau$) under the variants, and every positive cell stay `proved`; claim OZ2-12).** Let $b>1$ and $c=4/\ln b$. Under each choice below, every cell (label × class × base) is decided; "negative" means negative for every $b>1$ unless a range is given.

*Convention A.* On admitted maps A equals F, and the admitted maps are those of Lemma 3.3. So for $\mathrm{Tr}$-density labels (R1–R4), (S-sq) and (S-Tr) have the verdicts of Proposition 7.1 and (S-τ) has the verdict of (S-sq); for $\tau$-density labels (R5–R8), (S-sq) and (S-τ) have the verdicts of Proposition 7.1 and (S-Tr) has the verdict of (S-sq). Explicitly: R2, R3, R4, R7 negative, every class (the witnesses of Proposition 7.1 items 1–3 are square); R1 and R8 negative for $b\ne e^4$ and positive for every class at $b=e^4$; R6: (S-sq) and (S-Tr) positive iff $b\ge2^{4/3}$, (S-τ) positive iff $2^{4/3}\le b\le e^4$; R5: (S-sq) and (S-Tr) positive iff $b\ge2^{8/3}$, (S-τ) negative (the witness $X\mapsto X\otimes I_2$ of item 6 is $\tau$-preserving, so admitted).

*Convention A⁺ (added after review round R3).* On the maps that A admits A⁺ equals A, hence F; a class that contains a map not preserving the reading's density normalization is negative: (S-τ) for R1–R4 (`tau2` is $\tau$-preserving and not $\mathrm{Tr}$-preserving) and (S-Tr) for R5–R8 (`Tr` $:M_2\to M_1$). Under F these cells are already negative for every $b$ except R5, (S-Tr), which F makes positive for $2^{8/3}\le b\le2^8$; the map $T(1)=I_2/2$, $M_1\to M_2$, sends the $\tau$-density 1 to $I_2/2$, with $\tau_2(I_2/2)=\tfrac12$. So A⁺ has the table of Proposition 7.1 with one change: R5, (S-Tr), negative for every $b$.

*Convention N.* N equals F whenever $T(\varphi)$ is a density matrix of the reading: on square maps, on $\mathrm{Tr}$-preserving maps for R1–R4 and on $\tau$-preserving maps for R5–R8. So N has the verdicts of Proposition 7.1 except possibly in (S-τ) for R1–R4 and (S-Tr) for R5–R8. Of these, R2, R3, R4, R7 are negative by square witnesses. The others:
- R1 (N = B), (S-τ), at $b=e^4$: `tau2` at $I_2/2$ has $\mathrm{LHS}=\tfrac12$, $G=0-\ln2$, $D_b=-4\ln2/\ln b-\tfrac12<0$. Negative, as under F.
- R8 (N = B′), (S-Tr), at $b=e^4$: $T(1)=E_{00}$, $M_1\to M_2$, at $\varphi=1$ has $\mathrm{LHS}=1-\tau_2(E_{00})=\tfrac12$, $G=(0-\ln2)-0$, $D_b=-4\ln2/\ln b-\tfrac12<0$. Negative, as under F.
- R6 (N = B′), (S-Tr): the same map has $\mathrm{LHS}=1-\mathrm{Tr} E_{00}=0$, $G=-\ln2$, $D_b=-4\ln2/\ln b<0$. Negative, as under F.
- R5 (N = B‴), (S-Tr): the same map has $\mathrm{LHS}=0$, $G=\mathrm{Tr} \eta(2E_{00})-0=-2\ln2$, $D_b=-8\ln2/\ln b<0$. **Negative for every $b$** (under F it is positive for $2^{8/3}\le b\le2^8$).

So N has the table of Proposition 7.1 with one change: R5, (S-Tr), negative for every $b$.

*Variant definitions.* The verdict depends only on (density, norm); write $\kappa s$ for the norm-density factor of Lemma 2.3.

| Variant | ($\mathrm{Tr}$, $\tau$) R3, R4 | ($\mathrm{Tr}$, $\mathrm{Tr}$) R1, R2 | ($\tau$, $\tau$) R7, R8 | ($\tau$, $\mathrm{Tr}$) R5, R6 |
| --- | --- | --- | --- | --- |
| B | negative | (S-sq), (S-Tr) positive iff $b=e^4$; (S-τ) negative | (S-sq) positive iff $b=e^4$; (S-Tr), (S-τ) negative | (S-sq) positive iff $b\ge2^{4/3}$; (S-Tr) positive iff $2^{4/3}\le b\le2^8$; (S-τ) negative |
| B′ | negative | (S-sq) positive iff $b=e^4$; (S-Tr), (S-τ) negative | (S-sq), (S-τ) positive iff $b=e^4$; (S-Tr) negative | (S-sq) positive iff $b\ge2^{4/3}$; (S-τ) positive iff $2^{4/3}\le b\le e^4$; (S-Tr) negative |
| B″ | negative | negative | negative | (S-sq) positive iff $b\ge2^{2/3}$; (S-Tr), (S-τ) negative |
| B‴ | negative | negative | negative | (S-sq) positive iff $b\ge2^{8/3}$; (S-Tr), (S-τ) negative |

*Proof.* *($\mathrm{Tr}$, $\tau$).* The identity on $M_2$ has gain 0 under every choice and $\mathrm{LHS}=\tfrac12$.

*Square maps.* By the square-map gains of §3.6 ("Other statements"), on square maps: ($\mathrm{Tr}$, $\mathrm{Tr}$) and ($\tau$, $\tau$) under B, B′ are U($c$) of Theorem C, which fails for some $d$ (square witnesses) unless $c=1$, and holds at $c=1$ by Theorem B; under B″ they are R2 under F (negative by Proposition 7.1 item 2, unital square witness), under B‴ R7 under F (negative by item 3, square witness). ($\tau$, $\mathrm{Tr}$) under B and B′ is R6 under F on square maps (item 5: positive iff $b\ge2^{4/3}$), under B‴ R5 under F (item 6: positive iff $b\ge2^{8/3}$), under B″ Proposition 3.6 (positive iff $b\ge2^{2/3}$).

*Non-square cells where the square verdict is positive.* Below, $\omega$-entropies are $H_1$; $T(1)=E_{00}$ and $T(1)=I_m/m$ are maps $M_1\to M_2$, $M_1\to M_m$ at $\varphi=1$; `tau2` is at $I_2/2$ ($\mathrm{Tr}$-density) or $I_2$ ($\tau$-density).
- B, ($\mathrm{Tr}$, $\mathrm{Tr}$), $b=e^4$: (S-Tr) positive, since the B gain of a $\mathrm{Tr}$-preserving map at a $\mathrm{Tr}$-density is $g$ and Theorem B gives $g\ge1-x^2$; (S-τ): `tau2`, $\mathrm{LHS}=\tfrac12$, $G=-\ln2$, $D_b=-4\ln2/\ln b-\tfrac12$.
- B, ($\tau$, $\tau$), $b=e^4$: (S-Tr): $T(1)=E_{00}$, $\mathrm{LHS}=\tfrac12$, $G=0$, $D_b=-\tfrac12$; (S-τ): `tau2`, $\mathrm{LHS}=1-\tau_1(1)=0$, $G=-\ln2$, $D_b=-4\ln2/\ln b$.
- B, ($\tau$, $\mathrm{Tr}$): (S-τ): `tau2`, $\mathrm{LHS}=0$, $G=-\ln2$, $D_b=-4\ln2/\ln b$. (S-Tr): the B gain is $g$, $\mathrm{LHS}=1-nx^2$, so $D\ge-c\ln v-1+nv$ with $v=x^2\le n$, minimum at $v=c/n$. For $n=1$, $D=cH_1(\omega)-(1-\mathrm{Tr} \omega^2)\ge0$ iff (by Lemma 7.4 and the case $\omega=I_2/2$) $c\ge\tfrac1{2\ln2}$, i.e. $b\le2^8$; $T(1)=I_2/2$ gives $D_b=4\ln2/\ln b-\tfrac12<0$ for $b>2^8$. For $n=2$: the minimum $k(c)=c(1+\ln2-\ln c)-1$ is positive on $[\tfrac12,4]$ (concave; $k(\tfrac12)=\ln2-\tfrac12>0$, $k(4)=3-4\ln2>0$), and for $4<c\le c_{\max}$, $v\le2<c/2$ gives $D\ge3-c\ln2\ge0$. For $n\ge3$: $k_n(c)=c(1+\ln n-\ln c)-1$ is concave, $k_n(\tfrac12)=\tfrac12(1+\ln2n)-1>0$ ($\ln6>1$ by F1) and $k_n(c_{\max})\ge c_{\max}(1-\ln2)-1>0$ (as in item 5). So (S-Tr) is positive iff $2^{4/3}\le b\le2^8$.
- B′, ($\mathrm{Tr}$, $\mathrm{Tr}$), $b=e^4$: (S-Tr): $T(1)=E_{00}$ at the $\mathrm{Tr}$-density 1, $\mathrm{LHS}=0$, $G=-\ln2$, $D_b=-4\ln2/\ln b$; (S-τ): `tau2`, $\mathrm{LHS}=\tfrac12$, $G=(0-0)-(\ln2-\ln2)=0$, $D_b=-\tfrac12$.
- B′, ($\tau$, $\tau$), $b=e^4$: (S-τ) positive, since on $\tau$-preserving maps at $\tau$-densities B′ equals F at R8 (proof of Proposition 3.4) and Proposition 7.1 item 4 applies; (S-Tr): $T(1)=E_{00}$, $\mathrm{LHS}=\tfrac12$, $G=-\ln2$, $D_b=-4\ln2/\ln b-\tfrac12$.
- B′, ($\tau$, $\mathrm{Tr}$): (S-τ) equals R6 under F on $\tau$-preserving maps, item 5 (including the witness $T_n$ for $b>e^4$); (S-Tr): $T(1)=E_{00}$, $\mathrm{LHS}=0$, $G=-\ln2$, $D_b=-4\ln2/\ln b$.
- B″, ($\tau$, $\mathrm{Tr}$): (S-τ): `tau2`, $\mathrm{LHS}=0$, $G=-\tfrac12\ln2$, $D_b=-2\ln2/\ln b$; (S-Tr): $T(1)=I_m/m$, $D_b=\bigl(4\ln m/\ln b-(m-1)\bigr)/m$, negative for $m$ large, since $\ln m/(m-1)\to0$.
- B‴, ($\tau$, $\mathrm{Tr}$): (S-Tr): $T(1)=E_{00}$, $\mathrm{LHS}=0$, $G=2(0-\ln2)-0$, $D_b=-8\ln2/\ln b$; (S-τ): on $\tau$-preserving maps at $\tau$-densities B‴ equals F at R5, so the witness $X\mapsto X\otimes I_2$ of item 6 applies. ∎

### 7.2 The spectral norm

Read $\lVert Y\rVert_2$ as the spectral norm $\lVert Y\rVert_{\mathrm{op}}$ (largest singular value). No trace enters the norm; the density and the entropy keep their two normalizations each, and in this subsection the base is $e$ or 2: eight readings S(density, entropy, $b$) (the letter S is the notation of `cert/CERT.md` §8 and of the N9 outputs; convention N is a different thing). Every other base is Proposition 7.2′ below. The inequality is $1-\lVert T(\varphi^{1/2})\rVert_{\mathrm{op}}^2\le4G/\ln b$.

**Proposition 7.2 (`certified`: `cert/out/oz2_n12.out`, `cert/out/oz2_n12_x.out`, `cert/CERT.md` §2a; claim OZ2-12).** Under each of the eight spectral-norm readings with $b\in\lbrace e,2\rbrace$ the printed inequality fails for a square CPTP map; so the answer is negative for each class of maps of §2.3.

1. For `repl` at $\varphi=s_2I_2/2$, $T(\varphi^{1/2})=(2s)^{1/2}E_{00}$ has rank one, so its spectral norm equals its Hilbert–Schmidt norm for $\mathrm{Tr}$. Hence LHS, $G$ and $D$ equal those of the reading with $\kappa=1$ and the same density and entropy: S($\mathrm{Tr}$, $\mathrm{Tr}$) as R1, S($\mathrm{Tr}$, $\tau$) as R2, S($\tau$, $\mathrm{Tr}$) as R5, S($\tau$, $\tau$) as R6. By Table A, $D<0$ in all cases except S($\tau$, $\tau$, ln).
2. S($\tau$, $\tau$, ln), and also S($\tau$, $\tau$, log2): let $T(X)=\mathrm{Tr}(X)P_2/2$ on $M_3$ and $\varphi=I_3$. Then $\mathrm{LHS}=-\tfrac54$, $G=-\ln\tfrac32$, and $D=\tfrac54-4\ln\tfrac32<0$ (natural log), $D=\tfrac54-4\ln\tfrac32/\ln2<0$ (base 2).

*Proof.* (1) A positive semidefinite matrix $Y$ of rank one has a single nonzero eigenvalue $\lambda=\mathrm{Tr}Y$, so $\lVert Y\rVert_{\mathrm{op}}^2=\lambda^2=\mathrm{Tr}[Y^2]$. (2) $T$ is the replacement channel onto $\omega=P_2/2$, CPTP as in the proof of Theorem C item 3. $\varphi^{1/2}=I_3$, $T(\varphi^{1/2})=3\omega=\tfrac32P_2$, with spectral norm $\tfrac32$; $\mathrm{LHS}=1-\tfrac94$. $T(\varphi)=\tfrac32P_2$ has eigenvalues $\tfrac32,\tfrac32,0$, so $\tfrac13\mathrm{Tr} \eta(T\varphi)=-\tfrac13\cdot2\cdot\tfrac32\ln\tfrac32=-\ln\tfrac32$, and $\tfrac13\mathrm{Tr} \eta(I_3)=0$. $D<0$ in natural log iff $\ln\tfrac32>\tfrac5{16}$, which is F6; in base 2, $4\ln\tfrac32/\ln2>4\ln\tfrac32>\tfrac54$ because $0<\ln2<1$. ∎

**Proposition 7.2 under the other choices (under B, B′, B″, B‴: `certified`, §9 item N9 (f), pair N9, `cert/out/oz2_n9.out`, `cert/out/oz2_n9_x.out`, `cert/CERT.md` §8; under N: `certified`, supplementary rows of item N9 (f), equal to the F values; under A and A⁺: the values are those of F, `certified` by pair N12, and the identification is `proved`).** Under A, A⁺, N, B, B′, B″ and B‴, each of the eight spectral-norm readings with $b\in\lbrace e,2\rbrace$ has a negative answer for every class, with a square CPTP witness.
- A, A⁺, N: both witnesses above are square, so $T(\varphi)$ is a density matrix of the reading and the values are those of F.
- B, B′ (square gain $g$; the entropy label plays no role): $\mathrm{Tr}$-densities: `repl` at $I_2/2$, $\mathrm{LHS}=-1$, $G=-\ln2$, $D=1-4\ln2$, resp. $-3$. $\tau$-densities, base 2: `repl` at $I_2$, $\mathrm{LHS}=-3$, $G=-\ln2$, $D=-1$. $\tau$-densities, natural log (`repl` gives $3-4\ln2>0$ there): the $M_3$ map of item 2 at $I_3$, $\mathrm{LHS}=-\tfrac54$, $G=H_1(P_2/2)-H_1(I_3/3)=-\ln\tfrac32$ (under B′ the two terms $-\ln3$ cancel), $D=\tfrac54-4\ln\tfrac32<0$ by F6.
- B‴ (square gain $dg$): `repl`, $G=-2\ln2$: $D=1-8\ln2$, resp. $-7$ ($\mathrm{Tr}$-densities) and $3-8\ln2$, resp. $-5$ ($\tau$-densities).
- B″ (square gain $g/d$): $\mathrm{Tr}$-densities: `repl`, $G=-\tfrac12\ln2$, $D=1-2\ln2$, resp. $-1$. $\tau$-densities (`repl` gives $3-2\ln2$, resp. $1$, and the $M_3$ map gives $\tfrac54-\tfrac43\ln\tfrac32>0$): the completely depolarizing channel on $M_d$ at $\varphi=dE_{00}$. $T(\varphi^{1/2})=d^{1/2}I_d/d$ has spectral norm squared $1/d$, so $\mathrm{LHS}=1-\tfrac1d$; $G=\tfrac1dH_1(I_d/d)-\tfrac1dH_1(E_{00})=\tfrac1d\ln d$; $D=\bigl(4\ln d/\ln b-(d-1)\bigr)/d$. Natural log, $d=11$: negative since $\ln11<\tfrac52$ (§3.6). Base 2, $d=18$: negative since $18^4<2^{17}$.

**Proposition 7.2′ (the spectral norm at every base $b>1$; `proved`; claim OZ2-12; added after review round R3, adversarial referee item 1 and third referee item 2).** Read $\lVert\cdot\rVert_2$ as the spectral norm, let $b>1$ and $c=4/\ln b$. The readings are S(density, entropy, $b$), under the conventions F, A, A⁺, N and the variant definitions B, B′, B″, B‴, for the classes of §2.3. For $b\in\lbrace e,2\rbrace$ this is Proposition 7.2. The scalar facts used below, and the arithmetic of the closed forms of LHS at small $d$, are checked exactly in `cert/r3/20261129T005235Z/r3_exact_check.out` (one implementation, `cert/r3/r3_exact_check.py`; not a certificate). That check does not compute the closed forms from the maps: checks B2 and B4 take the spectrum of $T(\varphi^{1/2})$ as entered by hand and check an arithmetic identity, and B1, B3, B5.lhs and B7 (like A3 for §3.6) are one-line arithmetic; the closed forms rest on the hand computations below (corrected after review round R5, adversarial referee item 11). Write $Y=T(\rho^{1/2})$ for a square map and $\varphi=s_d\rho$.

1. *$\mathrm{Tr}$-densities* (S($\mathrm{Tr}$, $\mathrm{Tr}$, $b$) and S($\mathrm{Tr}$, $\tau$, $b$)): negative for every $b$, every class, every convention and variant definition. The identity on $M_2$ at $\varphi=I_2/2$ has $\lVert\varphi^{1/2}\rVert_{\mathrm{op}}^2=\tfrac12$, $\mathrm{LHS}=\tfrac12$, gain 0 under every choice, $D_b=-\tfrac12$.
2. *$\tau$-densities, readings negative for every $b$ and every class* (square witnesses).
   - (a) S($\tau$, $\mathrm{Tr}$, $b$) under F, A, A⁺, N, and both $\tau$-density readings under B‴: the replacement channel $R_d(X)=\mathrm{Tr}(X)P_{d-1}/(d-1)$ on $M_d$ (Theorem C item 3) at $\varphi=I_d$. $R_d(\varphi^{1/2})=\tfrac d{d-1}P_{d-1}$, so $\mathrm{LHS}=1-\tfrac{d^2}{(d-1)^2}=-\tfrac{2d-1}{(d-1)^2}$; the gain is $\mathrm{Tr} \eta(\tfrac d{d-1}P_{d-1})-\mathrm{Tr} \eta(I_d)=-d\ln\tfrac d{d-1}$ (under B‴ the square gain is $dg$ with $g=-\ln\tfrac d{d-1}$, the same number). $D_b<0$ iff $\ln b<4d(d-1)^2\ln\tfrac d{d-1}/(2d-1)$; by F4, $\ln\tfrac d{d-1}>\tfrac1d$, so this holds whenever $\ln b\le4(d-1)^2/(2d-1)$, which is true for $d$ large.
   - (b) Both $\tau$-density readings under B″: the completely depolarizing channel on $M_d$ at $\varphi=dE_{00}$ (as in Proposition 7.2 under B″): $\mathrm{LHS}=1-\tfrac1d$, $G=\tfrac1d\ln d$, $D_b=\bigl(4\ln d/\ln b-(d-1)\bigr)/d$, negative once $(d-1)\ln b>4\ln d$, which is true for $d$ large.
3. *$\tau$-densities, the remaining readings:* S($\tau$, $\tau$, $b$) under F, A, A⁺, N, and both $\tau$-density readings under B and B′. On a square map each of them has $\mathrm{LHS}=1-d\lVert Y\rVert_{\mathrm{op}}^2$ and gain $g$ (Lemma 2.3 with $\theta s=1$; §3.6 for B and B′), so the inequality on square maps is $1-d\lVert Y\rVert_{\mathrm{op}}^2\le cg$.
   - (a) Class (S-sq), each of these readings: negative for $b<e^2$ and for $b>e^4$; positive at $b=e^4$ (given Theorem B); **not decided in this version** (`open`) for $e^2\le b<e^4$.
     - $b<e^2$, i.e. $c>2$: the replacement channel onto $P_k/k$ on $M_d$ ($d>k\ge1$) at $\varphi=I_d$, with $r=d/k$: $\mathrm{LHS}=1-r^2$, $g=-\ln r$, so $D_b<0$ iff $c>(r^2-1)/\ln r$. With $r=1+u$, F4 gives $(r^2-1)/\ln r<(2+u)(1+u)$, which is at most $c$ for $u=1/k$ and $k$ large. (At $r=\tfrac32$ this is the pair of Proposition 7.2 item 2.)
     - $b>e^4$, i.e. $c<1$: the completely depolarizing channel $T_d$ at $\varphi=dP_{d-1}/(d-1)$. $T_d(\varphi^{1/2})$ is a multiple of $I_d$, so $d\lVert Y\rVert_{\mathrm{op}}^2=\mathrm{Tr} Y^2$, $\mathrm{LHS}=\tfrac1d$, $g=\ln\tfrac d{d-1}$, and $D_b<0$ iff $b>(d/(d-1))^{4d}$; these thresholds decrease to $e^4$ (proof of Proposition 7.1 item 5, the family $T_n$).
     - $b=e^4$, i.e. $c=1$: for $Y\ge0$ on $M_d$, $\mathrm{Tr} Y^2\le d\lVert Y\rVert_{\mathrm{op}}^2$, so $\mathrm{LHS}\le1-x^2\le g$ by Theorem B.
   - (b) Class (S-τ). Under F, A, A⁺, N and B′: the verdicts of (a). The witnesses of (a) are square. At $b=e^4$, for a CP $\tau$-preserving $T:M_n\to M_m$ and with $T'$, $\rho$, $x'^2$, $u=mx'^2/n$ as in the proof of Corollary B2, $\lVert T(\varphi^{1/2})\rVert_{\mathrm{op}}^2=\tfrac{m^2}n\lVert T'(\rho^{1/2})\rVert_{\mathrm{op}}^2\ge\tfrac mnx'^2=u$, so $\mathrm{LHS}\le1-u\le-\ln u\le G$ (F3, Theorem B; under F, A, A⁺, N the gain is that of R6, and under B′ the gain on $\tau$-preserving maps at $\tau$-densities equals it, proof of Proposition 3.4). **Not decided in this version** (`open`) for $e^2\le b<e^4$. Under B: negative for every $b$ (`tau2` at $\varphi=I_2$: $\mathrm{LHS}=1-1=0$, $G=-\ln2$, $D_b=-4\ln2/\ln b$).
   - (c) Class (S-Tr). Under F: negative for every $b$ ($\mathrm{Tr}:M_n\to M_1$ at $nE_{00}$ as in Proposition 7.1 item 5; on $M_1$ every norm is the absolute value; $D_b<0$ once $n^4>b$). Under N and B′: negative for every $b$ ($T(1)=E_{00}$, $M_1\to M_2$, at $\varphi=1$: $\mathrm{LHS}=1-\lVert E_{00}\rVert_{\mathrm{op}}^2=0$, $G=(0-\ln2)-0$, $D_b=-4\ln2/\ln b$; N equals B′ at the ($\tau$, $\tau$) labels). Under A⁺: negative for every $b$ (`Tr` $:M_2\to M_1$ is not $\tau$-preserving). Under A only square maps are admitted, so the verdicts of (a). Under B: negative for $b<e^2$ (the square witnesses of (a)) and for $b>2^{16/3}$ ($T(1)=I_2/2$, $M_1\to M_2$, at $\varphi=1$: $\lVert I_2/2\rVert_{\mathrm{op}}^2=\tfrac14$, $\mathrm{LHS}=\tfrac34$, B gain $H_1(I_2/2)-0=\ln2$, $D_b=4\ln2/\ln b-\tfrac34$, negative iff $b>2^{16/3}$); **not decided in this version** (`open`) for $e^2\le b\le2^{16/3}$.
4. *The cells not decided in this version* (`open`), all with $\tau$-densities: S($\tau$, $\tau$, $b$) under F, A⁺ and N, classes (S-sq) and (S-τ), and under A every class; S($\tau$, $\mathrm{Tr}$, $b$) and S($\tau$, $\tau$, $b$) under B and B′, class (S-sq), and under B′ also (S-τ); all these for $e^2\le b<e^4$. Under B, class (S-Tr), for $e^2\le b\le2^{16/3}$. Every other cell (density × entropy × convention or variant × class × base) is decided in items 1–3. The bases $e$ and 2 lie below $e^2$, so Proposition 7.2 is the case $b\in\lbrace e,2\rbrace$ of items 1–3.

*Proof.* For a positive semidefinite $Y$ on $M_m$, $\lVert Y\rVert_{\mathrm{op}}$ is its largest eigenvalue and $\mathrm{Tr} Y^2\le m\lVert Y\rVert_{\mathrm{op}}^2$. The maps are CPTP (replacement and depolarizing channels: proofs of Theorem C and Proposition 4.1), respectively CP with the stated trace property (`tau2`, `Tr`, $T(1)=E_{00}$, $T(1)=I_2/2$: §3.1, §3.6, §7.1). The values are computed as in Proposition 7.2 and Theorem C; the gains under the variants are those of §3.6 (square gain $g$ under B, B′, $g/d$ under B″, $dg$ under B‴). The facts $e^2<2^{16/3}$ (as $e^6<(\tfrac{11}4)^6<2^{16}$, F7) and $2^{16/3}<e^4$ (as $2^{16}<(\tfrac83)^{12}<e^{12}$, F1) place the B range inside $[e^2,e^4)$ at its upper end. ∎

## 8. Table of all steps

Paths are relative to this problem's folder in the development repository (not distributed), except Lean paths. "cert" abbreviates `cert/CERT.md` with `cert/out/oz2_p1.out`, `cert/out/oz2_p1_x.out`, `cert/out/compare.txt`, `cert/out/versions.txt` (run of 2026-11-28T20:15:09Z). "cert N12" abbreviates `cert/CERT.md` §2a with `cert/out/oz2_n12.out`, `cert/out/oz2_n12_x.out` and the same `compare.txt` and `versions.txt`. "cert N48" abbreviates `cert/CERT.md` §2b with `cert/out/oz2_n48.out`, `cert/out/oz2_n48_x.out`, `cert/out/compare_n48.txt`, `cert/out/versions_n48.txt` (run of 2026-11-28T21:25Z) and `cert/rerun/fresh_clone_20261128T212544Z/`. "cert N9" abbreviates `cert/CERT.md` §8 with `cert/out/oz2_n9.out`, `cert/out/oz2_n9_x.out`, `cert/out/compare_n9.txt`, `cert/out/versions_n9.txt` (run of 2026-11-28T22:52Z at `8a4ded8`) and `cert/rerun/fresh_clone_20261128T225349Z/`. "Lean" abbreviates `lean/Pipeline/Ozawa2/` (repo root), with the build record of §10 (`lean_logs/build.log`, `lean_logs/axioms.log`, `lean_logs/versions.txt`).

| Step | Content | Status | Evidence |
| --- | --- | --- | --- |
| §1 | Verbatim statement (a transcription of the source, not a computation and not a mathematical claim) | — (no status word applies to a transcription; it was checked glyph by glyph against the source by `GATE.md` row 1 and independently by both R1 reviewers; the page content stream was decoded again by the R5 adversarial referee) | `GATE.md` row 1; `reviews/R1-checker.md`, `reviews/R1-adversary.md` ("Checks run"); `reviews/R5-adversary.md` ("Checks run", "Quotation") |
| Prop. 2.2 | The 16 readings are all combinations of the stated conventions | `proved` (OZ2-12) | §2.4 |
| Lemma 2.3 | Scaling for square maps | `proved`; `numerical` | §2.5; `prover/sanity.log` (2) |
| F1–F6 | Scalar facts | `proved`; F2, F5 also `certified` as decisions | §2.6; cert |
| §3.1 | `repl`, `Tr`, `id_M2` are completely positive and $\mathrm{Tr}$-preserving | `formalized`; `certified` | Lean `Channels.lean:138`, `:161`, `:113` (with `:92`, `:100`, `:140`, `:163`); cert, "Channel checks" |
| §3.1 | `Tr` is not $\tau$-preserving; the maps `tau2`, `id_M1` | `certified` | cert, "Channel checks" |
| §3.1 | `repl` is not unital | `certified` (N8, both implementations); hand line $T(I_2)=2E_{00}$ | §3.1; cert N48 (output lines 26–36); `cert/out/oz2_p1.out` line 11 |
| Lemma 3.1 | LHS and $G$ of `repl`, `Tr`, `id_M2` at $d=2$, all readings | `formalized`; `certified` | Lean `Witness.lean:70`, `:81`, `:87`, `:107`, `:118`, `:130`, `Readings.lean:122`; cert, Part 1 |
| Theorem A (a) | 15 readings: `repl` has $D<0$ | `formalized` (the 15 negative verdicts; witness values for R1); `certified` (signs and all exact values) | Lean `Readings.lean:171`, `Standard.lean:36`, `:57`, `:76`, `:85`; cert, Part 1; Table A |
| Theorem A (b) | R3, R4: identity has $D=-\tfrac12$ | `formalized` (negative verdict, for any logarithm function); `certified` | Lean `Readings.lean:222`; cert, rows `id_M2` |
| Theorem A (c1) | R6-ln, convention F: `Tr` $:M_2\to M_1$ has $D=3-8\ln2<0$ ($T(\varphi)$ not a density of the reading) | `formalized` (negative verdict for maps $M_2\to M_1$); `certified` | Lean `Readings.lean:206`; cert, row `R6-ln:Tr` |
| Theorem A (c2) | R6-ln: `repl` has $D=3-4\ln2>0$ | `formalized` (strict inequality); `certified` | Lean `Readings.lean:188`; cert, row `R6-ln:repl` |
| Theorem A (c2) | R6-ln: `id_M2`, `tau2`, `id_M1` satisfy the inequality | `certified` | cert, rows `R6-ln` |
| Theorem A (c3) | R6-ln, convention F: positive for square and $\tau$-preserving maps | `proved` (OZ2-10) | Corollary B2 |
| Theorem A (d) | Convention F: `Tr` has $D<0$ under all 16 readings; values of `Tr` at $I_2$ for R5–R8 under N, B, B′, B″, B‴ | `formalized` (the 16 negative verdicts for maps $M_2\to M_1$); `certified`; values under N `certified` (N9 (a)); under B, B′, B″, B‴ `proved` | Lean `Readings.lean:206`, `Standard.lean:96`; cert, rows `Tr`; cert N9 |
| Remark 3.2 | R6-ln witness $M_3\to M_2$ (a value $D<0$ under convention F only; under A⁺ a counterexample through an undefined term) | `certified` under convention F (OZ2-13; pair N12); values under B, B′ `certified` (pair N48); under B″, B‴ `certified` (pair N9, optional item); under A, A⁺ and N: `proved`; `numerical` | §3.3; cert N12; cert N48; cert N9; `prover/sanity.log` (4a) |
| §2.4 items 3, 4 | Other trace normalizations and role-dependent traces: not readings (reasons stated; `open`, row below); infinite dimension with both sides infinite-dimensional: R1 negative for every base $b\ne e^4$ and the spectral norm negative for every base (under F, A, N, B on the instances whose terms are all defined, and only under the instance-level treatment), and under A⁺ R1 negative for every base (the identity at a density matrix of infinite entropy, an instance with an undefined term) and S($\mathrm{Tr}$, $\mathrm{Tr}$, $b$) negative for every base (the identity at $P/2$, all terms defined); direct sums with the canonical trace: every verdict of Theorem A, §3.6 and §7 unchanged | `proved` (OZ2-12) | §2.4 |
| §2.4 item 4 (a), one infinite-dimensional side | Infinite source, target $M_m$: R3 and S($\mathrm{Tr}$, $\mathrm{Tr}$, $b$) negative for every base and R1 for every $b\ne e^4$ (instance-level treatment); every reading negative for every base under A⁺. Source $M_n$, infinite target: R1 negative for every $b\ne e^4$; S($\mathrm{Tr}$, $\mathrm{Tr}$, $b$) negative for every base; R5 negative under F for $b<2^{8/3}$ and $b>2^8$, under B for $b<2^{4/3}$ and $b>2^8$; S($\tau$, $\mathrm{Tr}$, $b$) negative for every base under F, and under B for $b<e^2$ and $b>2^{16/3}$; R5 and S($\tau$, $\mathrm{Tr}$, $b$) negative for every base under A⁺ and positive only vacuously under A (no map admitted) | `proved` (OZ2-12) | §2.4 |
| §2.4 item 4 (a), cells not decided | R1 at base $e^4$ with both sides or one side infinite-dimensional (under F, A, N, B on the instances whose terms are all defined; with source $M_n$ also under A⁺); source $M_n$, infinite target: R5 for $2^{8/3}\le b\le2^8$ under F and for $2^{4/3}\le b\le2^8$ under B, S($\tau$, $\mathrm{Tr}$, $b$) under B for $e^2\le b\le2^{16/3}$ | `open` | — |
| §2.4 item 4 (a), map-level treatment | Maps with an infinite-dimensional source, under F, A, N, B, when a map with an instance containing an undefined term is set aside (the principle stated for A in §2.2): every verdict | `open` | — |
| §2.4 items 3 (a), 3 (b), 4 (c) | Other trace multiples; role- or size-dependent trace types; weighted traces on direct sums | `open` (not counted as readings; nothing decided) | §2.4 |
| §2.4 item 4 (d) | General finite von Neumann algebras with a faithful tracial state; non-tracial settings | `open` (not counted as readings; nothing decided) | §2.4 |
| §2.4 item 7 | Per-map reading of the quantifier over $T$: which $T$ have a positive answer | `open` beyond the maps and classes decided in this file | §2.4 |
| Lemma 3.3 | Admitted maps under convention A | `proved` | §3.6 |
| §2.2, §3.6 | Definition of A⁺, N and of the variants B, B′, B″, B‴; which labels each agrees with F on density matrices for | `proved` (OZ2-1) | §2.2 |
| §3.6, values under B, B′ | `repl` at $s_2I_2/2$ under B and B′: LHS and $G=-\ln2$, signs of $D$ | `certified` (N4) | §3.6; cert N48 |
| §3.6, values under B″, B‴ | `repl` at $s_2I_2/2$: $G=-\tfrac12\ln2$, resp. $-2\ln2$; signs of $D$ | `certified` (N9 (b), (c)) | §3.6; cert N9 |
| Prop. 3.4 | The printed question under A, A⁺, N, B, B′, B″, B‴ | negative entries under B, B′: `certified` (N4–N6); under N, B″, B‴, with their witness values: `certified` (N9 (a)–(c)); under A and A⁺: witness values `certified` (Table A; for A⁺ at R6-ln (S-Tr), that `Tr` is not $\tau$-preserving, §3.1), identification `proved`; positive entries `proved`, resting on Theorem B (OZ2-1, OZ2-10) | §3.6; cert N48; cert N9 |
| Prop. 3.5 | Variant B, R5-ln = R6-ln, every $\mathrm{Tr}$-preserving CP map: $D\ge0$ | `proved` (OZ2-10) | §3.6 |
| Prop. 3.6 | Variant B″, $\tau$-density, $\mathrm{Tr}$-norm, square maps: $D\ge0$ for $b\ge2^{2/3}$ | `proved` (OZ2-10) | §3.6 |
| §3.6, other statements | Prop. A′, 4.1, 5.7 under A, A⁺, N, B, B′, B″, B‴ | `proved` | §3.6 |
| §3.6, Prop. A′ (1) under B″ | R1, R8 (equally R2, R7) on $M_d$: the item-1 pair is a witness only for $d=2$ (both bases) and $d=3$ (base 2); "fails for some CPTP map on $M_d$": true for every $d\ne4$ (natural log) and every $d\ne6$ (base 2), false for $d=4$ (natural log, Theorem B) | `proved` (a fixed-dimension statement, not a verdict cell; witnesses: item-1 pair, Theorem C item 3 pair, Proposition 4.1 pair); integer comparisons checked exactly by one implementation, `cert/r3/20261129T005235Z/r3_exact_check.out` (not certified) | §3.6 |
| §3.6, Prop. A′ (1) under B″, base 2, $d=6$ | Whether the inequality fails for some CPTP map on $M_6$ | `open` | — |
| Prop. A′ | R1, R8 in every $d\ge2$ (convention F; equally A, A⁺, N, B, B′; under B‴ with other values; under B″ the two rows above); R3, R4 at the identity (every choice) | `proved` (OZ2-9; $d=2$ `formalized`, `certified`); `numerical` | §3.4; §3.6; `prover/sanity.log` (4c) |
| Prop. 4.1, closed forms, every $d\ge2$ | Depolarizing channel is CPTP and unital; LHS $=1/d$; the two entropies | `formalized`; `certified` for $d\le12$ | Lean `Depolarizing.lean:43`, `:79`, `:82`, `:127`, `:143`, `:151`; cert, Part 2 |
| Prop. 4.1, thresholds, every $d\ge2$ | The R2 inequality holds for the pair iff $d\le4$ (ln), $d\le6$ (base 2); fails among unital CPTP maps for every $d\ge5$, resp. $d\ge7$ | `formalized`; `certified` for $d\le12$ | Lean `Depolarizing.lean:250`, `:256`, `:263`, `:279`, `:296`; cert, Part 2 |
| Prop. 4.1, strictness | $D>0$ for $d\le4$ (ln), $d\le6$ (base 2) | `certified` | cert, Part 2 |
| Prop. 4.1, general base | $D<0$ iff $(d/(d-1))^4<b$ | `proved` | §4 |
| Lemma 5.1 | Dilation identities | `proved`; `numerical` | §5.1; `prover/sanity.log` (1) |
| Lemma 5.2 | $D(\hat\rho\Vert\sigma)\ge-2\ln\mathrm{Tr}[\hat\rho^{1/2}\sigma^{1/2}]$ | `proved` (known: Petz; Tomamichel Cor. 4.21); `numerical` | §5.2; the exploration notes `LAB.md` (development repository) (Lemma (b) alone) |
| Theorem B | The chain for every CPTP map | `proved` (OZ2-4; known in substance); `numerical` | §5.3; the exploration notes `LAB.md` (development repository) (Results: P2); `prover/sanity.log` (1); `logs/rows.log` |
| Lemma 5.3 | $T(I)\le I$ gives gain $\ge0$ | `proved` (OZ2-11; known) | §5.3 |
| Corollary B1 | Variant: gain $\ge0$, unital, pure inputs | `proved` (OZ2-11); `numerical` | §5.3; `prover/sanity.log` (6,7) |
| Corollary B2 | R6-ln for square and $\tau$-preserving maps | `proved` (OZ2-10); `numerical` | §5.4; `prover/sanity.log` (3) |
| Prop. 5.7 | Unital variant under each reading | `proved` (OZ2-11); `numerical` | §5.5; `prover/sanity.log` (6,7) |
| Prop. 5.7, R2 failures | The unital variant fails under R2 for every $d\ge5$ (ln), $d\ge7$ (base 2) | `formalized` | Lean `Depolarizing.lean:263`, `:279` |
| Prop. 5.7, R2, $b=2$, $d=6$ | Whether the unital variant holds | `open` | — |
| Theorem C | Only $c=1$ is universal (free constant $c$ in place of the printed 4; square maps, unnormalized trace, natural log; not a verdict on the printed question; U(4) is the printed inequality under R1-ln restricted to square maps) | `proved` (OZ2-5); closed forms of item 2 `formalized`; closed forms of items 2, 3 for $d\le6$ `numerical` (three routes) | §6; Lean `Depolarizing.lean:127`, `:143`, `:151`; the exploration notes `LAB.md` (development repository) (Results: P3), `plans/P2P3/logs/p3_sharp.log`; `prover/sanity.log` (5) |
| Remark 6.1 | Optimal constant $c^{+}(d)$ in fixed $d$ (free-constant setting of §6; not a verdict on the printed question) | `open` | — |
| Prop. 6.1a | $c^{-}(d)=1$ for every $d\ge2$ (free-constant setting of §6; not a verdict on the printed question) | `proved` (OZ2-7) | §6 |
| Remark 6.1, OZ2-7 | At $d=3$ a pair with $g<0$ and ratio below $\rho^{-}(3)$ (free-constant setting of §6; not a verdict on the printed question) | `numerical` | the exploration notes `LAB.md` (development repository) (Results: P3); `plans/P2P3/logs/p3_mpbest_cptp.log` |
| Remark 6.1 | Best ratio found over unital channels at $d=3$ equals $\rho^{+}(3)$ (free-constant setting of §6; not a verdict on the printed question) | `numerical` ($c^{+}(3)=\rho^{+}(3)$: `heuristic`) | the exploration notes `LAB.md` (development repository) (Results: P3); `plans/P2P3/logs/p3_mpbest_unital.log` |
| Remark 6.2, OZ2-8 | Flat inputs: $1-x^2$ and $g$ depend only on the spectrum of $T(\rho)$; the value $\rho^{+}(3)$ is attained by more than one unital channel (free-constant setting of §6; not a verdict on the printed question) | `proved`; `numerical` | §6; the exploration notes `LAB.md` (development repository) (P3 observations) |
| F7 | $\ln2>2/3$, $\ln(9/4)<5/6$ | `proved` (hand proof); `certified` (FACT lines of pair N48) | §2.6; cert N48 |
| Prop. 7.1 | Other bases, items 1–6, convention F; every cell decided | `proved` (OZ2-12); finite witnesses of items 1, 4–6 from round R1 `certified` (N7; item 5 (S-Tr) for $n=2,\dots,5$ only); finite witnesses added after R2 `certified` (N9 (d), (e): $T_3$, $T_4$ for item 5 and $X\mapsto X\otimes I_2$ for $n=2,4,16$ for item 6 only; the general families `proved`) | §7.1; cert N48; cert N9 |
| Lemma 7.4 | $H_1(\omega)\ge2\ln2(1-\mathrm{Tr} \omega^2)$ | `proved` | §7.1 |
| Prop. 7.3 | Other bases under A, A⁺, N, B, B′, B″, B‴; every cell decided | `proved` (OZ2-12); explicit finite witnesses `certified` (N9 (a), (b), (g) and the supplementary rows of `cert/CERT.md` §8 (g)); families and positive cells `proved` | §7.1; cert N9 |
| Prop. 7.2 | Spectral norm, $b\in\lbrace e,2\rbrace$, convention F | `certified` (OZ2-12); `numerical` | §7.2; cert N12; `prover/sanity.log` (4b), (4c) |
| Prop. 7.2, other choices | Spectral norm, $b\in\lbrace e,2\rbrace$, under A, A⁺, N, B, B′, B″, B‴: negative, square witnesses | under N, B, B′, B″, B‴: `certified` (OZ2-12; N9 (f), N as supplementary rows); under A and A⁺: values those of F (`certified`, cert N12), identification `proved` | §7.2; cert N9 |
| Prop. 7.2′ (1)–(3) | Spectral norm, every base $b>1$, every convention and variant: the decided cells | `proved` (OZ2-12; positive cells rest on Theorem B); scalar facts, and the arithmetic of the small-$d$ closed forms (spectra entered by hand, not computed from the maps), checked exactly by one implementation, `cert/r3/20261129T005235Z/r3_exact_check.out` (not certified) | §7.2 |
| Prop. 7.2′ (4) | Spectral-norm cells not decided in this version ($\tau$-densities, $e^2\le b<e^4$; under B, (S-Tr), $e^2\le b\le2^{16/3}$) | `open` | — |

## 9. Certification

**Archived and certified** (two independent implementations, exact or interval arithmetic; archive in `cert/out/`): the pairs P1 and N12, run of 2026-11-28T20:15:09Z, 136 of 136 decisions identical (102 for P1, 34 for N12); and the pair N48, run of 2026-11-28T21:25Z, 81 of 81 DECISION lines and 204 of 204 compared lines (DECISION, VALUE, RULE, FACT) identical (`cert/out/compare_n48.txt`; fresh-clone rerun in `cert/rerun/fresh_clone_20261128T212544Z/`); and the pair N9, run of 2026-11-28T22:52Z at `8a4ded8`, 164 of 164 DECISION lines and 383 of 383 compared lines (DECISION, VALUE, RULE, FACT) identical (`cert/out/compare_n9.txt`; fresh-clone rerun in `cert/rerun/fresh_clone_20261128T225349Z/`). Certified: everything in §3.5, Proposition 4.1 for $d=2,\dots,12$, the items N1 and N2, the items N4–N8 below, and the item N9 below with the caveat stated there. Specification: §3.5 for P1; the tables below for N1–N9.

**Items N1 and N2: `certified`** in the run of 2026-11-28T20:15:09Z (pair N12: 34 decisions, identical in both implementations). `cert/CERT.md` §2a gives the values and reports no disagreement with this file. Each item is an exact finite computation of the same kind as those of §3.5. N3 was not requested.

| Item | Used in | State | What to certify |
| --- | --- | --- | --- |
| N1 | Remark 3.2 (OZ2-13) | `certified`: `cert/out/oz2_n12.out`, `cert/out/oz2_n12_x.out`, `cert/out/compare.txt` (pair N12); `cert/CERT.md` §2a | $T:M_3\to M_2$, $T(X)=\mathrm{Tr}(X)E_{00}$ (images of the nine matrix units; Choi matrix positive semidefinite; $\mathrm{Tr}$-preserving true, $\tau$-preserving false); $\varphi=3E_{00}\in M_3$; reading R6-ln. Exact outputs: $\mathrm{LHS}=-2$, $G=\tfrac12\mathrm{Tr} \eta(T\varphi)-\tfrac13\mathrm{Tr} \eta(\varphi)=-\tfrac12\ln3$, $D=2-2\ln3$. Decision `fails`; the fact needed is $\ln3>1$. |
| N2 | Proposition 7.2 (OZ2-12) | `certified`: `cert/out/oz2_n12.out`, `cert/out/oz2_n12_x.out`, `cert/out/compare.txt` (pair N12); `cert/CERT.md` §2a | (i) $T(X)=\mathrm{Tr}(X)P_2/2$ on $M_3$ (CP, trace preserving), $\varphi=I_3$, spectral norm, $\tau$-density, $\tau$-entropy: $\lVert T(\varphi^{1/2})\rVert_{\mathrm{op}}^2=\tfrac94$ exactly (largest eigenvalue of an exact rational diagonal matrix), $\mathrm{LHS}=-\tfrac54$, $G=-\ln\tfrac32$; decisions `fails` in both bases; facts needed: $\ln\tfrac32>\tfrac5{16}$ (natural log) and $3^{16}>2^{21}$ (base 2, exact). (ii) For `repl` on $M_2$ at $\varphi=sI_2/2$, $s=1,2$: $T(\varphi^{1/2})$ has rank one, and $\lVert T(\varphi^{1/2})\rVert_{\mathrm{op}}^2=2s$ exactly. |
| N3 (optional cross-check) | Proposition A′, Theorem C | not requested | For $d=3,\dots,12$: $T(X)=\mathrm{Tr}(X)E_{00}$ on $M_d$ at $\rho=P_2/2$: $x^2=2$, $g=-\ln2$. Depolarizing at $P_{d-1}/(d-1)$ under R1: $1-x^2=1/d$, $g=\ln\tfrac d{d-1}$ (already `formalized` for every $d$, §10). Replacement onto $P_{d-1}/(d-1)$ at $I_d/d$: $1-x^2=-\tfrac1{d-1}$, $g=-\ln\tfrac d{d-1}$. Signs of $\rho^{+}(d)-(1-\tfrac1d)$, $1-\rho^{+}(d)$, $\rho^{-}(d)-1$, $\tfrac d{d-1}-\rho^{-}(d)$: all positive. These statements are proved for all $d$ in the text; a certificate for small $d$ is a cross-check only. The exploration script `p3_sharp.py` (development repository) already evaluates the last two families for $d=2,\dots,6$ by three routes (`numerical` until the certificate run reruns and archives it). |

**Items N4–N8, requested after review round R1: `certified`** in the run of 2026-11-28T21:25Z (pair N48: `cert/out/oz2_n48.out`, `cert/out/oz2_n48_x.out`, `cert/out/compare_n48.txt`, `cert/out/versions_n48.txt`; `cert/CERT.md` §2b, which reports no disagreement with this file). Caveat (`cert/CERT.md` §2b, point 1): N7 (ii) covers $n=2,\dots,5$ only, so "(S-Tr) negative for every $b$" in Proposition 7.1 item 5 is `certified` for $b<625$ and the hand computation for general $n$. Exact statements also in `reviews/R1-response.md`, section on the certificate requests. Each is an exact finite computation of the kind of §3.5: map given by Kraus operators (A) and by images of matrix units with Choi matrix (B); exact LHS; $G$ as an exact combination of logarithms; sign of $D$ decided exactly or by rigorous enclosure, no tolerance. Notation: $\omega_X=X/\mathrm{Tr}X$; variant B: $H(X)=\mathrm{Tr} \eta(\omega_X)/\ln b$; variant B′ on $M_k$: $H(X)=(\mathrm{Tr} \eta(\omega_X)-\ln k)/\ln b$.

| Item | Used in | What to certify |
| --- | --- | --- |
| N4 | §3.6 table, Prop. 3.4 (B, B′, 14 labels and R5/R6-ln for square maps) | `repl` on $M_2$ at $\varphi=s_2I_2/2$, variants B and B′, all 16 labels: $\mathrm{LHS}=1-2s\kappa_2$ (values $-1,-1,0,0,-3,-3,-1,-1$ for R1–R8), $G=-\ln2$ for every label under both B and B′; $D$ in base 2: $-3,-3,-4,-4,-1,-1,-3,-3$; natural log: $1-4\ln2$ (R1, R2, R7, R8) `fails`, $-4\ln2$ (R3, R4) `fails`, $3-4\ln2$ (R5, R6) `holds-strict`. |
| N5 | Prop. 3.4, variant B, R5-ln = R6-ln, class (S-τ) | (i) `tau2`: $M_2\to M_1$, $X\mapsto\mathrm{Tr}(X)/2$; CP, $\tau$-preserving true, $\mathrm{Tr}$-preserving false; $\varphi=I_2$; $\mathrm{LHS}=0$; $G_B=0-\ln2=-\ln2$; $D=-4\ln2$, `fails`. (ii) $T=\mathrm{id}_{M_2}\otimes\tau_2:M_4\to M_2$, $X\otimes Y\mapsto\tau_2(Y)X$ (Kraus $2^{-1/2}(I_2\otimes\langle j\rvert)$, $j=0,1$); CP, $\tau$-preserving true, $\mathrm{Tr}$-preserving false; $\varphi=I_4$; $T(\varphi^{1/2})=I_2$; $\mathrm{LHS}=-1$; $G_B=\ln2-\ln4=-\ln2$; $D=1-4\ln2$, `fails` (fact $\ln2>1/4$). Also under convention F (R6-ln): $D=0$ for (i), $D=1$ for (ii). |
| N6 | Prop. 3.4, variant B′, R5-ln = R6-ln, class (S-Tr); Prop. 7.1 item 4 (R8, $b=e^4$) | $T:M_1\to M_2$, $T(1)=E_{00}$ (Kraus: the column $e_0$); CP, $\mathrm{Tr}$-preserving true, $\tau$-preserving false; $\varphi=1$. Variant B′, $\tau$-density, $\mathrm{Tr}$-norm: $\mathrm{LHS}=0$, $G=(0-\ln2)-(0-\ln1)=-\ln2$, $D=-4\ln2$, `fails`. Convention F: R6-ln $\mathrm{LHS}=0$, $G=0$, $D=0$ (`holds-equal`); R8 any base: $\mathrm{LHS}=\tfrac12$, $G=0$, $D=-\tfrac12$ (`fails`). |
| N7 | Prop. 7.1 items 4–6 (convention F, general base $b$) | (i) R1, `tau2` at $\varphi=I_2/2$: $\mathrm{LHS}=\tfrac12$, $G=-\tfrac12\ln2$; $D_b=-2\ln2/\ln b-\tfrac12$; at $b=e^4$: $D=-(1+\ln2)/2<0$. (ii) R6, $\mathrm{Tr}:M_n\to M_1$ at $\varphi=nE_{00}$, $n=2,3,4,5$: $\mathrm{LHS}=1-n$, $G=-(n-1)\ln n$; sign of $D_b=(n-1)(1-4\ln n/\ln b)$ equals the sign of $\ln b-4\ln n$; decisions at $b=e$ ($n=2$: $1-4\ln2$, `fails`) and at $b=n^4$ (`holds-equal`). (iii) R6, `tau2` at $\varphi=2E_{00}$: $\mathrm{LHS}=\tfrac12$, $G=\ln2$; $D_b=4\ln2/\ln b-\tfrac12$: `holds-strict` at $b=e$, `holds-equal` at $b=2^8$, `fails` at $b=2^9$. (iv) R5, $T:M_1\to M_2$, $T(1)=I_2/2$ (Kraus $2^{-1/2}e_0$, $2^{-1/2}e_1$; $\mathrm{Tr}$-preserving true, $\tau$-preserving false), $\varphi=1$: $\mathrm{LHS}=\tfrac12$, $G=\ln2$; $D_b=4\ln2/\ln b-\tfrac12$: `holds-equal` at $b=2^8$, `fails` at $b=2^9$. (v) R5, `tau2` at $\varphi=2E_{00}$: $\mathrm{LHS}=\tfrac12$, $G=2\ln2$; $D_b=8\ln2/\ln b-\tfrac12$: `holds-equal` at $b=2^{16}$, `fails` at $b=2^{17}$. |
| N8 | §3.1 | Unitality of the five P1 maps in implementation B (`id_M2`, `id_M1` unital; `repl` not unital, $T(I_2)=2E_{00}$; `Tr`, `tau2` not applicable). |

**Item N9, requested after review round R2: `certified`** in the run of 2026-11-28T22:52Z at `8a4ded8` (pair N9: `cert/out/oz2_n9.out`, `cert/out/oz2_n9_x.out`, `cert/out/compare_n9.txt`, `cert/out/versions_n9.txt`; 164 of 164 DECISION lines and 383 of 383 compared lines (DECISION, VALUE, RULE, FACT) identical; fresh-clone rerun in `cert/rerun/fresh_clone_20261128T225349Z/`; `cert/CERT.md` §8, which reports no disagreement with this file). Caveat: Proposition 7.1 item 6 (S-τ) is certified for n = 2, 4, 16 and item 5 (S-τ) for T₃, T₄ only; the general families and every universal statement remain hand computations (`proved`).

State of each sub-item (`cert/CERT.md` §8, "Certified values"):
- (a) `certified`.
- (b) `certified`, including the supplementary $m=10$ (ln) and $m=17$ (log2) rows.
- (c) `certified`.
- (d) `certified`: $T_3$ at $b=2^8$ and $2^7$; the optional $T_4$ at $b=100$; and $b=e^4$ holds strictly for both.
- (e) `certified` for $n=2$, $4$ and $16$; the general-$n$ family is `proved`.
- (f) `certified` for B, B′, B″ and B‴.
- (g) `certified`, together with the further finite witnesses in the proof of Proposition 7.3 (`cert/CERT.md` §8 item (g)).

Notes from the certificate runs (`cert/CERT.md` §8):
- Item (g) as printed below lists only part of the finite witnesses used in the proof of Proposition 7.3; the others were certified as supplementary rows (`cert/CERT.md` §8, item (g) and Caveat 2). The B″ ($\tau$, $\mathrm{Tr}$) witnesses of Proposition 7.3 are those of item (b).
- Item (f) as printed below does not specify the entropy label for B and B′, so both entropy labels were certified.

The same statements are in `reviews/R2-response.md`, section on the certificate requests. Same kind of computation as N4–N8. Notation as above, and convention N and the variants B″, B‴ as in §2.2: on $M_k$, B″: $H(X)=\tfrac1k\mathrm{Tr} \eta(\omega_X)/\ln b$; B‴: $H(X)=\mathrm{Tr} \eta(k\omega_X)/\ln b$; N: $H(X)=\theta_k\mathrm{Tr} \eta(s_k\omega_X)/\ln b$.

| Item | Used in | What to certify |
| --- | --- | --- |
| N9 (a) | Prop. 3.4, convention N | `repl` on $M_2$ at $s_2I_2/2$, all 16 labels, convention N: LHS and $G$ equal to Table A (LHS $-1,-1,0,0,-3,-3,-1,-1$; $G=-\ln2,-\tfrac12\ln2,-\ln2,-\tfrac12\ln2,-2\ln2,-\ln2,-2\ln2,-\ln2$), decisions as Table A. $T(1)=E_{00}$, $M_1\to M_2$, $\varphi=1$, convention N, R6-ln: LHS $0$, $G=-\ln2$, $D=-4\ln2$ `fails`; R5, general base: LHS $0$, $G=-2\ln2$, $D_b=-8\ln2/\ln b$ (`fails` at $b=e,2$; rule: every $b>1$); R8 at $b=e^4$: LHS $\tfrac12$, $G=-\ln2$, $D=-\ln2-\tfrac12$ `fails`. `tau2` at $I_2/2$, convention N, R1 at $b=e^4$: LHS $\tfrac12$, $G=-\ln2$, $D=-\ln2-\tfrac12$ `fails`. `Tr` $:M_2\to M_1$ at $I_2$, convention N, R5–R8, both bases: LHS $-3$, $G=0$, $D=3$ `holds-strict`. |
| N9 (b) | Prop. 3.4, variant B″ | `repl` at $s_2I_2/2$, 16 labels: LHS as above, $G=-\tfrac12\ln2$; $D$ ln: $1-2\ln2$ (R1, R2, R7, R8) `fails`, $-2\ln2$ (R3, R4) `fails`, $3-2\ln2$ (R5, R6) `holds-strict`; $D$ log2: $-1,-1,-2,-2,1,1,-1,-1$. `tau2` at $I_2$, $\tau$-density, $\mathrm{Tr}$-norm: LHS $0$, $G=-\tfrac12\ln2$, $D=-2\ln2$ (ln), $-2$ (log2), `fails`. $T:M_1\to M_m$, $T(1)=I_m/m$ (Kraus $m^{-1/2}e_j$; $\mathrm{Tr}$-preserving true, $\tau$-preserving false), $\varphi=1$, $\tau$-density, $\mathrm{Tr}$-norm: LHS $1-\tfrac1m$, $G=\tfrac1m\ln m$; $m=11$, ln: $D=(4\ln11-10)/11$ `fails` (fact $\ln11<\tfrac52$); $m=18$, log2: $D=(4\log_218-17)/18$ `fails` (fact $18^4<2^{17}$); supplementary: $m=10$ ln `holds-strict`, $m=17$ log2 `holds-strict`. |
| N9 (c) | Prop. 3.4, variant B‴ | `repl` at $s_2I_2/2$, 16 labels: $G=-2\ln2$; $D$ ln: $1-8\ln2$ (R1, R2, R7, R8), $-8\ln2$ (R3, R4), $3-8\ln2$ (R5, R6), all `fails`; log2: $-7,-7,-8,-8,-5,-5,-7,-7$. |
| N9 (d) | Prop. 7.1 item 5 (R6, (S-τ), convention F) | $T_3=\mathrm{Tr}(\cdot)/3:M_3\to M_1$ ($\tau$-preserving true, $\mathrm{Tr}$-preserving false), $\varphi=\tfrac32P_2$: LHS $\tfrac13$, $G=\ln\tfrac32$, $D_b=4\ln\tfrac32/\ln b-\tfrac13$; `fails` at $b=2^8$ (exact: $(3/2)^3<4$), `holds-strict` at $b=2^7$; rule: $D_b<0$ iff $b>(3/2)^{12}=531441/4096$. Optionally $T_4$ at $\tfrac43P_3$: $G=\ln\tfrac43$, LHS $\tfrac14$, `fails` at $b=100$ (exact: $4^{16}<100\cdot3^{16}$). |
| N9 (e) | Prop. 7.1 item 6 (R5, (S-τ), convention F) | $T:M_n\to M_{2n}$, $X\mapsto X\otimes I_2$ (Kraus $I_n\otimes e_j$; $\tau$-preserving true, $\mathrm{Tr}$-preserving false), $\varphi=nE_{00}$: LHS $1-2n$, $G=-n\ln n$, $D_b=2n-1-4n\ln n/\ln b$. $n=2$: $b=e$, $D=3-8\ln2$ `fails`; $b=2$, $D=-5$ `fails`. $n=4$, $b=16$: $D=-1$ `fails`. $n=16$, $b=2^8$: $D=-1$ `fails`. Also convention F, R6, $n=2$: $G=0$, $D=3$ `holds-strict`. |
| N9 (f) | Prop. 7.2 under B, B′, B″, B‴ | Spectral norm, $\mathrm{LHS}=1-\lVert T(\varphi^{1/2})\rVert_{\mathrm{op}}^2$. B and B′: `repl` at $I_2/2$: LHS $-1$, $G=-\ln2$, $D=1-4\ln2$, $-3$; `repl` at $I_2$: LHS $-3$, $G=-\ln2$, log2 $D=-1$; $T(X)=\mathrm{Tr}(X)P_2/2$ on $M_3$ at $I_3$: LHS $-\tfrac54$, $G=-\ln\tfrac32$ (B and B′), $D=\tfrac54-4\ln\tfrac32$ `fails`. B‴: `repl`, $G=-2\ln2$: $D=1-8\ln2$, $-7$ (at $I_2/2$); $3-8\ln2$, $-5$ (at $I_2$). B″: `repl` at $I_2/2$: $G=-\tfrac12\ln2$, $D=1-2\ln2$, $-1$; completely depolarizing channel on $M_d$ at $dE_{00}$: $\lVert T(\varphi^{1/2})\rVert_{\mathrm{op}}^2=\tfrac1d$, LHS $1-\tfrac1d$, $G=\tfrac1d\ln d$; $d=11$ ln `fails`, $d=18$ log2 `fails`; supplementary: the $M_3$ map under B″, $G=-\tfrac13\ln\tfrac32$, $D=\tfrac54-\tfrac43\ln\tfrac32$ `holds-strict`. |
| N9 (g) | Prop. 7.3 | B, ($\tau$-density, $\mathrm{Tr}$-norm): `tau2` at $I_2$, $D_b=-4\ln2/\ln b$ (rule: every $b$); $T(1)=I_2/2$ at 1, $G=\ln2$, LHS $\tfrac12$, `holds-equal` at $b=2^8$, `fails` at $2^9$. B, ($\tau$, $\tau$): $T(1)=E_{00}$ at 1, LHS $\tfrac12$, $G=0$, $D=-\tfrac12$. B′, ($\mathrm{Tr}$, $\mathrm{Tr}$): $T(1)=E_{00}$ at 1, LHS $0$, $G=-\ln2$; `tau2` at $I_2/2$, LHS $\tfrac12$, $G=0$, $D=-\tfrac12$. B‴, ($\tau$, $\mathrm{Tr}$): $T(1)=E_{00}$ at 1, LHS $0$, $G=-2\ln2$. |

**No certificate applies** to Theorem B, Lemma 5.1, Lemma 5.2, Lemma 5.3, Corollary B1, Corollary B2, Theorem C, Lemma 3.3, Propositions 3.5 and 3.6, Proposition 6.1a, Lemma 7.4, Proposition 7.3 apart from its finite witnesses, the positive items of Proposition 7.1, and (added after review round R3) Proposition 7.2′ and the B″ fixed-dimension cells of §3.6: they are universal statements with written proofs, and their only numerical inputs are the scalar facts F1–F7 and exact integer comparisons. For Proposition 7.2′ and the B″ cells these comparisons, and the arithmetic of the small-$d$ closed forms of Proposition 7.2′ (from spectra entered by hand, not computed from the maps), are checked exactly by one implementation (`cert/r3/r3_exact_check.py`, output `cert/r3/20261129T005235Z/r3_exact_check.out`, run of 2026-11-29T00:52:36Z through `cert/r3/run_r3.sh`, Python 3.12.10, fractions and integers only; the run used the working-tree script that is committed after the R4 revision, sha256 `6bcc73485356a9cc20c9ea66000053676f4f41ec35bf85509480ce31f1cf820c`, recorded in the output header; the earlier run of 2026-11-28T23:55:55Z in `cert/r3/r3_exact_check.out` is superseded and kept unchanged); that check is not a certificate and gives no `certified` status. The sanity runs in `prover/` and `logs/` and the exploratory run in `plans/P2P3/` are `numerical` evidence and are not certificates.

## 10. Lean: what is formalized, and what is not

Source of this section: the formalization run of 2026-11-28 (`lean_notes.md`), checked against the Lean files and the logs. Lean paths are relative to `lean/Pipeline/Ozawa2/` in the repo root.

### 10.1 Build record

- Lean 4.37.0-rc1, Lake 5.0.0, Mathlib revision `8ec7bd8e5f837ab7e335374928e18341c4e9f385` (`lean_logs/versions.txt`, which also lists the sha256 of the seven files; the files were re-hashed on 2026-11-28 and all seven match).
- `lake build Pipeline.Ozawa2.Main` completes: 5746 jobs (`lean_logs/build.log`; a second run in `lean_logs/orchestrator_rebuild.log`). The build was not rerun for this section.
- **Rebuild of 2026-11-28T21:18Z (after R1).** The formalization run replaced the module-doc title at `Main.lean:9` and changed nothing else. The new title states the d = 2 table verdicts under convention F, and the OZ2-6 ranges d ≥ 5 (natural log) and d ≥ 7 (base 2). The old title is quoted in `lean_notes.md`. The rebuild completed: `Build completed successfully (5746 jobs).` `axioms.log` is unchanged. `lean_logs/build.log`, `axioms.log` and `versions.txt` were regenerated. `versions.txt` now records, for each file, the sha256 of its LF content and its `git hash-object`. Earlier sha256 values for `Depolarizing.lean`, `Readings.lean` and `Witness.lean` had been taken from CRLF working copies; their content is unchanged, as are their git hashes. New sha256 of `Main.lean`: `5e5c15c3c7c57ccefcdb9b272d0059a77de8b69bdeedfad1d7bf690132b2f0d1` (git `9738cfcb625adf940cb93b44efe6298910789bcc`). The statement in the first bullet ("all seven match") refers to the earlier record.
- **Rebuild of 2026-11-28T22:43:16Z (after R2, R2 line-by-line referee item 5).** The word "standard" was removed from reading R1 in the Lean doc comments (`Standard.lean:5`, `Readings.lean:54`, `Main.lean:20`) and in the heading of `lean_notes.md` §1.1. No Lean statement, definition or proof changed; the file name `Standard.lean` and all identifiers are unchanged. Tools: Lean 4.37.0-rc1, Lake 5.0.0, Mathlib `8ec7bd8e5f837ab7e335374928e18341c4e9f385`. `lake build Pipeline.Ozawa2.Main` passes: `Build completed successfully (5746 jobs).` There is no `sorry`, and all 20 `#print axioms` lines report exactly `[propext, Classical.choice, Quot.sound]`; `axioms.log` is byte-identical to the previous run. `lean_logs/build.log`, `axioms.log` and `versions.txt` were regenerated. New sha256 (git hash), LF content:
  - `Main.lean`: `2f6144aa81c20d46b2ad9e35916fb985733b6751d903eabe97e81f8e21004279` (`75ea218cdcaa6e8adc2f29aaa1d854c7f2157833`);
  - `Readings.lean`: `f6bf7aedc4da9e34986d3504567f719028fdd3c354f5cd44b36391b55d8eec70` (`79474d3a3c42bd4e18c6177c6569d33e3d8281aa`);
  - `Standard.lean`: `ed52ba02fd45b56906cba796bb86fcf55e9ffb39b0eb80cf56636b6038c708b3` (`cc381c264cbe551c926eaab7eaf74ac2bd490285`).
- **Rebuild of 2026-11-28T23:38:15Z (after R3; R3 third referee item 4 and a further review item, O1).** Doc comments only: `Main.lean:9` now names the source "Open Problems, item (5)(ii)" instead of "Problem (5)"; the module doc of `Readings.lean` (lines 23–24) and the docstring of `table_trace` (`Readings.lean:204`–`205`) now say that the statement is under convention F (for R5–R8, $T\varphi=2$ is not a $\tau$-density of $M_1$ and the entropy is evaluated by its formula). No statement, definition or proof changed, and no line was added or removed, so every Lean line number cited in this file is unchanged. Tools: Lean 4.37.0-rc1, Lake 5.0.0, Mathlib `8ec7bd8e5f837ab7e335374928e18341c4e9f385`. `lake build Pipeline.Ozawa2.Main` passes: `Build completed successfully (5746 jobs).` There is no `sorry`, and all 20 `#print axioms` lines report exactly `[propext, Classical.choice, Quot.sound]`; `axioms.log` is byte-identical to the previous run. `lean_logs/build.log`, `axioms.log` and `versions.txt` were regenerated. New sha256 (git hash), LF content:
  - `Main.lean`: `802e9b005f77da9f1f0bc29385bbfef89aade8583c7b904dfd6d13dbcadd0b3a` (`c9182dafd01b1b0a54df2a1798a7c5d2015823bf`);
  - `Readings.lean`: `3f63ec5a61640c2111885fb5e46f6db9dab5cebc7124f86f6003afa3104a218e` (`4a8d0116b4b743f6a0a4ff5b5d258a59e920e27e`).
  The other five files are unchanged (hashes in `lean_logs/versions.txt`). The hashes given in the two bullets above for `Main.lean` and `Readings.lean` are those of earlier versions.
- No `sorry`, `admit`, `axiom` or `native_decide` occurs in the folder (text search; repeated after the R3 rebuild).
- `lean_logs/axioms.log`: 20 theorems, each depending on exactly `propext`, `Classical.choice`, `Quot.sound`. The supporting lemmas cited below are used by those theorems.

### 10.2 Formal statements and the steps they check

| Lean theorem | File:line | What it states | Step here |
| --- | --- | --- | --- |
| `krausMap_isCompletelyPositive`, `krausMap_isTracePreserving` | `Channels.lean:92`, `:100` | A map $X\mapsto\sum_iK_iXK_i^{\ast}$ is completely positive; it preserves $\mathrm{Tr}$ when $\sum_iK_i^{\ast}K_i=1$ | §3.1 |
| `replChannel_isCPTP`, `replChannel_apply` | `Channels.lean:138`, `:140` | `repl` is CPTP and equals $X\mapsto\mathrm{Tr}(X)E_{00}$ | §3.1 |
| `traceChannel_isCPTP`, `traceChannel_apply` | `Channels.lean:161`, `:163` | `Tr` $:M_2\to M_1$ is CPTP and equals $X\mapsto\mathrm{Tr}(X)$ | §3.1 |
| `id_isCPTP` | `Channels.lean:113` | The identity is CPTP | §3.1 |
| `repl_hs`, `entropy_repl_phiS`, `entropy_phiS` | `Witness.lean:70`, `:81`, `:87` | For $\varphi=sI_2/2$: $\mathrm{Tr}[T(\varphi^{1/2})^2]=2s$ for `repl` ($s\ge0$); $-\mathrm{Tr}[T\varphi\lg T\varphi]=-s\lg s$ ($s\ne0$); $-\mathrm{Tr}[\varphi\lg\varphi]=-s\lg(s/2)$, for any function $\lg$ | Lemma 3.1, `repl` |
| `trace_hs`, `entropy_trace_phiS` | `Witness.lean:107`, `:118` | The same two quantities for `Tr`: $2s$ and $-s\lg s$ | Lemma 3.1, `Tr` |
| `id_hs` | `Witness.lean:130` | $\mathrm{Tr}[\varphi]=s$ as the squared norm of $\varphi^{1/2}$ | Lemma 3.1, `id_M2` |
| `repl_ineq_iff` | `Readings.lean:122` | For every reading and logarithm, the inequality for `repl` at $\varphi=s_2I_2/2$ is equivalent to the scalar inequality built from the values of Lemma 3.1 | Lemma 3.1; Table A |
| `replacement_witness`, `replacement_witness_bits` | `Standard.lean:36`, `:57` | R1: `repl` is CPTP, $\varphi=I_2/2$ is a density matrix, $\mathrm{LHS}=-1$, $H(T\varphi)=0$, $H(\varphi)=\ln2$ (base 2: $0$ and $1$), and $4(H(T\varphi)-H(\varphi))<\mathrm{LHS}$ | Table A, row R1 |
| `ozawa_question_ii_false`, `ozawa_question_ii_false_bits` | `Standard.lean:76`, `:85` | R1, natural log and base 2: it is not true that every CPTP map on $M_2$ and every density matrix satisfy the printed inequality | Theorem A (a), R1 |
| `ozawa_question_ii_false_trace` | `Standard.lean:96` | The same for CPTP maps $M_2\to M_1$, R1, natural log | Theorem A (d), R1 |
| `ozawaQuestion_R1_iff` | `Readings.lean:93` | The general-reading statement, at R1 with natural log, is the statement negated at `Standard.lean:76` | consistency of the encoding |
| `table_repl` | `Readings.lean:171` | For each of the 15 readings other than R6-ln: it is not true that every CPTP map on $M_2$ and every density matrix of the reading satisfy the inequality (witness in the proof: `repl` at $s_2I_2/2$) | Theorem A (a) |
| `repl_R6_ln_holds` | `Readings.lean:188` | Under R6-ln, `repl` at $\varphi=I_2$ satisfies the inequality, strictly | Theorem A (c2) |
| `table_trace` | `Readings.lean:206` | For each of the 16 readings: the same negation for CPTP maps $M_2\to M_1$ (witness: `Tr`) | Theorem A (c1), (d) |
| `table_id` | `Readings.lean:222` | Under R3 and R4, for any logarithm function: the negation for CPTP maps on $M_2$ (witness: the identity) | Theorem A (b) |
| `depolChannel_apply`, `depolChannel_isCPTP`, `depolChannel_isUnital` | `Depolarizing.lean:43`, `:79`, `:82` | For $d\ge1$: the depolarizing channel equals $X\mapsto\mathrm{Tr}(X)I_d/d$, is CPTP and unital | Prop. 4.1 |
| `depol_lhs`, `entropy_depol_phiP`, `entropy_phiP` | `Depolarizing.lean:127`, `:143`, `:151` | For every $d\ge2$ and $\varphi=P_{d-1}/(d-1)$: $1-\mathrm{Tr}[T(\varphi^{1/2})^2]=1/d$; $-\mathrm{Tr}[T\varphi\lg T\varphi]=-\lg(1/d)$; $-\mathrm{Tr}[\varphi\lg\varphi]=-\lg(1/(d-1))$ | Prop. 4.1; Theorem C item 2 |
| `depol_R2_ln_iff`, `depol_R2_bits_iff` | `Depolarizing.lean:250`, `:256` | For every $d\ge2$: the R2 inequality holds for this pair iff $d\le4$ (natural log), iff $d\le6$ (base 2) | Prop. 4.1 |
| `oz2_6_ln`, `oz2_6_bits` | `Depolarizing.lean:263`, `:279` | For every $d\ge5$ (natural log), every $d\ge7$ (base 2): it is not true that every unital CPTP map on $M_d$ and every density matrix satisfy the R2 inequality | Prop. 4.1; Prop. 5.7, R2 |
| `oz2_6_thresholds` | `Depolarizing.lean:296` | The pair fails at $d=5$ and holds at $d=4$ (natural log); fails at $d=7$ and holds at $d=6$ (base 2) | Prop. 4.1 |

### 10.3 Definitions used in Lean, and how they deviate from the text

1. **CPTP.** `IsCPTP T` (`Channels.lean:58`) is `IsCompletelyPositive T` (`:50`) together with `IsTracePreserving T` (`:54`). Complete positivity: for every $k$, the map $\mathrm{id}_{M_k}\otimes T$ (`ampliation`, `:45`), acting blockwise on matrices indexed by $\mathrm{Fin}(k)\times n$ (block $(a,b)$ of the output is $T$ of block $(a,b)$ of the input), sends positive semidefinite matrices (Mathlib's `Matrix.PosSemidef`) to positive semidefinite matrices. This is the definition of §2.1 with the tensor factors in the other order. Trace preservation is for the unnormalized trace. Mathlib's own completely positive maps (for abstract C⋆-algebras) are not used. The witnesses are defined by their Kraus operators and their complete positivity is proved, not assumed.
2. **Trace preservation between different sizes.** Only $\mathrm{Tr}$-preservation is defined in Lean. So the Lean statements about maps $M_2\to M_1$ belong to the class (S-Tr) of §2.3. That `Tr` is not $\tau$-preserving is `certified`, not `formalized`.
3. **The quantifier.** Each negative Lean statement negates a universal statement over CPTP maps $M_2\to M_2$ (or $M_2\to M_1$; for Proposition 4.1 over unital CPTP maps $M_d\to M_d$) and over density matrices of that size only. This is a restriction of the printed quantifier ("a CPTP map", no sizes given). The negation of the restricted statement implies the negation of any version that quantifies over a larger class of maps containing these.
4. **Density matrix.** `φ.PosSemidef` and `φ.trace = 1`, or `φ.trace = n` for the $\tau$-readings (`Readings.lean:44`, `:84`).
5. **$\varphi^{1/2}$.** Mathlib's `CFC.sqrt φ`, the positive semidefinite square root given by the continuous functional calculus; it is defined for every matrix, not only for the witnesses.
6. **$\lVert\cdot\rVert_2$.** `hsNorm` (`Spectral.lean:180`) is Mathlib's Frobenius norm $(\sum_{i,j}\lvert X_{ij}\rvert^2)^{1/2}$; `hsNorm_sq` (`:183`) proves that its square is the real part of $\mathrm{Tr}(XX^{\ast})$. For the $\tau$-norm the square is multiplied by $1/m$ (`Readings.lean:47`). Definition 2.1 writes $\mathrm{Tr}[T(\varphi^{1/2})^2]$, which is the same number because $T(\varphi^{1/2})$ is Hermitian.
7. **Entropy.** `entropyWith lg X` (`Spectral.lean:97`) is the real part of $-\mathrm{Tr}(X\cdot\mathrm{cfc}(\lg)(X))$, with `lg` equal to `Real.log` or to `Real.logb 2`. Mathlib sets `Real.log 0 = 0`, which gives the convention $0\log0=0$. Taking the real part changes nothing for Hermitian $X$. For the $\tau$-entropy the value is multiplied by $1/k$ on $M_k$ (`Readings.lean:50`). For positive semidefinite $X$ this number is $\theta_k\mathrm{Tr} \eta(X)/\ln b$ of §2.2; that identification is how the Lean statement is read and is not itself a Lean theorem. Since `entropyWith` is applied by its formula to every matrix, including matrices that are not density matrices of the reading, the Lean statements are statements under convention F of §2.2.
8. **The inequality and the question.** `OzawaIneq` (`Readings.lean:76`) is the inequality $D\ge0$ of Definition 2.1; `OzawaQuestion` (`:84`) is its universal closure over CPTP maps $M_n\to M_m$ and density matrices of the reading. The eight normalizations are `R1`–`R8` (`:55`–`:69`), with the same assignment as the table of §2.2.
9. **Scalar inputs.** The Lean proofs take $0.6931471803<\ln2<0.6931471808$ from Mathlib (`Real.log_two_gt_d9`, `Real.log_two_lt_d9`) instead of F1 and F2, and, according to `lean_notes.md` §1.3, the thresholds of Proposition 4.1 from $\ln y<y-1$, $\ln y>1-1/y$ and exact rational comparisons instead of F5. The hand proofs in §2.6, §3 and §4 are therefore an independent route.

### 10.4 Not checked by Lean

- The exact value of $D$ for readings other than R1 (Lean checks the signs; the exact values are `certified`), and the strict sign $D>0$ in Proposition 4.1 for small $d$ (`certified`).
- The maps `tau2` and `id_M1` and that `Tr` is not $\tau$-preserving (`certified`); that `repl` is not unital (`certified`, N8).
- Conventions A, A⁺ and N and the variant definitions B, B′, B″, B‴ (§2.2, §3.6): Lean formalizes convention F only. Lemma 3.3, Propositions 3.4, 3.5, 3.6, 6.1a, 7.2′, 7.3, Lemma 7.4, the items of Proposition 7.1 added after rounds R1 and R2, and the B″ fixed-dimension cells of §3.6 are not formalized.
- Theorem A (c3) and Corollary B2; Lemmas 5.1–5.3; Theorem B; Corollary B1; the positive parts of Proposition 5.7; Theorem C apart from the closed forms of its item 2; Proposition A′ for $d\ge3$; Proposition 7.1 (all `proved`). Remark 3.2 and Proposition 7.2 are `certified`, not `formalized`.
- Proposition 2.2 (an enumeration, not a mathematical statement about the source) and the transcription of §1.

### 10.5 Feasibility of the rest

Nothing in this subsection was built.

- **Remark 3.2, Proposition 7.2, Proposition A′:** feasible at low cost. The witnesses are diagonal and follow the pattern of `Witness.lean`; the spectral-norm reading needs Mathlib's operator norm on matrices.
- **Theorem C:** the closed forms of item 2 are done; item 3 needs the replacement channel onto $P_{d-1}/(d-1)$ on $M_d$ (same pattern as `Depolarizing.lean`); the bounds reduce to F4.
- **Lemma 5.3:** moderate. A doubly substochastic matrix argument with Jensen's inequality for $\eta$; it needs eigenbases of $\rho$ and $T(\rho)$.
- **Theorem B, Corollaries B1 and B2:** low to moderate feasibility. Feasible fragments: F3; the finite-sum core of Lemma 5.2 (convexity of $\alpha\mapsto\ln\sum_jc_je^{\alpha t_j}$ with $c_j>0$, tangent at $\alpha=1$); Cauchy–Schwarz for $\mathrm{Tr}[AB]$; the scalar minimization in Corollary B2. Hard parts: the matrix relative entropy with a non-normalized second argument and supports; the passage between Lemma 5.2 and two eigenbases; the dilation $V$ and the identity $f(V\rho V^{\ast})=Vf(\rho)V^{\ast}$ in the continuous functional calculus. Recommendation unchanged: formalize the fragments, and list the matrix layer as infeasible for now unless the formalization run finds Mathlib support.

## 11. Sources, and corrections for the record

Sources used, with what was read in this run (2026-11-28):

- Oberwolfach Report 22/2018, [DOI 10.4171/OWR/2018/22](https://doi.org/10.4171/OWR/2018/22): statement taken from [GATE.md](GATE.md) row 1; the PDF was not re-read.
- N. Ozawa, *An entropic proof of cutoff on Ramanujan graphs*, [arXiv:2009.00837](https://arxiv.org/abs/2009.00837): steps (18)–(19) as recorded in [GATE.md](GATE.md) row 1; not re-read.
- M. Tomamichel, *Quantum Information Processing with Finite Resources*, [arXiv:1504.00233v5](https://arxiv.org/abs/1504.00233): §2.6.4 (eq. (2.67)), Definition 4.19 (eq. (4.86)), Corollary 4.21, eqs. (5.9)–(5.12), Definition 5.2 (eqs. (5.16)–(5.19)), Lemma 5.3 (eq. (5.28)) read from the PDF text.
- D. Petz, Rep. Math. Phys. 23 (1986) 57–65, [DOI 10.1016/0034-4877(86)90067-4](https://doi.org/10.1016/0034-4877(86)90067-4): bibliographic record only (Crossref); the article was not read.
- H. Zhu, M. Hayashi, L. Chen, [arXiv:1706.00390v2](https://arxiv.org/abs/1706.00390): §2.3, Proposition 5, eq. (58), Remark 4 read from the PDF text.
- Buscemi–Das–Wilde [arXiv:1601.01207v3](https://arxiv.org/abs/1601.01207), Das–Khatri–Siopsis–Wilde [arXiv:1707.06584v2](https://arxiv.org/abs/1707.06584): as recorded in [GATE-RECHECK-L1-2026-11-28.md](GATE-RECHECK-L1-2026-11-28.md); not re-read.

- Lean: the seven files of `lean/Pipeline/Ozawa2/`, `lean_notes.md`, and `lean_logs/` (`build.log` tail, `axioms.log`, `versions.txt`, `orchestrator_rebuild.log`): read on 2026-11-28; file hashes compared with `lean_logs/versions.txt`; the build was not rerun for this file.
- exploratory run: the exploration notes `LAB.md` (development repository) (read on 2026-11-28 after the run had finished); its logs were not re-run.

Corrections for the record (the files concerned are in the development repository and are not distributed):

1. [GATE-RECHECK-L1-2026-11-28.md](GATE-RECHECK-L1-2026-11-28.md) cites Tomamichel's Definition 5.2 with eq. (5.18) for the Petz-type entropy $\bar H^{\downarrow}$ and (5.18)–(5.19) for the pair. In v5 the Petz-type entropies $\bar H^{\downarrow}$, $\bar H^{\uparrow}$ are eqs. (5.16), (5.17); (5.18), (5.19) are the sandwiched ones (order of the raw text extraction). Lemma 5.3, eq. (5.28), and Corollary 4.21 are as cited there.
2. Petz's paper appeared in 1986 (volume 23, issue 1, per Crossref). Tomamichel's bibliography entry [132] prints the year 1984.
3. Reference [18] of Zhu–Hayashi–Chen, left unidentified in the priority re-check, is E. Chitambar and G. Gour, Phys. Rev. A 94 (2016) 052336.
4. `BRIEF.md` §4 and §5 (M4) credit the identity of Step 1 to Buscemi–Das–Wilde; the correction appended to `BRIEF.md` stands, and §5.6 above follows it.

To our knowledge the negative answers to question (5)(ii) in this file are the first published answers, and we claim priority and credit for them. Statements marked as known are credited to their authors and are not claimed.

Claim ids of the statements of this file: OZ2-1 (Theorem A (a), (b), (c1), (c2), (d); the negative entries of Proposition 3.4); OZ2-4 (Theorem B); OZ2-5 (Theorem C); OZ2-6 (Proposition 4.1); OZ2-7 (Remark 6.1 and Proposition 6.1a) and OZ2-8 (Remark 6.2); OZ2-9 (Proposition A′, including its B″ cells in §3.6); OZ2-10 (Corollary B2, Theorem A (c3), Propositions 3.5, 3.6 and the positive entries of Proposition 3.4); OZ2-11 (Lemma 5.3, Corollary B1, Proposition 5.7); OZ2-12 (Proposition 2.2 and §2.4, Propositions 7.1–7.3 and 7.2′, Lemma 7.4); OZ2-13 (Remark 3.2); OZ2-C (the certificate pair N48, items N4–N8); OZ2-C9 (the certificate pair N9, item N9 (a)–(g) and the optional Remark 3.2 rows). OZ2-2 and OZ2-3 are contained in Corollary B1 (§5.6).
