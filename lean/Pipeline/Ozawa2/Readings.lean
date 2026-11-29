import Pipeline.Ozawa2.Standard

/-!
# OZ2-1, the reading table (BRIEF.md §1.2–1.3, CERT.md §2), `d = 2`

A `Reading` fixes the three normalizations of BRIEF.md §1.2; the log base is the separate
parameter `lg` (`Real.log` or `Real.logb 2`).  For `T : M_n → M_m`:

* density: `φ ≥ 0` with `Tr φ = 1` (`densTau = false`) or `Tr φ = n` (`densTau = true`, density
  with respect to `τ_n = Tr/n`);
* norm: `‖X‖₂² = Tr(X Xᴴ)` (`normTau = false`) or `τ_m(X Xᴴ)` (`normTau = true`);
* entropy: `H(X) = -Tr(X lg X)` (`entTau = false`) or `-τ_k(X lg X)` on the algebra `M_k` that
  holds `X` (`entTau = true`).

`OzawaQuestion r lg n m` is the printed universal statement under reading `r`, for all CPTP maps
`M_n(ℂ) → M_m(ℂ)` (CPTP with the unnormalized trace: `Tr (T X) = Tr X`).

Results (each a negated universal statement, or a strict inequality for one instance):
* `table_repl`: under 15 of the 16 readings (all but R6 with natural log), the printed question
  for maps `M₂ → M₂` is false; witness: replacement channel, `φ = (s/2) I`.
* `repl_R6_ln_holds`: under R6 with natural log the replacement channel at `φ = I` satisfies the
  inequality strictly (`RHS - LHS = 3 - 4 log 2 > 0`).
* `table_trace`: under all 16 readings, with H evaluated by its formula (convention F), the printed question for maps `M₂ → M₁` is false;
  witness: `Tr : M₂ → ℂ`, which preserves `Tr` but not `τ` (for R5–R8, `T φ = 2` is not a τ-density of `M₁`, and convention F evaluates H there by its formula).
* `table_id`: under R3 and R4 (both bases) it fails already for `T = id` on `M₂`.
-/

set_option linter.unusedSectionVars false

namespace Pipeline.Ozawa2

open Matrix
open scoped MatrixOrder ComplexOrder

/-- A choice of the three normalizations of BRIEF.md §1.2. -/
structure Reading where
  densTau : Bool
  normTau : Bool
  entTau : Bool

namespace Reading

/-- `Tr φ` for a density matrix on `M_k`: `1`, or `k` under the `τ`-normalization. -/
def dens (r : Reading) (k : ℕ) : ℝ := if r.densTau then k else 1

/-- `‖X‖₂² = normScale · Tr(X Xᴴ)` on `M_k`. -/
noncomputable def normScale (r : Reading) (k : ℕ) : ℝ := if r.normTau then 1 / k else 1

/-- `H(X) = entScale · (-Tr(X lg X))` on `M_k`. -/
noncomputable def entScale (r : Reading) (k : ℕ) : ℝ := if r.entTau then 1 / k else 1

end Reading

/-- R1: Tr, Tr, Tr. -/
def R1 : Reading := ⟨false, false, false⟩
/-- R2: Tr-density, Tr-norm, τ-entropy. -/
def R2 : Reading := ⟨false, false, true⟩
/-- R3: Tr-density, τ-norm, Tr-entropy. -/
def R3 : Reading := ⟨false, true, false⟩
/-- R4: Tr-density, τ-norm, τ-entropy. -/
def R4 : Reading := ⟨false, true, true⟩
/-- R5: τ-density, Tr-norm, Tr-entropy. -/
def R5 : Reading := ⟨true, false, false⟩
/-- R6: τ-density, Tr-norm, τ-entropy. -/
def R6 : Reading := ⟨true, false, true⟩
/-- R7: τ-density, τ-norm, Tr-entropy. -/
def R7 : Reading := ⟨true, true, false⟩
/-- R8: τ everywhere. -/
def R8 : Reading := ⟨true, true, true⟩

section Question

variable {n m : Type*} [Fintype n] [DecidableEq n] [Fintype m] [DecidableEq m]

/-- The printed inequality for one map `T` and one input `φ`, under reading `r`, logarithm `lg`. -/
def OzawaIneq (r : Reading) (lg : ℝ → ℝ) (T : Matrix n n ℂ →ₗ[ℂ] Matrix m m ℂ)
    (φ : Matrix n n ℂ) : Prop :=
  1 - r.normScale (Fintype.card m) * hsNorm (T (CFC.sqrt φ)) ^ 2 ≤
    4 * (r.entScale (Fintype.card m) * entropyWith lg (T φ)
      - r.entScale (Fintype.card n) * entropyWith lg φ)

variable (n m) in
/-- The printed question (ii) under reading `r` and logarithm `lg`, for maps `M_n → M_m`. -/
def OzawaQuestion (r : Reading) (lg : ℝ → ℝ) : Prop :=
  ∀ T : Matrix n n ℂ →ₗ[ℂ] Matrix m m ℂ, IsCPTP T →
    ∀ φ : Matrix n n ℂ, φ.PosSemidef → φ.trace = ((r.dens (Fintype.card n) : ℝ) : ℂ) →
      OzawaIneq r lg T φ

end Question

/-- Sanity check: reading R1 with natural log is literally the statement negated in
`ozawa_question_ii_false`. -/
lemma ozawaQuestion_R1_iff :
    OzawaQuestion (Fin 2) (Fin 2) R1 Real.log ↔
      ∀ T : Matrix (Fin 2) (Fin 2) ℂ →ₗ[ℂ] Matrix (Fin 2) (Fin 2) ℂ, IsCPTP T →
        ∀ φ : Matrix (Fin 2) (Fin 2) ℂ, φ.PosSemidef → φ.trace = 1 →
          1 - hsNorm (T (CFC.sqrt φ)) ^ 2 ≤ 4 * (vnEntropy (T φ) - vnEntropy φ) := by
  simp [OzawaQuestion, OzawaIneq, R1, Reading.dens, Reading.normScale, Reading.entScale,
    vnEntropy_eq]

lemma Reading.dens_pos (r : Reading) {k : ℕ} (hk : 0 < k) : 0 < r.dens k := by
  unfold Reading.dens; split_ifs <;> simp [hk]

/-! ### Generic witnesses -/

/-- Replacement channel at `φ = (s/2) I`, `s = Tr φ`. -/
theorem not_question_of_repl (r : Reading) (lg : ℝ → ℝ)
    (h : 4 * (r.entScale 2 * (-(r.dens 2 * lg (r.dens 2)))
          - r.entScale 2 * (-(r.dens 2 / 2 * lg (r.dens 2 / 2)) * 2))
        < 1 - r.normScale 2 * (2 * r.dens 2)) :
    ¬ OzawaQuestion (Fin 2) (Fin 2) r lg := by
  intro hq
  have hs := r.dens_pos (k := 2) two_pos
  have h0 := hq replChannel replChannel_isCPTP (phiS (r.dens 2)) (phiS_psd hs.le)
    (by rw [phiS_trace]; simp)
  unfold OzawaIneq at h0
  rw [Fintype.card_fin, repl_hs hs.le, entropy_repl_phiS hs.ne', entropy_phiS] at h0
  linarith

/-- Instance version: the replacement channel at `φ = (s/2) I` satisfies the inequality iff the
displayed scalar inequality holds. -/
theorem repl_ineq_iff (r : Reading) (lg : ℝ → ℝ) :
    OzawaIneq r lg replChannel (phiS (r.dens 2)) ↔
      1 - r.normScale 2 * (2 * r.dens 2) ≤
        4 * (r.entScale 2 * (-(r.dens 2 * lg (r.dens 2)))
          - r.entScale 2 * (-(r.dens 2 / 2 * lg (r.dens 2 / 2)) * 2)) := by
  have hs := r.dens_pos (k := 2) two_pos
  unfold OzawaIneq
  rw [Fintype.card_fin, repl_hs hs.le, entropy_repl_phiS hs.ne', entropy_phiS]

/-- Trace functional `M₂ → M₁` at `φ = (s/2) I`. -/
theorem not_question_of_trace (r : Reading) (lg : ℝ → ℝ)
    (h : 4 * (r.entScale 1 * (-(r.dens 2 * lg (r.dens 2)))
          - r.entScale 2 * (-(r.dens 2 / 2 * lg (r.dens 2 / 2)) * 2))
        < 1 - r.normScale 1 * (2 * r.dens 2)) :
    ¬ OzawaQuestion (Fin 2) (Fin 1) r lg := by
  intro hq
  have hs := r.dens_pos (k := 2) two_pos
  have h0 := hq traceChannel traceChannel_isCPTP (phiS (r.dens 2)) (phiS_psd hs.le)
    (by rw [phiS_trace]; simp)
  unfold OzawaIneq at h0
  rw [Fintype.card_fin, Fintype.card_fin, trace_hs hs.le, entropy_trace_phiS,
    entropy_phiS] at h0
  linarith

/-- Identity on `M₂` at `φ = (s/2) I`: the entropy gain is `0`. -/
theorem not_question_of_id (r : Reading) (lg : ℝ → ℝ)
    (h : 0 < 1 - r.normScale 2 * r.dens 2) :
    ¬ OzawaQuestion (Fin 2) (Fin 2) r lg := by
  intro hq
  have hs := r.dens_pos (k := 2) two_pos
  have h0 := hq LinearMap.id id_isCPTP (phiS (r.dens 2)) (phiS_psd hs.le)
    (by rw [phiS_trace]; simp)
  unfold OzawaIneq at h0
  rw [Fintype.card_fin, id_hs hs.le, LinearMap.id_apply, sub_self, mul_zero] at h0
  linarith

/-! ### The table -/

lemma log_half : Real.log (1 / 2) = -Real.log 2 := by rw [one_div, Real.log_inv]

lemma logb_half : Real.logb 2 (1 / 2) = -1 := by
  rw [one_div, Real.logb_inv, Real.logb_self_eq_one one_lt_two]

/-! Scalar facts used by the table: `log 1 = 0`, `log (1/2) = -log 2`, `logb 2 2 = 1`,
`logb 2 (1/2) = -1`, and `0.6931471803 < log 2 < 0.6931471808` (Mathlib's `Real.log_two_gt_d9`,
`Real.log_two_lt_d9`). -/

/-- **Reading table, replacement channel (`M₂ → M₂`).**  The printed question is false under
15 of the 16 readings: all of R1–R8 in base 2, and all but R6 with natural log. -/
theorem table_repl :
    ¬ OzawaQuestion (Fin 2) (Fin 2) R1 Real.log ∧ ¬ OzawaQuestion (Fin 2) (Fin 2) R1 (Real.logb 2) ∧
    ¬ OzawaQuestion (Fin 2) (Fin 2) R2 Real.log ∧ ¬ OzawaQuestion (Fin 2) (Fin 2) R2 (Real.logb 2) ∧
    ¬ OzawaQuestion (Fin 2) (Fin 2) R3 Real.log ∧ ¬ OzawaQuestion (Fin 2) (Fin 2) R3 (Real.logb 2) ∧
    ¬ OzawaQuestion (Fin 2) (Fin 2) R4 Real.log ∧ ¬ OzawaQuestion (Fin 2) (Fin 2) R4 (Real.logb 2) ∧
    ¬ OzawaQuestion (Fin 2) (Fin 2) R5 Real.log ∧ ¬ OzawaQuestion (Fin 2) (Fin 2) R5 (Real.logb 2) ∧
                                                  ¬ OzawaQuestion (Fin 2) (Fin 2) R6 (Real.logb 2) ∧
    ¬ OzawaQuestion (Fin 2) (Fin 2) R7 Real.log ∧ ¬ OzawaQuestion (Fin 2) (Fin 2) R7 (Real.logb 2) ∧
    ¬ OzawaQuestion (Fin 2) (Fin 2) R8 Real.log ∧ ¬ OzawaQuestion (Fin 2) (Fin 2) R8 (Real.logb 2) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;>
    refine not_question_of_repl _ _ ?_ <;>
    norm_num [R1, R2, R3, R4, R5, R6, R7, R8, Reading.dens, Reading.normScale, Reading.entScale,
      log_half, logb_half, Real.logb_self_eq_one] <;>
    linarith [Real.log_two_gt_d9, Real.log_two_lt_d9]

/-- **R6 with natural log: the replacement channel is not a witness.**  At `φ = I` (trace 2) it
satisfies the inequality strictly: `LHS = -3`, `RHS = -4 log 2`. -/
theorem repl_R6_ln_holds :
    OzawaIneq R6 Real.log replChannel (phiS 2) ∧
    1 - R6.normScale 2 * hsNorm (replChannel (CFC.sqrt (phiS 2))) ^ 2
      < 4 * (R6.entScale 2 * entropyWith Real.log (replChannel (phiS 2))
        - R6.entScale 2 * entropyWith Real.log (phiS 2)) := by
  have hd : R6.dens 2 = 2 := by simp [R6, Reading.dens]
  refine ⟨?_, ?_⟩
  · rw [← hd, repl_ineq_iff, hd]
    simp only [R6, Reading.normScale, Reading.entScale, Bool.false_eq_true, ite_true, ite_false]
    norm_num
    linarith [Real.log_two_lt_d9]
  · rw [repl_hs (by norm_num), entropy_repl_phiS (by norm_num), entropy_phiS]
    simp only [R6, Reading.normScale, Reading.entScale, Bool.false_eq_true, ite_true, ite_false]
    norm_num
    linarith [Real.log_two_lt_d9]

/-- **Reading table, trace functional (`M₂ → M₁`), convention F.**  The printed question is false under all 16
readings, in particular under R6 with natural log (`-3 ≤ -8 log 2` fails); for R5–R8, `T φ = 2` is not a τ-density of `M₁`, and `entropyWith` evaluates H there by its formula (convention F). -/
theorem table_trace :
    ¬ OzawaQuestion (Fin 2) (Fin 1) R1 Real.log ∧ ¬ OzawaQuestion (Fin 2) (Fin 1) R1 (Real.logb 2) ∧
    ¬ OzawaQuestion (Fin 2) (Fin 1) R2 Real.log ∧ ¬ OzawaQuestion (Fin 2) (Fin 1) R2 (Real.logb 2) ∧
    ¬ OzawaQuestion (Fin 2) (Fin 1) R3 Real.log ∧ ¬ OzawaQuestion (Fin 2) (Fin 1) R3 (Real.logb 2) ∧
    ¬ OzawaQuestion (Fin 2) (Fin 1) R4 Real.log ∧ ¬ OzawaQuestion (Fin 2) (Fin 1) R4 (Real.logb 2) ∧
    ¬ OzawaQuestion (Fin 2) (Fin 1) R5 Real.log ∧ ¬ OzawaQuestion (Fin 2) (Fin 1) R5 (Real.logb 2) ∧
    ¬ OzawaQuestion (Fin 2) (Fin 1) R6 Real.log ∧ ¬ OzawaQuestion (Fin 2) (Fin 1) R6 (Real.logb 2) ∧
    ¬ OzawaQuestion (Fin 2) (Fin 1) R7 Real.log ∧ ¬ OzawaQuestion (Fin 2) (Fin 1) R7 (Real.logb 2) ∧
    ¬ OzawaQuestion (Fin 2) (Fin 1) R8 Real.log ∧ ¬ OzawaQuestion (Fin 2) (Fin 1) R8 (Real.logb 2) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;>
    refine not_question_of_trace _ _ ?_ <;>
    norm_num [R1, R2, R3, R4, R5, R6, R7, R8, Reading.dens, Reading.normScale, Reading.entScale,
      log_half, logb_half, Real.logb_self_eq_one] <;>
    linarith [Real.log_two_gt_d9, Real.log_two_lt_d9]

/-- **R3, R4: false already for `T = id` on `M₂`** (`LHS = 1/2 > 0 = RHS`), any logarithm. -/
theorem table_id (lg : ℝ → ℝ) :
    ¬ OzawaQuestion (Fin 2) (Fin 2) R3 lg ∧ ¬ OzawaQuestion (Fin 2) (Fin 2) R4 lg := by
  refine ⟨not_question_of_id _ _ ?_, not_question_of_id _ _ ?_⟩ <;>
    simp [R3, R4, Reading.dens, Reading.normScale] <;> norm_num

end Pipeline.Ozawa2
