import Pipeline.Ozawa2.Witness
import Mathlib.Analysis.Complex.ExponentialBounds

/-!
# OZ2-1, reading R1 (convention F): negative verdicts for CPTP maps M₂ → M₂ (natural log and base 2) and M₂ → M₁ (natural log)

Ozawa, Oberwolfach Report 22/2018, Open Problems, item (5)(ii), verbatim:

> Let `T` be a CPTP map. Is it true that `1 - ‖T(φ^{1/2})‖₂² ≤ 4 (H(T(φ)) - H(φ))` for every
> density matrix `φ`?

Reading R1: `Tr`-normalized density matrices (`φ ≥ 0`, `Tr φ = 1`), the unnormalized
Hilbert–Schmidt norm, `H(X) = -Tr(X log X)`.  We prove the negation of the universally quantified
statement for maps `M₂(ℂ) → M₂(ℂ)`, with the natural logarithm (`ozawa_question_ii_false`) and
with log base 2 (`ozawa_question_ii_false_bits`).

Witness: the replacement channel `T(X) = Tr(X) |0⟩⟨0|`, given by its Kraus operators `|0⟩⟨0|`,
`|0⟩⟨1|` (so complete positivity and trace preservation are proved), and `φ = I/2`.
Values: `1 - ‖T(φ^{1/2})‖₂² = -1`, `H(Tφ) = 0`, `H(φ) = log 2` (`= 1` bit), so the right side is
`-4 log 2 < -1` (resp. `-4 < -1`).  The only transcendental input is `log 2 > 1/4`, from
Mathlib's `Real.log_two_gt_d9 : 0.6931471803 < log 2`.
-/

set_option linter.unusedSectionVars false

namespace Pipeline.Ozawa2

open Matrix
open scoped MatrixOrder ComplexOrder

lemma phiS_one : phiS 1 = (1 / 2 : ℝ) • (1 : Matrix (Fin 2) (Fin 2) ℂ) := rfl

lemma phiS_one_trace : (phiS 1).trace = 1 := by rw [phiS_trace]; simp

/-- The witness, natural log: all values computed from the definitions. -/
theorem replacement_witness :
    IsCPTP replChannel ∧ (∀ X, replChannel X = X.trace • ket0bra0) ∧
    (phiS 1).PosSemidef ∧ (phiS 1).trace = 1 ∧
    1 - hsNorm (replChannel (CFC.sqrt (phiS 1))) ^ 2 = -1 ∧
    vnEntropy (replChannel (phiS 1)) = 0 ∧ vnEntropy (phiS 1) = Real.log 2 ∧
    4 * (vnEntropy (replChannel (phiS 1)) - vnEntropy (phiS 1))
      < 1 - hsNorm (replChannel (CFC.sqrt (phiS 1))) ^ 2 := by
  have h1 : 1 - hsNorm (replChannel (CFC.sqrt (phiS 1))) ^ 2 = -1 := by
    rw [repl_hs zero_le_one]; norm_num
  have h2 : vnEntropy (replChannel (phiS 1)) = 0 := by
    rw [vnEntropy_eq, entropy_repl_phiS one_ne_zero]; simp
  have h3 : vnEntropy (phiS 1) = Real.log 2 := by
    rw [vnEntropy_eq, entropy_phiS, one_div, Real.log_inv]; ring
  refine ⟨replChannel_isCPTP, replChannel_apply, phiS_psd zero_le_one, phiS_one_trace, h1, h2,
    h3, ?_⟩
  rw [h1, h2, h3]
  have := Real.log_two_gt_d9
  norm_num at this ⊢
  linarith

/-- The witness, entropy in bits. -/
theorem replacement_witness_bits :
    1 - hsNorm (replChannel (CFC.sqrt (phiS 1))) ^ 2 = -1 ∧
    vnEntropy₂ (replChannel (phiS 1)) = 0 ∧ vnEntropy₂ (phiS 1) = 1 ∧
    4 * (vnEntropy₂ (replChannel (phiS 1)) - vnEntropy₂ (phiS 1))
      < 1 - hsNorm (replChannel (CFC.sqrt (phiS 1))) ^ 2 := by
  have h1 : 1 - hsNorm (replChannel (CFC.sqrt (phiS 1))) ^ 2 = -1 := by
    rw [repl_hs zero_le_one]; norm_num
  have h2 : vnEntropy₂ (replChannel (phiS 1)) = 0 := by
    rw [vnEntropy₂_eq, entropy_repl_phiS one_ne_zero]; simp
  have h3 : vnEntropy₂ (phiS 1) = 1 := by
    rw [vnEntropy₂_eq, entropy_phiS, one_div, Real.logb_inv, Real.logb_self_eq_one one_lt_two]
    ring
  refine ⟨h1, h2, h3, ?_⟩
  rw [h1, h2, h3]
  norm_num

/-- **OZ2-1 (reading R1, natural logarithm).**  The printed question (ii) has a negative answer:
it is not true that for every CPTP map `T : M₂(ℂ) → M₂(ℂ)` and every density matrix `φ`,
`1 - ‖T(φ^{1/2})‖₂² ≤ 4 (H(T(φ)) - H(φ))`. -/
theorem ozawa_question_ii_false :
    ¬ ∀ T : Matrix (Fin 2) (Fin 2) ℂ →ₗ[ℂ] Matrix (Fin 2) (Fin 2) ℂ, IsCPTP T →
      ∀ φ : Matrix (Fin 2) (Fin 2) ℂ, φ.PosSemidef → φ.trace = 1 →
        1 - hsNorm (T (CFC.sqrt φ)) ^ 2 ≤ 4 * (vnEntropy (T φ) - vnEntropy φ) := by
  intro h
  obtain ⟨hT, -, hφ, htr, -, -, -, hlt⟩ := replacement_witness
  exact absurd (h replChannel hT (phiS 1) hφ htr) (not_le.mpr hlt)

/-- **OZ2-1 (reading R1, log base 2).** -/
theorem ozawa_question_ii_false_bits :
    ¬ ∀ T : Matrix (Fin 2) (Fin 2) ℂ →ₗ[ℂ] Matrix (Fin 2) (Fin 2) ℂ, IsCPTP T →
      ∀ φ : Matrix (Fin 2) (Fin 2) ℂ, φ.PosSemidef → φ.trace = 1 →
        1 - hsNorm (T (CFC.sqrt φ)) ^ 2 ≤ 4 * (vnEntropy₂ (T φ) - vnEntropy₂ φ) := by
  intro h
  obtain ⟨hT, -, hφ, htr, -⟩ := replacement_witness
  obtain ⟨-, -, -, hlt⟩ := replacement_witness_bits
  exact absurd (h replChannel hT (phiS 1) hφ htr) (not_le.mpr hlt)

/-- The same negative answer for maps `M₂ → M₁ = ℂ` (the trace functional, `φ = I/2`),
natural log: `-1 ≤ -4 log 2` fails. -/
theorem ozawa_question_ii_false_trace :
    ¬ ∀ T : Matrix (Fin 2) (Fin 2) ℂ →ₗ[ℂ] Matrix (Fin 1) (Fin 1) ℂ, IsCPTP T →
      ∀ φ : Matrix (Fin 2) (Fin 2) ℂ, φ.PosSemidef → φ.trace = 1 →
        1 - hsNorm (T (CFC.sqrt φ)) ^ 2 ≤ 4 * (vnEntropy (T φ) - vnEntropy φ) := by
  intro h
  have h0 := h traceChannel traceChannel_isCPTP (phiS 1) (phiS_psd zero_le_one) phiS_one_trace
  rw [trace_hs zero_le_one, vnEntropy_eq, vnEntropy_eq, entropy_trace_phiS, entropy_phiS,
    one_div, Real.log_inv] at h0
  have := Real.log_two_gt_d9
  norm_num at h0 this
  linarith

end Pipeline.Ozawa2
