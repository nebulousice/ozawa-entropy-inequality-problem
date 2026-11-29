import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Analysis.Complex.Basic

/-!
# OZ2, channel layer: completely positive trace-preserving maps on matrix algebras

Mathlib has no notion of a completely positive map between matrix algebras `M_n(ℂ) → M_m(ℂ)`
(it has `CompletelyPositiveMap` only for abstract C⋆-algebras, through `CStarMatrix`).  We use the
textbook definition directly:

* `ampliation k T` is `id_{M_k} ⊗ T`, acting blockwise on `M_k(M_n) = Matrix (Fin k × n) (Fin k × n) ℂ`:
  the `(a, b)` block of the output is `T` applied to the `(a, b)` block of the input;
* `IsCompletelyPositive T` : for every `k : ℕ`, `id_{M_k} ⊗ T` maps positive semidefinite matrices
  to positive semidefinite matrices;
* `IsTracePreserving T` : `Tr (T X) = Tr X` for every `X`;
* `IsCPTP T` : both; `T` is a `ℂ`-linear map.

`krausMap K` is `X ↦ ∑ᵢ Kᵢ X Kᵢᴴ`.  We prove that every Kraus map is completely positive
(`krausMap_isCompletelyPositive`) and that it is trace preserving when `∑ᵢ Kᵢᴴ Kᵢ = 1`
(`krausMap_isTracePreserving`).  So complete positivity of the witnesses below is *proved* from
their Kraus form, not assumed.

Witness channels:
* `replChannel` on `M₂`, Kraus operators `|0⟩⟨0|`, `|0⟩⟨1|`; `replChannel X = Tr(X) • |0⟩⟨0|`;
* `traceChannel : M₂ → M₁ = Matrix (Fin 1) (Fin 1) ℂ`, Kraus operators `⟨0|`, `⟨1|`;
  `traceChannel X = Tr(X) • 1`;
* `LinearMap.id` on `M₂`;
* `depolChannel e` on `M_d`, `d = e + 2`: Kraus operators `d^{-1/2} |l⟩⟨i|`;
  `depolChannel e X = Tr(X) • (1/d) • 1` (unital).
-/

set_option linter.unusedSectionVars false

namespace Pipeline.Ozawa2

open Matrix
open scoped ComplexOrder

section Defs

variable {n m : Type*} [Fintype n] [DecidableEq n] [Fintype m] [DecidableEq m]

/-- `id_{M_k} ⊗ T` on `M_k(M_n)`: the `(a, b)` block of the output is `T` of the `(a, b)` block. -/
def ampliation (k : ℕ) (T : Matrix n n ℂ → Matrix m m ℂ)
    (X : Matrix (Fin k × n) (Fin k × n) ℂ) : Matrix (Fin k × m) (Fin k × m) ℂ :=
  Matrix.of fun p q => T (Matrix.of fun i j => X (p.1, i) (q.1, j)) p.2 q.2

/-- Complete positivity: `id_{M_k} ⊗ T` is positive for every `k`. -/
def IsCompletelyPositive (T : Matrix n n ℂ →ₗ[ℂ] Matrix m m ℂ) : Prop :=
  ∀ (k : ℕ) (X : Matrix (Fin k × n) (Fin k × n) ℂ), X.PosSemidef → (ampliation k T X).PosSemidef

/-- Trace preservation: `Tr (T X) = Tr X` (unnormalized traces). -/
def IsTracePreserving (T : Matrix n n ℂ →ₗ[ℂ] Matrix m m ℂ) : Prop :=
  ∀ X : Matrix n n ℂ, (T X).trace = X.trace

/-- A CPTP map (quantum channel) `M_n(ℂ) → M_m(ℂ)`. -/
def IsCPTP (T : Matrix n n ℂ →ₗ[ℂ] Matrix m m ℂ) : Prop :=
  IsCompletelyPositive T ∧ IsTracePreserving T

/-- Unital: `T 1 = 1`. -/
def IsUnital (T : Matrix n n ℂ →ₗ[ℂ] Matrix n n ℂ) : Prop := T 1 = 1

/-- The Kraus map `X ↦ ∑ᵢ Kᵢ X Kᵢᴴ`, as a `ℂ`-linear map. -/
def krausMap {ι : Type*} [Fintype ι] (K : ι → Matrix m n ℂ) :
    Matrix n n ℂ →ₗ[ℂ] Matrix m m ℂ where
  toFun X := ∑ i, K i * X * (K i)ᴴ
  map_add' X Y := by simp only [Matrix.mul_add, Matrix.add_mul, Finset.sum_add_distrib]
  map_smul' c X := by
    simp only [Matrix.mul_smul, Matrix.smul_mul, Finset.smul_sum, RingHom.id_apply]

omit [DecidableEq n] [Fintype m] [DecidableEq m] in
lemma krausMap_apply {ι : Type*} [Fintype ι] (K : ι → Matrix m n ℂ) (X : Matrix n n ℂ) :
    krausMap K X = ∑ i, K i * X * (K i)ᴴ := rfl

/-- `I_k ⊗ K`. -/
def idKron (k : ℕ) (K : Matrix m n ℂ) : Matrix (Fin k × m) (Fin k × n) ℂ :=
  Matrix.of fun p q => if p.1 = q.1 then K p.2 q.2 else 0

omit [DecidableEq n] [Fintype m] [DecidableEq m] in
lemma ampliation_krausMap {ι : Type*} [Fintype ι] (k : ℕ) (K : ι → Matrix m n ℂ)
    (X : Matrix (Fin k × n) (Fin k × n) ℂ) :
    ampliation k (krausMap K) X = ∑ i, idKron k (K i) * X * (idKron k (K i))ᴴ := by
  ext p q
  simp only [ampliation, krausMap_apply, Matrix.of_apply, Matrix.sum_apply, Matrix.mul_apply,
    Matrix.conjTranspose_apply, idKron, Fintype.sum_prod_type]
  refine Finset.sum_congr rfl fun i _ => ?_
  simp only [ite_mul, zero_mul, Finset.sum_ite_irrel, Finset.sum_const_zero, Finset.sum_ite_eq,
    Finset.mem_univ, ite_true, apply_ite star, star_zero, mul_ite, mul_zero]

/-- Every Kraus map is completely positive. -/
theorem krausMap_isCompletelyPositive {ι : Type*} [Fintype ι] (K : ι → Matrix m n ℂ) :
    IsCompletelyPositive (krausMap K) := by
  intro k X hX
  rw [ampliation_krausMap]
  exact posSemidef_sum _ fun i _ => hX.mul_mul_conjTranspose_same _

omit [DecidableEq m] in
/-- A Kraus map with `∑ᵢ Kᵢᴴ Kᵢ = 1` is trace preserving. -/
theorem krausMap_isTracePreserving {ι : Type*} [Fintype ι] (K : ι → Matrix m n ℂ)
    (hK : ∑ i, (K i)ᴴ * K i = 1) : IsTracePreserving (krausMap K) := by
  intro X
  rw [krausMap_apply, Matrix.trace_sum]
  simp_rw [Matrix.trace_mul_comm (K _ * X) (K _)ᴴ, ← Matrix.mul_assoc]
  rw [← Matrix.trace_sum, ← Finset.sum_mul, hK, Matrix.one_mul]

theorem krausMap_isCPTP {ι : Type*} [Fintype ι] (K : ι → Matrix m n ℂ)
    (hK : ∑ i, (K i)ᴴ * K i = 1) : IsCPTP (krausMap K) :=
  ⟨krausMap_isCompletelyPositive K, krausMap_isTracePreserving K hK⟩

omit [DecidableEq n] in
/-- The identity map is CPTP. -/
theorem id_isCPTP : IsCPTP (LinearMap.id : Matrix n n ℂ →ₗ[ℂ] Matrix n n ℂ) := by
  refine ⟨fun k X hX => ?_, fun X => rfl⟩
  have : ampliation k (LinearMap.id : Matrix n n ℂ →ₗ[ℂ] Matrix n n ℂ) X = X := by
    ext p q; rfl
  rw [this]; exact hX

end Defs

/-! ## The replacement channel `T(X) = Tr(X) |0⟩⟨0|` on `M₂` -/

/-- `|0⟩⟨0|`. -/
def ket0bra0 : Matrix (Fin 2) (Fin 2) ℂ := !![1, 0; 0, 0]

/-- Kraus operators `|0⟩⟨0|` and `|0⟩⟨1|`. -/
def replKraus : Fin 2 → Matrix (Fin 2) (Fin 2) ℂ := ![!![1, 0; 0, 0], !![0, 1; 0, 0]]

/-- The replacement channel on `M₂`, defined by its Kraus form. -/
noncomputable def replChannel : Matrix (Fin 2) (Fin 2) ℂ →ₗ[ℂ] Matrix (Fin 2) (Fin 2) ℂ :=
  krausMap replKraus

lemma replKraus_sum : ∑ i, (replKraus i)ᴴ * replKraus i = 1 := by
  ext a b
  fin_cases a <;> fin_cases b <;>
    simp [replKraus, Fin.sum_univ_two, Matrix.mul_apply, Matrix.conjTranspose_apply]

theorem replChannel_isCPTP : IsCPTP replChannel := krausMap_isCPTP replKraus replKraus_sum

theorem replChannel_apply (X : Matrix (Fin 2) (Fin 2) ℂ) :
    replChannel X = X.trace • ket0bra0 := by
  ext a b
  fin_cases a <;> fin_cases b <;>
    simp [replChannel, krausMap_apply, replKraus, ket0bra0, Fin.sum_univ_two, Matrix.mul_apply,
      Matrix.conjTranspose_apply, Matrix.trace_fin_two]

/-! ## The trace functional `Tr : M₂ → M₁ = ℂ` -/

/-- Kraus operators `⟨0|`, `⟨1|` (row vectors, `1 × 2` matrices). -/
def traceKraus : Fin 2 → Matrix (Fin 1) (Fin 2) ℂ := ![!![1, 0], !![0, 1]]

/-- `Tr : M₂ → M₁`, defined by its Kraus form. -/
noncomputable def traceChannel : Matrix (Fin 2) (Fin 2) ℂ →ₗ[ℂ] Matrix (Fin 1) (Fin 1) ℂ :=
  krausMap traceKraus

lemma traceKraus_sum : ∑ i, (traceKraus i)ᴴ * traceKraus i = 1 := by
  ext a b
  fin_cases a <;> fin_cases b <;>
    simp [traceKraus, Fin.sum_univ_two, Matrix.mul_apply, Matrix.conjTranspose_apply]

theorem traceChannel_isCPTP : IsCPTP traceChannel := krausMap_isCPTP traceKraus traceKraus_sum

theorem traceChannel_apply (X : Matrix (Fin 2) (Fin 2) ℂ) :
    traceChannel X = X.trace • (1 : Matrix (Fin 1) (Fin 1) ℂ) := by
  ext a b
  fin_cases a; fin_cases b
  simp [traceChannel, krausMap_apply, traceKraus, Fin.sum_univ_two, Matrix.mul_apply,
    Matrix.conjTranspose_apply, Matrix.trace_fin_two]

end Pipeline.Ozawa2
