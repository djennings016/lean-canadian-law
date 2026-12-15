import CaLaw.Rules.Properties
import CaLaw.Rules.EtaAdminReliefPenalties

/-!
# Algebraic properties of `eta-admin-relief-penalties` (ETA ss. 281-285.1)

Universal kernel proofs over the typed statutory penalty formulas in
`CaLaw.Rules.EtaAdminReliefPenalties`.
-/

namespace CaLaw.Rules.EtaAdminReliefPenaltiesProperties

open CaLaw.Rules
open CaLaw.Rules.EtaAdminReliefPenalties

private theorem le_max_left {a b : Amount} : ale a (amountMax a b) := by
  cases h : amountLe a b
  · rw [max_eq_left_of_not_le (by simp [h])]; exact ale_refl a
  · rw [max_eq_right_of_le h]; exact (le_iff a b).mp h

private theorem le_max_right {a b : Amount} : ale b (amountMax a b) := by
  cases h : amountLe a b
  · rw [max_eq_left_of_not_le (by simp [h])]
    exact Int.le_of_lt (lt_of_not_ale (fun hle => by rw [(le_iff a b).mpr hle] at h; cases h))
  · rw [max_eq_right_of_le h]; exact ale_refl b

/-- s. 284.1(1) penalty is always capped at $1,000. -/
theorem penalty284_1_1_le_1000 (actual reported : Amount) :
    ale (penalty284_1_1 actual reported) (d 1000) := by
  exact min_le_left

/-- s. 284.1(2) penalty is always capped at $1,000. -/
theorem penalty284_1_2_le_1000 (divII itc : Amount) :
    ale (penalty284_1_2 divII itc) (d 1000) := by
  exact min_le_left

/-- s. 285 false statement or omission penalty is always at least $250. -/
theorem penalty285_ge_250 (actNet repNet actTax repTax repReb actReb : Amount) :
    ale (d 250) (penalty285 actNet repNet actTax repTax repReb actReb) := by
  exact le_max_left

/-- s. 285.02 evasion penalty is always at least $250. -/
theorem penalty285_02_ge_250 (taxEvaded : Amount) :
    ale (d 250) (penalty285_02 taxEvaded) := by
  exact le_max_left

/-- s. 285.03(2) section 325 avoidance penalty never exceeds 50% of the avoided liability. -/
theorem penalty285_03_2_le_half_avoided (avoided grossEnt : Amount) :
    ale (penalty285_03_2 avoided grossEnt) (amountMul ⟨50, 100⟩ avoided) := by
  exact min_le_left

/-- s. 285.03(2) section 325 avoidance penalty never exceeds $100,000 + gross entitlements. -/
theorem penalty285_03_2_le_cap (avoided grossEnt : Amount) :
    ale (penalty285_03_2 avoided grossEnt) (amountAdd (d 100000) grossEnt) := by
  exact min_le_right

/-- s. 285.1(3) planning/valuation penalty is always at least $1,000. -/
theorem penalty285_1_3_ge_1000 (grossEnt : Amount) :
    ale (d 1000) (penalty285_1_3 grossEnt) := by
  exact le_max_left

/-- s. 285.1(3) planning/valuation penalty is always at least gross entitlements. -/
theorem penalty285_1_3_ge_gross_entitlements (grossEnt : Amount) :
    ale grossEnt (penalty285_1_3 grossEnt) := by
  exact le_max_right

/-- s. 285.1(5) participating misrepresentation penalty is always at least $1,000. -/
theorem penalty285_1_5_ge_1000 (grossComp actNet nfNet actTax nfTax nfReb actReb : Amount) :
    ale (d 1000) (penalty285_1_5 grossComp actNet nfNet actTax nfTax nfReb actReb) := by
  exact le_max_left

/-- s. 285.1(14) maximum combined penalty dominates the subsection (2) total. -/
theorem maxPenalty285_1_14_ge_sub2 (sub2 sub4 : Amount) :
    ale sub2 (maxPenalty285_1_14 sub2 sub4) := by
  exact le_max_left

/-- s. 285.1(14) maximum combined penalty dominates the subsection (4) total. -/
theorem maxPenalty285_1_14_ge_sub4 (sub2 sub4 : Amount) :
    ale sub4 (maxPenalty285_1_14 sub2 sub4) := by
  exact le_max_right

end CaLaw.Rules.EtaAdminReliefPenaltiesProperties
