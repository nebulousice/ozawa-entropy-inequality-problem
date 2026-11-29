import Pipeline.Ozawa2.Channels
import Pipeline.Ozawa2.Spectral
import Pipeline.Ozawa2.Witness
import Pipeline.Ozawa2.Standard
import Pipeline.Ozawa2.Readings
import Pipeline.Ozawa2.Depolarizing

/-!
# OZ2: Ozawa's question (ii), Oberwolfach Report 22/2018, Open Problems, item (5)(ii) — negative verdicts under the formula convention F for H: at d = 2, 15 of 16 readings for M₂ → M₂ and all 16 for M₂ → M₁; under R2 for unital maps on M_d, every d ≥ 5 (natural log) and every d ≥ 7 (base 2) (OZ2-6)

Printed question (verbatim): "Let `T` be a CPTP map. Is it true that
`1 - ‖T(φ^{1/2})‖₂² ≤ 4 (H(T(φ)) - H(φ))` for every density matrix `φ`?"

Files:
* `Channels.lean` — complete positivity (`id_{M_k} ⊗ T` positive for all `k`), trace preservation,
  Kraus maps are CP (`krausMap_isCompletelyPositive`) and TP when `∑ Kᴴ K = 1`; the replacement
  channel, the trace functional `M₂ → M₁`, the identity.
* `Spectral.lean` — von Neumann entropy via `cfc`, `CFC.sqrt`, Frobenius (Hilbert–Schmidt) norm.
* `Witness.lean` — exact values for the `d = 2` witnesses.
* `Standard.lean` — **OZ2-1 under reading R1**: `ozawa_question_ii_false` (natural log),
  `ozawa_question_ii_false_bits` (base 2), `ozawa_question_ii_false_trace` (maps `M₂ → M₁`).
* `Readings.lean` — the reading table of BRIEF.md §1.3 / CERT.md §2 (`table_repl`, `table_trace`,
  `table_id`, `repl_R6_ln_holds`).
* `Depolarizing.lean` — **OZ2-6** for every `d` (`oz2_6_ln`, `oz2_6_bits`, sharp thresholds
  `depol_R2_ln_iff`, `depol_R2_bits_iff`).
-/

#print axioms Pipeline.Ozawa2.ozawa_question_ii_false
#print axioms Pipeline.Ozawa2.ozawa_question_ii_false_bits
#print axioms Pipeline.Ozawa2.ozawa_question_ii_false_trace
#print axioms Pipeline.Ozawa2.replacement_witness
#print axioms Pipeline.Ozawa2.replacement_witness_bits
#print axioms Pipeline.Ozawa2.replChannel_isCPTP
#print axioms Pipeline.Ozawa2.krausMap_isCompletelyPositive
#print axioms Pipeline.Ozawa2.krausMap_isTracePreserving
#print axioms Pipeline.Ozawa2.ozawaQuestion_R1_iff
#print axioms Pipeline.Ozawa2.table_repl
#print axioms Pipeline.Ozawa2.table_trace
#print axioms Pipeline.Ozawa2.table_id
#print axioms Pipeline.Ozawa2.repl_R6_ln_holds
#print axioms Pipeline.Ozawa2.depolChannel_isCPTP
#print axioms Pipeline.Ozawa2.depolChannel_isUnital
#print axioms Pipeline.Ozawa2.depol_R2_ln_iff
#print axioms Pipeline.Ozawa2.depol_R2_bits_iff
#print axioms Pipeline.Ozawa2.oz2_6_ln
#print axioms Pipeline.Ozawa2.oz2_6_bits
#print axioms Pipeline.Ozawa2.oz2_6_thresholds
