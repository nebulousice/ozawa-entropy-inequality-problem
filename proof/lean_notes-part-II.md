# Lean notes: OZ2-1 and OZ2-6 (Ozawa's question (ii), OWR 22/2018, Open Problems, item (5)(ii))

*Doc-comment change after review round R3, 2026-11-28 (rebuild of 2026-11-28T23:38:15Z; `reviews/R3-response.md`). `Main.lean:9` now names the source "Open Problems, item (5)(ii)" (it said "Problem (5)"); this file's title is changed the same way. The module doc of `Readings.lean` (lines 23–24) and the docstring of `table_trace` (lines 204–205) now say that the statement is under convention F: for R5–R8 the value `T φ = 2` is not a τ-density of `M₁`, and `entropyWith` evaluates H there by its formula (R3 third referee item 4). No statement, definition or proof changed, and no line was added or removed, so every line number below is unchanged. `lake build Pipeline.Ozawa2.Main` passes (5746 jobs); the 20 `#print axioms` lines are unchanged (`[propext, Classical.choice, Quot.sound]`); the new sha256 and git hashes of `Main.lean` and `Readings.lean` are in `lean_logs/versions.txt` and `PROOF.md` §10.1.*

*Formalization run, 2026-11-28 (early, on certified items). Files: `lean/Pipeline/Ozawa2/*.lean`. Build logs, the axioms output and tool versions: `lean_logs/` (`build.log`, `axioms.log`, `versions.txt`). Nothing committed in that run.* *(2026-11-28: `lean/Pipeline.lean` line 15 has `import Pipeline.Ozawa2.Main`; the earlier note that this import was still needed is withdrawn.)*

*Title change, 2026-11-28. Line 9 of `Main.lean` (the module-doc title) used to end "— negative answer". It now ends "— negative verdicts under the formula convention F for H: at d = 2, 15 of 16 readings for M₂ → M₂ and all 16 for M₂ → M₁; under R2 for unital maps on M_d, every d ≥ 5 (natural log) and every d ≥ 7 (base 2) (OZ2-6)". The new title matches the statements of `table_repl` (`Readings.lean:171`), `table_trace` (`Readings.lean:206`), `oz2_6_ln` (`Depolarizing.lean:263`, `5 ≤ d`) and `oz2_6_bits` (`Depolarizing.lean:279`, `7 ≤ d`). An earlier draft put "at d = 2" in front of the OZ2-6 clause as well. It was not applied, because the R2 pair holds at d = 2 (`depol_R2_ln_iff`, `depol_R2_bits_iff`). Only the doc comment changed: no Lean statement or proof changed. The rebuild (2026-11-28T21:18:36Z, same toolchain and Mathlib revision) passes with 5746 jobs. The 20 axiom lines are unchanged, and the warning set is the same as in the previous build. The logs in `lean_logs/` (`build.log`, `axioms.log`, `versions.txt`) were regenerated. `versions.txt` now records, for every file, the sha256 of its LF content and its `git hash-object`. All seven files are LF. `lean_logs/orchestrator_rebuild.log` is the older second run, made before the title change.* *Wording change, 2026-11-28 (R2 line-by-line referee item 5). Reading R1 is not privileged, so the word "standard" was removed from it in three Lean doc comments and one heading here: `Standard.lean:5` (module-doc title, now "OZ2-1, reading R1 (convention F): negative verdicts for CPTP maps M₂ → M₂ (natural log and base 2) and M₂ → M₁ (natural log)", which matches `ozawa_question_ii_false`, `ozawa_question_ii_false_bits` and `ozawa_question_ii_false_trace`), `Readings.lean:54` ("R1 (standard)" now "R1"), `Main.lean:20` ("under the standard reading R1" now "under reading R1") and the heading of §1.1 below. The file name `Standard.lean` and every Lean identifier are unchanged, and no Lean statement or proof changed; no line numbers moved. The rebuild (2026-11-28T22:43:16Z, same toolchain and Mathlib revision) passes with 5746 jobs. `axioms.log` is byte-identical to the previous one (20 lines, each `[propext, Classical.choice, Quot.sound]`), and the set of warning lines is unchanged. `lean_logs/build.log`, `axioms.log` and `versions.txt` were regenerated.*

Toolchain: Lean 4.37.0-rc1, Lake 5.0.0, Mathlib `8ec7bd8e5f837ab7e335374928e18341c4e9f385`. `lake build Pipeline.Ozawa2.Main` passes (5746 jobs). There is no `sorry`, `admit` or `axiom` in the folder. Every `#print axioms` line in `Main.lean` (20 theorems) reports exactly `[propext, Classical.choice, Quot.sound]`.

## 1. What is machine-checked

The printed question (GATE.md row 1):

> (ii) Let $T$ be a CPTP map. Is it true that $1-\lVert T(\varphi^{1/2})\rVert_2^2\le 4\bigl(H(T(\varphi))-H(\varphi)\bigr)$ for every density matrix $\varphi$?

### 1.1 OZ2-1, reading R1 (`Standard.lean`)

`ozawa_question_ii_false` (line 76), natural log:

```lean
¬ ∀ T : Matrix (Fin 2) (Fin 2) ℂ →ₗ[ℂ] Matrix (Fin 2) (Fin 2) ℂ, IsCPTP T →
    ∀ φ : Matrix (Fin 2) (Fin 2) ℂ, φ.PosSemidef → φ.trace = 1 →
      1 - hsNorm (T (CFC.sqrt φ)) ^ 2 ≤ 4 * (vnEntropy (T φ) - vnEntropy φ)
```

`ozawa_question_ii_false_bits` (line 85) is the same with `vnEntropy₂` (log base 2). `ozawa_question_ii_false_trace` (line 96) is the same for maps `M₂ → M₁` (witness `Tr`).

`replacement_witness` (line 36) records the witness and its values, all computed from the definitions:
- `IsCPTP replChannel`, and `replChannel X = Tr(X) • |0⟩⟨0|` for every `X`;
- `φ = I/2` is positive semidefinite with trace 1;
- `1 - ‖T(φ^{1/2})‖₂² = -1`, `H(Tφ) = 0`, `H(φ) = log 2`;
- `4 (H(Tφ) - H(φ)) < 1 - ‖T(φ^{1/2})‖₂²`.

`replacement_witness_bits` (line 57) gives `H₂(Tφ) = 0`, `H₂(φ) = 1` and `-4 < -1`.

### 1.2 The reading table, d = 2 (`Readings.lean`)

`Reading` (line 36) fixes the three normalizations of BRIEF.md §1.2. The log base is a separate argument `lg` (`Real.log` or `Real.logb 2`). For `T : M_n → M_m`:
- the density condition is `φ ≥ 0` with `Tr φ = 1`, or `Tr φ = n`;
- the norm is `‖X‖₂² = Tr(X Xᴴ)`, or `(1/m) Tr(X Xᴴ)`;
- the entropy is `-Tr(X lg X)`, or `-(1/k) Tr(X lg X)` on `M_k`.

`OzawaQuestion n m r lg` (line 84) is the universal statement under that reading, over all CPTP maps `M_n → M_m`. `ozawaQuestion_R1_iff` (line 93) checks that R1 with natural log is literally the statement negated in §1.1.

| Theorem | Line | Statement |
| --- | --- | --- |
| `table_repl` | 171 | `¬ OzawaQuestion (Fin 2) (Fin 2) r lg` for the 15 pairs (R1–R8) × (ln, log₂) other than (R6, ln). Witness: replacement channel at `φ = (s/2) I`, `s = Tr φ ∈ {1, 2}`. |
| `repl_R6_ln_holds` | 188 | Under R6 with ln, the replacement channel at `φ = I` satisfies the inequality, strictly (`-3 < -4 log 2`). |
| `table_trace` | 206 | `¬ OzawaQuestion (Fin 2) (Fin 1) r lg` for all 16 pairs. Witness: `Tr : M₂ → M₁`, at `φ = (s/2) I`. Convention F: for R5–R8, `T φ = 2` is not a τ-density of `M₁`, and `entropyWith` evaluates H there by its formula. Under the other conventions and the variant definitions of `PROOF.md` §2.2 this map is, for R5–R8, not admitted (A), a counterexample through an undefined term (A⁺; called A′ before review round R4), or not a witness (N, B′, B″, B‴; under B with natural log) (`PROOF.md` Theorem A (d)). |
| `table_id` | 222 | Under R3 and R4, for any `lg`, the question fails already for `T = id` on `M₂` (`1/2 > 0`). |

These match every verdict of CERT.md §2 for the witnesses `repl`, `Tr` and `id_M2`.

### 1.3 OZ2-6, reading R2, depolarizing channel (`Depolarizing.lean`)

The witness is `depolChannel d`, i.e. $T(X)=\mathrm{Tr}(X) I/d$, defined by its Kraus operators $d^{-1/2}\lvert l\rangle\langle i\rvert$. It is proved CPTP (line 79) and unital (line 82). The input is `phiP e`, i.e. $\varphi=P/(d-1)$ with $d=e+1$, where $P$ is the projection onto the first $d-1$ basis vectors (line 110).

The closed forms are proved for every $d\ge2$: $1-\lVert T(\varphi^{1/2})\rVert_2^2=1/d$ and $H(T\varphi)=-\mathrm{lg}(1/d)$, $H(\varphi)=-\mathrm{lg}(1/(d-1))$ (unnormalized trace).

| Theorem | Line | Statement |
| --- | --- | --- |
| `depol_R2_ln_iff` | 250 | For `e ≥ 1`: `OzawaIneq R2 Real.log (depolChannel (e+1)) (phiP e) ↔ e + 1 ≤ 4`. |
| `depol_R2_bits_iff` | 256 | For `e ≥ 1`: the same with `Real.logb 2`, `↔ e + 1 ≤ 6`. |
| `oz2_6_ln` | 263 | For every `d ≥ 5`: `¬ ∀ T` (CPTP, unital, `M_d → M_d`) `∀ φ` (PSD, `Tr φ = 1`), `1 - hsNorm (T (CFC.sqrt φ))^2 ≤ 4 * ((1/d) * vnEntropy (T φ) - (1/d) * vnEntropy φ)`. |
| `oz2_6_bits` | 279 | The same with `vnEntropy₂`, for every `d ≥ 7`. |
| `oz2_6_thresholds` | 296 | The instance fails at `d = 5` and holds at `d = 4` (ln); it fails at `d = 7` and holds at `d = 6` (base 2). |

This covers **every** `d`. The certificate covers `d ≤ 12`, with a hand argument (proposed) for `d > 12`, so the Lean proof also checks that hand argument. No bound on `e` is used. The proofs use `log x < x - 1` for `x ≠ 1` (Mathlib `Real.log_lt_sub_one_of_pos`, which also gives `log x > 1 - 1/x`) and the exact comparisons `(7/6)^4 < 2 ≤ (6/5)^4`.

### 1.4 Supporting results (`Channels.lean`)

| Theorem | Line | Statement |
| --- | --- | --- |
| `krausMap_isCompletelyPositive` | 92 | Every Kraus map is completely positive. |
| `krausMap_isTracePreserving` | 100 | A Kraus map with `∑ Kᴴ K = 1` is trace preserving. |

## 2. Definitions, and how they relate to the printed symbols (deviations stated)

1. **CPTP.** Mathlib has no completely positive maps between matrix algebras; it has `CompletelyPositiveMap` only for abstract C⋆-algebras, which we did not use. We use the textbook definition (`Channels.lean`, lines 45–59):
   - `T` is a ℂ-linear map `Matrix n n ℂ →ₗ[ℂ] Matrix m m ℂ`;
   - complete positivity: for every `k : ℕ`, `id_{M_k} ⊗ T` maps positive semidefinite matrices to positive semidefinite matrices. Here `id_{M_k} ⊗ T` acts blockwise on `Matrix (Fin k × n) (Fin k × n) ℂ`: block `(a, b)` of the output is `T` of block `(a, b)` of the input;
   - trace preservation: `Tr (T X) = Tr X` for all `X`, with the unnormalized trace.

   The witnesses are defined **by their Kraus operators**, and complete positivity is **proved** (`krausMap_isCompletelyPositive`), not assumed. Positive semidefinite is Mathlib's `Matrix.PosSemidef` (Hermitian with a nonnegative quadratic form). The replacement channel's Kraus operators are $\lvert0\rangle\langle0\rvert$ and $\lvert0\rangle\langle1\rvert$ (`replKraus`, line 127). `replChannel_apply` (line 140) proves $T(X)=\mathrm{Tr}(X)\lvert0\rangle\langle0\rvert$.
2. **Matrix sizes.** The universal statements quantify over maps $M_2(\mathbb C)\to M_2(\mathbb C)$ only, and over $M_d\to M_d$ in OZ2-6. Restricting the universal quantifier makes its negation stronger, not weaker: if every CPTP map between matrix algebras of any sizes satisfied the inequality, then so would every CPTP map $M_2\to M_2$. So the formal negation implies the negation of any version that quantifies over more sizes.
3. **Density matrix.** A density matrix is `φ.PosSemidef ∧ φ.trace = 1` (R1). The τ-readings use `φ.trace = n` instead.
4. **The square root φ^{1/2}.** We use Mathlib's `CFC.sqrt φ` (`cfcₙ NNReal.sqrt`), with the `MatrixOrder` instances, where `0 ≤ φ ↔ φ.PosSemidef`. This is the unique positive semidefinite square root. It is defined for every matrix, not only diagonal ones; the witness values come from `CFC.sqrt_unique`.
5. **The norm ‖·‖₂.** `hsNorm X` is Mathlib's Frobenius norm ($(\sum_{ij}\lvert X_{ij}\rvert^2)^{1/2}$, scope `Matrix.Norms.Frobenius`), i.e. the unnormalized Hilbert–Schmidt norm. `hsNorm_sq` proves $\lVert X\rVert_2^2=\mathrm{Re} \mathrm{Tr}(XX^{\ast})$. The printed $\lVert\cdot\rVert_2^2$ is written `hsNorm (·) ^ 2`.
6. **Entropy.** $H(X)=-\mathrm{Tr}(X\log X)$ is defined as `(-(X * cfc Real.log X).trace).re`: Mathlib's real functional calculus for Hermitian matrices, for an arbitrary (not only diagonal) matrix, exactly as in the part (i) formalization `Pipeline.Ozawa`. The base-2 version uses `Real.logb 2`. Two conventions matter:
   - Mathlib has `Real.log 0 = 0`, which gives the usual convention $0\log0=0$;
   - we take the real part of the trace; the trace is real for Hermitian $X$, and $T(\varphi)$ and $\varphi$ are Hermitian here.

   For the τ-entropy the value is multiplied by `1/k` on `M_k` (`Reading.entScale`).
7. **Logarithm.** Natural log is `Real.log`; base 2 is `Real.logb 2` ($= \log x/\log 2$). The only transcendental facts used are Mathlib's `Real.log_two_gt_d9` and `Real.log_two_lt_d9` ($0.6931471803<\log2<0.6931471808$). R1 needs only $\log 2>1/4$. The whole $d=2$ table needs $1/2<\log 2<3/4$, where the upper bound is used only in `repl_R6_ln_holds`. `Real.exp_one_gt_d9` and `Real.exp_one_lt_d9` exist in this Mathlib (`Mathlib/Analysis/Complex/ExponentialBounds.lean`, lines 38 and 41) but were not needed.
8. **Generic CFC lemma.** The two-projection lemma `cfc_twoProj` is copied, with its proof, from `Pipeline/Ozawa/Spectral.lean`, so that `Ozawa2` does not import the folder of part (i).

## 3. Not formalized, and why

| Item | Reason |
| --- | --- |
| Supplementary column `tau2` ($X\mapsto\mathrm{Tr}(X)/2$, $M_2\to\mathbb C$) and the `id_M1` edge case of CERT.md §2 | Not used for any verdict of Theorem A under convention F (`tau2` is a witness in `PROOF.md` §3.6 and §7, `certified` there by the pairs N48 and N9; scope corrected 2026-11-29, after review round R5). Cheap to add, but omitted. |
| R6 with natural log for square or τ-preserving maps (positive, conditional on L1 = OZ2-4) | Not certified, and it depends on L1 (Stinespring, Petz–Rényi monotonicity), which is `proposed`. It is a universal positive statement: the matrix relative-entropy layer is the hard part (BRIEF.md §8, estimate 1500–3000 lines). |
| A formal definition of "trace preserving" between different sizes in the τ sense | Not needed. `table_trace` uses `Tr`-preservation, as CERT.md does. As in CERT.md §4 item 1, under R6-ln the only formal negative witness, `Tr : M₂ → M₁`, preserves `Tr` but not `τ`. |
| Statements "for every d ≥ 2" for R1/R8 (L3) and R3/R4 at `T = id` | Not certified beyond `d = 2`; a `d = 2` witness is enough for the negative answer. |
| Edge case `n = 1` under R1 ($1-\mathrm{Tr} \omega^2\le4H(\omega)$ for all states) | A universal statement on arbitrary states; it needs the spectral theorem for the entropy of a general state. Not requested. |
| Completeness of the 8 readings as "all admissible readings" | Not a mathematical statement; it is an enumeration made in the planning brief (CERT.md §4 item 6). |
| The verbatim reading of the OWR PDF | Not formalizable (GATE.md row 1). |
