import CaLaw.Rules.CapitalGainsDefinitions
import CaLaw.Rules.Properties

/-!
# CaLaw.Rules.CapitalGainsDefinitionsProperties: full-range properties for
Income Tax Act (I-3.3) block `ita-capital-gains-definitions`

Proves full-range algebraic properties over all `Amount` inputs for the typed
formulas in `CaLaw.Rules.CapitalGainsDefinitions`:

1. `ita5522` (s. 55(2.2), stock dividend amount = `greater pucIncrease stockDividendFmv`):
   - At least the paid-up capital increase (`stockDiv_ge_puc`).
   - At least the stock dividend fair market value (`stockDiv_ge_fmv`).
2. `ita5523A` (s. 55(2.3)(a), stock dividend safe-income portion = `lesser stockDividendAmount safeIncome`):
   - Never exceeds the stock dividend amount (`stockDivSafe_le_div`).
   - Never exceeds available safe income (`stockDivSafe_le_safe`).
3. `ita555D` (s. 55(5)(d), foreign affiliate safe income = `lesser taxFreeSurplusBalance affiliateSharesFmv`):
   - Never exceeds the tax-free surplus balance (`faSafe_le_surplus`).
   - Never exceeds the FMV of all issued shares (`faSafe_le_fmv`).
4. `ita555FI` and `ita555FIi` (s. 55(5)(f)(i)–(ii), automatic safe-income / excess dividend split):
   - Safe-income separate dividend never exceeds `taxablePart` (`sepSafe_le_taxable`)
     or `safeIncome` (`sepSafe_le_safe`).
   - Excess separate dividend is never negative (`sepExcess_floor`).
   - Excess separate dividend is nil when `taxablePart ≤ safeIncome` (`sepExcess_nil_when_covered`).

Limits recorded:
- `ita54Et` (`A - B`) and `ita555B` (`baseIncome + ...`) carry unconstrained
  subtraction / signed base income without a statutory zero floor; `ita5525`
  adds a nonnegative excess to `shareFmvBefore`. Their arithmetic is verified
  by golden and boundary theorems.
-/

namespace CaLaw.Rules.CapitalGainsDefinitions

open CaLaw.Rules

def ruleFormula (r : Rule) : Expr :=
  r.formula.getD (Expr.lit (Amount.ofInt 0))

def evalStockDiv (puc fmv : Amount) : Amount :=
  evalExpr [("pucIncrease", puc), ("stockDividendFmv", fmv)] (ruleFormula ita5522)

def evalStockDivSafe (divAmt safe : Amount) : Amount :=
  evalExpr [("stockDividendAmount", divAmt), ("safeIncome", safe)] (ruleFormula ita5523A)

def evalFaSafe (surplus fmv : Amount) : Amount :=
  evalExpr [("taxFreeSurplusBalance", surplus), ("affiliateSharesFmv", fmv)] (ruleFormula ita555D)

def evalSepSafe (taxable safe : Amount) : Amount :=
  evalExpr [("taxablePart", taxable), ("safeIncome", safe)] (ruleFormula ita555FI)

def evalSepExcess (taxable safe : Amount) : Amount :=
  evalExpr [("taxablePart", taxable), ("safeIncome", safe)] (ruleFormula ita555FIi)

theorem evalStockDiv_eq (puc fmv : Amount) :
    evalStockDiv puc fmv = amountMax puc fmv := by
  simp [evalStockDiv, ruleFormula, ita5522, evalExpr, lookupAmount]

theorem stockDiv_ge_puc (puc fmv : Amount) :
    ale puc (evalStockDiv puc fmv) := by
  rw [evalStockDiv_eq]
  by_cases h : amountLe puc fmv = true
  · rw [max_eq_right_of_le h]; exact (le_iff puc fmv).mp h
  · rw [max_eq_left_of_not_le h]; exact ale_refl puc

theorem stockDiv_ge_fmv (puc fmv : Amount) :
    ale fmv (evalStockDiv puc fmv) := by
  rw [evalStockDiv_eq]
  by_cases h : amountLe puc fmv = true
  · rw [max_eq_right_of_le h]; exact ale_refl fmv
  · rw [max_eq_left_of_not_le h]
    have hnot : ¬ ale puc fmv := fun ha => h ((le_iff puc fmv).mpr ha)
    exact Int.le_of_lt (lt_of_not_ale hnot)

theorem evalStockDivSafe_eq (divAmt safe : Amount) :
    evalStockDivSafe divAmt safe = amountMin divAmt safe := by
  simp [evalStockDivSafe, ruleFormula, ita5523A, evalExpr, lookupAmount]

theorem stockDivSafe_le_div (divAmt safe : Amount) :
    ale (evalStockDivSafe divAmt safe) divAmt := by
  rw [evalStockDivSafe_eq]
  exact min_le_left

theorem stockDivSafe_le_safe (divAmt safe : Amount) :
    ale (evalStockDivSafe divAmt safe) safe := by
  rw [evalStockDivSafe_eq]
  exact min_le_right

theorem evalFaSafe_eq (surplus fmv : Amount) :
    evalFaSafe surplus fmv = amountMin surplus fmv := by
  simp [evalFaSafe, ruleFormula, ita555D, evalExpr, lookupAmount]

theorem faSafe_le_surplus (surplus fmv : Amount) :
    ale (evalFaSafe surplus fmv) surplus := by
  rw [evalFaSafe_eq]
  exact min_le_left

theorem faSafe_le_fmv (surplus fmv : Amount) :
    ale (evalFaSafe surplus fmv) fmv := by
  rw [evalFaSafe_eq]
  exact min_le_right

theorem evalSepSafe_eq (taxable safe : Amount) :
    evalSepSafe taxable safe = amountMin taxable safe := by
  simp [evalSepSafe, ruleFormula, ita555FI, evalExpr, lookupAmount]

theorem sepSafe_le_taxable (taxable safe : Amount) :
    ale (evalSepSafe taxable safe) taxable := by
  rw [evalSepSafe_eq]
  exact min_le_left

theorem sepSafe_le_safe (taxable safe : Amount) :
    ale (evalSepSafe taxable safe) safe := by
  rw [evalSepSafe_eq]
  exact min_le_right

theorem evalSepExcess_eq (taxable safe : Amount) :
    evalSepExcess taxable safe = amountExcess taxable (amountMin taxable safe) := by
  simp [evalSepExcess, ruleFormula, ita555FIi, evalExpr, lookupAmount]

theorem sepExcess_floor (safe : Amount) : Floor (fun taxable => evalSepExcess taxable safe) := by
  intro taxable
  simp only [evalSepExcess_eq]
  exact excess_nonneg

theorem sepExcess_nil_when_covered {taxable safe : Amount} (h : ale taxable safe) :
    amountEq (evalSepExcess taxable safe) (Amount.ofInt 0) = true := by
  rw [evalSepExcess_eq]
  have hle : amountLe taxable safe = true := (le_iff taxable safe).mpr h
  rw [min_eq_left_of_le hle]
  exact excess_eq_zero (ale_refl taxable)

end CaLaw.Rules.CapitalGainsDefinitions
