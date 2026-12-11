/-
  CaLaw.Rules.CapitalGainsAcb — rendered from tools/rules_ita-capital-gains-acb.py.
  DO NOT EDIT BY HAND. Re-run: python3 tools/rules_ita-capital-gains-acb.py

  Block: ita-capital-gains-acb (Income Tax Act, I-3.3: change in use and
  adjusted cost base, ss. 45, 46(2)-(4), 47-53).
  Claim issue #152. Statement hash: none (newly split sub-block of ita-capital-gains).
-/
import CaLaw.Rules

set_option maxRecDepth 8192
set_option maxHeartbeats 0

namespace CaLaw.Rules.CapitalGainsAcb

open CaLaw.Rules

def sectionLabels : List String := ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "10.1", "11", "12", "12.1", "12.2", "12.3", "12.4", "12.5", "12.6", "12.7", "13", "14", "15", "15.1", "15.2", "16", "16.1", "17", "17.1", "18", "18.1", "18.2", "18.21", "18.3", "18.4", "19", "19.01", "19.1", "20", "20.01", "20.1", "20.2", "20.3", "20.4", "21", "22", "23", "24", "24.1", "25", "26", "27", "27.1", "28", "29", "30", "31", "32", "32.1", "33.1", "34", "34.1", "34.2", "34.3", "35", "36", "37", "37.1", "37.2", "37.3", "38", "38.1", "38.2", "39", "39.1", "40", "41", "42", "43", "43.1", "44", "44.1", "45", "46", "47", "47.1", "48", "48.1", "49", "49.1", "50", "51", "51.1", "52", "53", "54", "54.1", "54.2", "55", "56", "56.1", "56.2", "56.3", "56.4", "57", "58", "59", "59.1", "60", "60.001", "60.01", "60.011", "60.02", "60.021", "60.022", "60.03", "60.1", "60.11", "60.2", "61", "61.1", "61.2", "61.3", "61.4", "62", "63", "64", "64.01", "64.1", "65", "66", "66.1", "66.2", "66.21", "66.3", "66.4", "66.5", "66.6", "66.7", "66.8", "67", "67.1", "67.2", "67.3", "67.4", "67.41", "67.5", "67.6", "67.7", "68", "69", "70", "72", "73", "74.1", "74.2", "74.3", "74.4", "74.5", "75", "75.1", "75.2", "76", "76.1", "77", "78", "79", "79.1", "80", "80.01", "80.02", "80.03", "80.04", "80.1", "80.2", "80.3", "80.4", "80.5", "80.6", "81", "82", "83", "84", "84.1", "84.2", "85", "85.1", "86", "86.1", "87", "88", "88.1", "89", "90", "91", "92", "93", "93.1", "93.2", "93.3", "93.4", "94", "94.1", "94.2", "95", "96", "97", "98", "98.1", "98.2", "99", "100", "101", "102", "103", "104", "105", "106", "107", "107.1", "107.2", "107.3", "107.4", "108", "110", "110.1", "110.2", "110.4", "110.5", "110.6", "110.61", "110.62", "110.7", "111", "111.1", "112", "113", "114", "114.1", "114.2", "115", "115.1", "115.2", "116", "117", "117.1", "118", "118.01", "118.02", "118.03", "118.031", "118.04", "118.041", "118.05", "118.06", "118.07", "118.1", "118.2", "118.3", "118.4", "118.5", "118.6", "118.61", "118.62", "118.7", "118.8", "118.81", "118.9", "118.91", "118.92", "118.93", "118.94", "118.95", "119", "119.1", "120", "120.1", "120.2", "120.3", "120.31", "120.4", "121", "122", "122.1", "122.2", "122.3", "122.5", "122.51", "122.6", "122.61", "122.62", "122.63", "122.64", "122.7", "122.71", "122.72", "122.8", "122.9", "122.91", "122.92", "122.93", "123", "123.1", "123.2", "123.3", "123.4", "123.5", "123.6", "124", "125", "125.1", "125.11", "125.2", "125.21", "125.3", "125.4", "125.5", "125.6", "125.7", "126", "126.1", "127", "127.1", "127.2", "127.3", "127.4", "127.41", "127.42", "127.421", "127.43", "127.44", "127.45", "127.46", "127.47", "127.48", "127.49", "127.491", "127.5", "127.51", "127.52", "127.53", "127.531", "127.54", "127.55", "128", "128.1", "128.2", "128.3", "129", "130", "130.1", "131", "132", "132.1", "132.11", "132.2", "133", "134", "134.1", "134.2", "135", "135.1", "135.2", "136", "137", "137.1", "137.2", "138", "138.1", "138.2", "139", "139.1", "139.2", "140", "141", "141.1", "142", "142.1", "142.2", "142.3", "142.4", "142.5", "142.51", "142.6", "142.7", "143", "143.1", "143.2", "143.3", "143.4", "144", "144.1", "145", "146", "146.01", "146.02", "146.1", "146.2", "146.3", "146.4", "146.5", "146.6", "147", "147.1", "147.2", "147.3", "147.4", "147.5", "148", "148.1", "149", "149.01", "149.1", "149.2", "150", "150.1", "151", "152", "153", "154", "155", "156", "156.1", "157", "157.1", "158", "159", "160", "160.01", "160.1", "160.2", "160.21", "160.3", "160.4", "160.5", "161", "161.1", "161.2", "161.3", "161.4", "162", "163", "163.1", "163.2", "163.3", "164", "164.1", "165", "166", "166.1", "166.2", "167", "168", "168.1", "169", "170", "171", "172", "173", "174", "175", "176", "179", "179.1", "180", "180.01", "180.1", "180.2", "181", "181.1", "181.2", "181.3", "181.4", "181.5", "181.6", "181.7", "181.71", "181.8", "181.9", "182", "183", "183.1", "183.2", "183.3", "183.4", "184", "185", "185.1", "185.2", "186", "186.1", "186.2", "187", "187.1", "187.2", "187.3", "187.4", "187.5", "187.6", "187.61", "187.7", "188", "188.1", "188.2", "189", "190", "190.1", "190.11", "190.12", "190.13", "190.14", "190.15", "190.16", "190.17", "190.2", "190.21", "190.211", "190.22", "190.23", "190.24", "191", "191.1", "191.2", "191.3", "191.4", "191.5", "191.6", "192", "193", "194", "195", "196", "197", "198", "199", "200", "201", "202", "203", "204", "204.1", "204.2", "204.3", "204.4", "204.5", "204.6", "204.7", "204.8", "204.81", "204.82", "204.83", "204.84", "204.841", "204.85", "204.86", "204.87", "204.9", "204.91", "204.92", "204.93", "204.94", "205", "206", "206.1", "206.2", "206.3", "206.4", "207", "207.01", "207.02", "207.021", "207.022", "207.03", "207.04", "207.05", "207.06", "207.061", "207.062", "207.07", "207.1", "207.2", "207.3", "207.31", "207.4", "207.5", "207.6", "207.61", "207.62", "207.63", "207.64", "207.65", "207.7", "207.71", "207.8", "207.9", "208", "209", "210", "210.1", "210.2", "210.3", "211", "211.1", "211.2", "211.3", "211.4", "211.5", "211.6", "211.7", "211.8", "211.81", "211.82", "211.9", "211.91", "211.92", "211.93", "211.94", "211.95", "212", "212.1", "212.2", "212.3", "213", "214", "215", "216", "216.1", "217", "218", "218.1", "218.2", "218.3", "219", "219.1", "219.2", "219.3", "220", "221", "221.01", "221.1", "221.2", "222", "222.1", "223", "223.1", "224", "224.1", "224.2", "224.3", "225", "225.1", "225.2", "226", "227", "227.1", "228", "229.1", "230", "230.1", "231", "231.1", "231.2", "231.3", "231.31", "231.32", "231.4", "231.5", "231.6", "231.7", "231.8", "232", "233", "233.1", "233.2", "233.3", "233.4", "233.5", "233.6", "233.7", "233.8", "234", "235", "236", "237", "237.1", "237.2", "237.3", "237.4", "237.5", "238", "239", "239.1", "240", "241", "242", "243", "244", "244.1", "244.2", "244.3", "244.4", "244.5", "244.6", "244.7", "245", "246", "247", "248", "249", "249.1", "250", "250.1", "251", "251.1", "251.2", "252", "252.1", "253", "253.1", "254", "255", "256", "256.1", "257", "258", "259", "260", "261", "262", "263", "264", "265", "266", "267", "268", "269", "270", "271", "272", "273", "274", "275", "276", "277", "278", "279", "280", "281", "282", "283", "284", "285", "286", "287", "288", "289", "290", "291", "292", "293", "294", "295"]

def definitionIds : List String := ["ITA-45-1", "ITA-46-2", "ITA-46-3", "ITA-46-4", "ITA-47-1", "ITA-47-2", "ITA-47.1", "ITA-48.1-1", "ITA-49-1", "ITA-49-2", "ITA-49-2.1", "ITA-49-3", "ITA-49-3.01", "ITA-49-3.1", "ITA-49-5", "ITA-50-1.1", "ITA-50-2", "ITA-50-3", "ITA-51-1", "ITA-51-2", "ITA-51-3", "ITA-51.1", "ITA-52-1", "ITA-52-2", "ITA-52-3", "ITA-52-4", "ITA-52-7", "ITA-52-8", "ITA-53-1", "ITA-53-1.1", "ITA-53-1.2", "ITA-53-2", "ITA-53-4", "ITA-53-5", "ITA-53-6"]
def rule_ITA_45_1 : Rule := {
  id := "ITA-45-1"
  provision := "45(1)"
  sectionLabel := "45"
  kind := .definition
  actor := "taxpayer"
  statement := "For Subdivision c, a complete change in use of property between income-producing and other purposes deems a disposition and immediate reacquisition at fair market value (45(1)(a)); regular mixed use from acquisition allocates cost and proceeds proportionally (45(1)(b)); a subsequent change in the proportion of non-income use deems a proportional FMV disposition and reacquisition (45(1)(c)); and for a non-resident, 'gaining or producing income' means from a source in Canada (45(1)(d)). Marked debt: proportional-ratio formulas in (b) and (c) have variable denominators."
  conditions := ["Taxpayer changes use of property between gaining or producing income and another purpose, or regularly uses property for both purposes", "For a non-resident taxpayer, 'gaining or producing income' is read as from a source in Canada (s. 45(1)(d))", "Marked debt: prose conditions and variable-denominator use-proportion formulas"]
  overrides := [{ kind := .deeming, target := "45(1)", targetEncoded := true, words := "the taxpayer shall be deemed to have", note := "Deems FMV disposition and immediate reacquisition on change in use or proportional change" }]
  quote := "where a taxpayer, (i) having acquired property for some other purpose, has commenced at a later time to use it for the purpose of gaining or producing income, or (ii) having acquired property for the purpose of gaining or producing income, has commenced at a later time to use it for some other purpose, the taxpayer shall be deemed to have (iii) disposed of it at that later time for proceeds equal to its fair market value at that later time, and (iv) immediately thereafter reacquired it at a cost equal to that fair market value"
  formula := none
  amounts := []
  defLinks := []
}

def rule_ITA_45_2 : Rule := {
  id := "ITA-45-2"
  provision := "45(2)"
  sectionLabel := "45"
  kind := .permission
  actor := "taxpayer"
  statement := "A taxpayer may elect in their Part I return for a taxation year so that s. 45(1)(a)(i)/s. 13(7)(b) or s. 45(1)(c)(ii)/s. 13(7)(d)(i) does not deem a change to or increase in income-producing use; if later rescinded in a subsequent year's return, the change or increase is deemed to occur on the first day of that subsequent year."
  conditions := ["Taxpayer elects in respect of the property in their Part I return of income for the taxation year", "Subparagraph 45(1)(a)(i) or 45(1)(c)(ii) (or s. 13(7)(b) or (d)(i)) would otherwise apply", "Marked debt: prose conditions"]
  overrides := [{ kind := .deeming, target := "45(1)", targetEncoded := true, words := "the taxpayer is deemed not to have begun to use the property for the purpose of gaining or producing income", note := "Election overrides s. 45(1)(a)(i) and (c)(ii) deemed change in use until rescinded" }, { kind := .deeming, target := "45(1)", targetEncoded := true, words := "the taxpayer is deemed to have begun to use the property for the purpose of gaining or producing income on the first day of the subsequent taxation year", note := "Rescission under s. 45(2)(c) deems change or increase in use on first day of subsequent taxation year" }, { kind := .deeming, target := "13(7)(b)", targetEncoded := false, words := "if subparagraph (1)(a)(i) or paragraph 13(7)(b) would otherwise apply", note := "Also overrides s. 13(7)(b) in ita-cca" }, { kind := .deeming, target := "13(7)(d)(i)", targetEncoded := false, words := "if subparagraph (1)(c)(ii) or 13(7)(d)(i) would otherwise apply", note := "Also overrides s. 13(7)(d)(i) in ita-cca for partial change in use" }]
  quote := "For the purposes of this Subdivision and section 13, if a taxpayer elects in respect of any property of the taxpayer in the taxpayer’s return of income for a taxation year under this Part"
  formula := none
  amounts := []
  defLinks := ["ITA-45-1"]
}

def rule_ITA_45_3 : Rule := {
  id := "ITA-45-3"
  provision := "45(3)"
  sectionLabel := "45"
  kind := .permission
  actor := "taxpayer"
  statement := "Where income-producing property ceases in whole or in part to be used for that purpose and becomes or becomes part of the taxpayer's principal residence, s. 45(1)(a) and (c) do not apply if the taxpayer elects in writing by the earlier of 90 days after a Minister's demand and the filing-due date for the year of actual disposition."
  conditions := ["Property acquired in whole or in part for gaining or producing income ceases in whole or in part to be so used and becomes (or becomes part of) the taxpayer's principal residence", "Taxpayer notifies the Minister in writing on or before the earlier of 90 days after Minister's demand and filing-due date for year of actual disposition", "Not barred by s. 45(4) (CCA claimed after 1984)", "Marked debt: prose conditions"]
  overrides := [{ kind := .exception, target := "45(1)", targetEncoded := true, words := "paragraphs (1)(a) and (c) shall not apply to deem the taxpayer to have disposed of the property", note := "Defers s. 45(1)(a) and (c) deemed disposition on conversion to principal residence" }]
  quote := "paragraphs (1)(a) and (c) shall not apply to deem the taxpayer to have disposed of the property at that time and to have reacquired it immediately thereafter if the taxpayer so elects by notifying the Minister in writing on or before the earlier of"
  formula := none
  amounts := [("demand_days", ⟨90, 1⟩)]
  defLinks := ["ITA-45-1"]
}

def rule_ITA_45_4 : Rule := {
  id := "ITA-45-4"
  provision := "45(4)"
  sectionLabel := "45"
  kind := .applicationGate
  actor := "taxpayer"
  statement := "Notwithstanding s. 45(3), a s. 45(3) principal-residence change-in-use election is deemed not to have been made if any CCA deduction under regulations made under s. 20(1)(a) was allowed for any taxation year ending after 1984 and on or before the change in use to the taxpayer, their spouse or common-law partner, or a trust under which either is a beneficiary."
  conditions := ["Any deduction under s. 20(1)(a) regulations (CCA) was allowed in respect of the property", "Deduction was for a taxation year ending after 1984 and on or before the change in use", "Allowed to the taxpayer, spouse or common-law partner, or a trust under which either is a beneficiary", "Marked debt: prose conditions"]
  overrides := [{ kind := .notwithstanding, target := "45(3)", targetEncoded := true, words := "Notwithstanding subsection 45(3)", note := "Bars s. 45(3) election when post-1984 CCA was allowed" }, { kind := .deeming, target := "45(3)", targetEncoded := true, words := "an election described in that subsection shall be deemed not to have been made", note := "Nullifies s. 45(3) election" }]
  quote := "Notwithstanding subsection 45(3), an election described in that subsection shall be deemed not to have been made in respect of a change in use of property if any deduction in respect of the property has been allowed for any taxation year ending after 1984 and on or before the change in use under regulations made under paragraph 20(1)(a)"
  formula := none
  amounts := []
  defLinks := []
}

def rule_ITA_46_2 : Rule := {
  id := "ITA-46-2"
  provision := "46(2)"
  sectionLabel := "46"
  kind := .definition
  actor := "taxpayer"
  statement := "Where a taxpayer disposes of part of a personal-use property (other than excluded property gifted under s. 110.1(1) or s. 118.1(1)) and retains another part, the ACB and proceeds of the disposed part are each deemed to be at least that proportion of $1,000 that the part's ACB is of the whole property's ACB. Marked debt: proportional $1,000 floor has variable denominator (whole-property ACB)."
  conditions := ["Taxpayer disposes of part of a personal-use property and retains another part", "Not a part of an excluded property disposed of under s. 110.1(1) or s. 118.1(1) charitable/cultural/ecological gift definitions", "Marked debt: prose conditions and variable-denominator proportional $1,000 floor"]
  overrides := [{ kind := .exception, target := "110.1(1)", targetEncoded := false, words := "other than a part of an excluded property disposed of in circumstances to which subsection 110.1(1)", note := "Excludes charitable gifts of excluded property under s. 110.1(1)" }, { kind := .exception, target := "118.1(1)", targetEncoded := false, words := "in subsection 118.1(1), applies", note := "Excludes charitable, cultural, or ecological gifts of excluded property under s. 118.1(1)" }, { kind := .deeming, target := "46(2)", targetEncoded := true, words := "shall be deemed to be the greater of", note := "Deems proportional $1,000 floor for both ACB and proceeds of part disposed of" }]
  quote := "Where a taxpayer has disposed of part of a personal-use property (other than a part of an excluded property disposed of in circumstances to which subsection 110.1(1)"
  formula := none
  amounts := [("pup_floor_dollars", ⟨1000, 1⟩)]
  defLinks := []
}

def rule_ITA_46_3 : Rule := {
  id := "ITA-46-3"
  provision := "46(3)"
  sectionLabel := "46"
  kind := .definition
  actor := "taxpayer"
  statement := "Where personal-use properties ordinarily disposed of as a set are disposed of in multiple dispositions to one person or a non-arm's-length group and had total FMV over $1,000 immediately before the first disposition, they are deemed a single personal-use property and each disposition a part disposition."
  conditions := ["Personal-use properties would ordinarily be disposed of in one disposition as a set", "Disposed of by more than one disposition so all are acquired by one person or a non-arm's-length group", "Total FMV immediately before the first disposition exceeded $1,000", "Marked debt: prose conditions"]
  overrides := [{ kind := .deeming, target := "46(2)", targetEncoded := true, words := "the properties shall be deemed to be a single personal-use property and each such disposition shall be deemed to be a disposition of a part of that property", note := "Triggers s. 46(2) part-disposition proportional $1,000 floor instead of per-item $1,000 floors" }]
  quote := "the properties shall be deemed to be a single personal-use property and each such disposition shall be deemed to be a disposition of a part of that property"
  formula := none
  amounts := [("set_fmv_threshold_dollars", ⟨1000, 1⟩)]
  defLinks := ["ITA-46-2"]
}

def rule_ITA_46_4 : Rule := {
  id := "ITA-46-4"
  provision := "46(4)"
  sectionLabel := "46"
  kind := .definition
  actor := "taxpayer"
  statement := "Where a decrease in the FMV of personal-use property of a corporation, partnership, or trust causes a taxpayer's gain on disposing of a share or interest to become a loss or decrease, or a loss to increase, the taxpayer's gain or loss is deemed to be what it would have been without that decrease."
  conditions := ["It may reasonably be regarded that a decrease in FMV of personal-use property of a corporation, partnership, or trust reduced the taxpayer's gain or increased the taxpayer's loss on disposing of a share or interest", "Marked debt: prose conditions and counterfactual reasonableness standard"]
  overrides := [{ kind := .deeming, target := "46(4)", targetEncoded := true, words := "the amount of the gain or loss, as the case may be, shall be deemed to be the amount that it would have been but for the decrease.", note := "Anti-avoidance rule preventing conversion of non-deductible PUP losses into allowable share/interest capital losses" }]
  quote := "Where it may reasonably be regarded that, by reason of a decrease in the fair market value of any personal-use property of a corporation, partnership or trust"
  formula := none
  amounts := []
  defLinks := []
}

def rule_ITA_47_1 : Rule := {
  id := "ITA-47-1"
  provision := "47(1)"
  sectionLabel := "47"
  kind := .definition
  actor := "taxpayer"
  statement := "When a taxpayer owning post-1971 identical properties acquires one or more newly-acquired identical properties, previously-acquired properties are deemed disposed of at ACB (47(1)(a)), each identical property is deemed acquired at the weighted-average cost (total old ACBs + new cost divided by total count, 47(1)(b)), and each carries a proportional s. 53(2)(g.1) deduction A/B (47(1)(c)) paired with an offsetting add-back of the same amount A/B (47(1)(d)) to preserve debt-forgiveness tracking. Marked debt: variable-divisor averaging."
  conditions := ["Taxpayer owns one or more post-1971 identical properties and acquires one or more newly-acquired identical properties", "Not excluded by s. 47(3) (employee securities)", "Marked debt: prose conditions and variable-divisor weighted-average cost and A/B formulas"]
  overrides := [{ kind := .deeming, target := "47(1)", targetEncoded := true, words := "the taxpayer shall be deemed to have disposed of each such previously-acquired property immediately before the particular time for proceeds equal to its adjusted cost base", note := "Deems disposition of previously-acquired identical properties at ACB under s. 47(1)(a)" }, { kind := .deeming, target := "47(1)", targetEncoded := true, words := "the taxpayer shall be deemed to have acquired the identical property at the particular time at a cost equal to the quotient obtained", note := "Replaces individual lot cost with weighted-average ACB across identical properties under s. 47(1)(b)" }]
  quote := "the taxpayer shall be deemed to have acquired the identical property at the particular time at a cost equal to the quotient obtained when (i) the total of the adjusted cost bases to the taxpayer immediately before the particular time of the previously-acquired properties, and the cost to the taxpayer (determined without reference to this section) of the newly-acquired properties is divided by (ii) the number of the identical properties owned by the taxpayer immediately after the particular time"
  formula := none
  amounts := []
  defLinks := ["ITA-53-2"]
}

def rule_ITA_47_2 : Rule := {
  id := "ITA-47-2"
  provision := "47(2)"
  sectionLabel := "47"
  kind := .definition
  actor := "taxpayer"
  statement := "For s. 47(1), where identical properties are bonds, debentures, bills, notes, or similar obligations issued by a debtor, the divisor in s. 47(1)(b)(ii) is read as total principal amount of all such identical properties divided by the principal amount of the property."
  conditions := ["Group of identical properties under s. 47(1) consists of identical bonds, debentures, bills, notes, or similar obligations issued by a debtor", "Marked debt: prose conditions and principal-ratio variable divisor"]
  overrides := [{ kind := .deeming, target := "47(1)", targetEncoded := true, words := "subparagraph 47(1)(b)(ii) shall be read as follows", note := "Modifies s. 47(1)(b)(ii) count divisor to principal-amount ratio for identical debt obligations" }]
  quote := "For the purposes of subsection 47(1), where a group of identical properties referred to in that subsection is a group of identical bonds, debentures, bills, notes or similar obligations issued by a debtor, subparagraph 47(1)(b)(ii) shall be read as follows"
  formula := none
  amounts := []
  defLinks := ["ITA-47-1"]
}

def rule_ITA_47_3 : Rule := {
  id := "ITA-47-3"
  provision := "47(3)"
  sectionLabel := "47"
  kind := .exemption
  actor := "taxpayer"
  statement := "For s. 47(1), a security (s. 7(7)) acquired after February 27, 2000 is deemed not identical to any other security acquired by the taxpayer if acquired under ss. 7(1.1), (1.5), (8), or 147(10.1), or if it is a security to which s. 7(1.31) applies."
  conditions := ["Security within s. 7(7) acquired by taxpayer after February 27, 2000", "Acquired in circumstances to which s. 7(1.1), (1.5), (8), or 147(10.1) applies, or s. 7(1.31) applies", "Marked debt: prose conditions"]
  overrides := [{ kind := .deeming, target := "47(1)", targetEncoded := true, words := "is deemed not to be identical to any other security acquired by the taxpayer", note := "Carves employee-option and DPSP securities out of s. 47(1) identical-property averaging" }]
  quote := "For the purpose of subsection (1), a security (within the meaning assigned by subsection 7(7)) acquired by a taxpayer after February 27, 2000 is deemed not to be identical to any other security acquired by the taxpayer"
  formula := none
  amounts := []
  defLinks := ["ITA-47-1"]
}

def rule_ITA_47p1 : Rule := {
  id := "ITA-47.1"
  provision := "47.1"
  sectionLabel := "47.1"
  kind := .definition
  actor := "taxpayer"
  statement := "Transitional 1986 Indexed Security Investment Plan (ISIP) rules: s. 47.1(26.1) incorporates definitions from former ss. 47.1(1)-(26) of the 1952 Act (EN: as read July 1, 1986; FR: January 1, 1986 — bilingual divergence recorded); s. 47.1(27) deems 1986 capital losses where former s. 47.1(10)(f) applied on termination notwithstanding any other provision of the Act; and s. 47.1(28) deems ISIP securities disposed of and reacquired outside the Plan and put/call options closed out and rewritten outside the Plan on January 1, 1986 with nil 1986 indexed and unindexed gain or loss."
  conditions := ["Taxpayer owned indexed securities or outstanding put/call options under an Indexed Security Investment Plan on January 1, 1986, or had a pre-1986 termination to which former s. 47.1(10)(f) applied", "Marked debt: prose conditions and transitional proportionality formula A * B / C in s. 47.1(28)(a)"]
  overrides := [{ kind := .notwithstanding, target := "this Act", targetEncoded := false, words := "Notwithstanding any other provision of this Act", note := "s. 47.1(27) overrides other Act provisions for 1986 ISIP capital losses" }, { kind := .forGreaterCertainty, target := "47.1", targetEncoded := true, words := "for greater certainty, the taxpayer’s indexed gain or loss, as the case may be, for the 1986 taxation year from the Plan and unindexed gain or loss, as the case may be, for that year from the Plan shall be nil", note := "Clarifies nil 1986 ISIP gain/loss on termination transition" }]
  quote := "for greater certainty, the taxpayer’s indexed gain or loss, as the case may be, for the 1986 taxation year from the Plan and unindexed gain or loss, as the case may be, for that year from the Plan shall be nil"
  formula := none
  amounts := []
  defLinks := []
}

def rule_ITA_48p1_1 : Rule := {
  id := "ITA-48.1-1"
  provision := "48.1(1)"
  sectionLabel := "48.1"
  kind := .definition
  actor := "individual"
  statement := "Where an individual owns capital-property shares of a small business corporation that ceases to be an SBC because shares are listed on a designated stock exchange and elects in prescribed form, the individual is deemed (except for ss. 7, 35, 110(1)(d.1), 120.4(4)-(5)) to dispose of and immediately reacquire the share at proceeds/cost = max(acb, min(fmv, designated))."
  conditions := ["Individual owns capital property that is a share of a small business corporation", "Immediately after that time the corporation ceases to be an SBC because a class of its or another corporation's shares is listed on a designated stock exchange", "Individual elects in prescribed form to have s. 48.1 apply", "Marked debt: prose conditions"]
  overrides := [{ kind := .exception, target := "7", targetEncoded := false, words := "except for the purposes of sections 7 and 35, paragraph 110(1)(d.1) and subsections 120.4(4) and (5)", note := "Deemed disposition/reacquisition does not apply for employee stock option or TOSI rules" }, { kind := .deeming, target := "48.1(1)", targetEncoded := true, words := "to have disposed of the share at that time for proceeds of disposition equal to the greater of", note := "Crystallizes capital gains exemption up to designated amount bounded by [acb, fmv]" }]
  quote := "to have disposed of the share at that time for proceeds of disposition equal to the greater of (i) the adjusted cost base to the individual of the share at that time, and (ii) the lesser of the fair market value of the share at that time and such amount as is designated in the prescribed form by the individual in respect of the share"
  formula := some (Expr.greater (Expr.var "acb") (Expr.lesser (Expr.var "fmv") (Expr.var "designated")))
  amounts := []
  defLinks := []
}

def rule_ITA_48p1_2 : Rule := {
  id := "ITA-48.1-2"
  provision := "48.1(2)"
  sectionLabel := "48.1"
  kind := .duty
  actor := "individual"
  statement := "An election under s. 48.1(1) for a taxation year must be made on or before the individual's filing-due date for the year."
  conditions := ["Individual makes an election under s. 48.1(1) for a taxation year", "Marked debt: prose conditions"]
  overrides := []
  quote := "An election made under subsection 48.1(1) by an individual for a taxation year shall be made on or before the individual’s filing-due date for the year."
  formula := none
  amounts := []
  defLinks := ["ITA-48.1-1"]
}

def rule_ITA_48p1_3 : Rule := {
  id := "ITA-48.1-3"
  provision := "48.1(3)"
  sectionLabel := "48.1"
  kind := .saving
  actor := "individual"
  statement := "A s. 48.1(1) election not made by the s. 48.1(2) deadline is deemed made on time if, within 2 years after that filing-due date, it is made in prescribed form and an estimate of the s. 48.1(4) penalty is paid when made."
  conditions := ["Election was not made on or before the filing-due date under s. 48.1(2)", "Made in prescribed form on or before 2 years after that filing-due date", "An estimate of the s. 48.1(4) penalty is paid by the individual when the election is made", "Marked debt: prose conditions"]
  overrides := [{ kind := .deeming, target := "48.1(2)", targetEncoded := true, words := "the election shall be deemed for the purposes of subsections 48.1(1) and 48.1(2) to have been made on that day", note := "Cures late filing within 2-year window upon payment of estimated penalty" }]
  quote := "Where the election referred to in subsection 48.1(2) was not made on or before the day referred to therein, the election shall be deemed for the purposes of subsections 48.1(1) and 48.1(2) to have been made on that day if, on or before the day that is 2 years after that day"
  formula := none
  amounts := [("late_election_window_years", ⟨2, 1⟩)]
  defLinks := ["ITA-48.1-1"]
}

def rule_ITA_48p1_4 : Rule := {
  id := "ITA-48.1-4"
  provision := "48.1(4)"
  sectionLabel := "48.1"
  kind := .penalty
  actor := "individual"
  statement := "The penalty for a late-filed s. 48.1(3) election is the lesser of (a) 1/4 of 1% (1/400) of the excess of s. 48.1(1) deemed proceeds over ACB per month or part-month late, and (b) $100 per month or part-month late."
  conditions := ["Individual files a late election under s. 48.1(3)(a)", "months is the count of months or parts of a month from the s. 48.1(2) filing-due date to the day the election is made (shared-months convention across (a) and (b); EN/FR start-date divergence in FR 'date d'exigibilité du solde' recorded)", "Marked debt: prose conditions"]
  overrides := []
  quote := "the penalty in respect of an election referred to in paragraph 48.1(3)(a) is an amount equal to the lesser of (a) 1/4 of 1% of the amount, if any, by which (i) the proceeds of disposition determined under subsection 48.1(1) exceed (ii) the amount referred to in subparagraph 48.1(1)(c)(i)"
  formula := some (Expr.lesser (Expr.mul (Expr.rate ⟨1, 400⟩ (Expr.excess (Expr.var "proceeds") (Expr.var "acb"))) (Expr.var "months")) (Expr.mul (Expr.lit ⟨100, 1⟩) (Expr.var "months")))
  amounts := [("monthly_rate", ⟨1, 400⟩), ("monthly_cap_dollars", ⟨100, 1⟩)]
  defLinks := ["ITA-48.1-1"]
}

def rule_ITA_48p1_5 : Rule := {
  id := "ITA-48.1-5"
  provision := "48.1(5)"
  sectionLabel := "48.1"
  kind := .duty
  actor := "Minister and individual"
  statement := "The Minister must with all due dispatch examine each late s. 48.1(3) election, assess the penalty payable, and send a notice of assessment; the individual must pay forthwith to the Receiver General any excess of assessed penalty over amounts previously paid."
  conditions := ["Late election made under s. 48.1(3)(a)", "Marked debt: prose conditions"]
  overrides := []
  quote := "The Minister shall, with all due dispatch, examine each election referred to in paragraph 48.1(3)(a), assess the penalty payable and send a notice of assessment to the individual, who shall pay forthwith to the Receiver General the amount, if any, by which the penalty so assessed exceeds the total of all amounts previously paid on account of that penalty."
  formula := none
  amounts := []
  defLinks := ["ITA-48.1-1"]
}

def rule_ITA_49_1 : Rule := {
  id := "ITA-49-1"
  provision := "49(1)"
  sectionLabel := "49"
  kind := .definition
  actor := "grantor"
  statement := "Subject to ss. 49(3) and 49(3.1), granting an option (other than an option on a principal residence, a corporate option to issue shares/bonds/debentures, or a trust option to issue trust units) is a disposition of property with nil ACB to the grantor immediately before the grant."
  conditions := ["Grantor grants an option", "Not an option to acquire or dispose of a principal residence (49(1)(a)), a corporate share/debt issuance option (49(1)(b)), or a trust unit issuance option (49(1)(c))", "Marked debt: prose conditions"]
  overrides := [{ kind := .subjectTo, target := "49(3)", targetEncoded := true, words := "Subject to subsections 49(3) and 49(3.1)", note := "Overridden when call option is exercised under s. 49(3)" }, { kind := .subjectTo, target := "49(3.1)", targetEncoded := true, words := "Subject to subsections 49(3) and 49(3.1)", note := "Overridden when put option is exercised under s. 49(3.1)" }]
  quote := "Subject to subsections 49(3) and 49(3.1), for the purposes of this Subdivision, the granting of an option, other than (a) an option to acquire or to dispose of a principal residence, (b) an option granted by a corporation to acquire shares of its capital stock or bonds or debentures to be issued by it, or (c) an option granted by a trust to acquire units of the trust to be issued by the trust, is a disposition of a property the adjusted cost base of which to the grantor immediately before the grant is nil."
  formula := none
  amounts := []
  defLinks := []
}

def rule_ITA_49_2 : Rule := {
  id := "ITA-49-2"
  provision := "49(2)"
  sectionLabel := "49"
  kind := .definition
  actor := "corporation"
  statement := "When a corporate share/debt issuance option (s. 49(1)(b)) expires, the corporation is deemed to dispose of capital property for the grant proceeds with nil ACB, unless held by and granted to arm's-length persons (49(2)(a)) or granted for flow-through resource expenses under ss. 66–66.4 (49(2)(b))."
  conditions := ["An option described in s. 49(1)(b) expires", "Neither the arm's-length exception (49(2)(a)) nor the flow-through resource expense exception (49(2)(b)) applies", "Marked debt: prose conditions"]
  overrides := [{ kind := .deeming, target := "49(2)", targetEncoded := true, words := "the corporation that granted the option is deemed to have disposed of capital property at that time for proceeds equal to the proceeds received by it for the granting of the option", note := "Deems capital gain on expiry of non-arm's-length corporate share/debt issuance option" }, { kind := .exception, target := "49(2)", targetEncoded := true, words := "unless (a) the option is held, at that time, by a person who deals at arm’s length", note := "Excludes options held by and granted to arm's-length persons under s. 49(2)(a)" }, { kind := .exception, target := "66(15)", targetEncoded := false, words := "paragraph (e) of the definition", note := "Excludes flow-through resource expense options under ss. 66(15), 66.1(6), 66.2(5), and 66.4(5)" }]
  quote := "If at any time an option described in paragraph (1)(b) expires, the corporation that granted the option is deemed to have disposed of capital property at that time for proceeds equal to the proceeds received by it for the granting of the option, and the adjusted cost base to the corporation of that capital property immediately before that time is deemed to be nil"
  formula := none
  amounts := []
  defLinks := ["ITA-49-1"]
}

def rule_ITA_49_2p1 : Rule := {
  id := "ITA-49-2.1"
  provision := "49(2.1)"
  sectionLabel := "49"
  kind := .definition
  actor := "trust"
  statement := "When a trust unit issuance option (s. 49(1)(c)) expires while held by or having been granted to a non-arm's-length person, the trust is deemed to dispose of capital property for the grant proceeds with nil ACB."
  conditions := ["An option referred to in s. 49(1)(c) expires", "Option is held at expiry by, or was granted to, a person not dealing at arm's length with the trust", "Marked debt: prose conditions"]
  overrides := [{ kind := .deeming, target := "49(2.1)", targetEncoded := true, words := "the trust is deemed to have disposed of capital property at the particular time for proceeds equal to the proceeds received by it for the granting of the option", note := "Mirror of s. 49(2) for non-arm's-length trust unit options" }]
  quote := "If, at a particular time, an option referred to in paragraph (1)(c) expires, and the option is held at that time by a person who does not deal at arm’s length with the trust or was granted to a person who did not deal at arm’s length with the trust at the time that the option was granted"
  formula := none
  amounts := []
  defLinks := ["ITA-49-1"]
}

def rule_ITA_49_3 : Rule := {
  id := "ITA-49-3"
  provision := "49(3)"
  sectionLabel := "49"
  kind := .definition
  actor := "vendor and purchaser"
  statement := "Where an option to acquire property (call) is exercised, granting and exercising the option are deemed not dispositions: the vendor includes option consideration in proceeds of disposition (proceeds_otherwise + option_consideration), and the purchaser includes the option's ACB (or non-arm's-length person's pre-disposition ACB where s. 53(1)(j)/s. 7 applied) in cost."
  conditions := ["An option to acquire property is exercised so property is disposed of by vendor or acquired by purchaser", "Not opted out by pre-Feb 23, 1994 election under s. 49(3.2)", "Marked debt: prose conditions; formula models vendor proceeds of disposition"]
  overrides := [{ kind := .deeming, target := "49(1)", targetEncoded := true, words := "the granting and the exercise of the option shall be deemed not to be dispositions of property", note := "Reverses s. 49(1) grant disposition and folds option premium into underlying property transaction" }]
  quote := "Where an option to acquire property is exercised so that property is disposed of by a taxpayer (in this subsection referred to as the “vendor”) or so that property is acquired by another taxpayer (in this subsection referred to as the “purchaser”), for the purpose of computing the income of each such taxpayer the granting and the exercise of the option shall be deemed not to be dispositions of property"
  formula := some (Expr.add (Expr.var "proceeds_otherwise") (Expr.var "option_consideration"))
  amounts := []
  defLinks := ["ITA-49-1", "ITA-53-1"]
}

def rule_ITA_49_3p01 : Rule := {
  id := "ITA-49-3.01"
  provision := "49(3.01)"
  sectionLabel := "49"
  kind := .definition
  actor := "taxpayer"
  statement := "Where a taxpayer exercises an option to acquire a specified property, the total s. 53(2)(g.1) deductions made to the option's ACB immediately before exercise are deducted from and added to the ACB of the acquired specified property after exercise (preserving s. 53(2)(g.1) tracking)."
  conditions := ["Taxpayer exercises an option to acquire a specified property", "Marked debt: prose conditions"]
  overrides := []
  quote := "Where at any time a taxpayer exercises an option to acquire a specified property, (a) there shall be deducted after that time in computing the adjusted cost base to the taxpayer of the specified property the total of all amounts deducted under paragraph 53(2)(g.1)"
  formula := none
  amounts := []
  defLinks := ["ITA-53-2"]
}

def rule_ITA_49_3p1 : Rule := {
  id := "ITA-49-3.1"
  provision := "49(3.1)"
  sectionLabel := "49"
  kind := .definition
  actor := "vendor and purchaser"
  statement := "Where an option to dispose of property (put) is exercised, granting and exercising the option are deemed not dispositions: the vendor deducts the option's ACB from proceeds of disposition (proceeds_otherwise - option_acb), and the purchaser deducts the option consideration received from cost."
  conditions := ["An option to dispose of property is exercised so property is disposed of by vendor or acquired by purchaser", "Marked debt: prose conditions; formula models vendor proceeds of disposition"]
  overrides := [{ kind := .deeming, target := "49(1)", targetEncoded := true, words := "the granting and the exercise of the option shall be deemed not to be dispositions of property", note := "Reverses s. 49(1) grant disposition for put options on exercise" }]
  quote := "Where an option to dispose of property is exercised so that property is disposed of by a taxpayer (in this subsection referred to as the “vendor”) or so that property is acquired by another taxpayer (in this subsection referred to as the “purchaser”), for the purpose of computing the income of each such taxpayer the granting and the exercise of the option shall be deemed not to be dispositions of property"
  formula := some (Expr.sub (Expr.var "proceeds_otherwise") (Expr.var "option_acb"))
  amounts := []
  defLinks := ["ITA-49-1"]
}

def rule_ITA_49_3p2 : Rule := {
  id := "ITA-49-3.2"
  provision := "49(3.2)"
  sectionLabel := "49"
  kind := .permission
  actor := "individual"
  statement := "An individual (other than a trust) who disposes of property on exercise of an option granted by them before February 23, 1994 may elect in their return for the disposition year that s. 49(3) does not apply."
  conditions := ["Taxpayer is an individual other than a trust", "Disposes of property pursuant to exercise of an option granted by the individual before February 23, 1994", "Elects in return of income for the taxation year of disposition", "Marked debt: prose conditions"]
  overrides := [{ kind := .exception, target := "49(3)", targetEncoded := true, words := "subsection 49(3) does not apply in respect of the disposition in computing the income of the individual", note := "Grandfathering opt-out from s. 49(3) for pre-Feb 23, 1994 options" }]
  quote := "Where an individual (other than a trust) who disposes of property pursuant to the exercise of an option that was granted by the individual before February 23, 1994 so elects in the individual’s return of income for the taxation year in which the disposition occurs, subsection 49(3) does not apply in respect of the disposition in computing the income of the individual."
  formula := none
  amounts := []
  defLinks := ["ITA-49-3"]
}

def rule_ITA_49_4 : Rule := {
  id := "ITA-49-4"
  provision := "49(4)"
  sectionLabel := "49"
  kind := .duty
  actor := "Minister"
  statement := "Where an option granted in an initial year is exercised in a subsequent year and the taxpayer filed a s. 150 return for the initial year and files an amended initial-year return excluding the grant proceeds by the subsequent year's s. 150 filing deadline, the Minister must reassess tax, interest, or penalties for the initial year to give effect to the exclusion."
  conditions := ["Option granted in initial year is exercised in a subsequent taxation year", "Taxpayer filed a return for the initial year as required by s. 150", "Taxpayer files an amended return for the initial year excluding the grant proceeds on or before the s. 150 filing deadline for the subsequent year", "Marked debt: prose conditions"]
  overrides := []
  quote := "such reassessment of the taxpayer’s tax, interest or penalties for the year shall be made as is necessary to give effect to the exclusion."
  formula := none
  amounts := []
  defLinks := ["ITA-49-1"]
}

def rule_ITA_49_5 : Rule := {
  id := "ITA-49-5"
  provision := "49(5)"
  sectionLabel := "49"
  kind := .definition
  actor := "taxpayer"
  statement := "Where a taxpayer extends or renews an option governed by s. 49(1), (2), or (2.1), each extension or renewal is deemed a grant of an option when granted for ss. 49(1), (2), and (2.1), the original and each extension/renewal are deemed the same option for ss. 49(2)-(4) and s. 248(1) 'disposition', and all grant/extension years are treated as initial years under s. 49(4)."
  conditions := ["Taxpayer granted an original option to which s. 49(1), (2), or (2.1) applies", "Taxpayer grants one or more extensions or renewals of that original option", "Marked debt: prose conditions"]
  overrides := [{ kind := .deeming, target := "49(1)", targetEncoded := true, words := "the granting of each extension or renewal shall be deemed to be the granting of an option at the time the extension or renewal is granted", note := "Applies s. 49(1), (2), and (2.1) to option extensions and renewals" }, { kind := .deeming, target := "49(3)", targetEncoded := true, words := "the original option and each extension or renewal of it is deemed to be the same option", note := "Treats original option and extensions/renewals as the same option for ss. 49(2)-(4) and s. 248(1) 'disposition'" }, { kind := .deeming, target := "49(4)", targetEncoded := true, words := "subsection 49(4) shall be read as if the year in which the original option was granted and each year in which any extension or renewal thereof was granted were all initial years", note := "Extends s. 49(4) reassessment right to every extension/renewal year" }]
  quote := "for the purposes of subsections 49(1), 49(2) and 49(2.1), the granting of each extension or renewal shall be deemed to be the granting of an option at the time the extension or renewal is granted"
  formula := none
  amounts := []
  defLinks := ["ITA-49-1", "ITA-49-2", "ITA-49-2.1", "ITA-49-3", "ITA-49-3.1"]
}

def rule_ITA_49p1 : Rule := {
  id := "ITA-49.1"
  provision := "49.1"
  sectionLabel := "49.1"
  kind := .saving
  actor := "taxpayer"
  statement := "For greater certainty, where a taxpayer acquires a particular property in satisfaction of an absolute or contingent obligation of a person or partnership to provide it pursuant to a contract or arrangement one of the main objectives of which was to establish a right (absolute or contingent) to the property — and that right was not under the terms of a trust, partnership agreement, share, or debt obligation — no disposition of the right occurs."
  conditions := ["Taxpayer acquires a particular property in satisfaction of an absolute or contingent obligation to provide it", "One of the main objectives of the contract or arrangement was to establish a right (absolute or contingent) to the property", "The right was not under the terms of a trust, partnership agreement, share, or debt obligation", "Marked debt: prose conditions and 'one of the main objectives' judgment call"]
  overrides := [{ kind := .forGreaterCertainty, target := "248(1)", targetEncoded := false, words := "For greater certainty, where a taxpayer acquires a particular property", note := "Clarifies that physical settlement of a right to acquire property is not a disposition of the right" }]
  quote := "For greater certainty, where a taxpayer acquires a particular property in satisfaction of an absolute or contingent obligation of a person or partnership to provide the particular property"
  formula := none
  amounts := []
  defLinks := []
}

def rule_ITA_50_1 : Rule := {
  id := "ITA-50-1"
  provision := "50(1)"
  sectionLabel := "50"
  kind := .permission
  actor := "taxpayer"
  statement := "Where at year-end a non-PUP debt is established to have become a bad debt in the year, or a non-PUP share is held in a corporation that became bankrupt, is subject to a Winding-up and Restructuring Act order, or is insolvent/inactive with nil FMV and expected dissolution, the taxpayer may elect in their return to be deemed to dispose of and immediately reacquire it at nil."
  conditions := ["Debt (other than from PUP disposition) established to have become a bad debt in the year, OR share (not received for PUP) of bankrupt/winding-up/insolvent-inactive corporation at year-end", "Taxpayer elects in return of income for the taxation year", "Marked debt: prose conditions and 'reasonable to expect' dissolution test in (1)(b)(iii)(D)"]
  overrides := [{ kind := .deeming, target := "50(1)", targetEncoded := true, words := "the taxpayer shall be deemed to have disposed of the debt or the share, as the case may be, at the end of the year for proceeds equal to nil and to have reacquired it immediately after the end of the year at a cost equal to nil", note := "Allows capital loss realization on worthless debts/shares without legal disposal" }]
  quote := "the taxpayer shall be deemed to have disposed of the debt or the share, as the case may be, at the end of the year for proceeds equal to nil and to have reacquired it immediately after the end of the year at a cost equal to nil."
  formula := none
  amounts := []
  defLinks := []
}

def rule_ITA_50_1p1 : Rule := {
  id := "ITA-50-1.1"
  provision := "50(1.1)"
  sectionLabel := "50"
  kind := .definition
  actor := "taxpayer or non-arm's-length holder"
  statement := "Where a taxpayer had a deemed disposition under s. 50(1)(b)(iii) and the taxpayer or a non-arm's-length person owns the share when the corporation or a controlled corporation resumes carrying on business within 24 months, the holder is deemed to dispose of and immediately reacquire the share at its pre-s. 50(1) ACB."
  conditions := ["Taxpayer was deemed under s. 50(1)(b)(iii) to have disposed of a share at year-end", "Taxpayer or non-arm's-length person owns the share at the earliest time within the following 24 months that the corporation or a controlled corporation carries on business", "Marked debt: prose conditions"]
  overrides := [{ kind := .deeming, target := "50(1)", targetEncoded := true, words := "shall be deemed to have disposed of the share at that earliest time for proceeds of disposition equal to its adjusted cost base to the taxpayer determined immediately before the time of the disposition referred to in paragraph 50(1.1)(a)", note := "Recaptures s. 50(1)(b)(iii) loss if business resumes within 24 months" }]
  quote := "the taxpayer or the person, as the case may be, shall be deemed to have disposed of the share at that earliest time for proceeds of disposition equal to its adjusted cost base to the taxpayer determined immediately before the time of the disposition referred to in paragraph 50(1.1)(a) and to have reacquired it immediately after that earliest time at a cost equal to those proceeds."
  formula := none
  amounts := [("recapture_window_months", ⟨24, 1⟩)]
  defLinks := []
}

def rule_ITA_50_2 : Rule := {
  id := "ITA-50-2"
  provision := "50(2)"
  sectionLabel := "50"
  kind := .definition
  actor := "taxpayer"
  statement := "Where at year-end an arm's-length debt that is personal-use property is established to have become a bad debt in the year, the taxpayer is deemed to dispose of it at year-end and immediately reacquire it at max(0, acb - pup_gain), capping the allowable loss at the prior PUP capital gain."
  conditions := ["Debt is personal-use property owing to taxpayer at year-end by an arm's-length debtor", "Debt is established by taxpayer to have become a bad debt in the year", "Marked debt: prose conditions"]
  overrides := [{ kind := .deeming, target := "50(2)", targetEncoded := true, words := "the taxpayer shall be deemed to have disposed of it at the end of the year for proceeds equal to the amount, if any, by which", note := "Limits bad-debt loss on PUP debt to the prior gain reported on the PUP disposition" }]
  quote := "Where at the end of a taxation year a debt that is a personal-use property of a taxpayer is owing to the taxpayer by a person with whom the taxpayer deals at arm’s length and is established by the taxpayer to have become a bad debt in the year"
  formula := some (Expr.excess (Expr.var "acb") (Expr.var "pup_gain"))
  amounts := []
  defLinks := []
}

def rule_ITA_50_3 : Rule := {
  id := "ITA-50-3"
  provision := "50(3)"
  sectionLabel := "50"
  kind := .definition
  actor := "RHOSP trust"
  statement := "Each trust governed at the end of 1985 by a registered home ownership savings plan (former s. 146.2(1)(h)) is deemed to have disposed of each property immediately before 1986 at FMV and reacquired it immediately after 1985 at cost equal to FMV."
  conditions := ["Trust was governed at the end of 1985 by a registered home ownership savings plan", "Marked debt: prose conditions (historical transitional rule)"]
  overrides := [{ kind := .deeming, target := "50(3)", targetEncoded := true, words := "shall be deemed to have disposed, immediately before 1986, of each property it holds at that time for proceeds of disposition equal to the fair market value", note := "Transitional wind-up deemed disposition for 1985 RHOSP trusts" }]
  quote := "shall be deemed to have disposed, immediately before 1986, of each property it holds at that time for proceeds of disposition equal to the fair market value of the property at that time"
  formula := none
  amounts := []
  defLinks := []
}

def rule_ITA_51_1 : Rule := {
  id := "ITA-51-1"
  provision := "51(1)"
  sectionLabel := "51"
  kind := .definition
  actor := "taxpayer"
  statement := "Where a taxpayer acquires shares of a corporation from the corporation solely in exchange for capital-property shares or convertible bonds/debentures/notes (whose terms confer the exchange right), the exchange is deemed not a disposition (except for ss. 20(21), 44.1(6)-(7), 94(2)(m)) (51(1)(c)), new share cost is A * B / C (51(1)(d)), s. 53(2)(g.1) deductions are carried over via offsetting deduction and add-back (51(1)(d.1)-(d.2)), the exchange is deemed a transfer for ss. 74.4 and 74.5 (51(1)(e)), and if the convertible property was taxable Canadian property the new shares are deemed TCP for 60 months after the exchange (51(1)(f)). Marked debt: variable-divisor formula A * B / C."
  conditions := ["Taxpayer acquires shares of a corporation from the corporation in exchange for capital-property shares or convertible debt (whose terms confer the right to make the exchange) of the same corporation", "No consideration other than the shares is received", "Not overridden by s. 51(2) (gift benefit) or excluded by s. 51(4) (ss. 85/86)", "Marked debt: prose conditions and variable-divisor FMV allocation A * B / C"]
  overrides := [{ kind := .exception, target := "20(21)", targetEncoded := false, words := "except for the purposes of subsections 20(21) and 44.1(6) and (7) and paragraph 94(2)(m)", note := "Non-disposition deeming does not apply for ss. 20(21), 44.1(6)-(7), and 94(2)(m)" }, { kind := .deeming, target := "51(1)", targetEncoded := true, words := "the exchange is deemed not to be a disposition of the convertible property", note := "Tax-deferred rollover on conversion of shares or convertible debt under s. 51(1)(c)" }, { kind := .deeming, target := "74.4", targetEncoded := false, words := "for the purposes of sections 74.4 and 74.5, the exchange shall be deemed to be a transfer of the convertible property by the taxpayer to the corporation", note := "Preserves corporate attribution rules under ss. 74.4 and 74.5 (s. 51(1)(e))" }, { kind := .deeming, target := "51(1)", targetEncoded := true, words := "the share acquired by the taxpayer on the exchange is deemed to be, at any time that is within 60 months after the exchange, taxable Canadian property of the taxpayer", note := "60-month taxable Canadian property taint under s. 51(1)(f)" }]
  quote := "except for the purposes of subsections 20(21) and 44.1(6) and (7) and paragraph 94(2)(m), the exchange is deemed not to be a disposition of the convertible property"
  formula := none
  amounts := [("tcp_taint_months", ⟨60, 1⟩)]
  defLinks := ["ITA-53-2"]
}

def rule_ITA_51_2 : Rule := {
  id := "ITA-51-2"
  provision := "51(2)"
  sectionLabel := "51"
  kind := .definition
  actor := "taxpayer"
  statement := "Where s. 51(1) would otherwise apply to a share conversion but FMV of the convertible property exceeds FMV of the new shares and it is reasonable to regard a portion ('gift portion') as a benefit desired to be conferred on a related person, deemed proceeds are min(acb + gift_portion, fmv), capital loss is deemed nil, and new share cost is proportionally capped."
  conditions := ["Shares acquired in exchange for convertible property where s. 51(1) would otherwise apply", "FMV of convertible property immediately before exchange exceeds FMV of shares immediately after exchange", "Reasonable to regard a portion ('gift portion') as a benefit the taxpayer desired to confer on a related person", "Not excluded by s. 51(4) (ss. 85/86)", "Marked debt: prose conditions and 'reasonable to regard' benefit test"]
  overrides := [{ kind := .notwithstanding, target := "51(1)", targetEncoded := true, words := "Notwithstanding subsection 51(1)", note := "Explicitly overrides s. 51(1) tax-free rollover when a gift benefit is conferred on a related person" }, { kind := .exception, target := "51(1)", targetEncoded := true, words := "in circumstances such that, but for this subsection, subsection 51(1) would have applied", note := "Displaces s. 51(1) tax-free rollover when a gift benefit is conferred on a related person" }, { kind := .deeming, target := "51(2)", targetEncoded := true, words := "the taxpayer shall be deemed to have disposed of the convertible property for proceeds of disposition equal to the lesser of", note := "Triggers gain recognition up to gift portion capped at FMV and denies capital loss" }]
  quote := "the taxpayer shall be deemed to have disposed of the convertible property for proceeds of disposition equal to the lesser of (i) the total of its adjusted cost base to the taxpayer immediately before the exchange and the gift portion, and (ii) the fair market value of the convertible property immediately before the exchange"
  formula := some (Expr.lesser (Expr.add (Expr.var "acb") (Expr.var "gift_portion")) (Expr.var "fmv"))
  amounts := []
  defLinks := ["ITA-51-1"]
}

def rule_ITA_51_3 : Rule := {
  id := "ITA-51-3"
  provision := "51(3)"
  sectionLabel := "51"
  kind := .definition
  actor := "corporation"
  statement := "Where s. 51(1) applies to a share-for-share conversion (s. 51(1)(a)), the corporation's paid-up capital for each new share class is reduced by (A - B) * C / A (excess PUC increase over old PUC allocated proportionally) and increased by any s. 84(3)/(4)/(4.1) deemed-dividend add-back. Marked debt: variable-divisor PUC grind formula."
  conditions := ["Subsection 51(1) applies to an exchange of old shares under s. 51(1)(a)", "Marked debt: prose conditions and variable-divisor (A - B) * C / A formula"]
  overrides := []
  quote := "Where subsection 51(1) applies to the exchange of convertible property described in paragraph 51(1)(a) (referred to in this subsection as the “old shares”), in computing the paid-up capital in respect of a particular class of shares of the capital stock of the corporation"
  formula := none
  amounts := []
  defLinks := ["ITA-51-1"]
}

def rule_ITA_51_4 : Rule := {
  id := "ITA-51-4"
  provision := "51(4)"
  sectionLabel := "51"
  kind := .applicationGate
  actor := "taxpayer"
  statement := "Subsections 51(1) and 51(2) do not apply to any exchange to which subsection 85(1), subsection 85(2), or section 86 applies."
  conditions := ["Exchange is governed by s. 85(1), s. 85(2), or s. 86", "Marked debt: prose conditions"]
  overrides := [{ kind := .exception, target := "51(1)", targetEncoded := true, words := "Subsections 51(1) and 51(2) do not apply to any exchange to which subsection 85(1) or 85(2) or section 86 applies.", note := "Defers to s. 85 rollover or s. 86 reorganization" }, { kind := .exception, target := "51(2)", targetEncoded := true, words := "Subsections 51(1) and 51(2) do not apply to any exchange to which subsection 85(1) or 85(2) or section 86 applies.", note := "Defers to s. 85 or s. 86 over s. 51(2)" }]
  quote := "Subsections 51(1) and 51(2) do not apply to any exchange to which subsection 85(1) or 85(2) or section 86 applies."
  formula := none
  amounts := []
  defLinks := ["ITA-51-1", "ITA-51-2"]
}

def rule_ITA_51p1 : Rule := {
  id := "ITA-51.1"
  provision := "51.1"
  sectionLabel := "51.1"
  kind := .definition
  actor := "taxpayer"
  statement := "Where a taxpayer acquires a bond, debenture, or note of a debtor in exchange for a capital-property bond, debenture, or note of the same debtor pursuant to a conversion right with equal principal amount, the cost of the new obligation and proceeds of the old obligation are deemed equal to the old obligation's ACB."
  conditions := ["Taxpayer acquires new bond, debenture, or note of debtor in exchange for capital-property convertible obligation of same debtor", "Terms of convertible obligation conferred right to make the exchange", "Principal amount of new obligation equals principal amount of convertible obligation", "Marked debt: prose conditions"]
  overrides := [{ kind := .deeming, target := "51.1", targetEncoded := true, words := "the cost to the taxpayer of the new obligation and the proceeds of disposition of the convertible obligation shall be deemed to be equal to the adjusted cost base", note := "Rollover on debt-for-debt conversion at equal principal amount" }]
  quote := "the cost to the taxpayer of the new obligation and the proceeds of disposition of the convertible obligation shall be deemed to be equal to the adjusted cost base to the taxpayer of the convertible obligation immediately before the exchange."
  formula := none
  amounts := []
  defLinks := []
}

def rule_ITA_52_1 : Rule := {
  id := "ITA-52-1"
  provision := "52(1)"
  sectionLabel := "52"
  kind := .definition
  actor := "taxpayer"
  statement := "For Subdivision c, where a taxpayer acquired property after 1971 (excluding annuity contracts, trust beneficiary enforcement rights, s. 52(2)/(3) dividends, or trust capital-interest property) and an amount for its value was included in income (other than s. 7) or Part XIII tax base and not otherwise added to cost/ACB, that amount is added to cost: cost_otherwise + income_included."
  conditions := ["Property acquired after 1971 and not an excluded type under s. 52(1)(c)", "Particular amount in respect of property's value was included in income (otherwise than under s. 7) or Part XIII amount", "Amount was not otherwise added to cost or included in ACB", "Marked debt: prose conditions"]
  overrides := [{ kind := .exception, target := "52(2)", targetEncoded := true, words := "property acquired in circumstances to which subsection (2) or (3) applies", note := "Defers to s. 52(2) for dividends in kind" }, { kind := .exception, target := "52(3)", targetEncoded := true, words := "property acquired in circumstances to which subsection (2) or (3) applies", note := "Defers to s. 52(3) for stock dividends" }]
  quote := "In applying this Subdivision, an amount equal to the particular amount described by paragraph (d) shall be added in computing the cost at any time to a taxpayer of a property if"
  formula := some (Expr.add (Expr.var "cost_otherwise") (Expr.var "income_included"))
  amounts := []
  defLinks := ["ITA-52-2", "ITA-52-3"]
}

def rule_ITA_52_2 : Rule := {
  id := "ITA-52-2"
  provision := "52(2)"
  sectionLabel := "52"
  kind := .definition
  actor := "shareholder and corporation"
  statement := "Where a shareholder receives property after 1971 as a dividend in kind (other than a stock dividend), the shareholder is deemed to acquire the property at cost equal to its FMV and the corporation is deemed to dispose of it for proceeds equal to its FMV."
  conditions := ["Property received after 1971 by a shareholder as, on account of, in lieu of, or in satisfaction of a dividend payable in kind (other than a stock dividend)", "Marked debt: prose conditions"]
  overrides := [{ kind := .deeming, target := "52(2)", targetEncoded := true, words := "the shareholder shall be deemed to have acquired the property at a cost to the shareholder equal to its fair market value at that time", note := "Sets shareholder cost to FMV for dividends in kind" }, { kind := .deeming, target := "52(2)", targetEncoded := true, words := "the corporation shall be deemed to have disposed of the property at that time for proceeds equal to that fair market value.", note := "Sets corporate proceeds of disposition to FMV for dividends in kind" }]
  quote := "the shareholder shall be deemed to have acquired the property at a cost to the shareholder equal to its fair market value at that time, and the corporation shall be deemed to have disposed of the property at that time for proceeds equal to that fair market value."
  formula := none
  amounts := []
  defLinks := []
}

def rule_ITA_52_3 : Rule := {
  id := "ITA-52-3"
  provision := "52(3)"
  sectionLabel := "52"
  kind := .definition
  actor := "shareholder"
  statement := "Where a shareholder receives a stock dividend after 1971, the cost of the shares received is: for an individual, the amount of the stock dividend (52(3)(a)(i)); for a corporate/other shareholder, the amount adjusted for s. 112(1) deductions and s. 55(2) safe-income limits (52(3)(a)(ii)), plus any s. 52(3)(a.1)/(b) additions."
  conditions := ["Shareholder receives a stock dividend after 1971 in respect of a share owned by the shareholder", "Marked debt: prose conditions and s. 55(2) safe-income corporate-shareholder branch"]
  overrides := [{ kind := .deeming, target := "52(3)", targetEncoded := true, words := "the shareholder shall be deemed to have acquired the share or shares received by the shareholder as a stock dividend at a cost to the shareholder equal to the total of", note := "Fixes tax cost of stock-dividend shares" }]
  quote := "Where a shareholder of a corporation has, after 1971, received a stock dividend in respect of a share owned by the shareholder of the capital stock of the corporation, the shareholder shall be deemed to have acquired the share or shares received by the shareholder as a stock dividend at a cost to the shareholder equal to the total of"
  formula := none
  amounts := []
  defLinks := []
}

def rule_ITA_52_4 : Rule := {
  id := "ITA-52-4"
  provision := "52(4)"
  sectionLabel := "52"
  kind := .definition
  actor := "taxpayer"
  statement := "Where a taxpayer acquires property after 1971 as a prize in connection with a lottery scheme, the taxpayer is deemed to have acquired the property at a cost equal to its fair market value at that time."
  conditions := ["Property acquired by taxpayer after 1971 as a prize in connection with a lottery scheme", "Marked debt: prose conditions"]
  overrides := [{ kind := .deeming, target := "52(4)", targetEncoded := true, words := "the taxpayer shall be deemed to have acquired the property at a cost to the taxpayer equal to its fair market value at that time", note := "Steps up cost of lottery prize to FMV so prize value is not taxed as capital gain on later sale" }]
  quote := "Where any property has been acquired by a taxpayer at any time after 1971 as a prize in connection with a lottery scheme, the taxpayer shall be deemed to have acquired the property at a cost to the taxpayer equal to its fair market value at that time."
  formula := none
  amounts := []
  defLinks := []
}

def rule_ITA_52_7 : Rule := {
  id := "ITA-52-7"
  provision := "52(7)"
  sectionLabel := "52"
  kind := .definition
  actor := "corporation"
  statement := "Notwithstanding any other provision of the Act, where a corporation disposes of property to another corporation in a s. 219(1)(l) transaction, the cost of any consideration share is deemed to be min(cost_otherwise, puc_increase)."
  conditions := ["Corporation disposes of property to another corporation in a transaction to which s. 219(1)(l) applies", "Receives a share of a particular class of the other corporation as consideration", "Marked debt: prose conditions"]
  overrides := [{ kind := .notwithstanding, target := "this Act", targetEncoded := false, words := "Notwithstanding any other provision of this Act", note := "Overrides general cost rules for s. 219(1)(l) branch-tax subsidiary share issuances" }, { kind := .deeming, target := "52(7)", targetEncoded := true, words := "is deemed to be the lesser of the cost of the share to the corporation otherwise determined immediately after the disposition and the amount by which the paid-up capital in respect of that class increases because of the issuance of the share.", note := "Deems subsidiary consideration share cost to lesser of otherwise-determined cost and PUC increase" }]
  quote := "Notwithstanding any other provision of this Act, where a corporation disposes of property to another corporation in a transaction to which paragraph 219(1)(l) applies, the cost to it of any share of a particular class of the capital stock of the other corporation received by it as consideration for the property is deemed to be the lesser of the cost of the share to the corporation otherwise determined immediately after the disposition and the amount by which the paid-up capital in respect of that class increases because of the issuance of the share."
  formula := some (Expr.lesser (Expr.var "cost_otherwise") (Expr.var "puc_increase"))
  amounts := []
  defLinks := []
}

def rule_ITA_52_8 : Rule := {
  id := "ITA-52-8"
  provision := "52(8)"
  sectionLabel := "52"
  kind := .definition
  actor := "non-resident shareholder"
  statement := "Notwithstanding any other provision of the Act, where a corporation becomes resident in Canada, the cost to a non-resident shareholder of any share of the corporation (other than taxable Canadian property immediately before immigration) is deemed equal to its FMV at that time."
  conditions := ["Corporation becomes resident in Canada", "Shareholder is not resident in Canada at that time", "Share was not taxable Canadian property immediately before that time", "Marked debt: prose conditions"]
  overrides := [{ kind := .notwithstanding, target := "this Act", targetEncoded := false, words := "Notwithstanding any other provision of this Act", note := "Steps up cost of non-TCP shares of immigrating corporation to FMV for non-resident shareholders" }, { kind := .deeming, target := "52(8)", targetEncoded := true, words := "is deemed to be equal to the fair market value of the share at that time.", note := "Deems share cost equal to FMV on corporate immigration for non-resident non-TCP holders" }]
  quote := "Notwithstanding any other provision of this Act, where at any time a corporation becomes resident in Canada, the cost to any shareholder who is not at that time resident in Canada of any share of the corporation’s capital stock, other than a share that was taxable Canadian property immediately before that time, is deemed to be equal to the fair market value of the share at that time."
  formula := none
  amounts := []
  defLinks := []
}

def rule_ITA_53_1 : Rule := {
  id := "ITA-53-1"
  provision := "53(1)"
  sectionLabel := "53"
  kind := .definition
  actor := "taxpayer"
  statement := "In computing a taxpayer's adjusted cost base of property at any time, applicable amounts under paragraphs (a) to (t) are added to cost — including s. 40(3) negative-ACB deemed gains (a), s. 84(1) deemed dividends (b), capital contributions (c), partnership income/contributions (e), superficial losses (f), s. 7 employee stock option benefits (j), and flow-through entity additions (r)."
  conditions := ["Taxpayer computes adjusted cost base of property at any time", "One or more of the 30 statutory addition paragraphs (53(1)(a) through (t)) applies", "Marked debt: prose conditions summarizing the 30 addition paragraphs in s. 53(1)"]
  overrides := []
  quote := "In computing the adjusted cost base to a taxpayer of property at any time, there shall be added to the cost to the taxpayer of the property such of the following amounts in respect of the property as are applicable"
  formula := none
  amounts := []
  defLinks := []
}

def rule_ITA_53_1p1 : Rule := {
  id := "ITA-53-1.1"
  provision := "53(1.1)"
  sectionLabel := "53"
  kind := .definition
  actor := "taxpayer"
  statement := "For s. 53(1)(c), a pre-May 7, 1974 s. 85 election disposition where consideration did not include shares of the corporation is deemed a contribution of capital equal to max(0, agreed_amount - fmv_consideration)."
  conditions := ["Disposition of property occurred before May 7, 1974", "Taxpayer and corporation made a s. 85 election in respect of the property", "Consideration received did not include shares of the corporation", "Marked debt: prose conditions"]
  overrides := [{ kind := .deeming, target := "53(1)", targetEncoded := true, words := "the disposition of property shall be deemed to be a contribution of capital equal to the amount, if any, by which", note := "Feeds into s. 53(1)(c) capital-contribution ACB addition" }]
  quote := "For the purposes of paragraph 53(1)(c), where there has been a disposition of property before May 7, 1974 and (a) the taxpayer and the corporation referred to in that paragraph have made an election under section 85 in respect of that property, and (b) the consideration received by the taxpayer for the property did not include shares of the capital stock of the corporation, the disposition of property shall be deemed to be a contribution of capital equal to the amount, if any, by which"
  formula := some (Expr.excess (Expr.var "agreed_amount") (Expr.var "fmv_consideration"))
  amounts := []
  defLinks := ["ITA-53-1"]
}

def rule_ITA_53_1p2 : Rule := {
  id := "ITA-53-1.2"
  provision := "53(1.2)"
  sectionLabel := "53"
  kind := .definition
  actor := "taxpayer"
  statement := "For s. 53(1)(r) (flow-through entity before 2005), if the FMV of all a taxpayer's interests in and shares of a flow-through entity is nil on disposition, the FMV of each such interest or share is deemed to be $1."
  conditions := ["Taxpayer disposes of interests in and shares of a flow-through entity for s. 53(1)(r)", "FMV of all such interests and shares is nil at disposition", "Marked debt: prose conditions"]
  overrides := [{ kind := .deeming, target := "53(1)", targetEncoded := true, words := "the fair market value of each such interest or share at that time is deemed to be $1.", note := "Prevents division by zero in s. 53(1)(r) flow-through entity ACB addition" }]
  quote := "For the purposes of paragraph (1)(r), if the fair market value of all of a taxpayer’s interests in, and shares of the capital stock of, a flow-through entity is nil when the taxpayer disposes of those interests and shares, the fair market value of each such interest or share at that time is deemed to be $1."
  formula := none
  amounts := [("deemed_fmv_dollars", ⟨1, 1⟩)]
  defLinks := ["ITA-53-1"]
}

def rule_ITA_53_2 : Rule := {
  id := "ITA-53-2"
  provision := "53(2)"
  sectionLabel := "53"
  kind := .definition
  actor := "taxpayer"
  statement := "In computing a taxpayer's adjusted cost base of property at any time, applicable amounts under paragraphs (a) to (x) are deducted — including non-taxable dividends and PUC returns on shares (a), partnership losses/drawings (c), s. 80 debt-forgiveness reductions (g.1), trust capital distributions (h), and s. 53(2.1) government-assistance reductions (s)."
  conditions := ["Taxpayer computes adjusted cost base of property at any time", "One or more of the 29 statutory deduction paragraphs (53(2)(a) through (x)) applies", "Marked debt: prose conditions summarizing the 29 deduction paragraphs in s. 53(2)"]
  overrides := []
  quote := "In computing the adjusted cost base to a taxpayer of property at any time, there shall be deducted such of the following amounts in respect of the property as are applicable"
  formula := none
  amounts := []
  defLinks := []
}

def rule_ITA_53_2p1 : Rule := {
  id := "ITA-53-2.1"
  provision := "53(2.1)"
  sectionLabel := "53"
  kind := .permission
  actor := "taxpayer"
  statement := "For s. 53(2)(s), a taxpayer receiving an amount otherwise included under s. 12(1)(x) for the cost of non-depreciable property acquired in the year, the 3 preceding years, or the following year may elect by the relevant filing-due date to reduce cost by a specified amount not exceeding min(acb_without_s, assistance_received) (or nil if disposed of before the year)."
  conditions := ["Taxpayer receives an amount otherwise included in income under s. 12(1)(x) for non-depreciable property acquired within [-3, +1] taxation years", "Taxpayer elects on or before filing-due date for the receipt year (or following year if acquired then)", "acb_without_s is determined without reference to s. 53(2)(s) at the time the property was acquired (s. 53(2.1)(a))", "Formula computes the maximum permissible election amount when property has not been disposed of before the year (nil if disposed of before the year)", "Marked debt: prose conditions"]
  overrides := [{ kind := .exception, target := "12(1)(x)", targetEncoded := false, words := "receives an amount that would, but for this subsection, be included in the taxpayer’s income under paragraph 12(1)(x)", note := "Allows ACB reduction under s. 53(2)(s) in lieu of s. 12(1)(x) income inclusion" }]
  quote := "For the purpose of paragraph 53(2)(s), where in a taxation year a taxpayer receives an amount that would, but for this subsection, be included in the taxpayer’s income under paragraph 12(1)(x) in respect of the cost of a property (other than depreciable property)"
  formula := some (Expr.lesser (Expr.var "acb_without_s") (Expr.var "assistance_received"))
  amounts := [("preceding_years", ⟨3, 1⟩), ("following_years", ⟨1, 1⟩)]
  defLinks := ["ITA-53-2"]
}

def rule_ITA_53_4 : Rule := {
  id := "ITA-53-4"
  provision := "53(4)"
  sectionLabel := "53"
  kind := .definition
  actor := "transferee"
  statement := "Where a vendor disposes of a specified property with proceeds determined under s. 48.1(1)(c), s. 70, 73, 85(1), 87(4)(a)/(c), 88(1)(a), 97(2), 98(2)/(3)(f)/(5)(f), 104(4), 107(2)(a)/(2.1)(a), 107.4(3)(a), 111(4)(e), or 128.1, the transferee deducts and adds back max(0, g1_deductions - vendor_capital_gain) to preserve s. 53(2)(g.1) tracking."
  conditions := ["Vendor (person or partnership) disposes of a specified property", "Proceeds of disposition are determined under one of the rollover or deemed-disposition provisions listed in s. 53(4)", "vendor_capital_gain is computed without reference to s. 40(1)(a)(iii) reserve and s. 100(2)", "Marked debt: prose conditions"]
  overrides := []
  quote := "If at any time in a taxation year a person or partnership (in this subsection referred to as the “vendor”) disposes of a specified property and the proceeds of disposition of the property are determined under paragraph 48.1(1)(c), section 70 or 73, subsection 85(1)"
  formula := some (Expr.excess (Expr.var "g1_deductions") (Expr.var "vendor_capital_gain"))
  amounts := []
  defLinks := ["ITA-48.1-1", "ITA-53-2"]
}

def rule_ITA_53_5 : Rule := {
  id := "ITA-53-5"
  provision := "53(5)"
  sectionLabel := "53"
  kind := .definition
  actor := "transferee"
  statement := "Where a vendor disposes of a specified property to a non-arm's-length transferee (disregarding certain s. 251(5)(b) rights) and proceeds are not determined under any provision listed in s. 53(4), the transferee deducts and adds back max(0, g1_deductions - vendor_capital_gain) to preserve s. 53(2)(g.1) tracking."
  conditions := ["Vendor disposes of a specified property to a non-arm's-length transferee (with s. 80(2)(j) and s. 251(5)(b) reading rules)", "Proceeds of disposition are not determined under any provision listed in s. 53(4)", "vendor_capital_gain is computed without reference to s. 40(1)(a)(iii) reserve and s. 100(2) (s. 53(5)(e)(ii))", "Marked debt: prose conditions"]
  overrides := [{ kind := .exception, target := "53(4)", targetEncoded := true, words := "the proceeds of the disposition are not determined under any of the provisions referred to in subsection 53(4)", note := "Applies to non-arm's-length specified-property transfers not covered by s. 53(4)" }]
  quote := "the proceeds of the disposition are not determined under any of the provisions referred to in subsection 53(4)"
  formula := some (Expr.excess (Expr.var "g1_deductions") (Expr.var "vendor_capital_gain"))
  amounts := []
  defLinks := ["ITA-53-2", "ITA-53-4"]
}

def rule_ITA_53_6 : Rule := {
  id := "ITA-53-6"
  provision := "53(6)"
  sectionLabel := "53"
  kind := .definition
  actor := "new corporate entity"
  statement := "Where a new corporate entity acquires capital property that is a specified property on the amalgamation or merger of 2 or more predecessor corporations, the new entity deducts and adds back the predecessor's s. 53(2)(g.1) total (unless otherwise deducted under s. 53(2)(g.1))."
  conditions := ["New corporate entity acquires specified capital property on amalgamation or merger of 2 or more predecessor corporations", "Amounts not otherwise deducted under s. 53(2)(g.1) for the new entity", "Marked debt: prose conditions"]
  overrides := []
  quote := "Where a capital property that is a specified property is acquired by a new corporate entity at any time as a result of the amalgamation or merger of 2 or more predecessor corporations"
  formula := none
  amounts := [("min_predecessor_corps", ⟨2, 1⟩)]
  defLinks := ["ITA-53-2"]
}

def rules : List Rule := [rule_ITA_45_1, rule_ITA_45_2, rule_ITA_45_3, rule_ITA_45_4, rule_ITA_46_2, rule_ITA_46_3, rule_ITA_46_4, rule_ITA_47_1, rule_ITA_47_2, rule_ITA_47_3, rule_ITA_47p1, rule_ITA_48p1_1, rule_ITA_48p1_2, rule_ITA_48p1_3, rule_ITA_48p1_4, rule_ITA_48p1_5, rule_ITA_49_1, rule_ITA_49_2, rule_ITA_49_2p1, rule_ITA_49_3, rule_ITA_49_3p01, rule_ITA_49_3p1, rule_ITA_49_3p2, rule_ITA_49_4, rule_ITA_49_5, rule_ITA_49p1, rule_ITA_50_1, rule_ITA_50_1p1, rule_ITA_50_2, rule_ITA_50_3, rule_ITA_51_1, rule_ITA_51_2, rule_ITA_51_3, rule_ITA_51_4, rule_ITA_51p1, rule_ITA_52_1, rule_ITA_52_2, rule_ITA_52_3, rule_ITA_52_4, rule_ITA_52_7, rule_ITA_52_8, rule_ITA_53_1, rule_ITA_53_1p1, rule_ITA_53_1p2, rule_ITA_53_2, rule_ITA_53_2p1, rule_ITA_53_4, rule_ITA_53_5, rule_ITA_53_6]

def capitalGainsAcbRules : List Rule := rules

theorem ids_unique : idsUnique rules = true := by decide
theorem sections_exist : sectionsExist sectionLabels rules = true := by decide
theorem provisions_match_sections : provisionsMatchSections rules = true := by decide
theorem quotes_present : quotesPresent rules = true := by decide
theorem overrides_resolve : overridesResolve rules = true := by decide
theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide
theorem combo_edge_1 : edgeExists rules "ITA-45-1" "45(1)" .deeming = true := by decide
theorem combo_edge_2 : edgeExists rules "ITA-45-2" "45(1)" .deeming = true := by decide
theorem combo_edge_3 : edgeExists rules "ITA-45-2" "45(1)" .deeming = true := by decide
theorem combo_edge_4 : edgeExists rules "ITA-45-3" "45(1)" .exception = true := by decide
theorem combo_edge_5 : edgeExists rules "ITA-45-4" "45(3)" .notwithstanding = true := by decide
theorem combo_edge_6 : edgeExists rules "ITA-45-4" "45(3)" .deeming = true := by decide
theorem combo_edge_7 : edgeExists rules "ITA-46-2" "46(2)" .deeming = true := by decide
theorem combo_edge_8 : edgeExists rules "ITA-46-3" "46(2)" .deeming = true := by decide
theorem combo_edge_9 : edgeExists rules "ITA-46-4" "46(4)" .deeming = true := by decide
theorem combo_edge_10 : edgeExists rules "ITA-47-1" "47(1)" .deeming = true := by decide

/-! ## Golden cases and worked fact patterns (kernel-checked by decide) -/

-- Golden 1: s. 48.1(1) SBC going public, designated between ACB and FMV -> designated
theorem golden_48p1_1_middle :
    amountEq (evalExpr [("acb", ⟨10000, 1⟩), ("fmv", ⟨250000, 1⟩), ("designated", ⟨150000, 1⟩)]
      (rule_ITA_48p1_1.formula.getD (Expr.lit ⟨0, 1⟩))) ⟨150000, 1⟩ = true := by decide

-- Golden 2: s. 48.1(1) designated above FMV -> capped at FMV
theorem golden_48p1_1_cap_fmv :
    amountEq (evalExpr [("acb", ⟨10000, 1⟩), ("fmv", ⟨250000, 1⟩), ("designated", ⟨400000, 1⟩)]
      (rule_ITA_48p1_1.formula.getD (Expr.lit ⟨0, 1⟩))) ⟨250000, 1⟩ = true := by decide

-- Golden 3: s. 48.1(1) designated below ACB -> floored at ACB
theorem golden_48p1_1_floor_acb :
    amountEq (evalExpr [("acb", ⟨50000, 1⟩), ("fmv", ⟨250000, 1⟩), ("designated", ⟨20000, 1⟩)]
      (rule_ITA_48p1_1.formula.getD (Expr.lit ⟨0, 1⟩))) ⟨50000, 1⟩ = true := by decide

-- Golden 4: s. 48.1(4) late-filing penalty under $100/month cap: 1/4% of $20,000 * 6 mo = $300
theorem golden_48p1_4_rate_branch :
    amountEq (evalExpr [("proceeds", ⟨30000, 1⟩), ("acb", ⟨10000, 1⟩), ("months", ⟨6, 1⟩)]
      (rule_ITA_48p1_4.formula.getD (Expr.lit ⟨0, 1⟩))) ⟨300, 1⟩ = true := by decide

-- Golden 5: s. 48.1(4) late-filing penalty hits $100/month cap: min($500*6, $100*6) = $600
theorem golden_48p1_4_cap_branch :
    amountEq (evalExpr [("proceeds", ⟨210000, 1⟩), ("acb", ⟨10000, 1⟩), ("months", ⟨6, 1⟩)]
      (rule_ITA_48p1_4.formula.getD (Expr.lit ⟨0, 1⟩))) ⟨600, 1⟩ = true := by decide

-- Golden 6: s. 49(3) call option exercised: vendor proceeds = $100,000 + $5,000 = $105,000
theorem golden_49_3_call_exercised :
    amountEq (evalExpr [("proceeds_otherwise", ⟨100000, 1⟩), ("option_consideration", ⟨5000, 1⟩)]
      (rule_ITA_49_3.formula.getD (Expr.lit ⟨0, 1⟩))) ⟨105000, 1⟩ = true := by decide

-- Golden 7: s. 49(3.1) put option exercised: vendor proceeds = $80,000 - $3,000 = $77,000
theorem golden_49_3p1_put_exercised :
    amountEq (evalExpr [("proceeds_otherwise", ⟨80000, 1⟩), ("option_acb", ⟨3000, 1⟩)]
      (rule_ITA_49_3p1.formula.getD (Expr.lit ⟨0, 1⟩))) ⟨77000, 1⟩ = true := by decide

-- Golden 8: s. 50(2) PUP bad debt: ACB $12,000, prior PUP gain $4,000 -> deemed proceeds $8,000
theorem golden_50_2_pup_bad_debt :
    amountEq (evalExpr [("acb", ⟨12000, 1⟩), ("pup_gain", ⟨4000, 1⟩)]
      (rule_ITA_50_2.formula.getD (Expr.lit ⟨0, 1⟩))) ⟨8000, 1⟩ = true := by decide

-- Golden 9: s. 51(2) convertible property gift benefit: min($20k + $50k, $90k) = $70k
theorem golden_51_2_gift_portion :
    amountEq (evalExpr [("acb", ⟨20000, 1⟩), ("gift_portion", ⟨50000, 1⟩), ("fmv", ⟨90000, 1⟩)]
      (rule_ITA_51_2.formula.getD (Expr.lit ⟨0, 1⟩))) ⟨70000, 1⟩ = true := by decide

-- Golden 10: s. 52(1) income inclusion added to cost: $15,000 + $4,500 = $19,500
theorem golden_52_1_income_added :
    amountEq (evalExpr [("cost_otherwise", ⟨15000, 1⟩), ("income_included", ⟨4500, 1⟩)]
      (rule_ITA_52_1.formula.getD (Expr.lit ⟨0, 1⟩))) ⟨19500, 1⟩ = true := by decide

-- Golden 11: s. 52(7) subsidiary share cost capped at PUC increase: min($100k, $60k) = $60k
theorem golden_52_7_puc_cap :
    amountEq (evalExpr [("cost_otherwise", ⟨100000, 1⟩), ("puc_increase", ⟨60000, 1⟩)]
      (rule_ITA_52_7.formula.getD (Expr.lit ⟨0, 1⟩))) ⟨60000, 1⟩ = true := by decide

-- Golden 12: s. 53(4) rollover g.1 recomputation: excess($25k, $10k) = $15k
theorem golden_53_4_recomputation :
    amountEq (evalExpr [("g1_deductions", ⟨25000, 1⟩), ("vendor_capital_gain", ⟨10000, 1⟩)]
      (rule_ITA_53_4.formula.getD (Expr.lit ⟨0, 1⟩))) ⟨15000, 1⟩ = true := by decide

-- Worked fact pattern 1: Founder's SBC goes public (s. 48.1(1) + late penalty s. 48.1(4))
-- ACB $20,000, FMV $500,000, designated $420,000, filed 5 months late -> proceeds $420,000, penalty $500 (capped)
theorem fact_pattern_sbc_ipo_late_election :
    let p := evalExpr [("acb", ⟨20000, 1⟩), ("fmv", ⟨500000, 1⟩), ("designated", ⟨420000, 1⟩)]
      (rule_ITA_48p1_1.formula.getD (Expr.lit ⟨0, 1⟩))
    let pen := evalExpr [("proceeds", p), ("acb", ⟨20000, 1⟩), ("months", ⟨5, 1⟩)]
      (rule_ITA_48p1_4.formula.getD (Expr.lit ⟨0, 1⟩))
    amountEq p ⟨420000, 1⟩ = true && amountEq pen ⟨500, 1⟩ = true := by decide

-- Worked fact pattern 2: Convertible preferred share freeze with gift portion to child (s. 51(2))
-- ACB $10,000, FMV $100,000, gift portion $95,000 -> proceeds capped at FMV $100,000
theorem fact_pattern_convertible_gift_capped_at_fmv :
    amountEq (evalExpr [("acb", ⟨10000, 1⟩), ("gift_portion", ⟨95000, 1⟩), ("fmv", ⟨100000, 1⟩)]
      (rule_ITA_51_2.formula.getD (Expr.lit ⟨0, 1⟩))) ⟨100000, 1⟩ = true := by decide

-- Worked fact pattern 3: Government assistance election (s. 53(2.1)) + non-arm's-length transfer (s. 53(5))
-- Assistance $30,000 on $25,000 ACB -> max reduction $25,000; g.1 deductions $18,000, gain $20,000 -> 0 recomputation
theorem fact_pattern_assistance_and_nal_transfer :
    let red := evalExpr [("acb_without_s", ⟨25000, 1⟩), ("assistance_received", ⟨30000, 1⟩)]
      (rule_ITA_53_2p1.formula.getD (Expr.lit ⟨0, 1⟩))
    let recomp := evalExpr [("g1_deductions", ⟨18000, 1⟩), ("vendor_capital_gain", ⟨20000, 1⟩)]
      (rule_ITA_53_5.formula.getD (Expr.lit ⟨0, 1⟩))
    amountEq red ⟨25000, 1⟩ = true && amountEq recomp ⟨0, 1⟩ = true := by decide

end CaLaw.Rules.CapitalGainsAcb
