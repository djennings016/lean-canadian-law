/-
  CaLaw.Rules.CapitalGainsAcbProperties — full-range mathematical properties
  of the 12 typed formulas in CaLaw.Rules.CapitalGainsAcb (block
  ita-capital-gains-acb, Income Tax Act I-3.3 ss. 45, 46(2)-(4), 47-53).

  Kernel-checked proofs only (no axioms or unchecked escape hatches).
-/
import CaLaw.Rules
import CaLaw.Rules.CapitalGainsAcb

namespace CaLaw.Rules.CapitalGainsAcbProperties

open CaLaw.Rules
open CaLaw.Rules.CapitalGainsAcb

private def ale (a b : Amount) : Prop :=
  a.num * (b.den : Int) ≤ b.num * (a.den : Int)

private theorem amountLe_iff {a b : Amount} :
    amountLe a b = true ↔ ale a b := by
  unfold amountLe ale
  simp

private theorem ale_refl (a : Amount) : ale a a :=
  Int.le_refl _

private theorem min_le_left (a b : Amount) : ale (amountMin a b) a := by
  unfold amountMin
  by_cases h : amountLe a b = true
  · simp [h]; exact ale_refl a
  · simp [h]
    have hnot : ¬ (a.num * (b.den : Int) ≤ b.num * (a.den : Int)) := by
      intro hle; exact h (amountLe_iff.mpr hle)
    exact Int.le_of_lt (Int.lt_of_not_ge hnot)

private theorem min_le_right (a b : Amount) : ale (amountMin a b) b := by
  unfold amountMin
  by_cases h : amountLe a b = true
  · simp [h]; exact amountLe_iff.mp h
  · simp [h]; exact ale_refl b

private theorem le_max_left (a b : Amount) : ale a (amountMax a b) := by
  unfold amountMax
  by_cases h : amountLe a b = true
  · simp [h]; exact amountLe_iff.mp h
  · simp [h]; exact ale_refl a

private theorem excess_nonneg (a b : Amount) : ale ⟨0, 1⟩ (amountExcess a b) := by
  unfold amountExcess
  exact le_max_left ⟨0, 1⟩ (amountSub a b)

private theorem add_nonneg {a b : Amount} (ha : 0 ≤ a.num) (hb : 0 ≤ b.num) :
    ale ⟨0, 1⟩ (amountAdd a b) := by
  unfold amountAdd ale
  simp only [Int.zero_mul, Int.ofNat_one, Int.mul_one]
  exact Int.add_nonneg
    (Int.mul_nonneg ha (Int.natCast_nonneg b.den))
    (Int.mul_nonneg hb (Int.natCast_nonneg a.den))

private theorem min_nonneg {a b : Amount} (ha : 0 ≤ a.num) (hb : 0 ≤ b.num) :
    ale ⟨0, 1⟩ (amountMin a b) := by
  unfold amountMin ale
  by_cases h : amountLe a b = true
  · simp only [h, ite_true, Int.zero_mul, Int.ofNat_one, Int.mul_one]; exact ha
  · simp only [h, Bool.false_eq_true, ite_false, Int.zero_mul, Int.ofNat_one, Int.mul_one]; exact hb

private theorem mul_nonneg_num {a b : Amount} (ha : 0 ≤ a.num) (hb : 0 ≤ b.num) :
    0 ≤ (amountMul a b).num := by
  unfold amountMul
  exact Int.mul_nonneg ha hb

private theorem excess_nonneg_num (a b : Amount) : 0 ≤ (amountExcess a b).num := by
  have h := excess_nonneg a b
  unfold ale at h
  simp only [Int.zero_mul, Int.ofNat_one, Int.mul_one] at h
  exact h

/-- 1. s. 48.1(1): SBC going public election proceeds are always >= ACB. -/
theorem s48p1_1_ge_acb (acb fmv designated : Amount) :
    ale acb (evalExpr [("acb", acb), ("fmv", fmv), ("designated", designated)]
      (rule_ITA_48p1_1.formula.getD (Expr.lit ⟨0, 1⟩))) := by
  simp only [rule_ITA_48p1_1, Option.getD, evalExpr, lookupAmount, beq_self_eq_true, ite_true]
  exact le_max_left acb _

/-- 2. s. 48.1(4): late-filed election penalty is always non-negative for non-negative months. -/
theorem s48p1_4_nonneg (proceeds acb months : Amount) (hm : 0 ≤ months.num) :
    ale ⟨0, 1⟩ (evalExpr [("proceeds", proceeds), ("acb", acb), ("months", months)]
      (rule_ITA_48p1_4.formula.getD (Expr.lit ⟨0, 1⟩))) := by
  simp only [rule_ITA_48p1_4, Option.getD, evalExpr, lookupAmount, beq_self_eq_true, ite_true]
  apply min_nonneg
  · exact mul_nonneg_num (mul_nonneg_num (by decide) (excess_nonneg_num proceeds acb)) hm
  · exact mul_nonneg_num (by decide) hm

/-- 3. s. 48.1(4): late-filed election penalty never exceeds $100 * months. -/
theorem s48p1_4_le_cap (proceeds acb months : Amount) :
    ale (evalExpr [("proceeds", proceeds), ("acb", acb), ("months", months)]
      (rule_ITA_48p1_4.formula.getD (Expr.lit ⟨0, 1⟩))) (amountMul ⟨100, 1⟩ months) := by
  simp only [rule_ITA_48p1_4, Option.getD, evalExpr, lookupAmount, beq_self_eq_true, ite_true]
  exact min_le_right _ _

/-- 4. s. 49(3): call option vendor proceeds are non-negative when inputs are non-negative. -/
theorem s49_3_nonneg (po oc : Amount) (hpo : 0 ≤ po.num) (hoc : 0 ≤ oc.num) :
    ale ⟨0, 1⟩ (evalExpr [("proceeds_otherwise", po), ("option_consideration", oc)]
      (rule_ITA_49_3.formula.getD (Expr.lit ⟨0, 1⟩))) := by
  simp only [rule_ITA_49_3, Option.getD, evalExpr, lookupAmount, beq_self_eq_true, ite_true]
  exact add_nonneg hpo hoc

/-- 5. s. 49(3.1): put option vendor proceeds are non-negative when proceeds_otherwise >= option_acb. -/
theorem s49_3p1_nonneg (po oa : Amount) (h : ale oa po) :
    ale ⟨0, 1⟩ (evalExpr [("proceeds_otherwise", po), ("option_acb", oa)]
      (rule_ITA_49_3p1.formula.getD (Expr.lit ⟨0, 1⟩))) := by
  have hne : ("proceeds_otherwise" == "option_acb") = false := by decide
  simp only [rule_ITA_49_3p1, Option.getD, evalExpr, lookupAmount, beq_self_eq_true, ite_true,
    hne, Bool.false_eq_true, ite_false]
  unfold amountSub ale at *
  simp only [Int.zero_mul, Int.ofNat_one, Int.mul_one]
  exact Int.sub_nonneg.mpr h

/-- 6. s. 50(2): PUP bad debt deemed proceeds are always non-negative. -/
theorem s50_2_nonneg (acb gain : Amount) :
    ale ⟨0, 1⟩ (evalExpr [("acb", acb), ("pup_gain", gain)]
      (rule_ITA_50_2.formula.getD (Expr.lit ⟨0, 1⟩))) := by
  simp only [rule_ITA_50_2, Option.getD, evalExpr, lookupAmount, beq_self_eq_true, ite_true]
  exact excess_nonneg acb gain

/-- 7. s. 51(2): convertible property gift-portion deemed proceeds never exceed FMV. -/
theorem s51_2_le_fmv (acb gift fmv : Amount) :
    ale (evalExpr [("acb", acb), ("gift_portion", gift), ("fmv", fmv)]
      (rule_ITA_51_2.formula.getD (Expr.lit ⟨0, 1⟩))) fmv := by
  simp only [rule_ITA_51_2, Option.getD, evalExpr, lookupAmount, beq_self_eq_true, ite_true]
  exact min_le_right _ fmv

/-- 8. s. 51(2): convertible property gift-portion deemed proceeds never exceed acb + gift. -/
theorem s51_2_le_acb_plus_gift (acb gift fmv : Amount) :
    ale (evalExpr [("acb", acb), ("gift_portion", gift), ("fmv", fmv)]
      (rule_ITA_51_2.formula.getD (Expr.lit ⟨0, 1⟩))) (amountAdd acb gift) := by
  simp only [rule_ITA_51_2, Option.getD, evalExpr, lookupAmount, beq_self_eq_true, ite_true]
  exact min_le_left _ fmv

/-- 9. s. 52(1): cost with income inclusion is non-negative when inputs are non-negative. -/
theorem s52_1_nonneg (c inc : Amount) (hc : 0 ≤ c.num) (hi : 0 ≤ inc.num) :
    ale ⟨0, 1⟩ (evalExpr [("cost_otherwise", c), ("income_included", inc)]
      (rule_ITA_52_1.formula.getD (Expr.lit ⟨0, 1⟩))) := by
  simp only [rule_ITA_52_1, Option.getD, evalExpr, lookupAmount, beq_self_eq_true, ite_true]
  exact add_nonneg hc hi

/-- 10. s. 52(7): subsidiary share cost never exceeds PUC increase. -/
theorem s52_7_le_puc (c puc : Amount) :
    ale (evalExpr [("cost_otherwise", c), ("puc_increase", puc)]
      (rule_ITA_52_7.formula.getD (Expr.lit ⟨0, 1⟩))) puc := by
  simp only [rule_ITA_52_7, Option.getD, evalExpr, lookupAmount, beq_self_eq_true, ite_true]
  exact min_le_right c puc

/-- 11. s. 53(1.1): deemed contribution of capital is always non-negative. -/
theorem s53_1p1_nonneg (agreed fmv : Amount) :
    ale ⟨0, 1⟩ (evalExpr [("agreed_amount", agreed), ("fmv_consideration", fmv)]
      (rule_ITA_53_1p1.formula.getD (Expr.lit ⟨0, 1⟩))) := by
  simp only [rule_ITA_53_1p1, Option.getD, evalExpr, lookupAmount, beq_self_eq_true, ite_true]
  exact excess_nonneg agreed fmv

/-- 12. s. 53(2.1): maximum government-assistance ACB reduction never exceeds ACB without s. 53(2)(s). -/
theorem s53_2p1_le_acb (acb asst : Amount) :
    ale (evalExpr [("acb_without_s", acb), ("assistance_received", asst)]
      (rule_ITA_53_2p1.formula.getD (Expr.lit ⟨0, 1⟩))) acb := by
  simp only [rule_ITA_53_2p1, Option.getD, evalExpr, lookupAmount, beq_self_eq_true, ite_true]
  exact min_le_left acb asst

/-- 13. s. 53(4): rollover g.1 recomputation amount is always non-negative. -/
theorem s53_4_nonneg (g1 gain : Amount) :
    ale ⟨0, 1⟩ (evalExpr [("g1_deductions", g1), ("vendor_capital_gain", gain)]
      (rule_ITA_53_4.formula.getD (Expr.lit ⟨0, 1⟩))) := by
  simp only [rule_ITA_53_4, Option.getD, evalExpr, lookupAmount, beq_self_eq_true, ite_true]
  exact excess_nonneg g1 gain

/-- 14. s. 53(5): non-arm's-length transfer g.1 recomputation amount is always non-negative. -/
theorem s53_5_nonneg (g1 gain : Amount) :
    ale ⟨0, 1⟩ (evalExpr [("g1_deductions", g1), ("vendor_capital_gain", gain)]
      (rule_ITA_53_5.formula.getD (Expr.lit ⟨0, 1⟩))) := by
  simp only [rule_ITA_53_5, Option.getD, evalExpr, lookupAmount, beq_self_eq_true, ite_true]
  exact excess_nonneg g1 gain

end CaLaw.Rules.CapitalGainsAcbProperties
