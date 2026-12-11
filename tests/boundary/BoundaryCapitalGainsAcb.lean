/-
  Boundary test suite for CaLaw.Rules.CapitalGainsAcb (block ita-capital-gains-acb,
  Income Tax Act I-3.3 ss. 45, 46(2)-(4), 47-53).
  24 kernel-checked boundary theorems over all 12 typed formulas.
-/
import CaLaw.Rules
import CaLaw.Rules.CapitalGainsAcb

namespace BoundaryCapitalGainsAcb

open CaLaw.Rules
open CaLaw.Rules.CapitalGainsAcb

-- 1-2. s. 48.1(1): SBC going public election proceeds = max(acb, min(fmv, designated))
theorem boundary_48p1_1_equal_bounds :
    amountEq (evalExpr [("acb", ⟨50000, 1⟩), ("fmv", ⟨50000, 1⟩), ("designated", ⟨50000, 1⟩)]
      (rule_ITA_48p1_1.formula.getD (Expr.lit ⟨0, 1⟩))) ⟨50000, 1⟩ = true := by decide

theorem boundary_48p1_1_fmv_below_acb :
    amountEq (evalExpr [("acb", ⟨50000, 1⟩), ("fmv", ⟨30000, 1⟩), ("designated", ⟨40000, 1⟩)]
      (rule_ITA_48p1_1.formula.getD (Expr.lit ⟨0, 1⟩))) ⟨50000, 1⟩ = true := by decide

-- 3-4. s. 48.1(4): late-filed election penalty = min((1/400)*excess(proceeds, acb)*months, 100*months)
theorem boundary_48p1_4_zero_months :
    amountEq (evalExpr [("proceeds", ⟨100000, 1⟩), ("acb", ⟨10000, 1⟩), ("months", ⟨0, 1⟩)]
      (rule_ITA_48p1_4.formula.getD (Expr.lit ⟨0, 1⟩))) ⟨0, 1⟩ = true := by decide

theorem boundary_48p1_4_exact_cap_crossover :
    amountEq (evalExpr [("proceeds", ⟨50000, 1⟩), ("acb", ⟨10000, 1⟩), ("months", ⟨1, 1⟩)]
      (rule_ITA_48p1_4.formula.getD (Expr.lit ⟨0, 1⟩))) ⟨100, 1⟩ = true := by decide

-- 5-6. s. 49(3): call option exercised vendor proceeds = proceeds_otherwise + option_consideration
theorem boundary_49_3_zero_consideration :
    amountEq (evalExpr [("proceeds_otherwise", ⟨75000, 1⟩), ("option_consideration", ⟨0, 1⟩)]
      (rule_ITA_49_3.formula.getD (Expr.lit ⟨0, 1⟩))) ⟨75000, 1⟩ = true := by decide

theorem boundary_49_3_zero_proceeds :
    amountEq (evalExpr [("proceeds_otherwise", ⟨0, 1⟩), ("option_consideration", ⟨2500, 1⟩)]
      (rule_ITA_49_3.formula.getD (Expr.lit ⟨0, 1⟩))) ⟨2500, 1⟩ = true := by decide

-- 7-8. s. 49(3.1): put option exercised vendor proceeds = proceeds_otherwise - option_acb
theorem boundary_49_3p1_zero_option_acb :
    amountEq (evalExpr [("proceeds_otherwise", ⟨60000, 1⟩), ("option_acb", ⟨0, 1⟩)]
      (rule_ITA_49_3p1.formula.getD (Expr.lit ⟨0, 1⟩))) ⟨60000, 1⟩ = true := by decide

theorem boundary_49_3p1_equal_option_acb :
    amountEq (evalExpr [("proceeds_otherwise", ⟨5000, 1⟩), ("option_acb", ⟨5000, 1⟩)]
      (rule_ITA_49_3p1.formula.getD (Expr.lit ⟨0, 1⟩))) ⟨0, 1⟩ = true := by decide

-- 9-10. s. 50(2): PUP bad debt deemed proceeds = excess(acb, pup_gain)
theorem boundary_50_2_gain_exceeds_acb :
    amountEq (evalExpr [("acb", ⟨5000, 1⟩), ("pup_gain", ⟨9000, 1⟩)]
      (rule_ITA_50_2.formula.getD (Expr.lit ⟨0, 1⟩))) ⟨0, 1⟩ = true := by decide

theorem boundary_50_2_zero_gain :
    amountEq (evalExpr [("acb", ⟨5000, 1⟩), ("pup_gain", ⟨0, 1⟩)]
      (rule_ITA_50_2.formula.getD (Expr.lit ⟨0, 1⟩))) ⟨5000, 1⟩ = true := by decide

-- 11-12. s. 51(2): convertible property gift benefit deemed proceeds = min(acb + gift_portion, fmv)
theorem boundary_51_2_zero_gift :
    amountEq (evalExpr [("acb", ⟨25000, 1⟩), ("gift_portion", ⟨0, 1⟩), ("fmv", ⟨80000, 1⟩)]
      (rule_ITA_51_2.formula.getD (Expr.lit ⟨0, 1⟩))) ⟨25000, 1⟩ = true := by decide

theorem boundary_51_2_exact_fmv_match :
    amountEq (evalExpr [("acb", ⟨25000, 1⟩), ("gift_portion", ⟨55000, 1⟩), ("fmv", ⟨80000, 1⟩)]
      (rule_ITA_51_2.formula.getD (Expr.lit ⟨0, 1⟩))) ⟨80000, 1⟩ = true := by decide

-- 13-14. s. 52(1): income inclusion added to cost = cost_otherwise + income_included
theorem boundary_52_1_zero_inclusion :
    amountEq (evalExpr [("cost_otherwise", ⟨12000, 1⟩), ("income_included", ⟨0, 1⟩)]
      (rule_ITA_52_1.formula.getD (Expr.lit ⟨0, 1⟩))) ⟨12000, 1⟩ = true := by decide

theorem boundary_52_1_zero_base_cost :
    amountEq (evalExpr [("cost_otherwise", ⟨0, 1⟩), ("income_included", ⟨8500, 1⟩)]
      (rule_ITA_52_1.formula.getD (Expr.lit ⟨0, 1⟩))) ⟨8500, 1⟩ = true := by decide

-- 15-16. s. 52(7): subsidiary share cost = min(cost_otherwise, puc_increase)
theorem boundary_52_7_zero_puc :
    amountEq (evalExpr [("cost_otherwise", ⟨40000, 1⟩), ("puc_increase", ⟨0, 1⟩)]
      (rule_ITA_52_7.formula.getD (Expr.lit ⟨0, 1⟩))) ⟨0, 1⟩ = true := by decide

theorem boundary_52_7_cost_below_puc :
    amountEq (evalExpr [("cost_otherwise", ⟨35000, 1⟩), ("puc_increase", ⟨90000, 1⟩)]
      (rule_ITA_52_7.formula.getD (Expr.lit ⟨0, 1⟩))) ⟨35000, 1⟩ = true := by decide

-- 17-18. s. 53(1.1): deemed capital contribution = excess(agreed_amount, fmv_consideration)
theorem boundary_53_1p1_fmv_exceeds_agreed :
    amountEq (evalExpr [("agreed_amount", ⟨10000, 1⟩), ("fmv_consideration", ⟨15000, 1⟩)]
      (rule_ITA_53_1p1.formula.getD (Expr.lit ⟨0, 1⟩))) ⟨0, 1⟩ = true := by decide

theorem boundary_53_1p1_positive_excess :
    amountEq (evalExpr [("agreed_amount", ⟨30000, 1⟩), ("fmv_consideration", ⟨12000, 1⟩)]
      (rule_ITA_53_1p1.formula.getD (Expr.lit ⟨0, 1⟩))) ⟨18000, 1⟩ = true := by decide

-- 19-20. s. 53(2.1): max government-assistance ACB reduction = min(acb_without_s, assistance_received)
theorem boundary_53_2p1_zero_assistance :
    amountEq (evalExpr [("acb_without_s", ⟨40000, 1⟩), ("assistance_received", ⟨0, 1⟩)]
      (rule_ITA_53_2p1.formula.getD (Expr.lit ⟨0, 1⟩))) ⟨0, 1⟩ = true := by decide

theorem boundary_53_2p1_assistance_below_acb :
    amountEq (evalExpr [("acb_without_s", ⟨40000, 1⟩), ("assistance_received", ⟨12000, 1⟩)]
      (rule_ITA_53_2p1.formula.getD (Expr.lit ⟨0, 1⟩))) ⟨12000, 1⟩ = true := by decide

-- 21-22. s. 53(4): rollover g.1 recomputation = excess(g1_deductions, vendor_capital_gain)
theorem boundary_53_4_gain_exceeds_g1 :
    amountEq (evalExpr [("g1_deductions", ⟨10000, 1⟩), ("vendor_capital_gain", ⟨25000, 1⟩)]
      (rule_ITA_53_4.formula.getD (Expr.lit ⟨0, 1⟩))) ⟨0, 1⟩ = true := by decide

theorem boundary_53_4_zero_gain :
    amountEq (evalExpr [("g1_deductions", ⟨10000, 1⟩), ("vendor_capital_gain", ⟨0, 1⟩)]
      (rule_ITA_53_4.formula.getD (Expr.lit ⟨0, 1⟩))) ⟨10000, 1⟩ = true := by decide

-- 23-24. s. 53(5): non-arm's-length transfer g.1 recomputation = excess(g1_deductions, vendor_capital_gain)
theorem boundary_53_5_equal_amounts :
    amountEq (evalExpr [("g1_deductions", ⟨14000, 1⟩), ("vendor_capital_gain", ⟨14000, 1⟩)]
      (rule_ITA_53_5.formula.getD (Expr.lit ⟨0, 1⟩))) ⟨0, 1⟩ = true := by decide

theorem boundary_53_5_positive_excess :
    amountEq (evalExpr [("g1_deductions", ⟨20000, 1⟩), ("vendor_capital_gain", ⟨6000, 1⟩)]
      (rule_ITA_53_5.formula.getD (Expr.lit ⟨0, 1⟩))) ⟨14000, 1⟩ = true := by decide

end BoundaryCapitalGainsAcb
