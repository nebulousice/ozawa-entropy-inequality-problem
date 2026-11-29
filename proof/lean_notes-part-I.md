# Lean notes: ozawa-entropy-variation, OZ-1 (stage 7, Formaliser run 2026-11-27)

Toolchain: Lean 4.37.0-rc1, Mathlib rev 8ec7bd8e5f837ab7e335374928e18341c4e9f385 (`lean/lake-manifest.json`).
Check: `bash scripts/lean_check.sh Ozawa`. Result of this run: see "Build" at the end.

## What changed in this run

The first Lean version (see [cert/CERT.md](cert/CERT.md) §5) checked the matrix identities over ℚ and the scalar inequalities, with two hand steps joining them:
- (G1) `|ρ−σ| = s·1`;
- (G2) `δ(ρ,σ) = binEntropy(x)`.

Both hand steps are now machine-checked. Every quantity in the final theorems is computed from the matrices through Mathlib's continuous functional calculus (CFC). Nothing is supplied by hand.

## Files (all in `lean/Pipeline/Ozawa/`)

| File | Contents |
| --- | --- |
| `Rational.lean` | Part 1 of the first version, moved unchanged: identities over ℚ. Not used by the final theorems; kept because CERT.md cites these names. |
| `Scalar.lean` | Part 2 of the first version, moved unchanged: `ozawa_m5_nat`, `ozawa_m5_base2`, `ozawa_m7_nat`, `ozawa_m7_base2`, and so on. |
| `Spectral.lean` | General CFC lemmas, for any `A` with `ContinuousFunctionalCalculus ℝ A IsSelfAdjoint`. |
| `Witness.lean` | Definitions of entropy and δ, the complex witnesses, G1, G2 and the final theorems. |
| `Main.lean` | Imports the four files and ends with the `#print axioms` lines. |

## Definitions (Witness.lean, lines 31–44) and how they match the source

- **States** are `2×2` complex density matrices: `ρ.PosSemidef ∧ ρ.trace = 1`. The condition `A ≥ 0` is `A.PosSemidef`.
- **`|φ−ψ|(A)`** is `(CFC.abs (ρ - σ) * A).trace.re`.
  - `CFC.abs X` is Mathlib's own absolute value, `CFC.sqrt (star X * X)`, with the `MatrixOrder` instances.
- **Matrix logarithm** is `cfc Real.log X`.
  - This is exactly the body of Mathlib's `CFC.log`. `CFC.log` itself is declared only for `NormedRing`s, and matrices have no global norm instance.
  - Mathlib's `Real.log 0 = 0` gives the convention `0 log 0 = 0`.
- **Entropy:**
  - `vnEntropy X = (-(X * cfc Real.log X).trace).re`, that is `H(X) = −Tr(X log X)`, natural log;
  - `vnEntropy₂` is the same with `Real.logb 2`.
- **`ozawaDelta ρ σ`** is `vnEntropy ((1/2 : ℝ) • (ρ + σ)) - (vnEntropy ρ + vnEntropy σ) / 2`, and `ozawaDelta₂` is its base-2 version.
- **`(φ+ψ)(A²)`** is `((ρ + σ) * A ^ 2).trace.re`.
- **The power `1/2`** is `Real.sqrt`. The variant `ozawa_question_literal_false_rpow` uses `(·) ^ (1/(2:ℝ))` instead.

**How the Lean statement differs from the source.**
- The Lean theorems take real parts of traces. The source's quantities are real for Hermitian arguments. For the witnesses, the complex traces are proved equal to the real numbers 5/13, 1/13, 7/25 and 1/25 (`lhs5C`, `q5C`, `lhs7C`, `q7C`), so taking real parts loses nothing.
- The dimension is fixed to 2. This is a restriction of the counterexample, not of the question. A counterexample in `M₂(ℂ)` is a counterexample to the literal question.
- No weakening or change of constants: the constant 8, `A ≥ 0` and the definition of δ are as in the source (GATE.md, verbatim statement).

## Formalized (built; no `sorry`; `#print axioms` shows only `propext`, `Classical.choice`, `Quot.sound`)

General CFC lemmas (Spectral.lean):
- `spectrum_twoProj_subset` (line 34): if `P` is a self-adjoint idempotent, then `spectrum ℝ (a • P + b • (1 - P)) ⊆ {a, b}`.
- `cfc_twoProj` (line 55), the two-projection lemma: if moreover `a ≠ b`, then for every `f : ℝ → ℝ`, `cfc f (a • P + b • (1 - P)) = f a • P + f b • (1 - P)`.
- `cfc_norm_of_mul_self` (line 81): if `D` is self-adjoint, `D * D = s^2 • 1` and `s ≥ 0`, then `cfc (‖·‖) D = s • 1`.

G1 and G2 (Witness.lean):
- `abs5C` (line 143): `CFC.abs (ρ − σ₅) = (5/13) • 1`.
- `abs7C` (line 248): `CFC.abs (ρ − σ₇) = (7/25) • 1`.
- `delta5C` (line 158): `ozawaDelta ρ σ₅ = binEntropy (1/26)`. `delta5C₂` (line 169): `ozawaDelta₂ ρ σ₅ = binEntropy (1/26) / log 2`.
- `delta7C` (line 261) and `delta7C₂` (line 272): the same with `1/50`.
- Supporting lemmas:
  - `negTrace_twoProj` (line 57): `−Tr(M lg M)` for `M = a•P + b•(1−P)`;
  - `negTrace_proj` (line 70): pure states have entropy 0;
  - `lhs5C`, `q5C`, `lhs7C`, `q7C`, `W5C_two`, `W7C_two`, `D5C_sq`, `D7C_sq`;
  - `psd_of_proj`, which gives PSD from `P = Pᴴ P`.

Final theorems (Witness.lean):
- `ozawa_literal_fails_m5` (line 182), `_m5_bits` (line 193), `_m7` (line 284) and `_m7_bits` (line 295). Each states:

  ```
  rhoC.PosSemidef ∧ rhoC.trace = 1 ∧ sigC.PosSemidef ∧ sigC.trace = 1 ∧ AC.PosSemidef ∧
  Real.sqrt (8 * ozawaDelta rhoC sigC * ((rhoC + sigC) * AC ^ 2).trace.re)
    < (CFC.abs (rhoC - sigC) * AC).trace.re
  ```

  The `_bits` theorems use `ozawaDelta₂`.
- `ozawa_question_literal_false` (line 311), `_bits` (line 321) and `_rpow` (line 331):

  ```
  ¬ ∀ ρ σ A : Matrix (Fin 2) (Fin 2) ℂ, ρ.PosSemidef → ρ.trace = 1 → σ.PosSemidef →
      σ.trace = 1 → A.PosSemidef →
      (CFC.abs (ρ - σ) * A).trace.re ≤ Real.sqrt (8 * ozawaDelta ρ σ * ((ρ + σ) * A ^ 2).trace.re)
  ```

From the first version, unchanged: the ℚ identities (Rational.lean) and the scalar inequalities (Scalar.lean).

No `native_decide` and no `decide` on large terms anywhere. The tactics used include `simp`, `norm_num`, `ring`, `field_simp`, `module`, `linarith`, `nlinarith`, `gcongr`, `positivity`, `push_cast`, `fun_prop`, `ext` and `fin_cases`, together with Mathlib's CFC API; this list is not exhaustive (corrected 2026-11-28 after review round 5, read in the files: the sentence gave before a shorter list as if complete).

## Stated, not proved

None.

## Not formalized (outside this run's scope, not a gap in OZ-1)

- **The family table m = 1..7 (CERT.md §1).** Only m = 5 and m = 7 are formalized; the other rows are certified by computation only. Each further m would need its own scalar inequality. That is feasible with the same method, but nobody has asked for it.
- **Higher dimensions and general von Neumann algebras.** Not formalized. The 2×2 counterexample settles the literal question for density matrices on matrix algebras (PROOF.md §1.1). On paper, `M_d` for every `d ≥ 2` and normal states on `B(𝓗)` with `dim 𝓗 = ∞` are covered by the block extension of PROOF.md §6.5 (b) (`proposed`, not formalized). The formula `−Tr(ρ ln ρ)` of PROOF.md §1.2 uses a trace and a density operator; for a general von Neumann algebra PROOF.md fixes no definition of `H(φ)` (definitions of the entropy of a state of a general operator algebra exist in the literature and were not examined), and nothing is claimed there. (Corrected 2026-11-28 after review round 5; this item said before only "Not needed". Corrected again 2026-11-29 after review round 7; it said before, without a source, that `H(φ)` is not defined on a general von Neumann algebra without further structure. Corrected again 2026-11-29 after review round 9: the Hilbert space is written 𝓗, as in PROOF.md §1.2 (notation only).)
- **Corrected readings** (for example `|(φ−ψ)(A)|`, BRIEF.md P2–P4). These are not part of OZ-1. BRIEF.md lists their Lean feasibility as low (no Lieb concavity or matrix relative entropy in Mathlib).

## Build

`bash scripts/lean_check.sh Ozawa` passed on 2026-11-27 (wall time 3 min 36 s on a loaded machine): `lake build` reported "Build completed successfully (6965 jobs)", the sorry/admit scan found nothing, and all 28 `#print axioms` lines in `Main.lean` report `[propext, Classical.choice, Quot.sound]`. Logs: `lean/Pipeline/Ozawa/build.log`, `lean/Pipeline/Ozawa/axioms.log`. The warnings are linter and deprecation notices only, with no error: Mathlib's "consider adding `module`" notices, eight "This simp argument is unused" linter warnings in the unchanged `Rational.lean` (at 48:57, 55:25, 62:45, 62:63, 93:57, 100:25, 107:45, 107:63), and one deprecation (`Real.exp_nat_mul`, at 42:10) in the unchanged `Scalar.lean`. The Lean files of this run were committed, together with this file, at commit dc45a4d (2026-11-27).

*Corrected 2026-11-28 (review round 2, `reviews/R2-response.md`): the sentence above first said that the `module` notices and the deprecation were the only warnings and omitted the eight unused-simp-argument warnings. The list is read from the committed `lean/Pipeline/Ozawa/build.log`, which is the log of the rerun of 2026-11-28 (PROOF.md §12.1, run 4; same Lean files and toolchain as the run above). No Lean file and no log was changed.*

*Corrected 2026-11-28 (after review round 3, `reviews/R3-response.md`): the heading of the section on definitions gave the line range as 31–45; the four definitions occupy lines 31–44 of `Witness.lean` (line 45 is blank). No Lean file and no log was changed.*

*Corrected 2026-11-29 (after review round 9, `reviews/R9-response.md`): the section "Build" ended "Nothing has been committed (as of 2026-11-27).", a sentence written before the commit; `git log` shows that the Lean files of this run and this file were committed together at dc45a4d on 2026-11-27 (an earlier `Main.lean`, of the partial Lean run, had been committed at 0d46701 the same day). In the same pass the item on higher dimensions now writes the Hilbert space as 𝓗. No Lean file and no log was changed.*
