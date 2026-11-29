import Pipeline.Ozawa2.Channels
import Pipeline.Ozawa2.Spectral

/-!
# OZ2, witness layer: exact values for the `d = 2` witnesses

`phiS s = (s/2) • I` on `M₂`.  For `s = 1` this is the maximally mixed state `I/2` (trace 1);
for `s = 2` it is `I`, the density of the same state with respect to the normalized trace `τ₂`.

For the replacement channel, the trace functional `M₂ → M₁` and the identity we compute, from the
definitions (functional calculus, Frobenius norm), the quantities
`‖T(φ^{1/2})‖₂²`, `H(T φ)` and `H(φ)` for any logarithm `lg`.
-/

set_option linter.unusedSectionVars false

namespace Pipeline.Ozawa2

open Matrix
open scoped MatrixOrder ComplexOrder

/-- `φ_s = (s/2) • I` on `M₂`. -/
noncomputable def phiS (s : ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  (s / 2) • (1 : Matrix (Fin 2) (Fin 2) ℂ)

lemma phiS_psd {s : ℝ} (hs : 0 ≤ s) : (phiS s).PosSemidef :=
  posSemidef_real_smul Matrix.PosSemidef.one (by linarith)

lemma phiS_trace (s : ℝ) : (phiS s).trace = s := by
  simp only [phiS, Matrix.trace_smul, Matrix.trace_one, Fintype.card_fin, Complex.real_smul]
  push_cast
  ring

lemma sqrt_phiS {s : ℝ} (hs : 0 ≤ s) :
    CFC.sqrt (phiS s) = Real.sqrt (s / 2) • (1 : Matrix (Fin 2) (Fin 2) ℂ) :=
  sqrt_smul_one (by linarith)

lemma ket0bra0_sa : IsSelfAdjoint ket0bra0 := by
  rw [isSelfAdjoint_iff, Matrix.star_eq_conjTranspose]
  ext i j; fin_cases i <;> fin_cases j <;> simp [ket0bra0, Matrix.conjTranspose_apply]

lemma ket0bra0_idem : ket0bra0 * ket0bra0 = ket0bra0 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [ket0bra0, Matrix.mul_apply, Fin.sum_univ_two]

lemma ket0bra0_trace : ket0bra0.trace = 1 := by simp [ket0bra0, Matrix.trace_fin_two]

/-! ### Replacement channel -/

lemma replChannel_smul_one (c : ℝ) :
    replChannel (c • (1 : Matrix (Fin 2) (Fin 2) ℂ)) = (2 * c) • ket0bra0 := by
  rw [replChannel_apply]
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [ket0bra0, Complex.real_smul]; ring

/-- `‖r • P‖₂² = r² Re Tr P` for a self-adjoint idempotent `P`. -/
lemma hsNorm_smul_proj {n : Type*} [Fintype n] [DecidableEq n] {P : Matrix n n ℂ}
    (hP : IsSelfAdjoint P) (hPP : P * P = P) (r : ℝ) :
    hsNorm (r • P) ^ 2 = r ^ 2 * P.trace.re := by
  rw [hsNorm_sq, Matrix.conjTranspose_smul, star_trivial, ← Matrix.star_eq_conjTranspose,
    hP.star_eq, smul_mul_smul_comm, hPP, Matrix.trace_smul, Complex.real_smul,
    Complex.re_ofReal_mul]
  ring

lemma hsNorm_smul_ket0bra0 (r : ℝ) : hsNorm (r • ket0bra0) ^ 2 = r ^ 2 := by
  rw [hsNorm_smul_proj ket0bra0_sa ket0bra0_idem, ket0bra0_trace]
  simp

/-- `‖T(φ_s^{1/2})‖₂² = 2s` for the replacement channel. -/
lemma repl_hs {s : ℝ} (hs : 0 ≤ s) : hsNorm (replChannel (CFC.sqrt (phiS s))) ^ 2 = 2 * s := by
  rw [sqrt_phiS hs, replChannel_smul_one, hsNorm_smul_ket0bra0, mul_pow,
    Real.sq_sqrt (by linarith)]
  ring

lemma repl_phiS (s : ℝ) : replChannel (phiS s) = s • ket0bra0 := by
  rw [phiS, replChannel_smul_one]
  congr 1
  ring

/-- `H(T φ_s) = -(s lg s)` for the replacement channel (`T φ_s = s |0⟩⟨0|`). -/
lemma entropy_repl_phiS {s : ℝ} (hs : s ≠ 0) (lg : ℝ → ℝ) :
    entropyWith lg (replChannel (phiS s)) = -(s * lg s) := by
  rw [repl_phiS, entropyWith_smul_proj ket0bra0_sa ket0bra0_idem hs, ket0bra0_trace]
  simp

/-- `H(φ_s) = -2 (s/2) lg(s/2)`. -/
lemma entropy_phiS (s : ℝ) (lg : ℝ → ℝ) :
    entropyWith lg (phiS s) = -(s / 2 * lg (s / 2)) * 2 := by
  rw [phiS, entropyWith_smul_one]
  simp

/-! ### Trace functional `M₂ → M₁` -/

lemma traceChannel_smul_one (c : ℝ) :
    traceChannel (c • (1 : Matrix (Fin 2) (Fin 2) ℂ))
      = (2 * c) • (1 : Matrix (Fin 1) (Fin 1) ℂ) := by
  rw [traceChannel_apply]
  ext i j
  fin_cases i; fin_cases j
  simp [Complex.real_smul]
  ring

lemma hsNorm_smul_one₁ (r : ℝ) : hsNorm (r • (1 : Matrix (Fin 1) (Fin 1) ℂ)) ^ 2 = r ^ 2 := by
  rw [hsNorm_smul_proj (IsSelfAdjoint.one _) (mul_one _), Matrix.trace_one]
  simp

lemma trace_hs {s : ℝ} (hs : 0 ≤ s) : hsNorm (traceChannel (CFC.sqrt (phiS s))) ^ 2 = 2 * s := by
  rw [sqrt_phiS hs, traceChannel_smul_one, hsNorm_smul_one₁, mul_pow,
    Real.sq_sqrt (by linarith)]
  ring

lemma traceChannel_phiS (s : ℝ) :
    traceChannel (phiS s) = s • (1 : Matrix (Fin 1) (Fin 1) ℂ) := by
  rw [phiS, traceChannel_smul_one]
  congr 1
  ring

lemma entropy_trace_phiS (s : ℝ) (lg : ℝ → ℝ) :
    entropyWith lg (traceChannel (phiS s)) = -(s * lg s) := by
  rw [traceChannel_phiS, entropyWith_smul_one]
  simp

/-! ### Identity on `M₂` -/

lemma hsNorm_smul_one₂ (r : ℝ) : hsNorm (r • (1 : Matrix (Fin 2) (Fin 2) ℂ)) ^ 2 = 2 * r ^ 2 := by
  rw [hsNorm_smul_proj (IsSelfAdjoint.one _) (mul_one _), Matrix.trace_one]
  simp
  ring

lemma id_hs {s : ℝ} (hs : 0 ≤ s) :
    hsNorm ((LinearMap.id : Matrix (Fin 2) (Fin 2) ℂ →ₗ[ℂ] Matrix (Fin 2) (Fin 2) ℂ)
      (CFC.sqrt (phiS s))) ^ 2 = s := by
  rw [LinearMap.id_apply, sqrt_phiS hs, hsNorm_smul_one₂, Real.sq_sqrt (by linarith)]
  ring

end Pipeline.Ozawa2
