import Pipeline.Ozawa2.Readings

/-!
# OZ2-6: under reading R2 the printed inequality fails even for a unital channel

Reading R2 (BRIEF.md §1.2): `Tr`-normalized density matrices, unnormalized Hilbert–Schmidt norm,
entropy with the normalized trace, `H_τ(X) = -(1/d) Tr(X lg X)` on `M_d`.

Witness: the completely depolarizing channel `T(X) = Tr(X) I/d` on `M_d` (unital; given by its
Kraus operators `d^{-1/2} |l⟩⟨i|`, so CPTP is proved) and `φ = P/(d-1)`, `P` the projection onto
the first `d - 1` basis vectors.  Closed forms (proved here for every `d ≥ 2`):
`1 - ‖T(φ^{1/2})‖₂² = 1/d` and `H_τ(Tφ) - H_τ(φ) = (lg d - lg (d-1))/d`.

Results, for every `d ≥ 2` (not only `d ≤ 12` as in the certificate):
* `depol_R2_ln_iff`  : the witness satisfies the R2 inequality (natural log) iff `d ≤ 4`;
* `depol_R2_bits_iff`: the witness satisfies the R2 inequality (log base 2) iff `d ≤ 6`;
* `oz2_6_ln`, `oz2_6_bits`: for `d ≥ 5` (natural log), resp. `d ≥ 7` (base 2), the printed
  question under R2 is false even when restricted to unital CPTP maps `M_d → M_d`.
No transcendental constants are needed: `log x < x - 1` for `x ≠ 1` (Mathlib) and
`(7/6)^4 < 2 ≤ (6/5)^4`.
-/

set_option linter.unusedSectionVars false

namespace Pipeline.Ozawa2

open Matrix
open scoped MatrixOrder ComplexOrder

/-! ### The channel -/

/-- Kraus operators `d^{-1/2} |l⟩⟨i|`, `p = (l, i)`. -/
noncomputable def depolKraus (d : ℕ) (p : Fin d × Fin d) : Matrix (Fin d) (Fin d) ℂ :=
  Matrix.of fun a b => if a = p.1 then (if b = p.2 then (((Real.sqrt d)⁻¹ : ℝ) : ℂ) else 0) else 0

/-- The completely depolarizing channel on `M_d`, defined by its Kraus form. -/
noncomputable def depolChannel (d : ℕ) : Matrix (Fin d) (Fin d) ℂ →ₗ[ℂ] Matrix (Fin d) (Fin d) ℂ :=
  krausMap (depolKraus d)

lemma sqrt_inv_mul_self (d : ℕ) : (Real.sqrt d)⁻¹ * (Real.sqrt d)⁻¹ = (d : ℝ)⁻¹ := by
  rw [← mul_inv, Real.mul_self_sqrt (Nat.cast_nonneg d)]

theorem depolChannel_apply (d : ℕ) (X : Matrix (Fin d) (Fin d) ℂ) :
    depolChannel d X = X.trace • ((d : ℝ)⁻¹ • (1 : Matrix (Fin d) (Fin d) ℂ)) := by
  ext a c
  simp only [depolChannel, krausMap_apply, depolKraus, Matrix.sum_apply, Matrix.mul_apply,
    Matrix.conjTranspose_apply, Matrix.of_apply, Fintype.sum_prod_type, ite_mul, zero_mul,
    mul_ite, mul_zero, Finset.sum_ite_irrel, Finset.sum_const_zero, Finset.sum_ite_eq,
    Finset.sum_ite_eq', Finset.mem_univ, ite_true, apply_ite star, star_zero,
    Complex.star_def, Complex.conj_ofReal]
  simp only [Matrix.smul_apply, Matrix.one_apply, Matrix.trace, Matrix.diag_apply, smul_eq_mul,
    Complex.real_smul]
  by_cases h : a = c
  · subst h
    simp only [ite_true, mul_one, Finset.sum_mul]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [show (((d : ℝ)⁻¹ : ℝ) : ℂ) = (((Real.sqrt d)⁻¹ : ℝ) : ℂ) * (((Real.sqrt d)⁻¹ : ℝ) : ℂ) by
      rw [← Complex.ofReal_mul, sqrt_inv_mul_self]]
    ring
  · have h' : c ≠ a := fun h'' => h h''.symm
    simp [h, h']

lemma depolKraus_sum (d : ℕ) (hd : d ≠ 0) :
    ∑ p, (depolKraus d p)ᴴ * depolKraus d p = 1 := by
  ext b b'
  simp only [depolKraus, Matrix.sum_apply, Matrix.mul_apply, Matrix.conjTranspose_apply,
    Matrix.of_apply, Fintype.sum_prod_type, ite_mul, zero_mul, mul_ite, mul_zero,
    Finset.sum_ite_irrel, Finset.sum_const_zero, Finset.sum_ite_eq, Finset.sum_ite_eq',
    Finset.mem_univ, ite_true, apply_ite star, star_zero, Complex.star_def, Complex.conj_ofReal,
    Matrix.one_apply]
  by_cases h : b = b'
  · subst h
    simp only [ite_true, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    rw [← Complex.ofReal_mul, sqrt_inv_mul_self, ← Complex.ofReal_natCast, ← Complex.ofReal_mul,
      mul_inv_cancel₀ (Nat.cast_ne_zero.mpr hd), Complex.ofReal_one]
  · have h' : b' ≠ b := fun h'' => h h''.symm
    simp [h, h']

theorem depolChannel_isCPTP (d : ℕ) (hd : d ≠ 0) : IsCPTP (depolChannel d) :=
  krausMap_isCPTP _ (depolKraus_sum d hd)

theorem depolChannel_isUnital (d : ℕ) (hd : d ≠ 0) : IsUnital (depolChannel d) := by
  unfold IsUnital
  rw [depolChannel_apply, Matrix.trace_one, Fintype.card_fin, ← Complex.ofReal_natCast,
    Complex.coe_smul, smul_smul, mul_inv_cancel₀ (Nat.cast_ne_zero.mpr hd), one_smul]

/-! ### The input `φ = P/(d-1)`, `d = e + 1` -/

/-- The projection onto the first `e` basis vectors of `ℂ^{e+1}`. -/
def projP (e : ℕ) : Matrix (Fin (e + 1)) (Fin (e + 1)) ℂ :=
  Matrix.diagonal fun i => if i = Fin.last e then 0 else 1

lemma projP_sa (e : ℕ) : IsSelfAdjoint (projP e) := by
  rw [isSelfAdjoint_iff, Matrix.star_eq_conjTranspose, projP, Matrix.diagonal_conjTranspose]
  congr 1
  funext i
  split_ifs <;> simp_all

lemma projP_idem (e : ℕ) : projP e * projP e = projP e := by
  rw [projP, Matrix.diagonal_mul_diagonal]
  congr 1
  funext i
  split_ifs <;> simp

lemma projP_trace (e : ℕ) : (projP e).trace = e := by
  rw [projP, Matrix.trace_diagonal, Fin.sum_univ_castSucc]
  simp [Fin.castSucc_ne_last]

/-- `φ = P / e` (a density matrix on `M_{e+1}`, `e = d - 1`). -/
noncomputable def phiP (e : ℕ) : Matrix (Fin (e + 1)) (Fin (e + 1)) ℂ :=
  ((e : ℝ)⁻¹) • projP e

lemma phiP_psd (e : ℕ) : (phiP e).PosSemidef :=
  posSemidef_real_smul (psd_of_proj (projP_sa e) (projP_idem e)) (inv_nonneg.mpr (Nat.cast_nonneg e))

lemma phiP_trace {e : ℕ} (he : e ≠ 0) : (phiP e).trace = 1 := by
  rw [phiP, Matrix.trace_smul, projP_trace, Complex.real_smul, ← Complex.ofReal_natCast,
    ← Complex.ofReal_mul, inv_mul_cancel₀ (Nat.cast_ne_zero.mpr he), Complex.ofReal_one]

lemma depol_smul_projP (e : ℕ) (c : ℝ) :
    depolChannel (e + 1) (c • projP e) = (c * e * ((e : ℝ) + 1)⁻¹) • (1 : Matrix _ _ ℂ) := by
  rw [depolChannel_apply, Matrix.trace_smul, projP_trace]
  ext i j
  simp [Matrix.smul_apply, Matrix.one_apply, Complex.real_smul]

/-- `1 - ‖T(φ^{1/2})‖₂² = 1/d`. -/
lemma depol_lhs {e : ℕ} (he : e ≠ 0) :
    1 - hsNorm (depolChannel (e + 1) (CFC.sqrt (phiP e))) ^ 2 = ((e : ℝ) + 1)⁻¹ := by
  have he' : (e : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr he
  have he1 : (e : ℝ) + 1 ≠ 0 := by positivity
  rw [phiP, sqrt_smul_proj (projP_sa e) (projP_idem e) (inv_nonneg.mpr (Nat.cast_nonneg e)),
    depol_smul_projP, hsNorm_smul_proj (IsSelfAdjoint.one _) (mul_one _), Matrix.trace_one,
    Fintype.card_fin, mul_pow, mul_pow, Real.sq_sqrt (inv_nonneg.mpr (Nat.cast_nonneg e))]
  simp only [Nat.cast_add, Nat.cast_one, Complex.add_re, Complex.one_re, Complex.natCast_re]
  field_simp
  ring

lemma depol_phiP {e : ℕ} (he : e ≠ 0) :
    depolChannel (e + 1) (phiP e) = (((e : ℝ) + 1)⁻¹) • (1 : Matrix _ _ ℂ) := by
  rw [phiP, depol_smul_projP, inv_mul_cancel₀ (Nat.cast_ne_zero.mpr he), one_mul]

/-- `H(Tφ) = -lg(1/d)` (unnormalized trace). -/
lemma entropy_depol_phiP {e : ℕ} (he : e ≠ 0) (lg : ℝ → ℝ) :
    entropyWith lg (depolChannel (e + 1) (phiP e)) = -lg ((e : ℝ) + 1)⁻¹ := by
  rw [depol_phiP he, entropyWith_smul_one, Fintype.card_fin]
  have he1 : (e : ℝ) + 1 ≠ 0 := by positivity
  push_cast
  field_simp

/-- `H(φ) = -lg(1/(d-1))` (unnormalized trace). -/
lemma entropy_phiP {e : ℕ} (he : e ≠ 0) (lg : ℝ → ℝ) :
    entropyWith lg (phiP e) = -lg (e : ℝ)⁻¹ := by
  have he' : (e : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr he
  rw [phiP, entropyWith_smul_proj (projP_sa e) (projP_idem e) (inv_ne_zero he'), projP_trace]
  simp only [Complex.natCast_re]
  field_simp

/-- The R2 inequality for the witness, reduced to a scalar inequality. -/
lemma depol_R2_iff {e : ℕ} (he : e ≠ 0) (lg : ℝ → ℝ) :
    OzawaIneq R2 lg (depolChannel (e + 1)) (phiP e) ↔
      1 ≤ 4 * (lg (e : ℝ)⁻¹ - lg ((e : ℝ) + 1)⁻¹) := by
  have hpos : (0 : ℝ) < (e : ℝ) + 1 := by positivity
  unfold OzawaIneq
  simp only [R2, Reading.normScale, Reading.entScale, Bool.false_eq_true, ite_true, ite_false,
    Fintype.card_fin, one_mul]
  rw [depol_lhs he, entropy_depol_phiP he, entropy_phiP he]
  push_cast
  rw [show 4 * (1 / ((e : ℝ) + 1) * -lg ((e : ℝ) + 1)⁻¹ - 1 / ((e : ℝ) + 1) * -lg (e : ℝ)⁻¹)
      = (4 * (lg (e : ℝ)⁻¹ - lg ((e : ℝ) + 1)⁻¹)) * ((e : ℝ) + 1)⁻¹ by ring]
  constructor
  · intro h
    have := mul_le_mul_of_nonneg_right h hpos.le
    rwa [inv_mul_cancel₀ hpos.ne', mul_assoc, inv_mul_cancel₀ hpos.ne', mul_one] at this
  · intro h
    calc ((e : ℝ) + 1)⁻¹ = 1 * ((e : ℝ) + 1)⁻¹ := (one_mul _).symm
      _ ≤ _ := mul_le_mul_of_nonneg_right h (inv_nonneg.mpr hpos.le)

/-! ### Scalar thresholds -/

/-- `log y > 1 - 1/y` for `y > 0`, `y ≠ 1`. -/
lemma one_sub_inv_lt_log {y : ℝ} (hy : 0 < y) (hy1 : y ≠ 1) : 1 - y⁻¹ < Real.log y := by
  have h := Real.log_lt_sub_one_of_pos (inv_pos.mpr hy) (by
    intro h; apply hy1; rw [← inv_inv y, h, inv_one])
  rw [Real.log_inv] at h
  linarith

/-- Natural log: `1 ≤ 4 (log d - log (d-1))` iff `d ≤ 4` (`d = e + 1`, `e ≥ 1`). -/
lemma ln_threshold {e : ℕ} (he : 1 ≤ e) :
    1 ≤ 4 * (Real.log (e : ℝ)⁻¹ - Real.log ((e : ℝ) + 1)⁻¹) ↔ e + 1 ≤ 4 := by
  have he' : (1 : ℝ) ≤ e := by exact_mod_cast he
  have hx : (0 : ℝ) < e := by linarith
  rw [Real.log_inv, Real.log_inv,
    show -Real.log (e : ℝ) - -Real.log ((e : ℝ) + 1) = Real.log (((e : ℝ) + 1) / e) by
      rw [Real.log_div (by positivity) hx.ne']; ring]
  have hy : (0 : ℝ) < ((e : ℝ) + 1) / e := by positivity
  have hy1 : ((e : ℝ) + 1) / e ≠ 1 := by
    rw [Ne, div_eq_one_iff_eq hx.ne']; linarith
  constructor
  · intro h
    by_contra hlt
    have he4 : (4 : ℝ) ≤ e := by exact_mod_cast (show 4 ≤ e by omega)
    have h1 := Real.log_lt_sub_one_of_pos hy hy1
    have h2 : ((e : ℝ) + 1) / e - 1 = (e : ℝ)⁻¹ := by field_simp; ring
    have h3 : (e : ℝ)⁻¹ ≤ 1 / 4 := by rw [inv_eq_one_div]; gcongr
    linarith
  · intro h
    have he3 : (e : ℝ) ≤ 3 := by exact_mod_cast (show e ≤ 3 by omega)
    have h1 := one_sub_inv_lt_log hy hy1
    have h2 : 1 - (((e : ℝ) + 1) / e)⁻¹ = ((e : ℝ) + 1)⁻¹ := by field_simp; ring
    have h3 : (1 : ℝ) / 4 ≤ ((e : ℝ) + 1)⁻¹ := by
      rw [inv_eq_one_div]; gcongr; linarith
    linarith

/-- Base 2: `1 ≤ 4 (log₂ d - log₂ (d-1))` iff `d ≤ 6` (`d = e + 1`, `e ≥ 1`). -/
lemma bits_threshold {e : ℕ} (he : 1 ≤ e) :
    1 ≤ 4 * (Real.logb 2 (e : ℝ)⁻¹ - Real.logb 2 ((e : ℝ) + 1)⁻¹) ↔ e + 1 ≤ 6 := by
  have he' : (1 : ℝ) ≤ e := by exact_mod_cast he
  have hx : (0 : ℝ) < e := by linarith
  have hl2 : 0 < Real.log 2 := Real.log_pos one_lt_two
  have hy : (0 : ℝ) < ((e : ℝ) + 1) / e := by positivity
  have key : 4 * (Real.logb 2 (e : ℝ)⁻¹ - Real.logb 2 ((e : ℝ) + 1)⁻¹)
      = Real.log ((((e : ℝ) + 1) / e) ^ 4) / Real.log 2 := by
    rw [Real.logb_inv, Real.logb_inv, Real.log_pow, Real.log_div (by positivity) hx.ne',
      Real.logb, Real.logb]
    push_cast
    ring
  rw [key, le_div_iff₀ hl2, one_mul, Real.log_le_log_iff two_pos (by positivity)]
  constructor
  · intro h
    by_contra hlt
    have he6 : (6 : ℝ) ≤ e := by exact_mod_cast (show 6 ≤ e by omega)
    have hq : ((e : ℝ) + 1) / e ≤ 7 / 6 := by
      rw [div_le_iff₀ hx]; linarith
    have hq4 : (((e : ℝ) + 1) / e) ^ 4 ≤ (7 / 6) ^ 4 := pow_le_pow_left₀ hy.le hq 4
    norm_num at hq4
    linarith
  · intro h
    have he5 : (e : ℝ) ≤ 5 := by exact_mod_cast (show e ≤ 5 by omega)
    have hq : (6 : ℝ) / 5 ≤ ((e : ℝ) + 1) / e := by
      rw [le_div_iff₀ hx]; linarith
    have hq4 : ((6 : ℝ) / 5) ^ 4 ≤ (((e : ℝ) + 1) / e) ^ 4 :=
      pow_le_pow_left₀ (by norm_num) hq 4
    norm_num at hq4
    linarith

/-! ### OZ2-6 -/

/-- **Sharp threshold, natural log.**  For `d = e + 1 ≥ 2`, the depolarizing channel at
`φ = P/(d-1)` satisfies the R2 inequality iff `d ≤ 4`. -/
theorem depol_R2_ln_iff {e : ℕ} (he : 1 ≤ e) :
    OzawaIneq R2 Real.log (depolChannel (e + 1)) (phiP e) ↔ e + 1 ≤ 4 :=
  (depol_R2_iff (by omega) Real.log).trans (ln_threshold he)

/-- **Sharp threshold, base 2.**  For `d = e + 1 ≥ 2`, the depolarizing channel at
`φ = P/(d-1)` satisfies the R2 inequality iff `d ≤ 6`. -/
theorem depol_R2_bits_iff {e : ℕ} (he : 1 ≤ e) :
    OzawaIneq R2 (Real.logb 2) (depolChannel (e + 1)) (phiP e) ↔ e + 1 ≤ 6 :=
  (depol_R2_iff (by omega) (Real.logb 2)).trans (bits_threshold he)

/-- **OZ2-6, natural log.**  For every `d ≥ 5`, under reading R2 (`Tr φ = 1`, unnormalized
Hilbert–Schmidt norm, `H_τ = (1/d) H` on `M_d`) the printed inequality fails for some unital CPTP
map `M_d → M_d` and some density matrix. -/
theorem oz2_6_ln (d : ℕ) (hd : 5 ≤ d) :
    ¬ ∀ T : Matrix (Fin d) (Fin d) ℂ →ₗ[ℂ] Matrix (Fin d) (Fin d) ℂ, IsCPTP T → IsUnital T →
      ∀ φ : Matrix (Fin d) (Fin d) ℂ, φ.PosSemidef → φ.trace = 1 →
        1 - hsNorm (T (CFC.sqrt φ)) ^ 2
          ≤ 4 * ((1 / d : ℝ) * vnEntropy (T φ) - (1 / d : ℝ) * vnEntropy φ) := by
  obtain ⟨e, rfl⟩ : ∃ e, d = e + 1 := ⟨d - 1, by omega⟩
  intro h
  have he : e ≠ 0 := by omega
  have h0 := h (depolChannel (e + 1)) (depolChannel_isCPTP _ (by omega))
    (depolChannel_isUnital _ (by omega)) (phiP e) (phiP_psd e) (phiP_trace he)
  have h1 : OzawaIneq R2 Real.log (depolChannel (e + 1)) (phiP e) := by
    simpa [OzawaIneq, R2, Reading.normScale, Reading.entScale, vnEntropy_eq] using h0
  have := (depol_R2_ln_iff (by omega)).mp h1
  omega

/-- **OZ2-6, base 2.**  For every `d ≥ 7`, the same with entropy in bits. -/
theorem oz2_6_bits (d : ℕ) (hd : 7 ≤ d) :
    ¬ ∀ T : Matrix (Fin d) (Fin d) ℂ →ₗ[ℂ] Matrix (Fin d) (Fin d) ℂ, IsCPTP T → IsUnital T →
      ∀ φ : Matrix (Fin d) (Fin d) ℂ, φ.PosSemidef → φ.trace = 1 →
        1 - hsNorm (T (CFC.sqrt φ)) ^ 2
          ≤ 4 * ((1 / d : ℝ) * vnEntropy₂ (T φ) - (1 / d : ℝ) * vnEntropy₂ φ) := by
  obtain ⟨e, rfl⟩ : ∃ e, d = e + 1 := ⟨d - 1, by omega⟩
  intro h
  have he : e ≠ 0 := by omega
  have h0 := h (depolChannel (e + 1)) (depolChannel_isCPTP _ (by omega))
    (depolChannel_isUnital _ (by omega)) (phiP e) (phiP_psd e) (phiP_trace he)
  have h1 : OzawaIneq R2 (Real.logb 2) (depolChannel (e + 1)) (phiP e) := by
    simpa [OzawaIneq, R2, Reading.normScale, Reading.entScale, vnEntropy₂_eq] using h0
  have := (depol_R2_bits_iff (by omega)).mp h1
  omega

/-- The threshold rows of CERT.md (OZ2-6) for the witness instance: fails at `d = 5` and holds
at `d = 4` (natural log); fails at `d = 7` and holds at `d = 6` (base 2). -/
theorem oz2_6_thresholds :
    ¬ OzawaIneq R2 Real.log (depolChannel 5) (phiP 4) ∧
    OzawaIneq R2 Real.log (depolChannel 4) (phiP 3) ∧
    ¬ OzawaIneq R2 (Real.logb 2) (depolChannel 7) (phiP 6) ∧
    OzawaIneq R2 (Real.logb 2) (depolChannel 6) (phiP 5) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · rw [depol_R2_ln_iff (e := 4) (by norm_num)]; norm_num
  · rw [depol_R2_ln_iff (e := 3) (by norm_num)]
  · rw [depol_R2_bits_iff (e := 6) (by norm_num)]; norm_num
  · rw [depol_R2_bits_iff (e := 5) (by norm_num)]

end Pipeline.Ozawa2
