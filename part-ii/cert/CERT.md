# OZ2-P1 certificates: Ozawa's question (ii), OWR 22/2018, Open Problems, item (5)(ii), under every reading

*Certifier run, 2026-11-28. Stage-5-style certification for plan P1 (BRIEF.md §7). Nothing here has been committed, posted or sent (true of the first run; this file has been committed since). Nothing here is a ledger entry; the orchestrator decides the status words.*

*Extended 2026-11-28 (second Certifier run, against PROOF.md at commit `2ca1294`): items **N1** (Remark 3.2, ledger OZ2-13) and **N2** (Proposition 7.2, ledger OZ2-12) of PROOF.md §9, in the new pair `oz2_n12.py` / `oz2_n12_x.py` (§2a). The P1 scripts are unchanged (same sha256); the current archived run in `out/` reproduces the earlier run (now in `out/20261128T193353Z/`) with byte-identical bodies (`out/reproduce_prev.txt`).*

*Extended 2026-11-28 (third Certifier run, against PROOF.md at `4c6347a`, run at HEAD `0e477c5`): items **N4–N8** of PROOF.md §9 (conventions B and B′, the new witnesses of Propositions 3.4 and 7.1, F7, and unitality of the Part 1 maps by a second implementation), in the new pair `oz2_n48.py` / `oz2_n48_x.py` with its own runner `run_n48.sh` (§2b). Nothing earlier in `cert/` was changed or rerun.*

*Extended 2026-11-28 (fourth Certifier run, against PROOF.md at `21c8e3c`, run at HEAD `8a4ded8`): item **N9** of PROOF.md §9 (conventions N, B″, B‴, the finite witnesses of Propositions 3.4, 7.1, 7.2 and 7.3 added after review round R2), in the new pair `oz2_n9.py` / `oz2_n9_x.py` with its own runner `run_n9.sh` (§8). Nothing earlier in `cert/` was changed or rerun.*

*Consolidation after review round R3 (2026-11-28; `reviews/R3-response.md`): no certificate was rerun and no output was changed. The heading now names the source as printed ("Open Problems, item (5)(ii)"); §6 now lists the pair N9 and states the line-ending behaviour of `run_cert.sh` exactly (R3 checker item 6, adversary item 4); the spectral-norm readings are written S(density, entropy) here and in PROOF.md. The folder `r3/` holds `r3_exact_check.py` and its output `r3_exact_check.out`: an exact check, by **one** implementation (Python fractions and integers), of the integer and rational comparisons behind the statements added to PROOF.md after round R3 (the B″ fixed-dimension cells of §3.6 and Proposition 7.2′). It is not a certificate, and the statements it supports stay `proposed`.*

*Consolidation after review round R4 (2026-11-29; `reviews/R4-response.md`): no certificate was rerun and no certificate output was changed.*
*1. `r3/`. The runner `r3/run_r3.sh` now takes an output folder, refuses to overwrite an existing `r3_exact_check.out` (exit 2), records the sha256 of both `r3/r3_exact_check.py` and `r3/run_r3.sh` with their committed or uncommitted state, and removes CR from the output. `r3/r3_exact_check.py` gained section D, one check: the fact $e<3$ used in PROOF.md §2.4 item 4 (a). The new run is archived in `r3/20261129T005235Z/r3_exact_check.out` (2026-11-29T00:52:36Z, at HEAD `544f2b5`, with the working-tree scripts that are committed after this consolidation: sha256 `6bcc73485356a9cc20c9ea66000053676f4f41ec35bf85509480ce31f1cf820c` for `r3_exact_check.py` and `42c2614648296aa589688ec335071691a5c6005e18de2dd655e4e3f3d44a31fc` for `run_r3.sh`, both recorded in its header; RESULT PASS, 44 CHECK lines, all True, exit 0). Its sections C, A and B are line for line those of the earlier run. The earlier run of 2026-11-28T23:55:55Z in `r3/r3_exact_check.out` is **superseded** and kept unchanged. It is still one implementation and not a certificate.*
*2. Words. The history notes above and the run descriptions in §2b and §8 call B, B′, B″, B‴ "conventions". In PROOF.md §2.2 they are **variant definitions** of $H$ (each changes $H$ also at density matrices for six of the eight labels); F, A, A⁺ and N are the conventions. The run descriptions are kept as written, as history. The strict convention added to PROOF.md after review round R3 under the name A′ is called A⁺ since the consolidation of review round R4 (it is not used in this file). (Corrected 2026-11-29, consolidation of review round R5: this sentence said "called A′ in PROOF.md until review round R3".)*
*3. The comment headers of `oz2_p1.py` (line 4) and `run_cert.sh` (line 2) still name the source "Problem (5)"; §6 says why they are not edited.*

*Consolidation after review round R5 (2026-11-29; `reviews/R5-response.md`): no certificate or check was rerun and no output was changed. Text only: history note 2 above (when the name A′ was used) and the role of `tau2` in the witness table of §1 (it is used for no verdict of Theorem A under convention F, and it is a witness in §2b and §8).*

## 1. What is certified

The statement as printed (BRIEF.md §1.1; GATE.md row 1):

> (ii) Let $T$ be a CPTP map. Is it true that $1-\lVert T(\varphi^{1/2})\rVert_2^2\le 4\bigl(H(T(\varphi))-H(\varphi)\bigr)$ for every density matrix $\varphi$?

For each of the 16 readings of BRIEF.md §1.2–1.3 (R1–R8: density $\mathrm{Tr}$/$\tau$, norm $\mathrm{Tr}$/$\tau$, entropy $\mathrm{Tr}$/$\tau$; each with natural log and base 2), and for each witness below, both implementations decide the sign of

```math
D=\mathrm{RHS}-\mathrm{LHS}=4\,\frac{H(T\varphi)-H(\varphi)}{\ln b}-\Bigl(1-\lVert T(\varphi^{1/2})\rVert_2^2\Bigr)
```

as one of `fails` ($D<0$), `holds-strict` ($D>0$) or `holds-equal` ($D=0$). Parameters, as in BRIEF.md §1.2: $\varphi=s\rho$ with $\mathrm{Tr}\rho=1$, $s\in\lbrace1,n\rbrace$; $\lVert X\rVert_2^2=\kappa \mathrm{Tr}X^{\ast}X$, $\kappa\in\lbrace1,1/m\rbrace$; $H(X)=-\theta \mathrm{Tr}X\ln X$ with $\theta\in\lbrace1,1/k\rbrace$ on the algebra $M_k$ that holds $X$; $0\ln0=0$.

Witnesses ($\rho=I/2$ on $M_2$, so $\varphi=sI/2$; $\rho=1$ on $M_1$):

| key | map | Tr-preserving | $\tau$-preserving | role |
| --- | --- | --- | --- | --- |
| `repl` | $T(X)=\mathrm{Tr}(X)\lvert0\rangle\langle0\rvert$ on $M_2$ | yes | yes | main witness (BRIEF.md Theorem A) |
| `Tr` | $\mathrm{Tr}:M_2\to\mathbb C$ | yes | **no** | witness for R6-ln (and all others) |
| `id_M2` | identity on $M_2$ | yes | yes | R3/R4 fail already here |
| `tau2` | $X\mapsto\mathrm{Tr}(X)/2$, $M_2\to\mathbb C$ | **no** | yes | supplementary (column of `rows.log`; not used for any verdict of Theorem A under convention F; a witness in PROOF.md §3.6 and §7, certified in §2b and §8; scope corrected 2026-11-29) |
| `id_M1` | identity on $M_1=\mathbb C$ | yes | yes | edge case $n=m=1$ |

Plus OZ2-6: reading R2, completely depolarizing channel $T(X)=\mathrm{Tr}(X)I/d$ (unital) at $\varphi=P_{d-1}/(d-1)$, $d=2,\dots,12$, both bases.

Complete positivity and trace / $\tau$ preservation are checked exactly in both implementations. Unitality: implementation A for the five witnesses; A and B for the depolarizing family; the five witnesses are checked by a second implementation in §2b (N8). *(Text corrected 2026-11-28, consolidation of review round R2, adversary issue 8: this sentence previously said that unitality is checked in both implementations; no script or output was changed.)* (A: weighted Kraus form, $\sum w_kA_k^{T}A_k$; B: Choi matrix PSD by exact elimination, $\mathrm{Tr} T(E_{ij})=\delta_{ij}$). All matrices are real, so adjoint = transpose.

## 2a. Items N1 and N2 (PROOF.md §9; both implementations, 34 decisions, all agree)

Definitions as in §1 and PROOF.md Definition 2.1; the reading R6 is ($s=n$, $\kappa=1$, $\theta_k=1/k$). Run: `out/oz2_n12.out` (A), `out/oz2_n12_x.out` (B), `out/compare.txt` (pair N12: DECISIONS IDENTICAL).

**N1 (Remark 3.2, OZ2-13).** $T:M_3\to M_2$, $T(X)=\mathrm{Tr}(X)E_{00}$; $\varphi=3E_{00}\in M_3$; reading R6.

| Check | A (`oz2_n12.py`) | B (`oz2_n12_x.py`) |
| --- | --- | --- |
| definition $T(E_{ij})=\delta_{ij}E_{00}$, all 9 units | true (Kraus $E_{0j}$, $2\times3$) | channel built from these images |
| CP | Kraus form, by construction | Choi matrix ($6\times6$) PSD by exact elimination: true |
| $\mathrm{Tr}$-preserving / $\tau$-preserving | true / **false** | true / **false** |
| $\tau_3(\varphi)$ | $1$ ($\mathrm{Tr}\varphi=3$) | $\varphi=3\rho$, $\rho=E_{00}$, $s=n=3$ |
| LHS | $-2$ exactly | $-2$ exactly |
| $G$ | $-\tfrac12\ln3$ (form $\lbrace3:-1/2\rbrace$) | $2G=\ln(1/3)$, checked as an identity of rationals |
| R6-ln: $D=2-2\ln3$ | **fails**, Arb ball $D\in[-0.197224577336\pm2.20\cdot10^{-13}]$ | **fails**, fact $\ln3>1$ (artanh, 2 terms: $\ln3\ge13/12$) |
| R6-log2 (supplementary, no claim in PROOF.md): $D=2-2\log_23$ | fails, Arb $[-1.16992500144\pm2.32\cdot10^{-12}]$ | fails, exact $2^4\cdot3^{-4}<1$ |

All claimed values of PROOF.md Remark 3.2 / §9 N1 agree: LHS $=-2$, $G=-\tfrac12\ln3$, $D=2-2\ln3<0$, fact $\ln3>1$.

**N2 (Proposition 7.2, OZ2-12): $\lVert\cdot\rVert_2$ read as the spectral norm.** $\mathrm{LHS}=1-\lVert T(\varphi^{1/2})\rVert_{\mathrm{op}}^2$. The norm component of R$j$ is void under this reading, so R1=R3, R2=R4, R5=R7, R6=R8 (PROOF.md's S(Tr, Tr), S(Tr, τ), S(τ, Tr), S(τ, τ); written N(·, ·) in PROOF.md before review round R3). Both scripts decide all 16 pairs (R$j$, $b$) at both witnesses, with $\varphi$ normalized per reading ($s=1$ or $s=n$).

(i) $T(X)=\mathrm{Tr}(X)P_2/2$ on $M_3$, $P_2=\mathrm{diag}(1,1,0)$; $\varphi=sI_3/3$. Definition checked on all 9 units (A); Choi $9\times9$ PSD (B); $\mathrm{Tr}$- and $\tau$-preserving (square). $\lVert T(\varphi^{1/2})\rVert_{\mathrm{op}}^2=3s/4$ (eigenvalue of multiplicity 2; $Y^{T}Y$ has rank 2). $G=-\theta s\ln\tfrac32$, with $\theta s=1,\tfrac13,3,1$ for (density, entropy) $=$ (Tr,Tr), (Tr,τ), (τ,Tr), (τ,τ).

| (density, entropy) [readings] | $\lVert Y\rVert_{\mathrm{op}}^2$ | LHS | $G$ | $D$ (ln) | $D$ (log2) | A / B | claim |
| --- | --- | --- | --- | --- | --- | --- | --- |
| (Tr, Tr) [R1, R3] | $3/4$ | $1/4$ | $-\ln\tfrac32$ | $-\tfrac14-4\ln\tfrac32$ | $-\tfrac14-4\log_2\tfrac32$ | fails / fails | none (supplementary) |
| (Tr, τ) [R2, R4] | $3/4$ | $1/4$ | $-\tfrac13\ln\tfrac32$ | $-\tfrac14-\tfrac43\ln\tfrac32$ | $-\tfrac14-\tfrac43\log_2\tfrac32$ | fails / fails | none (supplementary) |
| (τ, Tr) [R5, R7] | $9/4$ | $-5/4$ | $-3\ln\tfrac32$ | $\tfrac54-12\ln\tfrac32$ | $\tfrac54-12\log_2\tfrac32$ | fails / fails | none (supplementary) |
| **(τ, τ) [R6, R8]** | **$9/4$** | **$-5/4$** | **$-\ln\tfrac32$** | **$\tfrac54-4\ln\tfrac32$** (Arb: $-0.371860432433\pm3.43\cdot10^{-13}$) | **$\tfrac54-4\log_2\tfrac32$** (Arb: $-1.08985000288\pm4.63\cdot10^{-12}$) | **fails / fails** (both bases) | fails (PROOF.md) |

Facts used by B for the claimed row: $\ln\tfrac32>\tfrac5{16}$ (artanh, 1 term: $\ln\tfrac32\ge\tfrac25$) and, base 2, the exact $2^5(2/3)^{16}<1$, i.e. $3^{16}>2^{21}$ ($43046721>2097152$), exactly the facts PROOF.md §9 N2 names. The supplementary rows need $\ln(27/8)>5/16$ or only $\ln(3/2)>0$.

(ii) `repl` on $M_2$ at $\varphi=sI_2/2$, $s=1,2$. Both scripts: $Y=T(\varphi^{1/2})$ has **rank one**, $\lVert Y\rVert_{\mathrm{op}}^2=2s=\lVert Y\rVert_{2,\mathrm{Tr}}^2$ exactly, and LHS, $G$ and the decision equal those of the $\kappa=1$ reading with the same density and entropy (R1, R2, R5, R6), computed by the P1 routines.

| (density, entropy) [readings] | $s$ | $\lVert Y\rVert_{\mathrm{op}}^2$ | LHS | $G$ | $D$ (ln) | $D$ (log2) | A / B (= claim) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| (Tr, Tr) [R1, R3] | 1 | 2 | $-1$ | $-\ln2$ | $1-4\ln2$ | $-3$ | fails / fails |
| (Tr, τ) [R2, R4] | 1 | 2 | $-1$ | $-\tfrac12\ln2$ | $1-2\ln2$ | $-1$ | fails / fails |
| (τ, Tr) [R5, R7] | 2 | 4 | $-3$ | $-2\ln2$ | $3-8\ln2$ | $-5$ | fails / fails |
| (τ, τ) [R6, R8] | 2 | 4 | $-3$ | $-\ln2$ | $3-4\ln2>0$ | $-1$ | **ln: holds-strict**; log2: fails |

Verdict (both scripts): under every one of the 16 spectral-norm pairs a square CPTP witness with $D<0$ exists; under (τ,τ)-ln (R6/R8-ln) the only witness of the two is the $M_3$ map, exactly as Proposition 7.2 says (item 1 for the others, item 2 for (τ,τ)).

**Disagreements with PROOF.md: none.** Every claimed value (Remark 3.2; Proposition 7.2 items 1, 2; §9 N1, N2) equals the certified value.

## 2b. Items N4–N8 (PROOF.md §9 after review round R1; both implementations; 204 compared lines, all identical)

*Third Certifier run, 2026-11-28, against PROOF.md at `4c6347a` (requested base); the run itself is at HEAD `0e477c5`, whose only change to the target's `PROOF.md` is one added line in §10.1 (Lean rebuild note), so §§2.2, 2.6, 3.6, 7.1 and 9 are identical at the two commits. New pair: `oz2_n48.py` (A) / `oz2_n48_x.py` (B), run by the new runner `run_n48.sh`. `run_cert.sh`, the P1 and N12 scripts and their archived outputs are untouched.*

Definitions exactly as in PROOF.md §2.2: LHS $=1-\kappa_m\mathrm{Tr}[T(\varphi^{1/2})^2]$; convention F, $G=\theta_m\mathrm{Tr} \eta(T\varphi)-\theta_n\mathrm{Tr} \eta(\varphi)$; convention B, $G=\mathrm{Tr} \eta(\omega_{T\varphi})-\mathrm{Tr} \eta(\omega_\varphi)$; convention B′, $G=(\mathrm{Tr} \eta(\omega_{T\varphi})-\ln m)-(\mathrm{Tr} \eta(\omega_\varphi)-\ln n)$; $\omega_X=X/\mathrm{Tr}X$; $D=4G/\ln b-\mathrm{LHS}$. Every value is computed from the matrix-level definition of the map; nothing is copied from the text except the claims, which each script compares with its own results (exit 1 on any MISMATCH).

**Run.** `out/oz2_n48.out` (A), `out/oz2_n48_x.out` (B), `out/versions_n48.txt`, `out/compare_n48.txt` (PASS; 81 DECISION, 95 VALUE, 20 RULE and 8 FACT lines, identical in A and B). Fresh-clone reproduction: `rerun/fresh_clone_20261128T212544Z/` (local `git clone` at `0e477c5` with the three new files copied in; PASS; bodies after the 8-line header byte-identical to `out/`). All four output files have LF line endings.

### Method of the two implementations

| Layer | A (`oz2_n48.py`) | B (`oz2_n48_x.py`) |
| --- | --- | --- |
| Library | python-flint 0.7.1 (`fmpq`, `fmpq_mat`, `fmpq_poly.factor`, `fmpz.factor`, `arb` at 256 bits) | sympy 1.14.0 (`Matrix`, `diagonalize`, `sqrt`, `eigenvals`, `charpoly`, `factorint`) and `fractions.Fraction`; no flint, no Arb, no floats |
| Map | weighted Kraus operators, checked equal to the defining formula on every matrix unit; CP by construction | images $T(E_{ij})$ written from the defining formula; CP: the Choi matrix is real symmetric and the coefficients of its characteristic polynomial alternate in sign (all roots real, so this is equivalent to PSD) |
| Tr- / τ-preservation, unitality | $\sum w A^{T}A=I_n$ / $=(m/n)I_n$; $\sum wAA^{T}=I_m$ | $\mathrm{Tr} T(E_{ij})=\delta_{ij}$ / $=(m/n)\delta_{ij}$; $\sum_iT(E_{ii})=I_m$ |
| $\mathrm{Tr}[T(\varphi^{1/2})^2]$ | flat input ($\varphi^2=\mu\varphi$ checked), $=\mathrm{Tr}[T(\varphi)^2]/\mu$; Arb enclosure from $\sqrt{\varphi_{ii}}$ must contain it | $\varphi^{1/2}=P \mathrm{diag}(\sqrt\lambda)P^{T}$ from an orthonormal sympy diagonalization (checked $(\varphi^{1/2})^2=\varphi$); trace simplified exactly, must be rational |
| Spectra | characteristic polynomial factored over $\mathbb Q$; linear factors only | `eigenvals`; every eigenvalue a nonnegative rational |
| Gain | $\mathbb Q$-linear form in $\lbrace1,\ln p\rbrace$ | the same kind of form, built independently (`factorint`) |
| Sign of $D$ | $\ln b>0$ first; sign of $F=4G-\mathrm{LHS}\cdot\ln b$; zero form gives `holds-equal` exactly; otherwise an Arb ball for $F$ must exclude 0 | same reduction; $F$ scaled to $k_0+\sum k_p\ln p$ ($k$ integers); sign of $Re^{k_0}-1$ with $R=\prod p^{k_p}$ exact and $e^{k_0}$ enclosed by $\sum_{j\le K}1/j!<e<\sum_{j\le K}1/j!+1/(K! K)$; exact comparison of $R$ with 1 when $k_0=0$ |
| Whole-range rules (RULE lines) | from the $b$-free LHS and $G$: $D_b=\mathrm{LHS} (L^{\ast}/\ln b-1)$ with $L^{\ast}=4G/\mathrm{LHS}$; signs of LHS and $L^{\ast}$ decided as above | same, independently |

The remainder bound of B: $\sum_{j>K}1/j!\le\frac1{(K+1)!}\sum_{i\ge0}(K+1)^{-i}=\frac1{K! K}$. The Choi criterion of B: for a monic real-rooted $p$ with coefficients $c_k$ of $x^{N-k}$, $(-1)^Np(x)=\sum_k(-1)^kc_k\lvert x\rvert^{N-k}\ge\lvert x\rvert^N>0$ for $x<0$ when every $(-1)^kc_k\ge0$; conversely all roots $\ge0$ makes every $(-1)^kc_k$ an elementary symmetric function of the roots. Both scripts are self-contained: neither imports any other OZ2 script, and no code is shared.

### Item map (script lines and output lines; output line numbers are the same in `oz2_n48.out` and `oz2_n48_x.out` up to line 229)

| Item | A script lines | B script lines | Output lines | Decisions (A = B) | Result |
| --- | --- | --- | --- | --- | --- |
| Channel checks (12 maps: the five P1 maps, `idxtau2`, `e0` ($T(1)=E_{00}$), `half` ($T(1)=I_2/2$), `Tr_M2`–`Tr_M5`, `repl32`) | 159–235, 349–362 | 133–190, 302–314 | 11–24 | 12 VALUE lines | CP true for all; TP / τP flags as claimed (e.g. `tau2`, `idxtau2`: TP false, τP true; `e0`, `half`, `Tr_Mn`: TP true, τP false) |
| **N8** unitality, five P1 maps | 171–188, 364–375 | 157–169, 316–326 | 26–36 | 5 of 5 | `id_M2`, `id_M1` unital; `repl` not unital, $T(I_2)=\mathrm{diag}(2,0)=2E_{00}$; `Tr`, `tau2` n.a. |
| **N4** `repl` at $s_2I_2/2$, B and B′, 16 labels | 377–392 | 328–339 | 38–102 | 32 of 32 | LHS $-1,-1,0,0,-3,-3,-1,-1$; $G=-\ln2$ for every label in both conventions; log2: $D=-3,-3,-4,-4,-1,-1,-3,-3$ (all `fails`); ln: $1-4\ln2$ (R1, R2, R7, R8) `fails`, $-4\ln2$ (R3, R4) `fails`, $3-4\ln2$ (R5, R6) `holds-strict` |
| **N5** (i) `tau2` at $I_2$, (ii) $\mathrm{id}\otimes\tau_2$ at $I_4$ | 394–405 | 341–351 | 104–117 | 6 of 6 | B (R5-ln and R6-ln): (i) LHS 0, $G=-\ln2$, $D=-4\ln2$ `fails`; (ii) $T(\varphi^{1/2})=I_2$, LHS $-1$, $G=-\ln2$, $D=1-4\ln2$ `fails`. F, R6-ln: (i) $D=0$ `holds-equal`; (ii) $G=0$, $D=1$ `holds-strict` |
| **N6** $T(1)=E_{00}$ at $\varphi=1$ | 407–415 | 352–360 | 119–132 | 6 of 6, 1 rule | B′ (R5-ln, R6-ln): LHS 0, $G=-\ln2$, $D=-4\ln2$ `fails`. F, R6-ln: LHS 0, $G=0$, $D=0$ `holds-equal`. F, R8: LHS $\tfrac12$, $G=0$ (the zero form), $D=-\tfrac12$ at $b=e,2,e^4$ and, by the RULE line, for every $b>1$ |
| **N7 (i)** R1, `tau2` at $I_2/2$ | 418–423 | 364–367 | 135–141 | 3 of 3, 1 rule | LHS $\tfrac12$, $G=-\tfrac12\ln2$, $D_b=-2\ln2/\ln b-\tfrac12$; $b=e^4$: $D=-\tfrac12-\tfrac12\ln2=-(1+\ln2)/2$ `fails`; $L^{\ast}=-4\ln2<0$, so $D_b<0$ for every $b>1$ |
| **N7 (ii)** R6, $\mathrm{Tr}:M_n\to M_1$ at $nE_{00}$, $n=2..5$ | 424–434 | 368–378 | 142–161 | 8 of 8, 4 rules | LHS $1-n$, $G=-(n-1)\ln n$ (printed $-\ln2$, $-2\ln3$, $-6\ln2$, $-4\ln5$); $b=e$: $D=(n-1)(1-4\ln n)$ `fails` for each $n$; $b=n^4$: $D=0$ `holds-equal`; $L^{\ast}=4\ln n$, LHS $<0$: $D_b<0$ iff $b<n^4$ |
| **N7 (iii)** R6, `tau2` at $2E_{00}$ | 435–440 | 379–382 | 162–168 | 3 of 3, 1 rule | LHS $\tfrac12$, $G=\ln2$; $b=e$: $4\ln2-\tfrac12$ `holds-strict`; $b=2^8$: 0 `holds-equal`; $b=2^9$: $-\tfrac1{18}$ `fails`; $D_b<0$ iff $b>2^8$ |
| **N7 (iv)** R5, $T(1)=I_2/2$ at $\varphi=1$ | 441–445 | 383–386 | 169–175 | 3 of 3, 1 rule | LHS $\tfrac12$, $G=\ln2$; $b=2^8$: 0 `holds-equal`; $b=2^9$: $-\tfrac1{18}$ `fails` ($b=e$ supplementary: `holds-strict`); $D_b<0$ iff $b>2^8$ |
| **N7 (v)** R5, `tau2` at $2E_{00}$ | 446–449 | 387–389 | 176–180 | 2 of 2, 1 rule | LHS $\tfrac12$, $G=2\ln2$; $b=2^{16}$: 0 `holds-equal`; $b=2^{17}$: $-\tfrac1{34}$ `fails`; $D_b<0$ iff $b>2^{16}$ |
| N7, Prop. 7.1 item 1 thresholds (supplementary to N7) | 450–476 | 390–411 | 181–209 | 9 of 9, 11 rules | `repl` $L^{\ast}$: R1, R8 $4\ln2$ ($b<16$); R2 $2\ln2$ ($b<4$); R5 $\tfrac83\ln2$; R6 $\tfrac43\ln2$; R7 $8\ln2$ ($b<256$); R3, R4: LHS 0, $D_b<0$ for every $b$; `id_M2` under R3, R4: $D_b=-\tfrac12$ for every $b$; `Tr` R6: $\tfrac83\ln2$. Decisions at $2^{4/3}$, $2^{8/3}$ (`holds-equal`) and on either side ($2^{5/4}$, $2^{5/2}$ `fails`; $2^{3/2}$, $2^3$ `holds-strict`) |
| **F7** and threshold order | 485–502 | 420–439 | 221–229 (B: NOTE lines 230–236) | 8 FACT lines | $\ln2-\tfrac23>0$; $\tfrac56-\ln\tfrac94>0$; $\tfrac12<\ln2<\tfrac34$ (so $4<3/\ln2<6$ and $2<3/(2\ln2)$; with F7, $3/(2\ln2)<\tfrac94$); $2^{4/3}<2^{8/3}<e^4<2^8<2^{16}$. B closes every constant-term fact with $K=4$ series terms; B also checks exactly the rational steps of the hand proof of F7 (§2.6): $\tfrac{65}{24}+\tfrac1{100}=\tfrac{6524}{2400}<\tfrac{11}4$, $(\tfrac{11}4)^2=\tfrac{121}{16}<8$, $(\tfrac94)^6=\tfrac{531441}{4096}<130$, $(\tfrac83)^5=\tfrac{32768}{243}>134$ |
| Optional spot check: Remark 3.2 pair under B and B′ | 478–483 | 413–418 | 211–219 | 4 of 4 | $T:M_3\to M_2$, $\varphi=3E_{00}$, τ-density, Tr-norm, ln: B: LHS $-2$, $G=0$, $D=2$; B′: $G=\ln3-\ln2$, $D=2+4\ln\tfrac32$; both `holds-strict` |

**Agreement.** 81 of 81 DECISION lines, 95 of 95 VALUE lines, 20 of 20 RULE lines and 8 of 8 FACT lines are identical between A and B (`out/compare_n48.txt`). Both scripts exit 0.

**Disagreements with PROOF.md: none.** Every value and decision claimed in PROOF.md §9 items N4–N8, §3.6 (table and proof of Proposition 3.4), §2.6 F7, and Proposition 7.1 items 1 and 4–6 equals the certified value. The optional Remark 3.2 values under B and B′ (§3.3) also agree.

**Scope and caveats.**
1. N7 certifies the closed forms of $D_b$ as exact identities in $\ln b$ (LHS and $G$ do not depend on $b$), the whole-range sign rules that follow from them, and the decisions at the listed bases. Proposition 7.1 item 5's "(S-Tr) negative for every $b>1$" needs $\mathrm{Tr}:M_n\to M_1$ for $n$ with $n^4>b$, so for every $n$; the certificate covers $n=2,\dots,5$ only ($b<625$). The general-$n$ values are the hand computation of the proof.
2. The positive entries of Proposition 3.4 and Proposition 7.1 (Theorem B, Proposition 3.5, Corollary B2) are universal statements and are not certified (PROOF.md §9, "No certificate applies").
3. N8 is now checked by both implementations. The status word for "`repl` is not unital" is the orchestrator's decision.
4. Mutation test (scratch copies, not archived): flipping the claimed decision of N4 B/B′ R5-ln (A), of N4 R5/R6-ln (B), of N7 (iii) at $2^8$ (A, B), of N8 `repl` unital (A, B), changing the defining formula of `tau2` in A (Kraus ≠ definition), and removing the factor $\tfrac12$ from the images of $\mathrm{id}\otimes\tau_2$ in B. All eight mutants exited 1 (A: 2, 1, 1 MISMATCH lines and one assertion failure; B: 4, 1, 1 and 11 MISMATCH lines).

**Notes for the Formaliser.** Every item is rational arithmetic plus at most one fact of the form $\ln2\gtrless r$, $\ln3$, $\ln5$ bounds, or an exact power comparison: the base-$2^k$ decisions are exact rationals (`norm_num`); $D=-4\ln2$ and $1-4\ln2$, $3-4\ln2$ need $\tfrac12<\ln2<\tfrac34$ (`Real.log_two_gt_d9`, `Real.log_two_lt_d9`); F7 $\ln2>\tfrac23$ also follows from `Real.log_two_gt_d9` ($0.6931471803>2/3$); $\ln\tfrac94<\tfrac56$ needs $\ln3<1.0986$-type bounds or the $e^5>(9/4)^6$ route of §2.6. The matrices are at most $4\times4$ (N5 (ii)) with rational entries; the Choi and trace checks are `decide`/`norm_num` on `Matrix (Fin k) (Fin k) ℚ`. N8 is the one-line matrix identity $E_{00}+E_{00}=\mathrm{diag}(2,0)\ne I_2$.

## 2. Results (both implementations, 102 decisions, all agree)

Exact values (natural log for the gain; $\mathrm{RHS}=4 \mathrm{gain}/\ln b$). "A / B" = decision of implementation A / B.

| Reading | `repl`: LHS, gain, $D$ (ln; log2) | A / B | `Tr`: LHS, gain, $D$ (ln; log2) | A / B | `id_M2`: LHS, $D$ | A / B | Answer |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R1 Tr,Tr,Tr | $-1$, $-\ln2$, $1-4\ln2$; $-3$ | fails / fails (both bases) | $-1$, $-\ln2$, $1-4\ln2$; $-3$ | fails / fails | $0$, $0$ | holds-equal | **no** |
| R2 Tr,Tr,τ | $-1$, $-\tfrac12\ln2$, $1-2\ln2$; $-1$ | fails / fails | $-1$, $-\tfrac12\ln2$, $1-2\ln2$; $-1$ | fails / fails | $0$, $0$ | holds-equal | **no** |
| R3 Tr,τ,Tr | $0$, $-\ln2$, $-4\ln2$; $-4$ | fails / fails | $-1$, $-\ln2$, $1-4\ln2$; $-3$ | fails / fails | $\tfrac12$, $-\tfrac12$ | **fails** | **no** |
| R4 Tr,τ,τ | $0$, $-\tfrac12\ln2$, $-2\ln2$; $-2$ | fails / fails | $-1$, $-\tfrac12\ln2$, $1-2\ln2$; $-1$ | fails / fails | $\tfrac12$, $-\tfrac12$ | **fails** | **no** |
| R5 τ,Tr,Tr | $-3$, $-2\ln2$, $3-8\ln2$; $-5$ | fails / fails | $-3$, $-2\ln2$, $3-8\ln2$; $-5$ | fails / fails | $-1$, $1$ | holds-strict | **no** |
| R6 τ,Tr,τ | $-3$, $-\ln2$, **$3-4\ln2>0$**; $-1$ | **ln: holds-strict**; log2: fails (both) | $-3$, $-2\ln2$, $3-8\ln2$; $-5$ | fails / fails | $-1$, $1$ | holds-strict | **no** (ln: via `Tr` only, see §4 item 1) |
| R7 τ,τ,Tr | $-1$, $-2\ln2$, $1-8\ln2$; $-7$ | fails / fails | $-3$, $-2\ln2$, $3-8\ln2$; $-5$ | fails / fails | $0$, $0$ | holds-equal | **no** |
| R8 τ,τ,τ | $-1$, $-\ln2$, $1-4\ln2$; $-3$ | fails / fails | $-3$, $-2\ln2$, $3-8\ln2$; $-5$ | fails / fails | $0$, $0$ | holds-equal | **no** |

Supplementary columns (both implementations agree): `tau2` fails under R1–R4 ($D=-\tfrac12-2\ln2$ or $-\tfrac12$; log2 $-\tfrac52$ or $-\tfrac12$) and holds with equality under R5–R8 ($0\le0$). `id_M1` holds with equality ($0\le0$) under all 16 readings. Every value above matches BRIEF.md §1.3 and `logs/rows.log`.

**OZ2-6 (reading R2, unital depolarizing, $\varphi=P_{d-1}/(d-1)$).** LHS $=1/d$ exactly and gain $=\tfrac1d\ln\tfrac d{d-1}$ (both implementations, from the channel definition, $d=2,\dots,12$). $D<0$ iff $4\ln\tfrac d{d-1}<\ln b$, i.e. iff $(d/(d-1))^4<b$.

| $d$ | 2 | 3 | 4 | 5 | 6 | 7 | 8–12 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| natural log (A / B) | holds | holds | holds | **fails** | fails | fails | fails |
| base 2 (A / B) | holds | holds | holds | holds | holds | **fails** | fails |

All d ≥ 5 (ln) and all d ≥ 7 (base 2), not only d ≤ 12: $d\mapsto d/(d-1)$ is strictly decreasing, so $(d/(d-1))^4<b$ at $d_0$ implies it for every $d\ge d_0$. The closed forms LHS $=1/d$, gain $=\tfrac1d\ln\tfrac d{d-1}$ for general $d$ are a three-line hand computation ($T(\varphi^{1/2})=\sqrt{d-1} I/d$; $H_\tau(I/d)=\tfrac1d\ln d$; $H_\tau(P_{d-1}/(d-1))=\tfrac1d\ln(d-1)$). That computation is a proof step, not a certificate; the certificates cover $d\le12$ at definition level. The thresholds are sharp: $d=4$ (ln) and $d=6$ (base 2) hold, since $(4/3)^4=256/81>e$ and $(6/5)^4=1296/625\ge2$.

## 3. Transcendental input

**Base 2: none.** Implementation B reduces every base-2 item to an exact comparison $2^{-Np}R^{4q}\gtrless1$ of rationals (A gets the same items as exact rationals whenever the gain is a multiple of $\ln2$, and from Arb balls otherwise).

**Natural log.** B reduces every item to one comparison $\ln R\gtrless t$ with $R,t$ rational, and prints that fact. For the $d=2$ table the facts are equivalent to bounds on $\ln2$:

| Item | $D$ | Fact needed |
| --- | --- | --- |
| R1-ln, R8-ln `repl`; R1-ln, R3-ln `Tr` | $1-4\ln2$ | $\ln2>1/4$ (i.e. $e<16$) |
| R2-ln `repl`/`Tr`; R4-ln `Tr` | $1-2\ln2$ | $\ln2>1/2$ (i.e. $e<4$) |
| R5–R8-ln `Tr`; R5-ln `repl` | $3-8\ln2$ | $\ln2>3/8$ |
| R7-ln `repl` | $1-8\ln2$ | $\ln2>1/8$ |
| R3-ln, R4-ln `repl` | $-4\ln2$, $-2\ln2$ | $\ln2>0$ |
| **R6-ln `repl` (holds)** | $3-4\ln2$ | $\ln2<3/4$ (i.e. $e^3>16$) |

N1/N2 (§2a) add: $\ln3>1$ (N1, R6-ln), $\ln\tfrac32>\tfrac5{16}$ (N2 (i), (τ,τ)-ln), $\ln(27/8)>\tfrac5{16}$ (N2 (i), supplementary rows), $\ln4>3/4$ (N2 (ii), already implied by $\ln2>3/8$); base 2: $3^4>2^4$ (N1 supplementary) and $3^{16}>2^{21}$ (N2 (i)), exact. Each closed with at most 2 artanh terms.

So **reading R1 (both witnesses) needs only $4\ln2>1$**, as BRIEF.md §7 says. The whole $d=2$ table needs $1/2<\ln2<3/4$. OZ2-6 needs $\ln(4/3)>1/4$ (d=4 holds) and $\ln(5/4)<1/4$ (d=5 fails), i.e. $(5/4)^4<e<(4/3)^4$; the other $d$ need the analogous facts printed in `out/oz2_p1_x.out`.

**The bound B uses, with proof.** For rational $y>1$ put $z=(y-1)/(y+1)\in(0,1)$. Then

```math
L_K=2\sum_{k=0}^{K-1}\frac{z^{2k+1}}{2k+1}\ \le\ \ln y\ \le\ L_K+\frac{2z^{2K+1}}{(2K+1)(1-z^2)} .
```

Proof: for $|u|<1$, $\tfrac{d}{du}\tfrac12\ln\tfrac{1+u}{1-u}=\tfrac1{1-u^2}=\sum_{k\ge0}u^{2k}$; integrating from 0 to $z$ termwise (uniform convergence on $[0,z]$) gives $\ln y=\ln\tfrac{1+z}{1-z}=2\sum_{k\ge0}z^{2k+1}/(2k+1)$. All terms are positive, which gives the lower bound, and the tail satisfies $\sum_{k\ge K}\tfrac{z^{2k+1}}{2k+1}\le\tfrac{z^{2K+1}}{2K+1}\sum_{j\ge0}z^{2j}=\tfrac{z^{2K+1}}{(2K+1)(1-z^2)}$. For $y<1$ B uses $\ln y=-\ln(1/y)$. Every natural-log decision in this run closed with $K=1$: e.g. $2/3\le\ln2\le25/36$, $\ln4\ge6/5$, $\ln(4/3)\ge2/7$, $\ln(5/4)\le0.22314815$.

Implementation A takes $\ln p$ from Arb (`arb.log`, 256-bit balls) and decides only when the ball for $D$ excludes 0; it never uses the facts above.

## 4. Mismatches, caveats, things not certified

1. **R6 with natural log depends on the meaning of "TP" for $n\ne m$ (convention F of PROOF.md §2.2; under the variant definition B, the pair N48 gives certified τ-preserving witnesses, item N5).** The certified negative witness there is $\mathrm{Tr}:M_2\to\mathbb C$ at $\varphi=I$ ($D=3-8\ln2<0$). That map preserves $\mathrm{Tr}$ but not $\tau$. If "trace preserving" is read as $\tau$-preserving for $n\ne m$, or if only square maps are allowed, then **no certified witness exists under R6-ln**. The replacement channel satisfies the inequality there ($D=3-4\ln2>0$, certified), `id_M2` and `tau2` satisfy it, and the positive answer rests on lead L1, which is `proposed` (P2), not certified. BRIEF.md §1.3 states this correctly. The ledger wording of OZ2-1 ("negative under 15 of 16 … under R6-ln … T = Tr fails") is consistent with it, but any summary saying "negative under every reading" must carry this qualification. Both scripts print it on the R6-ln verdict line.
2. **Only $d=2$ is certified for the reading table.** The brief's statements "for every $d\ge2$" (R1/R8 via L3; R3/R4 at $T=\mathrm{id}$, LHS $=1-1/d$) are closed forms that were not certified here beyond $d=2$. A $d=2$ witness is enough for the negative answer.
3. **Edge case $n=1$, any $m$** (BRIEF.md §1.3: under R1, $1-\mathrm{Tr} \omega^2\le4H(\omega)$ for all states $\omega$): this is a universal statement, not a finite check. It was not certified; it is a proof step ($1-p\le-\ln p$).
4. **R6-ln for square and $\tau$-preserving maps** (positive, conditional on L1): not certifiable by computation; it belongs to P2.
5. **Method scope.** A needs a flat input ($\rho^2=\lambda\rho$, checked exactly) and a rational spectrum for $T(\varphi)$ and $\varphi$ (checked by factoring the characteristic polynomial over $\mathbb Q$). B needs diagonal $\varphi$ and $T(\varphi)$ (checked exactly) and exact rational $\sqrt{\varphi_{ii}\varphi_{kk}}$ (checked by `isqrt`). Every witness here meets both. Neither script is a general-purpose evaluator.
6. **Not certified here:** the statement itself (the glyph-level reading of the OWR PDF is GATE.md row 1, not a computation), and the claim that §1.2 lists every admissible reading (an enumeration by the Strategist).
7. **Each script checks against the claimed table.** It exits 0 only if every decision equals the claim of BRIEF.md §1.3 and OZ2-6. A mutation test (scratch copies, not archived) flipped the claim for R6-ln `repl` and moved the OZ2-6 thresholds (A: ln to d ≥ 4; B: base 2 to d ≥ 6). All four mutants exited 1 with exactly one MISMATCH line each.
8. **N1/N2 scope.** N1 is certified only under R6 (ln claimed; log2 supplementary). Its role (a non-square $\mathrm{Tr}$-preserving witness with target $M_2$) inherits caveat 1: it is not $\tau$-preserving. N2 certifies the two witnesses of Proposition 7.2 under the 16 spectral-norm pairs; it does not certify that the spectral norm is the only alternative norm reading (PROOF.md §2.4 item 2 is a reading decision, not a computation). The 12 supplementary $M_3$ rows carry no claim in PROOF.md; the scripts require only that they are decided, and the runner that A and B agree on them.
9. **N1/N2 mutation test** (scratch copies, not archived): flipping the N1 R6-ln claim, changing the claimed $\lVert Y\rVert_{\mathrm{op}}^2=9/4$ to 2, changing the claimed N1 gain coefficient to $-1/3$ (A and B each), and claiming `fails` for `repl` under (τ,τ)-ln (B): all seven mutants exited 1 with the expected number of MISMATCH lines (1, 4, 2, 1, 4, 2, 2).

No disagreement between A and B was found: 102 of 102 decisions of pair P1 and 34 of 34 of pair N12 are identical (`out/compare.txt`).

## 5. Independence of the two implementations

| Layer | A (`oz2_p1.py`) | B (`oz2_p1_x.py`) |
| --- | --- | --- |
| Library | python-flint 0.7.1 (`fmpq`, `fmpq_mat`, `fmpz.factor`, `fmpq_poly.factor`, `arb`, `arb_mat`) | Python standard library only (`fractions.Fraction`, `math.isqrt`) |
| Channel | weighted Kraus form $\sum_kw_kA_kXA_k^{T}$; CP by construction | images of matrix units $T(E_{ij})$; Choi matrix; CP by exact PSD elimination |
| Spectral norm (N2) | $Y^{T}Y=T(\varphi)^{T}T(\varphi)/\mu$ (flat input); largest root of the factored characteristic polynomial over $\mathbb Q$; rank by `fmpq_mat.rank`; Arb consistency: power-trace bracket $(\mathrm{Tr}M^{64}/m)^{1/64}\le\lambda_{\max}\le(\mathrm{Tr}M^{64})^{1/64}$ and Arb charpoly containing 0, with $M$ built from Arb square roots | $M=\sum_{i,k}\sqrt{\varphi_{ii}\varphi_{kk}} T(E_{ii})^{T}T(E_{kk})$ (exact roots); rank by elimination; characteristic polynomial by Faddeev–LeVerrier; largest rational root by the rational-root test; no larger root by deflation and a Sturm count on $(\lambda^{\ast},U]$ |
| $\lVert T(\varphi^{1/2})\rVert_2^2$ | flat-input identity $\varphi^{1/2}=\varphi/\sqrt\mu$, so $\mathrm{Tr}(T\varphi)^{T}(T\varphi)/\mu$; plus an Arb definition-level enclosure that must contain it | Gram form $\sum_{i,k}\sqrt{\varphi_{ii}\varphi_{kk}}\langle T(E_{ii}),T(E_{kk})\rangle$ with exact rational roots |
| Spectrum | factorisation of the characteristic polynomial over $\mathbb Q$ | diagonal check, then diagonal entries |
| Entropy | $\mathbb Q$-linear form in $\ln p$ ($p$ prime) | $\sum c_i\ln x_i$ over rationals $x_i$, merged into one $\ln R$ |
| Sign of $D$ | exact rational if the form vanishes or is a multiple of $\ln2$ in base 2; else Arb ball (256 bits) excluding 0 | base 2: exact $2^{-Np}R^{4q}\gtrless1$; base $e$: $\ln R\gtrless t$ by the artanh bound (§3) |

The N1/N2 scripts import helpers only from their own implementation (`oz2_n12.py` from `oz2_p1.py`; `oz2_n12_x.py` from `oz2_p1_x.py`). Shared between the two: the encoding of the readings ($s,\kappa,\theta,b$ from BRIEF.md §1.2), the witness definitions, the claimed decisions, and the Python interpreter. No code is shared.

## 6. Files and how to run

| File | Contents |
| --- | --- |
| `oz2_p1.py` | Implementation A (primary), Theorem A table and OZ2-6. Exit 0 iff PASS. Unchanged since the first run. |
| `oz2_p1_x.py` | Implementation B (cross-check), same items. Exit 0 iff PASS. Unchanged since the first run. |
| `oz2_n12.py` | Implementation A for N1, N2 (imports `oz2_p1.py`). Exit 0 iff PASS. |
| `oz2_n12_x.py` | Implementation B for N1, N2 (imports `oz2_p1_x.py`). Exit 0 iff PASS. |
| `run_cert.sh` | Runs all four and writes `oz2_p1.out`, `oz2_p1_x.out`, `oz2_n12.out`, `oz2_n12_x.out`, `versions.txt`, `compare.txt` and `reproduce_prev.txt` into `<out-dir>` (default `cert/out/`; it refuses to overwrite any of these files; subfolders are allowed). Exit 0 iff all four PASS, each pair's DECISION lines are identical (102 + 34), and, when `PREV_RUN` (default `out/20261128T193353Z`) exists, the bodies of `oz2_p1.out` and `oz2_p1_x.out` (after the 7-line header) are identical to that run after removing CR (the runner compares DECISION lines and bodies with `tr -d '\r'`, `run_cert.sh` lines 63–64 and 86). On Windows `oz2_p1.py`, `oz2_p1_x.py`, `oz2_n12.py` and `oz2_n12_x.py` write CRLF line endings (they do not reconfigure stdout, unlike the N48 and N9 scripts); the archived copies in `out/` are LF as stored by git (`.gitattributes`: `eol=lf` for this folder). (Corrected after review round R3, checker item 6; this row said "byte-identical" and "LF endings" before.) |
| `out/` | **Current archived run** of 2026-11-28T20:15:09Z: `versions.txt` (commit `2ca1294`, uncommitted cert/ changes listed; platform MINGW64 / Windows 11; Python 3.12.10; python-flint 0.7.1; bash 5.3.15; sha256 of all five files), the four outputs, `compare.txt` (PASS, 136 of 136 decisions agree) and `reproduce_prev.txt` (REPRODUCED=1). |
| `out/20261128T193353Z/` | The first archived run (P1 only; commit `1a58ba1`), moved here unchanged from `out/`. |
| `rerun/fresh_clone_20261128T193606Z/` | Reproduction of the first run from a fresh local `git clone` at `1a58ba1`, with the three cert files copied in. PASS. |
| `rerun/fresh_clone_20261128T201609Z/` | Reproduction of the current run from a fresh local `git clone` at `2ca1294`, with `oz2_n12.py`, `oz2_n12_x.py`, `run_cert.sh` and `out/20261128T193353Z/` copied in (not committed at `2ca1294`). PASS; REPRODUCED=1; N12 bodies identical to `out/`. |
| `oz2_n48.py` | Implementation A for N4–N8 (python-flint / Arb; self-contained). Exit 0 iff PASS. |
| `oz2_n48_x.py` | Implementation B for N4–N8 (sympy + `fractions`, exponential-series bounds; self-contained). Exit 0 iff PASS. |
| `run_n48.sh` | Runs the pair N48 and writes `oz2_n48.out`, `oz2_n48_x.out`, `versions_n48.txt`, `compare_n48.txt` into `<out-dir>` (default `cert/out/`; refuses to overwrite). Exit 0 iff both PASS and all DECISION / VALUE / RULE / FACT lines agree. Command: `bash targets/ozawa-owr-5ii/cert/run_n48.sh <empty-out-dir>`. Runtime about 2 s (A) and 5 s (B). Needs sympy 1.14 for B. |
| `out/oz2_n48.out`, `out/oz2_n48_x.out`, `out/versions_n48.txt`, `out/compare_n48.txt` | Archived run of the pair N48, 2026-11-28T21:25Z, commit `0e477c5` (new files uncommitted, listed in `versions_n48.txt`); PASS; LF endings. |
| `rerun/fresh_clone_20261128T212544Z/` | Reproduction of the N48 run from a fresh local `git clone` at `0e477c5` with the three new files copied in. PASS; bodies identical to `out/`. |
| `oz2_n9.py` | Implementation A for item N9 (python-flint / Arb, Kraus form; self-contained). Exit 0 iff PASS. |
| `oz2_n9_x.py` | Implementation B for item N9 (`fractions` + sympy, Choi $LDL^{T}$, artanh bounds, exact power comparisons; self-contained). Exit 0 iff PASS. |
| `run_n9.sh` | Runs the pair N9 and writes `oz2_n9.out`, `oz2_n9_x.out`, `versions_n9.txt`, `compare_n9.txt` into `<out-dir>` (refuses to overwrite). Exit 0 iff both PASS and all DECISION / VALUE / RULE / FACT lines agree. Command: `bash targets/ozawa-owr-5ii/cert/run_n9.sh <empty-out-dir>`. Runtime about 31 s (A) and 11 s (B). Needs python-flint 0.7.x (A) and sympy 1.14 (B). |
| `out/oz2_n9.out`, `out/oz2_n9_x.out`, `out/versions_n9.txt`, `out/compare_n9.txt` | Archived run of the pair N9, 2026-11-28T22:52Z, at `8a4ded8` (new files uncommitted, listed in `versions_n9.txt`); PASS; 164 DECISION and 383 compared lines identical; LF endings (the N9 scripts set LF output). |
| `rerun/fresh_clone_20261128T225349Z/` | Reproduction of the N9 run from a fresh local `git clone` at `8a4ded8` with the three new files copied in. PASS; bodies after the 8-line header and `compare_n9.txt` byte-identical to `out/` (`reproduce_n9.txt`). |
| `r3/r3_exact_check.py`, `r3/run_r3.sh`, `r3/20261129T005235Z/r3_exact_check.out` | Not a certificate: one implementation (Python fractions and integers) checking the integer and rational comparisons of the B″ fixed-dimension cells (PROOF.md §3.6) and of Proposition 7.2′ (PROOF.md §7.2), added after review round R3, with section D (one fact) added after review round R4. **Current run:** 2026-11-29T00:52:36Z in `r3/20261129T005235Z/`, Python 3.12.10, RESULT PASS, 44 CHECK lines, exit 0. Command (from the repository root): `bash targets/ozawa-owr-5ii/cert/r3/run_r3.sh <empty-out-dir>`; it refuses to overwrite an existing `r3_exact_check.out` and writes six `#` header lines, the stdout of `python -I targets/ozawa-owr-5ii/cert/r3/r3_exact_check.py` with CR removed, and the trailer `# exit code 0`. Reviewers: pass a folder in your own work directory. |
| `r3/r3_exact_check.out` | **Superseded** run of 2026-11-28T23:55:55Z, Python 3.12.10; RESULT PASS, exit 0; kept unchanged. Command (from the repository root): `bash targets/ozawa-owr-5ii/cert/r3/run_r3.sh`, which writes the five `#` header lines, the stdout of `python -I targets/ozawa-owr-5ii/cert/r3/r3_exact_check.py` and the trailer `# exit code 0`. (Rerun by the orchestrator through this wrapper at the time above; the body equals that of the first run of 2026-11-28T23:40:27Z, whose header and trailer were not produced by a documented command.) |

Commands, from the repo root (each into its own empty folder):

```bash
bash targets/ozawa-owr-5ii/cert/run_cert.sh <empty-out-dir>   # pairs P1 and N12
bash targets/ozawa-owr-5ii/cert/run_n48.sh  <empty-out-dir>   # pair N48
bash targets/ozawa-owr-5ii/cert/run_n9.sh   <empty-out-dir>   # pair N9
bash targets/ozawa-owr-5ii/cert/r3/run_r3.sh <empty-out-dir>  # r3 exact check (one implementation, not a certificate)
```

*Old source name in two hashed files (note added 2026-11-29, after review round R4).* The comment headers of `run_cert.sh` (line 2, "OWR 22/2018, Problem (5)") and `oz2_p1.py` (line 4, "Oberwolfach Report 22/2018, Problem (5)") still use the old name of the source. The source prints the question as "Open Problems", item (5), part (ii). The two files are left unchanged so that the sha256 values recorded in `out/versions.txt` (and in the earlier archives that use these scripts) stay valid; changing the comments would require a new run and archive of the pairs P1 and N12. The archived outputs do not contain the old name.

Requirements: Python ≥ 3.8 and python-flint 0.7.x (A only); B needs nothing beyond the standard library. Runtime (current run): `oz2_p1` 6 s, `oz2_p1_x` 10 s, `oz2_n12` 7 s, `oz2_n12_x` 6 s; about 40 s in all. Nothing was installed in this run.

## 7. Notes for the Formaliser (Lean 4 / Mathlib)

- Every decision reduces to rational arithmetic plus at most one bound on $\ln2$ or $e$. All base-2 items are closed by `norm_num` alone, e.g. $2\cdot(1/2)^4<1$, $(7/6)^4<2\le(6/5)^4$.
- Natural-log items (lemma names from memory; the Formaliser must check them against the pinned Mathlib): `Real.log_two_gt_d9` and `Real.log_two_lt_d9` give $1/2<\ln2<3/4$, which covers the whole $d=2$ table. For OZ2-6, `Real.exp_one_gt_d9` and `Real.exp_one_lt_d9` give $(5/4)^4<e<(4/3)^4$; combine them with `Real.add_one_le_exp` / `Real.log_le_sub_one_of_pos`-type monotonicity, or compare $(d/(d-1))^4$ with $e$ through `Real.exp_log`.
- The matrix layer is $2\times2$ diagonal (or scalar $d\times d$ for OZ2-6). The entropies are $-\theta\sum\lambda\ln\lambda$ over the eigenvalues $\{1/2,1/2\}$, $\{1,0\}$, $\{s\}$, $\{1/d\}^{d}$ and $\{1/(d-1)\}^{d-1}\cup\{0\}$. `Matrix (Fin 2) (Fin 2) ℝ` with `decide`/`norm_num` handles the trace-preservation and Choi checks.
- **N1, N2** reduce to rational arithmetic plus: $\ln3>1$ (from $e<3$, e.g. `Real.exp_one_lt_d9`, then an `exp`/`log` monotonicity lemma); $\ln\tfrac32>\tfrac5{16}$ (PROOF.md F6: $(3/2)^{16}>3^5>e^5$); base 2 by `norm_num`: $3^{16}>2^{21}$, $3^4>2^4$. The matrices are $3\times3$ diagonal ($\tfrac{3s}4P_2$, $sI_3/3$) or $2\times2$ rank one; the spectral norm of a diagonal PSD matrix is its largest diagonal entry, and for rank one it is the trace. `decide`/`norm_num` on `Matrix (Fin 3) (Fin 3) ℚ` covers the Choi and trace checks.

## 8. Item N9 (PROOF.md §9 item N9 after review round R2; both implementations; 383 compared lines, all identical)

*Fourth Certifier run, 2026-11-28, against PROOF.md at `21c8e3c` (requested base). The run itself is at HEAD `8a4ded8`, whose only change to the target's `PROOF.md` is four added lines in §10.1 (Lean rebuild note); §§2.2, 3.6, 7 and 9 are identical at the two commits. New pair `oz2_n9.py` (A) / `oz2_n9_x.py` (B), run by the new runner `run_n9.sh`. No earlier script or output was touched.*

Definitions exactly as in PROOF.md §2.2 and §9 item N9: LHS $=1-\kappa_m\mathrm{Tr}[T(\varphi^{1/2})^2]$ (spectral-norm readings S(density, entropy): $1-\lVert T(\varphi^{1/2})\rVert_{\mathrm{op}}^2$); on $M_k$, with $\omega_X=X/\mathrm{Tr}X$: F $\theta_k\mathrm{Tr} \eta(X)$; N $\theta_k\mathrm{Tr} \eta(s_k\omega_X)$; B $\mathrm{Tr} \eta(\omega_X)$; B′ $\mathrm{Tr} \eta(\omega_X)-\ln k$; B″ $\tfrac1k\mathrm{Tr} \eta(\omega_X)$; B‴ $\mathrm{Tr} \eta(k\omega_X)$ (natural-log units); $G=H(T\varphi)-H(\varphi)$, $D=4G/\ln b-\mathrm{LHS}$. In the output, `Bp`, `Bpp`, `Bppp` stand for B′, B″, B‴.

**Run.** `out/oz2_n9.out` (A), `out/oz2_n9_x.out` (B), `out/versions_n9.txt`, `out/compare_n9.txt`: PASS; 164 DECISION, 182 VALUE (18 of them channel checks), 25 RULE and 12 FACT lines, identical in A and B. Wall time 31 s (A), 11 s (B). Fresh-clone reproduction: `rerun/fresh_clone_20261128T225349Z/` (local `git clone` at `8a4ded8` with the three new files copied in; PASS; bodies after the 8-line header and `compare_n9.txt` byte-identical to `out/`; `reproduce_n9.txt`). LF line endings. Python 3.12.10, python-flint 0.7.1, sympy 1.14.0, bash 5.3.15.

### Method of the two implementations

| Layer | A (`oz2_n9.py`) | B (`oz2_n9_x.py`) |
| --- | --- | --- |
| Library | python-flint 0.7.1 (`fmpq`, `fmpq_mat`, `charpoly().factor()`, `fmpz.factor`, `arb` at 256 bits) | `fractions.Fraction` and sympy 1.14.0 (`sqrt`, `expand`, `nsimplify`, `eigenvals` for non-diagonal matrices, `factorint` for printing); no flint, no Arb, no mpmath, no floats |
| Map | weighted real Kraus operators, checked equal to an independent formula on every matrix unit; CP by construction | images $T(E_{ij})$ from the defining formula (no Kraus operators); CP: Choi matrix PSD by exact sparse $LDL^{T}$ over $\mathbb Q$ (a zero pivot forces a zero row) |
| Tr- / τ-preservation, unitality | $\sum wA^{T}A=I_n$ / $=(m/n)I_n$; $\sum wAA^{T}=I_m$ | $\mathrm{Tr} T(E_{ij})=\delta_{ij}$ / $\mathrm{Tr} T(E_{ij})/m=\delta_{ij}/n$; $\sum_iT(E_{ii})=I_m$ |
| $T(\varphi^{1/2})$ | flat input ($\varphi^2=\mu\varphi$ checked): $T(\varphi^{1/2})^2=T(\varphi)^2/\mu$; HS norm from the trace, op norm from the largest root of the factored characteristic polynomial of $T(\varphi)^2$; an Arb enclosure from $\sqrt{\varphi_{ii}}$ must contain the HS value | $\varphi^{1/2}=\mathrm{diag}$(sympy `sqrt`), checked to square to $\varphi$; $Y=T(\varphi^{1/2})$ with algebraic entries; HS $=\sum Y_{ac}Y_{ca}$ and op $=\lambda_{\max}(Y^2)$, each simplified and required rational; no flatness assumption |
| Gain | $\mathbb Q$-linear form in $\lbrace1,\ln p\rbrace$ | pair $(N,R)$ meaning $\tfrac1N\ln R$ with $R$ rational; $-\lambda\ln\lambda=\tfrac1q\ln((q/p)^p)$ for $\lambda=p/q$; converted to the prime form only for printing |
| Sign of $D$ | $\ln b>0$; sign of $F=4G-\mathrm{LHS}\ln b$; the zero form gives `holds-equal`; otherwise an Arb ball for $F$ must exclude 0 | $b=e^c$: rational enclosure of $\ln R$ from the artanh series ($z\le1/3$, remainder $\le2z^{2K+1}/((2K+1)(1-z^2))$), refined until decided; $b=q^r$: exact comparison of the rationals $R^a$ and $q^e$ |
| FACT lines | Arb, 256 bits | exact integers / rationals; $e$ enclosed by $\sum_{j\le12}1/j!<e<\sum_{j\le12}1/j!+1/(12!\cdot12)$ |

Neither script imports any other OZ2 script; no code is shared. A scratch test (not archived) confirmed that the $LDL^{T}$ test of B rejects the Choi matrix of the transpose map on $M_2$ and the matrices with rows $(1,2),(2,1)$ and $(0,1),(1,0)$. A mutation test in a scratch folder (not archived) rejected 10 of 10 mutants, each with exit code 1: in A, a flipped claim ($T_3$ at $b=2^7$), a wrong Kraus weight for `tau3`, $s_k=1$ in N, B″ without $1/k$; in B, images of $X\mapsto X\otimes I_2$ with one Kraus block dropped, a flipped artanh decision, B‴ without the factor $k$, the minimum instead of the maximum eigenvalue for the spectral norm, a reversed exact power comparison, and `dep11`/`dep18` replaced by the transpose map (CP=false detected).

### Maps (channel checks, both implementations)

CP true for all 18. `repl`, `replP2` ($\mathrm{Tr}(X)P_2/2$ on $M_3$): TP, τP, not unital. `dep11`, `dep18` ($\mathrm{Tr}(X)I_d/d$): TP, τP, unital. `Tr`, `e0` ($T(1)=E_{00}$), `unif2`, `unif10`, `unif11`, `unif17`, `unif18` ($T(1)=I_m/m$), `repl32`: TP, not τP. `tau2`, `tau3`, `tau4` ($\mathrm{Tr}(X)/n$), `xI2_2`, `xI2_4`, `xI2_16` ($X\mapsto X\otimes I_2$, $M_n\to M_{2n}$): τP, not TP.

### Certified values (every claim of PROOF.md §9 item N9 reproduced; no MISMATCH)

- **(a) N.** `repl` at $s_2I_2/2$, 16 labels: LHS $-1,-1,0,0,-3,-3,-1,-1$; $G=-\ln2,-\tfrac12\ln2,-\ln2,-\tfrac12\ln2,-2\ln2,-\ln2,-2\ln2,-\ln2$; $D$ and decisions equal to Table A (R6-ln `holds-strict` with $3-4\ln2$, all others `fails`). $T(1)=E_{00}$ at 1: R6-ln LHS 0, $G=-\ln2$, $D=-4\ln2$ `fails`; R5 LHS 0, $G=-2\ln2$, $D=-8\ln2$ (ln), $-8$ (log2) `fails`, RULE: $D_b<0$ for every $b>1$ (also for R6); R8 at $b=e^4$: LHS $\tfrac12$, $G=-\ln2$, $D=-\tfrac12-\ln2$ `fails`. `tau2` at $I_2/2$, R1, $b=e^4$: LHS $\tfrac12$, $G=-\ln2$, $D=-\tfrac12-\ln2$ `fails`. `Tr` at $I_2$, R5–R8, both bases: LHS $-3$, $G=0$, $D=3$ `holds-strict`.
- **(b) B″.** `repl`: $G=-\tfrac12\ln2$; ln: $1-2\ln2$ (R1, R2, R7, R8), $-2\ln2$ (R3, R4) `fails`, $3-2\ln2$ (R5, R6) `holds-strict`; log2: $-1,-1,-2,-2,1,1,-1,-1$ (R5, R6 `holds-strict`). `tau2` at $I_2$, labels R5 and R6: LHS 0, $G=-\tfrac12\ln2$, $D=-2\ln2$, $-2$ `fails`; RULE every $b>1$. $T(1)=I_m/m$ at 1, labels R5 and R6: $m=11$ ln: LHS $\tfrac{10}{11}$, $G=\tfrac1{11}\ln11$, $D=-\tfrac{10}{11}+\tfrac4{11}\ln11$ `fails`; $m=18$ log2: LHS $\tfrac{17}{18}$, $G=\tfrac1{18}\ln18$, $D=(4\log_218-17)/18$ `fails`; $m=10$ ln: $D=-\tfrac9{10}+\tfrac25\ln10$ `holds-strict`; $m=17$ log2: $D=(4\log_217-16)/17$ `holds-strict`. RULE: $m=11$: $D_b<0$ iff $\ln b>\tfrac25\ln11$; $m=18$: iff $\ln b>\tfrac4{17}\ln18$.
- **(c) B‴.** `repl`: $G=-2\ln2$; ln: $1-8\ln2$ (R1, R2, R7, R8), $-8\ln2$ (R3, R4), $3-8\ln2$ (R5, R6); log2: $-7,-7,-8,-8,-5,-5,-7,-7$; all 32 `fails`.
- **(d) R6, (S-τ), F.** $T_3$ at $\tfrac32P_2$: LHS $\tfrac13$, $G=\ln\tfrac32$; $b=2^8$ `fails`, $b=2^7$ `holds-strict`, $b=e^4$ `holds-strict` (supplementary); RULE: $D_b<0$ iff $\ln b>12\ln\tfrac32$, $b^{\ast}=531441/4096$. $T_4$ at $\tfrac43P_3$: LHS $\tfrac14$, $G=\ln\tfrac43$; $b=100$ `fails`, $b=e^4$ `holds-strict` (supplementary); RULE: $b^{\ast}=(4/3)^{16}=4294967296/43046721$.
- **(e) R5, (S-τ), F.** $X\mapsto X\otimes I_2$ at $nE_{00}$: $n=2$: LHS $-3$, $G=-2\ln2$, $D=3-8\ln2$ ($b=e$), $-5$ ($b=2$) `fails`; $n=4$, $b=16$: LHS $-7$, $G=-8\ln2$, $D=-1$ `fails`; $n=16$, $b=2^8$: LHS $-31$, $G=-64\ln2$, $D=-1$ `fails`. RULE: $D_b<0$ iff $\ln b<4n\ln n/(2n-1)$, that is $\tfrac83\ln2$, $\tfrac{32}7\ln2$, $\tfrac{256}{31}\ln2$. R6, $n=2$: $G=0$, $D=3$ `holds-strict` (both bases).
- **(f) Spectral norm.** B and B′ (both entropy labels): `repl` at $I_2/2$: LHS $-1$, $G=-\ln2$, $D=1-4\ln2$, $-3$ `fails`; `repl` at $I_2$: LHS $-3$, $G=-\ln2$, log2 $D=-1$ `fails` (ln $3-4\ln2$ `holds-strict`); `replP2` at $I_3$: LHS $-\tfrac54$, $G=-\ln\tfrac32$, $D=\tfrac54-4\ln\tfrac32$ `fails` (log2 also `fails`, supplementary). B‴: `repl`, $G=-2\ln2$: $1-8\ln2$, $-7$ at $I_2/2$; $3-8\ln2$, $-5$ at $I_2$; `fails`. B″: `repl` at $I_2/2$: $G=-\tfrac12\ln2$, $D=1-2\ln2$, $-1$ `fails`; `dep_d` at $dE_{00}$: op-norm squared $\tfrac1d$, LHS $1-\tfrac1d$, $G=\tfrac1d\ln d$; $d=11$ ln and $d=18$ log2 `fails`; supplementary `holds-strict`: `replP2` ($G=-\tfrac13\ln\tfrac32$, $D=\tfrac54-\tfrac43\ln\tfrac32$) and `repl` at $I_2$ ($3-2\ln2$, $1$). N (supplementary): equal to the F values of N2.
- **(g) Proposition 7.3.** B, (τ, Tr), labels R5 and R6: `tau2` at $I_2$: LHS 0, $G=-\ln2$, $D=-4\ln2$, $-4$ `fails`, RULE every $b$; $T(1)=I_2/2$: LHS $\tfrac12$, $G=\ln2$, $b=2^8$: $D=0$ `holds-equal`, $b=2^9$: $D=-\tfrac1{18}$ `fails`, RULE $b^{\ast}=256$. B, (τ, τ), R7 and R8: $T(1)=E_{00}$: LHS $\tfrac12$, $G=0$, $D=-\tfrac12$ `fails`, RULE every $b$. B′, (Tr, Tr), R1 and R2: $T(1)=E_{00}$: LHS 0, $G=-\ln2$ (at $e^4$: $D=-\ln2$ `fails`), RULE every $b$; `tau2` at $I_2/2$: LHS $\tfrac12$, $G=0$, $D=-\tfrac12$ `fails`, RULE every $b$. B‴, (τ, Tr), R5 and R6: $T(1)=E_{00}$: LHS 0, $G=-2\ln2$, $D=-8\ln2$, $-8$ `fails`, RULE every $b$. Supplementary (used in the proof of Prop. 7.3, not listed in item N9 (g)): B (Tr, Tr) `tau2` at $I_2/2$, $b=e^4$: LHS $\tfrac12$, $G=-\ln2$, `fails`; B (τ, τ) `tau2` at $I_2$: LHS 0, $G=-\ln2$, `fails`; B′ (τ, τ) $T(1)=E_{00}$: LHS $\tfrac12$, $G=-\ln2$, `fails`; B′ (τ, Tr) $T(1)=E_{00}$: RULE every $b$.
- **Optional (R2-response item 9).** Remark 3.2 pair, R6-ln: B″ $G=0$, $D=2$; B‴ $G=3\ln3-2\ln2$, $D=2-8\ln2+12\ln3$; both `holds-strict`.
- **FACT lines (both).** $\ln11<\tfrac52$; $\ln10>\tfrac94$; $18^4<2^{17}$; $17^4>2^{16}$; $(3/2)^3<2^2$; $(3/2)^{12}>2^7$; $4^{16}<100\cdot3^{16}$; $\ln\tfrac32>\tfrac5{16}$; $\ln\tfrac32>\tfrac13$; $\ln\tfrac43>\tfrac14$; $\ln2>\tfrac38$; $\ln2<\tfrac32$.

### Caveats

1. Every RULE line is the exact sign of $D_b$ for all $b>1$ for that one finite pair. Universal statements (Props. 3.5, 3.6, the positive parts of 7.1, the positive cells of 7.3, Lemma 7.4) are not certified. Prop. 7.1 item 6 (S-τ) is certified for $n=2,4,16$ only; the family statement "$D_b\le-1$ whenever $n^2\ge b$" for general $n$ is the hand computation. Prop. 7.1 item 5 (S-τ) is certified for $T_3$, $T_4$ only; the limit $(n/(n-1))^{4n}\downarrow e^4$ is the hand computation.
2. Item N9 (g) as printed lists a subset of the finite witnesses used in the proof of Prop. 7.3; the others were certified as supplementary (above). The B″ (τ, Tr) witnesses of Prop. 7.3 are those of N9 (b).
3. The decision table in `compare_n9.txt` prints keys in a 44-character column, so long keys push the A/B columns out of alignment; the full line-by-line comparison below it is the authority.

### Notes for the Formaliser

All base-2 and $b=q^r$ decisions reduce to `norm_num` on integers ($18^4<2^{17}$, $(3/2)^{12}$ against $2^7$ and $2^8$, $4^{16}<100\cdot3^{16}$; $\log_bn$ rational in (e)). Natural-log and $b=e^4$ items need only $\tfrac38<\ln2<\tfrac34$, $\ln11<\tfrac52$ (from $e>8/3$), $\ln\tfrac32>\tfrac5{16}$ (F6), and for supplementary rows $\ln10>\tfrac94$ ($e<11/4$, F7), $\ln\tfrac32>\tfrac13$ ($e<27/8$), $\ln\tfrac43>\tfrac14$ ($e<256/81$). All matrices are diagonal (largest $32\times32$, for $X\mapsto X\otimes I_2$ at $n=16$); in Lean the families are better proved symbolically in $n$, $m$, $d$ than by `decide` on large matrices.
