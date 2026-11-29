import Mathlib.Analysis.Matrix.HermitianFunctionalCalculus
import Mathlib.Analysis.Matrix.Order
import Mathlib.Analysis.Matrix.Normed
import Mathlib.Analysis.SpecialFunctions.ContinuousFunctionalCalculus.Rpow.Basic
import Mathlib.Analysis.SpecialFunctions.Log.Base

/-!
# OZ2, spectral layer: entropy, square root and Hilbert–Schmidt norm of matrices

All definitions are for arbitrary (not only diagonal) complex matrices and use Mathlib's
functional calculus:

* `φ^{1/2}` is Mathlib's `CFC.sqrt φ` (`= cfcₙ NNReal.sqrt φ`; with the `MatrixOrder` instances,
  `0 ≤ φ ↔ φ.PosSemidef`);
* the matrix logarithm is `cfc lg X` with `lg = Real.log` (natural log) or `lg = Real.logb 2`
  (base 2); Mathlib's convention `Real.log 0 = 0` gives `0 · log 0 = 0`;
* von Neumann entropy `H(X) = -Tr(X log X)` (`vnEntropy`, `vnEntropy₂`, and `entropyWith lg`),
  the real part of the trace (the trace is real for Hermitian `X`), exactly as in the part (i)
  formalization `Pipeline.Ozawa`;
* `‖X‖₂` is `hsNorm X`, Mathlib's Frobenius norm (`open scoped Matrix.Norms.Frobenius`), i.e. the
  unnormalized Hilbert–Schmidt norm; `hsNorm_sq : ‖X‖₂² = Re Tr(X Xᴴ)`.

The two-projection lemma `cfc_twoProj` is copied (with its proof) from `Pipeline.Ozawa.Spectral`,
so that this folder does not import another target's files.
-/

set_option linter.unusedSectionVars false

namespace Pipeline.Ozawa2

open Matrix
open scoped MatrixOrder ComplexOrder

section General

variable {A : Type*} [Ring A] [StarRing A] [TopologicalSpace A] [Algebra ℝ A] [StarModule ℝ A]
  [ContinuousFunctionalCalculus ℝ A IsSelfAdjoint]

omit [TopologicalSpace A] [ContinuousFunctionalCalculus ℝ A IsSelfAdjoint] in
lemma isSelfAdjoint_twoProj {P : A} (hP : IsSelfAdjoint P) (a b : ℝ) :
    IsSelfAdjoint (a • P + b • (1 - P)) :=
  (IsSelfAdjoint.smul (IsSelfAdjoint.all a) hP).add
    (IsSelfAdjoint.smul (IsSelfAdjoint.all b) ((IsSelfAdjoint.one (R := A)).sub hP))

lemma spectrum_twoProj_subset {P : A} (hP : IsSelfAdjoint P) (hPP : P * P = P) (a b : ℝ) :
    spectrum ℝ (a • P + b • (1 - P)) ⊆ {a, b} := by
  have hM : IsSelfAdjoint (a • P + b • (1 - P)) := isSelfAdjoint_twoProj hP a b
  have h1 : cfc (fun t : ℝ => (t - a) * (t - b)) (a • P + b • (1 - P))
      = cfc (fun _ : ℝ => (0 : ℝ)) (a • P + b • (1 - P)) := by
    rw [cfc_mul (fun t : ℝ => t - a) (fun t : ℝ => t - b) _,
      cfc_sub (fun t : ℝ => t) (fun _ : ℝ => a) _, cfc_sub (fun t : ℝ => t) (fun _ : ℝ => b) _,
      cfc_id' ℝ _ hM, cfc_const a _ hM, cfc_const b _ hM, cfc_const_zero]
    simp only [Algebra.algebraMap_eq_smul_one]
    have e1 : a • P + b • (1 - P) - a • (1 : A) = (b - a) • (1 - P) := by module
    have e2 : a • P + b • (1 - P) - b • (1 : A) = (a - b) • P := by module
    have e3 : (1 - P) * P = 0 := by rw [sub_mul, one_mul, hPP, sub_self]
    rw [e1, e2, smul_mul_smul_comm, e3, smul_zero]
  intro t ht
  have h2 : (t - a) * (t - b) = 0 := (eqOn_of_cfc_eq_cfc h1 (ha := hM)) ht
  rcases mul_eq_zero.mp h2 with h | h
  · exact Or.inl (by linarith)
  · exact Or.inr (by simp only [Set.mem_singleton_iff]; linarith)

/-- **Two-projection lemma.**  If `P` is a self-adjoint idempotent and `a ≠ b`, then for every
`f : ℝ → ℝ`, `cfc f (a • P + b • (1 - P)) = f a • P + f b • (1 - P)`. -/
theorem cfc_twoProj {P : A} (hP : IsSelfAdjoint P) (hPP : P * P = P) {a b : ℝ} (hab : a ≠ b)
    (f : ℝ → ℝ) : cfc f (a • P + b • (1 - P)) = f a • P + f b • (1 - P) := by
  have hM : IsSelfAdjoint (a • P + b • (1 - P)) := isSelfAdjoint_twoProj hP a b
  have hspec := spectrum_twoProj_subset hP hPP a b
  have hab' : a - b ≠ 0 := sub_ne_zero.mpr hab
  set c : ℝ := (f a - f b) / (a - b) with hc
  have hcongr : (spectrum ℝ (a • P + b • (1 - P))).EqOn f (fun t => f b + c * (t - b)) := by
    intro t ht
    rcases Set.mem_insert_iff.mp (hspec ht) with h | h
    · subst h
      simp only [hc]
      field_simp
      ring
    · rw [Set.mem_singleton_iff] at h
      subst h
      simp
  rw [cfc_congr hcongr, cfc_const_add (f b) (fun t => c * (t - b)) _ (by fun_prop) hM,
    cfc_const_mul c (fun t => t - b) _, cfc_sub (fun t : ℝ => t) (fun _ : ℝ => b) _,
    cfc_id' ℝ _ hM, cfc_const b _ hM]
  simp only [Algebra.algebraMap_eq_smul_one]
  have e2 : a • P + b • (1 - P) - b • (1 : A) = (a - b) • P := by module
  rw [e2, smul_smul, show c * (a - b) = f a - f b from div_mul_cancel₀ _ hab']
  module

end General

section Defs

variable {n : Type*} [Fintype n] [DecidableEq n]

/-- von Neumann entropy with logarithm `lg`: `-Tr(X · lg(X))`, `lg(X) = cfc lg X`. -/
noncomputable def entropyWith (lg : ℝ → ℝ) (X : Matrix n n ℂ) : ℝ :=
  (-(X * cfc lg X).trace).re

/-- von Neumann entropy, natural logarithm: `H(X) = -Tr(X log X)`. -/
noncomputable def vnEntropy (X : Matrix n n ℂ) : ℝ :=
  (-(X * cfc Real.log X).trace).re

/-- von Neumann entropy in bits: `H₂(X) = -Tr(X log₂ X)`, `log₂ = Real.logb 2`. -/
noncomputable def vnEntropy₂ (X : Matrix n n ℂ) : ℝ :=
  (-(X * cfc (Real.logb 2) X).trace).re

lemma vnEntropy_eq (X : Matrix n n ℂ) : vnEntropy X = entropyWith Real.log X := rfl

lemma vnEntropy₂_eq (X : Matrix n n ℂ) : vnEntropy₂ X = entropyWith (Real.logb 2) X := rfl

lemma mul_cfc_eq_cfc_mul (X : Matrix n n ℂ) (hX : IsSelfAdjoint X) (g : ℝ → ℝ) :
    X * cfc g X = cfc (fun t => t * g t) X := by
  rw [cfc_mul (fun t : ℝ => t) g X ((Matrix.finite_real_spectrum (A := X)).continuousOn _)
    ((Matrix.finite_real_spectrum (A := X)).continuousOn _), cfc_id' ℝ X hX]

/-- Entropy of a scalar matrix `c • 1`: `-(c lg c) · n`. -/
lemma entropyWith_smul_one (lg : ℝ → ℝ) (c : ℝ) :
    entropyWith lg (c • (1 : Matrix n n ℂ)) = -(c * lg c) * Fintype.card n := by
  unfold entropyWith
  rw [← Algebra.algebraMap_eq_smul_one, cfc_algebraMap, ← map_mul,
    Algebra.algebraMap_eq_smul_one, Matrix.trace_smul, Matrix.trace_one]
  simp [Complex.real_smul]

/-- Entropy of `a • P + b • (1 - P)` for a self-adjoint idempotent `P` and `a ≠ b`. -/
lemma entropyWith_twoProj {P : Matrix n n ℂ} (hP : IsSelfAdjoint P) (hPP : P * P = P)
    {a b : ℝ} (hab : a ≠ b) (lg : ℝ → ℝ) :
    entropyWith lg (a • P + b • (1 - P))
      = -(a * lg a) * P.trace.re - b * lg b * (Fintype.card n - P.trace.re) := by
  unfold entropyWith
  rw [mul_cfc_eq_cfc_mul _ (isSelfAdjoint_twoProj hP a b), cfc_twoProj hP hPP hab]
  simp [Matrix.trace_add, Matrix.trace_smul, Matrix.trace_sub, Matrix.trace_one,
    Complex.real_smul]
  ring

/-- Entropy of `a • P`, `P` a self-adjoint idempotent, `a ≠ 0`: `-(a lg a) · Tr P`. -/
lemma entropyWith_smul_proj {P : Matrix n n ℂ} (hP : IsSelfAdjoint P) (hPP : P * P = P)
    {a : ℝ} (ha : a ≠ 0) (lg : ℝ → ℝ) :
    entropyWith lg (a • P) = -(a * lg a) * P.trace.re := by
  have h := entropyWith_twoProj hP hPP (b := 0) ha lg
  simpa using h

lemma psd_of_proj {P : Matrix n n ℂ} (hP : IsSelfAdjoint P) (hPP : P * P = P) :
    P.PosSemidef := by
  have h := Matrix.posSemidef_conjTranspose_mul_self P
  rwa [← Matrix.star_eq_conjTranspose, hP.star_eq, hPP] at h

lemma posSemidef_real_smul {X : Matrix n n ℂ} (hX : X.PosSemidef) {c : ℝ} (hc : 0 ≤ c) :
    (c • X).PosSemidef := by
  have h : c • X = (c : ℂ) • X := by ext i j; simp [Complex.real_smul]
  rw [h]
  exact hX.smul (by exact_mod_cast hc)

/-- `(c • 1)^{1/2} = √c • 1` for `c ≥ 0` (Mathlib's `CFC.sqrt`). -/
lemma sqrt_smul_one {c : ℝ} (hc : 0 ≤ c) :
    CFC.sqrt (c • (1 : Matrix n n ℂ)) = Real.sqrt c • (1 : Matrix n n ℂ) := by
  refine CFC.sqrt_unique ?_ ?_
  · rw [smul_mul_smul_comm, Matrix.one_mul, Real.mul_self_sqrt hc]
  · rw [Matrix.nonneg_iff_posSemidef]
    exact posSemidef_real_smul Matrix.PosSemidef.one (Real.sqrt_nonneg c)

/-- `(c • P)^{1/2} = √c • P` for a self-adjoint idempotent `P` and `c ≥ 0`. -/
lemma sqrt_smul_proj {P : Matrix n n ℂ} (hP : IsSelfAdjoint P) (hPP : P * P = P) {c : ℝ}
    (hc : 0 ≤ c) : CFC.sqrt (c • P) = Real.sqrt c • P := by
  refine CFC.sqrt_unique ?_ ?_
  · rw [smul_mul_smul_comm, hPP, Real.mul_self_sqrt hc]
  · rw [Matrix.nonneg_iff_posSemidef]
    exact posSemidef_real_smul (psd_of_proj hP hPP) (Real.sqrt_nonneg c)

end Defs

section HS

open scoped Matrix.Norms.Frobenius

variable {m n : Type*} [Fintype m] [Fintype n]

/-- `‖X‖₂`: the Hilbert–Schmidt norm, i.e. Mathlib's Frobenius norm
`‖X‖ = (∑ᵢⱼ |Xᵢⱼ|²)^{1/2}`. -/
noncomputable def hsNorm (X : Matrix m n ℂ) : ℝ := ‖X‖

/-- `‖X‖₂² = Re Tr(X Xᴴ)`. -/
lemma hsNorm_sq (X : Matrix m n ℂ) : hsNorm X ^ 2 = (X * Xᴴ).trace.re := by
  have h := Matrix.frobenius_norm_sq_eq_trace X
  unfold hsNorm
  rw [← h]
  simp [← Complex.ofReal_pow]

end HS

end Pipeline.Ozawa2
