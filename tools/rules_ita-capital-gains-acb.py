#!/usr/bin/env python3
# Drafter: Google Gemini (google/gemini-4-neon)
# Reader: Google Gemini (google/gemini-4-neon, blind bilingual second reading)
"""Rules layer: Income Tax Act (I-3.3), block ita-capital-gains-acb:
Capital gains: change in use and adjusted cost base (Division B,
Subdivision c, s. 45, s. 46(2) to (4), and ss. 47 to 53).

This block encodes its whole registry scope:
- s. 45 (change in use, including the 45(2) and 45(3) elections and 45(4) bar);
- s. 46(2) to (4) (personal-use property part dispositions, sets, and corporate/
  partnership/trust PUP value decreases; s. 46(1) and (5) are in dependency
  block ita-capital-gains-core);
- s. 47 (identical properties);
- s. 47.1 (indexed security investment plans 1986 transition: live ss. 47.1(26.1),
  (27) and (28));
- s. 48 is repealed (1994, c. 21, s. 19(1)) — omitted;
- s. 48.1 (election when a small business corporation goes public, including late
  filing and penalty);
- s. 49 (options: grant, expiry, exercise, pre-1994 election, reassessment,
  extensions/renewals);
- s. 50 (bad debts, shares of bankrupt/insolvent corporations, PUP bad debts,
  1985 RHOSP deemed disposition);
- s. 51 (convertible property, related-person benefit rule, paid-up capital
  adjustment, and s. 85/86 application gate);
- s. 51.1 (conversion of debt obligation);
- s. 52 (cost of certain property: live ss. 52(1), (2), (3), (4), (7), (8);
  ss. 52(1.1) and (6) are repealed — omitted);
- s. 53 (adjustments to adjusted cost base: live ss. 53(1), (1.1), (1.2), (2),
  (2.1), (4), (5), (6); s. 53(3) is repealed — omitted).

Claim issue #151. Depends on ita-capital-gains-core (which encodes the core
s. 54, s. 248(1) and s. 257 definitions relied on here).

Run: python3 tools/rules_ita-capital-gains-acb.py
Then: lake build CaLaw
"""

import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "src-data", "cache.json")
XML_DIR = os.path.join(ROOT, "src-data", "laws-lois-xml", "eng", "acts")
CHAPTER = "I-3.3"
BLOCK = "ita-capital-gains-acb"
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "CapitalGainsAcb.lean")
NAMESPACE = "CaLaw.Rules.CapitalGainsAcb"
EXPORT = os.path.join(ROOT, "results", f"{BLOCK}-rules.json")

VARS = {
    # s. 46(2)
    "partAcb", "partAcbFraction", "partProceeds",
    # s. 48.1
    "acb", "fmv", "designated",
    "proceeds48_1", "monthsLate", "assessedPenalty", "previouslyPaid",
    # s. 50(2)
    "debtAcb", "pupDispositionGain",
    # s. 51(2), 51(3)
    "giftPortion", "fmvOld", "classFmvFraction", "totalNewFmv", "disallowedLoss",
    "totalPucIncrease", "oldPuc", "pucIncreaseRatio",
    "actualDeemedDividends", "hypotheticalDeemedDividends", "priorPucReductions",
    # s. 52(3), 52(7)
    "stockDividendAmount", "stockDividendFmv", "netDeductible112",
    "deemedGain55_2c", "reduction55_2_3b", "s15_1_1Inclusion",
    "costOtherwiseDetermined", "pucIncrease",
    # s. 53(1.1), 53(2.1), 53(4), 53(5)
    "electedAmount", "fmvConsideration",
    "acbAtAcquisition", "amountReceived",
    "vendorG1Total", "vendorGainWithoutReserve",
}

KINDS = {
    "duty", "prohibition", "permission", "power", "definition",
    "penalty", "exemption",
}
OKINDS = {
    "subjectTo", "notwithstanding", "forGreaterCertainty",
    "exception", "deeming",
}


def lit(x):
    return {"lit": str(x)}


def var(x):
    return {"var": x}


def add(a, b):
    return {"add": [a, b]}


def sub(a, b):
    return {"sub": [a, b]}


def mul(a, b):
    return {"mul": [a, b]}


def rate(r, e):
    return {"rate": [r, e]}


def excess(a, b):
    return {"excess": [a, b]}


def lesser(a, b):
    return {"lesser": [a, b]}


def greater(a, b):
    return {"greater": [a, b]}


def edge(kind, target, words, note=""):
    return {"kind": kind, "target": target, "words": words, "note": note}


def rule(rid, provision, section, kind, actor, statement, *,
         conditions=(), overrides=(), quote="",
         formula=None, amounts=(), def_links=()):
    return {
        "id": rid,
        "provision": provision,
        "section": section,
        "kind": kind,
        "actor": actor,
        "statement": statement,
        "conditions": list(conditions),
        "overrides": list(overrides),
        "quote": quote,
        "formula": formula,
        "amounts": list(amounts),
        "defLinks": list(def_links),
    }


ACT = "the Act"
TAXPAYER = "a taxpayer"
INDIVIDUAL = "an individual"
CORPORATION = "a corporation"
TRUST = "a trust"
MINISTER = "the Minister"

DATA = [
    # =====================================================================
    # Section 45: Change in use
    # =====================================================================
    rule(
        "ITA-45-1A", "45(1)(a)", "45", "definition", ACT,
        "For the purposes of Subdivision c, where a taxpayer who acquired property for another purpose commences at a later time to use it for gaining or producing income, or who acquired property for gaining or producing income commences at a later time to use it for another purpose, the taxpayer is deemed to have disposed of the property at that later time for proceeds equal to its fair market value at that time and immediately thereafter reacquired it at a cost equal to that fair market value.",
        conditions=[
            "the taxpayer acquired property for another purpose and later commenced to use it for gaining or producing income, or acquired it for gaining or producing income and later commenced to use it for another purpose",
        ],
        overrides=[
            edge("deeming", "disposition of property on full change in use at fair market value",
                 "the taxpayer shall be deemed to have",
                 "subpara. (iii) deems a disposition at that later time for proceeds equal to FMV."),
            edge("deeming", "immediate reacquisition of property on full change in use at fair market value",
                 "immediately thereafter reacquired it at a cost equal to that fair market value",
                 "subpara. (iv) deems immediate reacquisition at a cost equal to that FMV."),
        ],
        quote="having acquired property for some other purpose, has commenced at a later time to use it for the purpose of gaining or producing income",
    ),
    rule(
        "ITA-45-1B", "45(1)(b)", "45", "definition", ACT,
        "For the purposes of Subdivision c, where property has since acquisition been regularly used in part for gaining or producing income and in part for some other purpose, the taxpayer is deemed to have acquired the non-income-use proportion of the property at a cost equal to the same proportion of the whole property's cost, and on disposition the proceeds of disposition of that proportion are deemed to be the same proportion of the whole property's proceeds.",
        conditions=[
            "since acquisition, the property has been regularly used in part for gaining or producing income and in part for some other purpose",
            "for the deemed proceeds rule, the property has been disposed of",
        ],
        overrides=[
            edge("deeming", "proportional acquisition and cost of non-income-use portion of mixed-use property",
                 "the taxpayer shall be deemed to have acquired, for that other purpose, the proportion of the property",
                 "first deeming in para. (b): acquisition and cost of the non-income proportion."),
            edge("deeming", "proportional proceeds of disposition of non-income-use portion of mixed-use property",
                 "the proceeds of disposition of the proportion of the property deemed to have been acquired for that other purpose shall be deemed to be the same proportion",
                 "second deeming in para. (b): proceeds on disposition of the mixed-use property."),
        ],
        quote="where property has, since it was acquired by a taxpayer, been regularly used in part for the purpose of gaining or producing income and in part for some other purpose",
    ),
    rule(
        "ITA-45-1C", "45(1)(c)", "45", "definition", ACT,
        "For the purposes of Subdivision c, where after acquisition there is a change in the relation between the regular income-producing use and regular other-purpose use of property: (i) if other-purpose use increases, the taxpayer is deemed to have disposed of the property for proceeds equal to the increase proportion of its fair market value at that time and immediately reacquired it at a cost equal to those proceeds; (ii) if other-purpose use decreases, the taxpayer is deemed to have disposed of the property for proceeds equal to the decrease proportion of its fair market value at that time and immediately reacquired it at a cost equal to those proceeds.",
        conditions=[
            "at any time after the taxpayer acquired the property, there has been a change in the relation between regular income-producing use and regular other-purpose use",
        ],
        overrides=[
            edge("deeming", "deemed disposition on increase in non-income use at proportional FMV",
                 "if the use regularly made of the property for those other purposes has increased, the taxpayer shall be deemed to have",
                 "clause (i)(A) deems disposition for proceeds equal to (increase / whole use) * FMV."),
            edge("deeming", "deemed immediate reacquisition on increase in non-income use",
                 "immediately thereafter reacquired the property so disposed of at a cost equal to the proceeds referred to in clause 45(1)(c)(i)(A)",
                 "clause (i)(B) deems immediate reacquisition at that same amount."),
            edge("deeming", "deemed disposition on decrease in non-income use at proportional FMV",
                 "if the use regularly made of the property for those other purposes has decreased, the taxpayer shall be deemed to have",
                 "clause (ii)(A) deems disposition for proceeds equal to (decrease / whole use) * FMV."),
            edge("deeming", "deemed immediate reacquisition on decrease in non-income use",
                 "immediately thereafter reacquired the property so disposed of at a cost equal to the proceeds referred to in clause 45(1)(c)(ii)(A)",
                 "clause (ii)(B) deems immediate reacquisition at that same amount."),
        ],
        quote="where, at any time after a taxpayer has acquired property, there has been a change in the relation between the use regularly made by the taxpayer of the property for gaining or producing income and the use regularly made of the property for other purposes",
    ),
    rule(
        "ITA-45-1D", "45(1)(d)", "45", "definition", ACT,
        "In applying s. 45(1) in respect of a non-resident taxpayer, every reference to 'gaining or producing income' is read as a reference to 'gaining or producing income from a source in Canada'.",
        conditions=[
            "s. 45(1) is being applied in respect of a non-resident taxpayer",
        ],
        overrides=[
            edge("exception", "45(1)(a)",
                 "shall be read as a reference to",
                 "modifies the reading of 'gaining or producing income' across s. 45(1)(a)-(c) for non-resident taxpayers."),
            edge("exception", "45(1)(b)",
                 "shall be read as a reference to",
                 ""),
            edge("exception", "45(1)(c)",
                 "shall be read as a reference to",
                 ""),
            edge("deeming", "reading of gaining or producing income for non-resident taxpayers under s. 45(1)",
                 "shall be read as a reference to",
                 "directs that 'gaining or producing income' be read as 'gaining or producing income from a source in Canada'."),
        ],
        quote="in applying this subsection in respect of a non-resident taxpayer, a reference to",
    ),
    rule(
        "ITA-45-2", "45(2)", "45", "permission", TAXPAYER,
        "For the purposes of Subdivision c and s. 13, a taxpayer may elect in the taxpayer's Part I return of income for a taxation year so that: (a) where s. 45(1)(a)(i) or s. 13(7)(b) would otherwise apply, the taxpayer is deemed not to have begun to use the property for gaining or producing income; (b) where s. 45(1)(c)(ii) or s. 13(7)(d)(i) would otherwise apply, the taxpayer is deemed not to have increased income-producing use relative to other-purpose use; and (c) if the taxpayer rescinds the election in a subsequent taxation year's return, (i) where para. (a) applied, the taxpayer is deemed to have begun to use the property for gaining or producing income on the first day of that subsequent year, and (ii) where para. (b) applied, the taxpayer is deemed to have increased regular income-producing use on the first day of that subsequent year by the amount that would have been the increase in the election year if the election had not been made.",
        conditions=[
            "the taxpayer elects in respect of the property in the taxpayer's Part I return of income for the taxation year",
            "for para. (a), s. 45(1)(a)(i) or s. 13(7)(b) would otherwise apply to the property for the year",
            "for para. (b), s. 45(1)(c)(ii) or s. 13(7)(d)(i) would otherwise apply to the property for the year",
            "for para. (c), the taxpayer rescinds the election in the taxpayer's Part I return for a subsequent taxation year",
        ],
        overrides=[
            edge("exception", "45(1)(a)",
                 "if subparagraph (1)(a)(i) or paragraph 13(7)(b) would otherwise apply to the property for the taxation year",
                 "the election displaces s. 45(1)(a)(i) (and external s. 13(7)(b)) while it remains in force."),
            edge("exception", "45(1)(c)",
                 "if subparagraph (1)(c)(ii) or 13(7)(d)(i) would otherwise apply to the property for the taxation year",
                 "the election displaces s. 45(1)(c)(ii) (and external s. 13(7)(d)(i)) while it remains in force."),
            edge("deeming", "taxpayer deemed not to have begun income-producing use under s. 45(2)(a)",
                 "the taxpayer is deemed not to have begun to use the property for the purpose of gaining or producing income",
                 "displaces s. 45(1)(a)(i) and s. 13(7)(b) while the election stands."),
            edge("deeming", "taxpayer deemed not to have increased income-producing use under s. 45(2)(b)",
                 "the taxpayer is deemed not to have increased the use regularly made of the property for the purpose of gaining or producing income",
                 "displaces s. 45(1)(c)(ii) and s. 13(7)(d)(i) while the election stands."),
            edge("deeming", "deemed start of income-producing use on first day of rescission year under s. 45(2)(c)(i)",
                 "the taxpayer is deemed to have begun to use the property for the purpose of gaining or producing income on the first day of the subsequent taxation year",
                 "effect of rescinding a para. (a) election."),
            edge("deeming", "deemed increase in income-producing use on first day of rescission year under s. 45(2)(c)(ii)",
                 "the taxpayer is deemed to have increased the use regularly made of the property for the purpose of gaining or producing income on the first day of the subsequent taxation year",
                 "effect of rescinding a para. (b) election."),
        ],
        quote="For the purposes of this Subdivision and section 13, if a taxpayer elects in respect of any property of the taxpayer in the taxpayer’s return of income for a taxation year under this Part",
    ),
    rule(
        "ITA-45-3", "45(3)", "45", "permission", TAXPAYER,
        "If property acquired in whole or in part for gaining or producing income ceases in whole or in part to be used for that purpose and becomes (or becomes part of) the taxpayer's principal residence, the taxpayer may elect by written notice to the Minister on or before the earlier of 90 days after a Ministerial demand for the election and the taxpayer's filing-due date for the year of actual disposition, whereupon s. 45(1)(a) and s. 45(1)(c) do not apply to deem a disposition and reacquisition at the time of change in use.",
        conditions=[
            "the property was acquired by the taxpayer in whole or in part for gaining or producing income",
            "the property ceases in whole or in part to be used for that purpose and becomes, or becomes part of, the taxpayer's principal residence",
            "the taxpayer notifies the Minister in writing on or before the earlier of (a) 90 days after a Ministerial demand for an election under s. 45(3) is sent, and (b) the taxpayer's filing-due date for the year of actual disposition",
        ],
        overrides=[
            edge("exception", "45(1)(a)",
                 "paragraphs (1)(a) and (c) shall not apply to deem the taxpayer to have disposed of the property at that time and to have reacquired it immediately thereafter",
                 "election displaces deemed disposition and reacquisition under s. 45(1)(a); subject to the s. 45(4) CCA bar."),
            edge("exception", "45(1)(c)",
                 "paragraphs (1)(a) and (c) shall not apply to deem the taxpayer to have disposed of the property at that time and to have reacquired it immediately thereafter",
                 ""),
        ],
        amounts=[("ministerial demand election deadline in days", 90, 1)],
        quote="If at any time a property that was acquired by a taxpayer for the purpose of gaining or producing income, or that was acquired in part for that purpose, ceases in whole or in part to be used for that purpose and becomes, or becomes part of, the principal residence of the taxpayer",
    ),
    rule(
        "ITA-45-4", "45(4)", "45", "prohibition", TAXPAYER,
        "Notwithstanding s. 45(3), a s. 45(3) election is deemed not to have been made in respect of a change in use of property if any capital cost allowance deduction under regulations made under s. 20(1)(a) has been allowed in respect of the property for any taxation year ending after 1984 and on or before the change in use to the taxpayer, the taxpayer's spouse or common-law partner, or a trust under which either is a beneficiary.",
        conditions=[
            "any deduction under regulations made under s. 20(1)(a) (capital cost allowance) in respect of the property was allowed for any taxation year ending after 1984 and on or before the change in use",
            "the deduction was allowed to the taxpayer, the taxpayer's spouse or common-law partner, or a trust under which the taxpayer or the taxpayer's spouse or common-law partner is a beneficiary",
        ],
        overrides=[
            edge("notwithstanding", "45(3)",
                 "Notwithstanding subsection 45(3)",
                 "overrides the s. 45(3) principal-residence deferral election whenever post-1984 CCA was claimed."),
            edge("deeming", "s. 45(3) election deemed not to have been made",
                 "an election described in that subsection shall be deemed not to have been made",
                 "nullifies the election."),
        ],
        quote="Notwithstanding subsection 45(3), an election described in that subsection shall be deemed not to have been made in respect of a change in use of property if any deduction in respect of the property has been allowed for any taxation year ending after 1984 and on or before the change in use",
    ),

    # =====================================================================
    # Section 46(2)-(4): Personal-use property (part dispositions, sets,
    # corporate/partnership/trust PUP value decrease)
    # Note: s. 46(1) and s. 46(5) are encoded in ita-capital-gains-core.
    # =====================================================================
    rule(
        "ITA-46-2A", "46(2)(a)", "46", "definition", ACT,
        "For the purposes of Subdivision c, where a taxpayer disposes of part of a personal-use property (other than part of an excluded property disposed of in charitable/cultural/ecological gift circumstances under s. 110.1(1) or s. 118.1(1)) and retains another part, the adjusted cost base of the disposed part immediately before disposition is deemed to be the greater of its adjusted cost base otherwise determined and the part's ACB proportion of $1,000. In the typed formula, partAcbFraction supplies the ratio (partAcb / wholePropertyAcb) as one exact rational amount because Expr has no division by a variable.",
        conditions=[
            "the taxpayer disposed of part of a personal-use property owned by the taxpayer and retained another part of the property",
            "the part is not part of an excluded property (s. 46(5), encoded in ita-capital-gains-core) disposed of in circumstances to which s. 110.1(1) or the s. 118.1(1) definitions total charitable gifts, total cultural gifts or total ecological gifts apply",
        ],
        overrides=[
            edge("exception", "excluded property gifted under s. 110.1(1) or s. 118.1(1)",
                 "other than a part of an excluded property disposed of in circumstances to which subsection 110.1(1)",
                 "carves out gifting-arrangement excluded property from the $1,000 proportional floor."),
            edge("deeming", "adjusted cost base of disposed part of personal-use property",
                 "the adjusted cost base to the taxpayer, immediately before the disposition, of the part so disposed of shall be deemed to be the greater of",
                 "sets the proportional $1,000 floor on the part's ACB."),
        ],
        formula=greater(var("partAcb"), mul(var("partAcbFraction"), lit(1000))),
        amounts=[("personal-use property floor base", 1000, 1)],
        quote="the adjusted cost base to the taxpayer, immediately before the disposition, of the part so disposed of shall be deemed to be the greater of",
    ),
    rule(
        "ITA-46-2B", "46(2)(b)", "46", "definition", ACT,
        "For the purposes of Subdivision c, where a taxpayer disposes of part of a personal-use property (other than part of an excluded property gifted under s. 110.1(1) or s. 118.1(1)) and retains another part, the proceeds of disposition of the disposed part are deemed to be the greater of its proceeds of disposition otherwise determined and the proportional $1,000 amount determined under s. 46(2)(a)(ii). In the typed formula, partAcbFraction supplies the ratio (partAcb / wholePropertyAcb) as one exact rational amount.",
        conditions=[
            "the taxpayer disposed of part of a personal-use property owned by the taxpayer and retained another part of the property",
            "the part is not part of an excluded property (s. 46(5), encoded in ita-capital-gains-core) disposed of in circumstances to which s. 110.1(1) or the s. 118.1(1) definitions total charitable gifts, total cultural gifts or total ecological gifts apply",
        ],
        overrides=[
            edge("exception", "excluded property gifted under s. 110.1(1) or s. 118.1(1)",
                 "other than a part of an excluded property disposed of in circumstances to which subsection 110.1(1)",
                 "carves out gifting-arrangement excluded property from the $1,000 proportional floor."),
            edge("deeming", "proceeds of disposition of disposed part of personal-use property",
                 "the proceeds of disposition of the part so disposed of shall be deemed to be the greater of",
                 "sets the proportional $1,000 floor on the part's proceeds."),
        ],
        formula=greater(var("partProceeds"), mul(var("partAcbFraction"), lit(1000))),
        amounts=[("personal-use property floor base", 1000, 1)],
        quote="the proceeds of disposition of the part so disposed of shall be deemed to be the greater of",
    ),
    rule(
        "ITA-46-3", "46(3)", "46", "definition", ACT,
        "For the purposes of Subdivision c, where personal-use properties of a taxpayer that would ordinarily be disposed of in one disposition as a set have been disposed of by more than one disposition so that all are acquired by one person or a non-arm's-length group, and had a total fair market value greater than $1,000 immediately before the first disposition, the properties are deemed to be a single personal-use property and each disposition is deemed to be a disposition of a part of that property (engaging s. 46(2)).",
        conditions=[
            "the properties are personal-use properties of the taxpayer that would ordinarily be disposed of in one disposition as a set",
            "they have been disposed of by more than one disposition so that all have been acquired by one person or by a group of persons not dealing with each other at arm's length",
            "immediately before the first disposition, the properties had a total fair market value greater than $1,000",
        ],
        overrides=[
            edge("deeming", "set of personal-use properties deemed a single personal-use property",
                 "the properties shall be deemed to be a single personal-use property",
                 "aggregates the set so only one $1,000 floor applies across the set."),
            edge("deeming", "each separate disposition of set items deemed a part disposition",
                 "each such disposition shall be deemed to be a disposition of a part of that property",
                 "triggers the proportional floor in s. 46(2) instead of separate $1,000 floors under s. 46(1)."),
        ],
        amounts=[("set total FMV threshold", 1000, 1)],
        quote="the properties shall be deemed to be a single personal-use property and each such disposition shall be deemed to be a disposition of a part of that property.",
    ),
    rule(
        "ITA-46-4", "46(4)", "46", "definition", ACT,
        "Where it may reasonably be regarded that, because of a decrease in the fair market value of personal-use property of a corporation, partnership or trust, a taxpayer's gain from disposing of a share of the corporation or an interest in the trust or partnership became a loss or was reduced, or the taxpayer's loss was increased, the gain or loss is deemed to be the amount it would have been had the decrease not occurred.",
        conditions=[
            "there is a decrease in the fair market value of personal-use property of a corporation, partnership or trust",
            "it may reasonably be regarded that because of that decrease, the taxpayer's gain from disposing of a share of the corporation or an interest in the trust or partnership became a loss or is less than it would have been, or the taxpayer's loss is greater than it would have been",
        ],
        overrides=[
            edge("deeming", "gain or loss on share or trust/partnership interest excluding PUP value decrease",
                 "the amount of the gain or loss, as the case may be, shall be deemed to be the amount that it would have been but for the decrease",
                 "prevents converting a non-deductible personal-use property loss into a capital loss on shares or trust/partnership interests."),
        ],
        quote="the amount of the gain or loss, as the case may be, shall be deemed to be the amount that it would have been but for the decrease.",
    ),

    # =====================================================================
    # Section 47: Identical properties
    # =====================================================================
    rule(
        "ITA-47-1", "47(1)", "47", "definition", ACT,
        "Where after 1971 a taxpayer who owns one or more identical properties acquired after 1971 acquires one or more additional identical properties ('newly-acquired properties'), then for computing the adjusted cost base of each identical property at any subsequent time: (a) each previously-acquired property is deemed disposed of immediately before acquisition for proceeds equal to its ACB immediately before acquisition; (b) each identical property is deemed acquired at a cost equal to (total prior ACBs + cost of newly-acquired properties determined without reference to s. 47) divided by the total number of identical properties owned immediately after (or the s. 47(2) quotient for bonds/obligations); (c) an amount A/B (total prior s. 53(2)(g.1) deductions divided by the same count or s. 47(2) quotient) is deducted in computing each property's ACB; and (d) the same amount determined under (c) is added in computing each property's ACB (carrying forward s. 53(2)(g.1) debt-forgiveness/cost-reduction tracking). Prose formula only: Expr has no division by a variable count B.",
        conditions=[
            "the acquisition occurs at a particular time after 1971",
            "the taxpayer already owns one or more identical properties acquired after 1971 and acquires one or more newly-acquired identical properties",
        ],
        overrides=[
            edge("deeming", "deemed disposition of previously-acquired identical properties at ACB",
                 "the taxpayer shall be deemed to have disposed of each such previously-acquired property immediately before the particular time for proceeds equal to its adjusted cost base",
                 "para. (a) resets the pool without triggering gain or loss."),
            edge("deeming", "deemed averaged acquisition cost of each identical property",
                 "the taxpayer shall be deemed to have acquired the identical property at the particular time at a cost equal to the quotient obtained",
                 "para. (b) establishes weighted-average cost across the identical pool."),
        ],
        quote="for the purposes of computing, at any subsequent time, the adjusted cost base of the taxpayer of each such identical property",
        def_links=["ITA-47-2", "ITA-47-3"],
    ),
    rule(
        "ITA-47-2", "47(2)", "47", "definition", ACT,
        "For the purposes of s. 47(1), where a group of identical properties is a group of identical bonds, debentures, bills, notes or similar obligations issued by a debtor, the divisor in s. 47(1)(b)(ii) is read as the quotient obtained when the total principal amounts of all such identical obligations owned immediately after acquisition is divided by the principal amount of the particular obligation.",
        conditions=[
            "the group of identical properties referred to in s. 47(1) consists of identical bonds, debentures, bills, notes or similar obligations issued by a debtor",
        ],
        overrides=[
            edge("exception", "47(1)",
                 "subparagraph 47(1)(b)(ii) shall be read as follows",
                 "replaces the unit-count divisor in s. 47(1)(b)(ii) with principal-amount weighting for identical debt obligations."),
            edge("deeming", "reading of s. 47(1)(b)(ii) divisor for identical debt obligations",
                 "subparagraph 47(1)(b)(ii) shall be read as follows",
                 ""),
        ],
        quote="where a group of identical properties referred to in that subsection is a group of identical bonds, debentures, bills, notes or similar obligations issued by a debtor, subparagraph 47(1)(b)(ii) shall be read as follows",
    ),
    rule(
        "ITA-47-3", "47(3)", "47", "definition", ACT,
        "For the purpose of s. 47(1), a security (within the meaning of s. 7(7)) acquired by a taxpayer after February 27, 2000 is deemed not to be identical to any other security acquired by the taxpayer if (a) it is acquired in circumstances to which any of s. 7(1.1), 7(1.5), 7(8) or 147(10.1) applies, or (b) it is a security to which s. 7(1.31) applies.",
        conditions=[
            "the property is a security within the meaning of s. 7(7) acquired after February 27, 2000",
            "(a) acquired in circumstances to which s. 7(1.1), (1.5) or (8) or s. 147(10.1) applies, OR (b) s. 7(1.31) applies to the security",
        ],
        overrides=[
            edge("deeming", "employee option or DPSP security deemed not identical to any other security",
                 "is deemed not to be identical to any other security acquired by the taxpayer",
                 "prevents cost averaging under s. 47(1) from blending deferred employee-option or DPSP securities with other holdings."),
        ],
        quote="a security (within the meaning assigned by subsection 7(7)) acquired by a taxpayer after February 27, 2000 is deemed not to be identical to any other security acquired by the taxpayer",
    ),

    # =====================================================================
    # Section 47.1: Indexed Security Investment Plans (1986 transition)
    # Note: ss. 47.1(1)-(26) are no longer in the consolidated text; only
    # ss. 47.1(26.1), (27) and (28) remain live.
    # =====================================================================
    rule(
        "ITA-47.1-26.1", "47.1(26.1)", "47.1", "definition", ACT,
        "Words and expressions used in s. 47.1(27) and s. 47.1(28) have the meanings assigned to them by s. 47.1(1) to (26) of the Income Tax Act, R.S.C. 1952, c. 148, as they read on July 1, 1986 (English) or January 1, 1986 (French: 'au 1er janvier 1986'), insofar as not inconsistent with s. 47.1(27) and s. 47.1(28). Bilingual escalation (R. v. Daoust): the English and French reference dates conflict by six months with no shared reading (both languages use January 1, 1986 in subsections (27) and (28)).",
        conditions=[
            "applied to words and expressions in s. 47.1(27) and s. 47.1(28) insofar as not inconsistent with those subsections",
        ],
        quote="Words and expressions used in subsections 47.1(27) and 47.1(28) have the meanings assigned to them by subsections 47.1(1) to (26)",
    ),
    rule(
        "ITA-47.1-27", "47.1(27)", "47.1", "definition", ACT,
        "Notwithstanding any other provision of the Act, where former s. 47.1(10)(f) (R.S.C. 1952, c. 148, as it read on January 1, 1986) applied to the pre-1986 termination of an indexed security investment plan, any amount that would have been deemed under that paragraph to be a capital loss of the taxpayer from the Plan for 1986 or a subsequent taxation year is deemed to be a capital loss of the taxpayer for the 1986 taxation year from the disposition of property in 1986.",
        conditions=[
            "former s. 47.1(10)(f) as it read on January 1, 1986 applied to the pre-1986 termination of an indexed security investment plan under which the taxpayer was a participant",
        ],
        overrides=[
            edge("notwithstanding", "any other provision of this Act",
                 "Notwithstanding any other provision of this Act",
                 "accelerates all post-1985 ISIP termination loss installments into the 1986 taxation year."),
            edge("deeming", "accelerated 1986 capital loss from pre-1986 ISIP termination",
                 "shall be deemed to be a capital loss of the taxpayer for the 1986 taxation year from the disposition of property in 1986",
                 "deems the loss realized in 1986."),
        ],
        quote="Notwithstanding any other provision of this Act, where paragraph 47.1(10)(f) of the Income Tax Act",
        def_links=["ITA-47.1-26.1"],
    ),
    rule(
        "ITA-47.1-28", "47.1(28)", "47.1", "definition", ACT,
        "Where a taxpayer was a participant under an indexed security investment plan on January 1, 1986: (a) each indexed security owned under the Plan on that date is deemed disposed of under the Plan on that date for proceeds A * B / C — where A is the Plan's indexing base on that date determined as if former s. 47.1(3)(a)(i) (R.S.C. 1952, c. 148) were read as 'the fair market value of all indexed securities owned by the taxpayer under the Plan at the end of the preceding taxation year', B is the security's FMV on that date, and C is the FMV of all indexed securities owned under the Plan on that date (prose formula because Expr has no division by variable C); (b) each such security is deemed reacquired outside the Plan immediately after that date at a cost equal to those deemed proceeds; (c) each outstanding put or call option under former s. 47.1(4)(a)(iv)(B) or (C) is deemed closed out on that date at the cost to close out on a prescribed stock exchange in Canada; (d) each such option is deemed written outside the Plan immediately after that date for proceeds equal to that close-out cost; and (e) for greater certainty, the taxpayer's indexed and unindexed gain or loss from the Plan for 1986 is nil.",
        conditions=[
            "the taxpayer was a participant under an indexed security investment plan on January 1, 1986",
        ],
        overrides=[
            edge("deeming", "deemed disposition of ISIP indexed securities on January 1, 1986",
                 "each indexed security owned under the Plan by the taxpayer on that date shall be deemed to have been disposed of under the Plan on that date",
                 "para. (a) deemed disposition at proportional indexing base."),
            edge("deeming", "deemed reacquisition of ISIP indexed securities outside the Plan",
                 "shall be deemed to have been reacquired outside the Plan by the taxpayer immediately after that date",
                 "para. (b) deemed reacquisition at the para. (a) proceeds."),
            edge("deeming", "deemed close-out of ISIP put or call options on January 1, 1986",
                 "shall be deemed to have been closed out under the Plan on that date at a cost equal to",
                 "para. (c) deemed option close-out."),
            edge("deeming", "deemed writing of closed-out ISIP options outside the Plan",
                 "shall be deemed to be written outside the Plan immediately after that date for proceeds equal to",
                 "para. (d) deemed writing outside the Plan."),
            edge("forGreaterCertainty", "1986 indexed and unindexed gain or loss from an ISIP",
                 "for greater certainty, the taxpayer’s indexed gain or loss, as the case may be, for the 1986 taxation year from the Plan",
                 "para. (e) confirms nil 1986 gain or loss from the Plan."),
        ],
        quote="Where a taxpayer was a participant under a Plan on January 1, 1986, the following rules apply:",
        def_links=["ITA-47.1-26.1"],
    ),

    # =====================================================================
    # Section 48 is repealed (1994, c. 21, s. 19(1)).
    # Section 48.1: Election when small business corporation goes public
    # =====================================================================
    rule(
        "ITA-48.1-1", "48.1(1)", "48.1", "permission", INDIVIDUAL,
        "Where at any time in a taxation year an individual owns capital property that is a share of a corporation that at that time is a small business corporation and immediately thereafter ceases to be one because a class of its or another corporation's shares is listed on a designated stock exchange, and the individual elects in prescribed form, the individual is deemed — except for ss. 7 and 35, s. 110(1)(d.1), and s. 120.4(4) and (5) — (c) to have disposed of the share at that time for proceeds equal to the greater of its adjusted cost base and the lesser of its fair market value and the designated amount, and (d) to have immediately reacquired the share at a cost equal to those proceeds.",
        conditions=[
            "the taxpayer is an individual owning capital property that is a share of a class of the capital stock of a corporation",
            "at that time the corporation is a small business corporation and immediately after that time ceases to be one because a class of its or another corporation's shares is listed on a designated stock exchange",
            "the individual elects in prescribed form to have s. 48.1 apply",
        ],
        overrides=[
            edge("exception", "ss. 7, 35, 110(1)(d.1), 120.4(4) and 120.4(5)",
                 "except for the purposes of sections 7 and 35, paragraph 110(1)(d.1) and subsections 120.4(4) and (5)",
                 "the deemed disposition and reacquisition do not apply for those provisions (all outside this block)."),
            edge("deeming", "deemed disposition of small business corporation share on going public",
                 "to have disposed of the share at that time for proceeds of disposition equal to the greater of",
                 "para. (c) fixes the deemed proceeds (allowing the individual to crystallize the lifetime capital gains exemption)."),
            edge("deeming", "deemed immediate reacquisition of share at deemed proceeds",
                 "to have reacquired the share immediately after that time at a cost equal to those proceeds of disposition",
                 "para. (d) steps up the share's cost to the deemed proceeds."),
        ],
        formula=greater(var("acb"), lesser(var("fmv"), var("designated"))),
        quote="the individual is deemed, except for the purposes of sections 7 and 35, paragraph 110(1)(d.1) and subsections 120.4(4) and (5)",
    ),
    rule(
        "ITA-48.1-2", "48.1(2)", "48.1", "duty", INDIVIDUAL,
        "An election made under s. 48.1(1) by an individual for a taxation year must be made on or before the individual's filing-due date for the year.",
        conditions=[
            "the individual makes an election under s. 48.1(1) for a taxation year",
        ],
        quote="An election made under subsection 48.1(1) by an individual for a taxation year shall be made on or before the individual’s filing-due date for the year.",
    ),
    rule(
        "ITA-48.1-3", "48.1(3)", "48.1", "permission", INDIVIDUAL,
        "Where a s. 48.1(1) election was not made on or before the filing-due date in s. 48.1(2), the election is deemed for the purposes of s. 48.1(1) and s. 48.1(2) to have been made on that day if, on or before 2 years after that day, (a) the election is made in prescribed form, and (b) an estimate of the s. 48.1(4) penalty is paid when the election is made.",
        conditions=[
            "the election referred to in s. 48.1(2) was not made on or before the individual's filing-due date",
            "on or before the day that is 2 years after that filing-due date, the election is made in prescribed form and an estimate of the penalty is paid when the election is made",
        ],
        overrides=[
            edge("deeming", "late-filed s. 48.1(1) election deemed timely",
                 "the election shall be deemed for the purposes of subsections 48.1(1) and 48.1(2) to have been made on that day",
                 "retroactively validates an election filed within the 2-year grace window."),
        ],
        amounts=[("late election maximum window in years", 2, 1)],
        quote="the election shall be deemed for the purposes of subsections 48.1(1) and 48.1(2) to have been made on that day if, on or before the day that is 2 years after that day",
    ),
    rule(
        "ITA-48.1-4", "48.1(4)", "48.1", "penalty", INDIVIDUAL,
        "For the purposes of s. 48.1, the penalty for a late-filed election under s. 48.1(3)(a) is the lesser of (a) 1/4 of 1% (0.25%) of the excess, if any, of the s. 48.1(1) deemed proceeds over the share's adjusted cost base for each month or part of a month in the late period starting on the day referred to in s. 48.1(2) (the filing-due date) and ending on the day the election is made, and (b) $100 multiplied by the number of months all or part of which fall in that period. Bilingual note: French s. 48.1(4)(a) says 'date d'exigibilité du solde visée au paragraphe (2)' (balance-due day), whereas both English and French s. 48.1(2) specify the filing-due date ('date d'échéance de production'); the typed formula takes the period length monthsLate as an input.",
        conditions=[
            "an individual makes a late-filed election under s. 48.1(3)(a)",
            "monthsLate is the count of months or part-months from the s. 48.1(2) day to the day the election is made",
        ],
        formula=lesser(
            mul(rate("1/400", excess(var("proceeds48_1"), var("acb"))), var("monthsLate")),
            mul(lit(100), var("monthsLate")),
        ),
        amounts=[
            ("monthly penalty rate", 1, 400),
            ("monthly penalty dollar cap", 100, 1),
        ],
        quote="For the purposes of this section, the penalty in respect of an election referred to in paragraph 48.1(3)(a) is an amount equal to the lesser of",
    ),
    rule(
        "ITA-48.1-5", "48.1(5)", "48.1", "duty", "the Minister and the individual",
        "The Minister must, with all due dispatch, examine each late-filed election under s. 48.1(3)(a), assess the penalty payable, and send a notice of assessment to the individual, and the individual must pay forthwith to the Receiver General the excess, if any, of the assessed penalty over all amounts previously paid on account of that penalty.",
        conditions=[
            "a late-filed election under s. 48.1(3)(a) has been made",
            "the individual's payment duty arises upon notice of assessment for any unpaid excess",
        ],
        formula=excess(var("assessedPenalty"), var("previouslyPaid")),
        quote="The Minister shall, with all due dispatch, examine each election referred to in paragraph 48.1(3)(a), assess the penalty payable and send a notice of assessment to the individual",
    ),

    # =====================================================================
    # Section 49: Options
    # =====================================================================
    rule(
        "ITA-49-1", "49(1)", "49", "definition", ACT,
        "Subject to s. 49(3) and s. 49(3.1), for the purposes of Subdivision c, the granting of an option — other than (a) an option to acquire or dispose of a principal residence, (b) an option granted by a corporation to acquire shares, bonds or debentures to be issued by it, or (c) an option granted by a trust to acquire units to be issued by the trust — is a disposition of property whose adjusted cost base to the grantor immediately before the grant is nil.",
        conditions=[
            "a taxpayer grants an option",
            "the option is not (a) an option to acquire or dispose of a principal residence, (b) an option granted by a corporation to acquire shares, bonds or debentures to be issued by it, or (c) an option granted by a trust to acquire units to be issued by the trust",
        ],
        overrides=[
            edge("subjectTo", "49(3)",
                 "Subject to subsections 49(3) and 49(3.1)",
                 "yields to s. 49(3) when an option to acquire property is exercised."),
            edge("subjectTo", "49(3.1)",
                 "Subject to subsections 49(3) and 49(3.1)",
                 "yields to s. 49(3.1) when an option to dispose of property is exercised."),
            edge("exception", "options for a principal residence, corporate treasury securities, or trust units",
                 "other than",
                 "paras. (a), (b) and (c) exclude those three option classes from immediate disposition on grant."),
        ],
        quote="Subject to subsections 49(3) and 49(3.1), for the purposes of this Subdivision, the granting of an option, other than",
    ),
    rule(
        "ITA-49-2", "49(2)", "49", "definition", ACT,
        "If an option described in s. 49(1)(b) (granted by a corporation to acquire shares, bonds or debentures to be issued by it) expires, the corporation is deemed to have disposed of capital property at that time for proceeds equal to the proceeds received for granting the option, with a deemed adjusted cost base of nil, unless (a) the option is held at expiry by an arm's-length person and was granted to an arm's-length person at grant, or (b) the option is to acquire shares in consideration for incurring Canadian exploration/development/oil-and-gas property expenses under s. 66(15), 66.1(6), 66.2(5) or 66.4(5).",
        conditions=[
            "an option described in s. 49(1)(b) expires",
            "neither exception (a) (arm's-length at both grant and expiry) nor exception (b) (resource-expense consideration agreement) applies",
        ],
        overrides=[
            edge("deeming", "corporation deemed to dispose of capital property on expiry of s. 49(1)(b) option",
                 "the corporation that granted the option is deemed to have disposed of capital property at that time for proceeds equal to the proceeds received by it for the granting of the option",
                 "brings option grant proceeds into capital gains on expiry."),
            edge("deeming", "adjusted cost base of expired corporate option deemed nil",
                 "the adjusted cost base to the corporation of that capital property immediately before that time is deemed to be nil",
                 "ensures the full grant proceeds form the capital gain."),
            edge("exception", "arm's-length options and resource-expense options",
                 "unless",
                 "paras. (a) and (b) carve out arm's-length options and flow-through resource-expense options."),
        ],
        quote="If at any time an option described in paragraph (1)(b) expires, the corporation that granted the option is deemed to have disposed of capital property at that time",
    ),
    rule(
        "ITA-49-2.1", "49(2.1)", "49", "definition", ACT,
        "If an option referred to in s. 49(1)(c) (granted by a trust to acquire units to be issued by it) expires, and the option is held at expiry by a person not dealing at arm's length with the trust or was granted to a person not dealing at arm's length with the trust at grant, (a) the trust is deemed to have disposed of capital property at expiry for proceeds equal to the proceeds received for granting the option, and (b) its adjusted cost base immediately before expiry is deemed to be nil.",
        conditions=[
            "an option referred to in s. 49(1)(c) expires",
            "the option is held at expiry by a person not dealing at arm's length with the trust, OR was granted to a person not dealing at arm's length with the trust at grant",
        ],
        overrides=[
            edge("deeming", "trust deemed to dispose of capital property on expiry of non-arm's-length s. 49(1)(c) option",
                 "the trust is deemed to have disposed of capital property at the particular time for proceeds equal to the proceeds received by it for the granting of the option",
                 "para. (a) deemed disposition."),
            edge("deeming", "adjusted cost base of expired trust-unit option deemed nil",
                 "the adjusted cost base to the trust of that capital property immediately before the particular time is deemed to be nil",
                 "para. (b) deemed nil ACB."),
        ],
        quote="If, at a particular time, an option referred to in paragraph (1)(c) expires, and the option is held at that time by a person who does not deal at arm’s length with the trust",
    ),
    rule(
        "ITA-49-3", "49(3)", "49", "definition", ACT,
        "Where an option to acquire property is exercised so that property is disposed of by a vendor or acquired by a purchaser, for computing each taxpayer's income the granting and exercise of the option are deemed not to be dispositions of property, and (a) the consideration received by the vendor for the option is included in the vendor's proceeds of disposition of the property, and (b) the purchaser's cost of the property includes (i) where s. 53(1)(j) applied because a non-arm's-length person was deemed to receive a s. 7 benefit, that person's ACB of the option immediately before last disposing of it, or (ii) in any other case, the purchaser's ACB of the option.",
        conditions=[
            "an option to acquire property is exercised so that property is disposed of by a vendor or acquired by a purchaser",
        ],
        overrides=[
            edge("deeming", "granting and exercise of exercised call option deemed not dispositions",
                 "the granting and the exercise of the option shall be deemed not to be dispositions of property",
                 "merges the option transaction into the underlying sale and purchase; subject to s. 49(3.2) pre-1994 election."),
        ],
        quote="Where an option to acquire property is exercised so that property is disposed of by a taxpayer",
    ),
    rule(
        "ITA-49-3.01", "49(3.01)", "49", "definition", ACT,
        "Where a taxpayer exercises an option to acquire a specified property, (a) the total of all amounts deducted under s. 53(2)(g.1) in computing the taxpayer's adjusted cost base of the option immediately before exercise is deducted after that time in computing the taxpayer's ACB of the specified property, and (b) that same amount is added after that time in computing the ACB of the specified property (carrying forward s. 53(2)(g.1) debt-forgiveness/cost-reduction tracking across option exercise).",
        conditions=[
            "a taxpayer exercises an option to acquire a specified property",
        ],
        quote="Where at any time a taxpayer exercises an option to acquire a specified property",
    ),
    rule(
        "ITA-49-3.1", "49(3.1)", "49", "definition", ACT,
        "Where an option to dispose of property (a put option) is exercised so that property is disposed of by a vendor or acquired by a purchaser, for computing each taxpayer's income the granting and exercise of the option are deemed not to be dispositions of property, and there is deducted (a) in computing the vendor's proceeds of disposition of the property, the vendor's adjusted cost base of the option, and (b) in computing the purchaser's cost of the property, the consideration received by the purchaser for the option.",
        conditions=[
            "an option to dispose of property is exercised so that property is disposed of by a vendor or acquired by a purchaser",
        ],
        overrides=[
            edge("deeming", "granting and exercise of exercised put option deemed not dispositions",
                 "the granting and the exercise of the option shall be deemed not to be dispositions of property",
                 "merges the put option into the underlying disposition and acquisition."),
        ],
        quote="Where an option to dispose of property is exercised so that property is disposed of by a taxpayer",
    ),
    rule(
        "ITA-49-3.2", "49(3.2)", "49", "permission", INDIVIDUAL,
        "Where an individual (other than a trust) who disposes of property pursuant to the exercise of an option granted by the individual before February 23, 1994 elects in the individual's return of income for the taxation year of disposition, s. 49(3) does not apply in respect of the disposition in computing the individual's income.",
        conditions=[
            "the taxpayer is an individual other than a trust",
            "the individual disposes of property pursuant to the exercise of an option granted by the individual before February 23, 1994",
            "the individual elects in the return of income for the taxation year in which the disposition occurs",
        ],
        overrides=[
            edge("exception", "49(3)",
                 "subsection 49(3) does not apply in respect of the disposition in computing the income of the individual",
                 "allows opting out of the post-1994 s. 49(3) rule for pre-February 23, 1994 options."),
        ],
        quote="Where an individual (other than a trust) who disposes of property pursuant to the exercise of an option that was granted by the individual before February 23, 1994 so elects",
    ),
    rule(
        "ITA-49-4", "49(4)", "49", "duty", MINISTER,
        "Where an option granted by a taxpayer in an initial taxation year is exercised in a subsequent taxation year, the taxpayer filed a s. 150 return for the initial year, and on or before the s. 150 filing deadline for the subsequent year the taxpayer files an amended return for the initial year excluding the option-grant proceeds from income, the Minister must make such reassessment of tax, interest or penalties for the initial year as is necessary to give effect to the exclusion.",
        conditions=[
            "an option granted in an initial taxation year is exercised in a subsequent taxation year",
            "the taxpayer filed a return of income for the initial year as required by s. 150",
            "on or before the s. 150 filing deadline for the subsequent year, the taxpayer filed an amended return for the initial year excluding the proceeds received for granting the option",
        ],
        quote="such reassessment of the taxpayer’s tax, interest or penalties for the year shall be made as is necessary to give effect to the exclusion.",
    ),
    rule(
        "ITA-49-5", "49(5)", "49", "definition", ACT,
        "Where a taxpayer who granted an original option to which s. 49(1), 49(2) or 49(2.1) applies grants one or more extensions or renewals of it: (a) for s. 49(1), 49(2) and 49(2.1), each extension or renewal is deemed to be the granting of an option when granted; (b) for s. 49(2) to (4) and subpara. (b)(iv) of the s. 248(1) definition of disposition, the original option and each extension or renewal are deemed to be the same option; and (c) s. 49(4) is read as if the original grant year and each extension or renewal year were all initial years.",
        conditions=[
            "the taxpayer granted an original option to which s. 49(1), 49(2) or 49(2.1) applies",
            "the taxpayer grants one or more extensions or renewals of that original option",
        ],
        overrides=[
            edge("deeming", "each extension or renewal deemed a grant of an option under s. 49(1), (2), (2.1)",
                 "the granting of each extension or renewal shall be deemed to be the granting of an option at the time the extension or renewal is granted",
                 "para. (a) deems each extension or renewal a new option grant."),
            edge("deeming", "original option and extensions or renewals deemed the same option",
                 "the original option and each extension or renewal of it is deemed to be the same option",
                 "para. (b) unifies them for expiry, exercise and reassessment."),
            edge("exception", "49(4)",
                 "subsection 49(4) shall be read as if the year in which the original option was granted and each year in which any extension or renewal thereof was granted were all initial years",
                 "para. (c) modifies s. 49(4) so that every grant, extension and renewal year counts as an initial year for amended-return reassessment."),
            edge("deeming", "reading of s. 49(4) treating extension and renewal years as initial years",
                 "subsection 49(4) shall be read as if the year in which the original option was granted and each year in which any extension or renewal thereof was granted were all initial years",
                 ""),
        ],
        quote="Where a taxpayer has granted an option (in this subsection referred to as the",
    ),

    # =====================================================================
    # Section 50: Bad debts, bankrupt/insolvent shares, PUP bad debts, RHOSP
    # =====================================================================
    rule(
        "ITA-50-1", "50(1)", "50", "permission", TAXPAYER,
        "For the purposes of Subdivision c, where at the end of a taxation year (a) a debt owing to a taxpayer (other than a debt in respect of the disposition of personal-use property) is established by the taxpayer to have become a bad debt in the year, or (b) the taxpayer owns a share (other than one received as consideration for personal-use property) of a corporation that (i) became bankrupt in the year, (ii) is an insolvent Winding-up and Restructuring Act s. 6 corporation subject to a winding-up order made in the year, or (iii) at year-end is insolvent, neither it nor a controlled corporation carries on business, the share's FMV is nil, and it is reasonable to expect dissolution/winding-up without resuming business, and the taxpayer elects in the year's return, the taxpayer is deemed to have disposed of the debt or share at year-end for nil proceeds and immediately reacquired it after year-end at nil cost.",
        conditions=[
            "para. (a): a non-PUP debt owing at year-end is established by the taxpayer to have become a bad debt in the year; OR para. (b): a non-PUP corporate share owned at year-end satisfies (i) bankruptcy, (ii) Winding-up and Restructuring Act s. 6 insolvency and winding-up order, or (iii) insolvency, no business carried on by it or a controlled corporation, nil FMV, and reasonable expectation of dissolution/winding-up without resuming business",
            "the taxpayer elects in the taxpayer's return of income for the year to have s. 50(1) apply",
        ],
        overrides=[
            edge("exception", "debts arising from dispositions of personal-use property",
                 "other than a debt owing to the taxpayer in respect of the disposition of personal-use property",
                 "para. (a) excludes PUP debts (governed by s. 50(2)) from s. 50(1)."),
            edge("exception", "shares received as consideration for dispositions of personal-use property",
                 "other than a share received by a taxpayer as consideration in respect of the disposition of personal-use property",
                 "para. (b) excludes shares received as consideration for PUP from s. 50(1)."),
            edge("deeming", "deemed disposition of bad debt or insolvent share at year-end for nil proceeds",
                 "the taxpayer shall be deemed to have disposed of the debt or the share, as the case may be, at the end of the year for proceeds equal to nil",
                 "crystallizes the capital loss (or ABIL where eligible)."),
            edge("deeming", "deemed immediate reacquisition of bad debt or insolvent share at nil cost",
                 "to have reacquired it immediately after the end of the year at a cost equal to nil",
                 "sets future cost base to nil so any recovery produces a capital gain."),
        ],
        quote="the taxpayer shall be deemed to have disposed of the debt or the share, as the case may be, at the end of the year for proceeds equal to nil and to have reacquired it immediately after the end of the year at a cost equal to nil.",
    ),
    rule(
        "ITA-50-1.1", "50(1.1)", "50", "definition", ACT,
        "Where a taxpayer was deemed because of s. 50(1)(b)(iii) to have disposed of a share at year-end, and the taxpayer or a non-arm's-length person owns the share at the earliest time during the immediately following 24-month period when the corporation or a corporation controlled by it carries on business, that owner is deemed to have disposed of the share at that earliest time for proceeds equal to its adjusted cost base to the taxpayer immediately before the s. 50(1)(b)(iii) disposition and immediately reacquired it at a cost equal to those proceeds.",
        conditions=[
            "the taxpayer was deemed because of s. 50(1)(b)(iii) to have disposed of a share at the end of a taxation year",
            "the taxpayer or a person not dealing at arm's length owns the share at the earliest time during the immediately following 24-month period that the corporation or a corporation controlled by it carries on business",
        ],
        overrides=[
            edge("deeming", "recapture deemed disposition on resumption of business within 24 months",
                 "shall be deemed to have disposed of the share at that earliest time for proceeds of disposition equal to its adjusted cost base",
                 "recaptures the s. 50(1)(b)(iii) loss as a capital gain if business resumes within 24 months."),
            edge("deeming", "deemed immediate reacquisition at restored adjusted cost base",
                 "to have reacquired it immediately after that earliest time at a cost equal to those proceeds",
                 "restores the share's cost base."),
        ],
        amounts=[("business resumption recapture window in months", 24, 1)],
        quote="the taxpayer or the person, as the case may be, shall be deemed to have disposed of the share at that earliest time for proceeds of disposition equal to its adjusted cost base",
    ),
    rule(
        "ITA-50-2", "50(2)", "50", "definition", ACT,
        "Where at the end of a taxation year a debt that is personal-use property of a taxpayer is owing by an arm's-length person and is established to have become a bad debt in the year, (a) the taxpayer is deemed to have disposed of it at year-end for proceeds equal to the excess, if any, of its adjusted cost base immediately before year-end over the taxpayer's gain, if any, from the disposition of the personal-use property whose proceeds included the debt, and (b) the taxpayer is deemed to have immediately reacquired it at a cost equal to those proceeds (allowing a capital loss up to the prior PUP gain).",
        conditions=[
            "at the end of a taxation year, a debt that is personal-use property of the taxpayer is owing by a person with whom the taxpayer deals at arm's length",
            "the debt is established by the taxpayer to have become a bad debt in the year",
        ],
        overrides=[
            edge("deeming", "deemed disposition of arm's-length personal-use property bad debt",
                 "the taxpayer shall be deemed to have disposed of it at the end of the year for proceeds equal to the amount, if any, by which",
                 "para. (a) caps the allowable bad-debt loss at the prior PUP gain."),
            edge("deeming", "deemed immediate reacquisition of personal-use property bad debt",
                 "the taxpayer shall be deemed to have reacquired the debt immediately after the end of the year at a cost equal to the amount of the proceeds",
                 "para. (b) sets the reacquisition cost equal to the para. (a) proceeds."),
        ],
        formula=excess(var("debtAcb"), var("pupDispositionGain")),
        quote="Where at the end of a taxation year a debt that is a personal-use property of a taxpayer is owing to the taxpayer by a person with whom the taxpayer deals at arm’s length",
    ),
    rule(
        "ITA-50-3", "50(3)", "50", "definition", ACT,
        "Each trust governed at the end of 1985 by a registered home ownership savings plan (within former s. 146.2(1)(h), R.S.C. 1952, c. 148, as applicable to 1985) is deemed to have disposed, immediately before 1986, of each property it held at that time for proceeds equal to its fair market value and to have reacquired it immediately after 1985 at a cost equal to that fair market value.",
        conditions=[
            "the trust was at the end of 1985 governed by a registered home ownership savings plan within former s. 146.2(1)(h)",
        ],
        overrides=[
            edge("deeming", "deemed disposition of RHOSP trust property immediately before 1986 at FMV",
                 "shall be deemed to have disposed, immediately before 1986, of each property it holds at that time for proceeds of disposition equal to the fair market value",
                 "transitional bump on termination of RHOSP regime."),
            edge("deeming", "deemed reacquisition of RHOSP trust property immediately after 1985 at FMV",
                 "to have reacquired it immediately after 1985 at a cost equal to that fair market value",
                 "sets post-1985 cost equal to FMV."),
        ],
        quote="Each trust that was at the end of 1985 governed by a registered home ownership savings plan",
    ),

    # =====================================================================
    # Section 51: Convertible property
    # =====================================================================
    rule(
        "ITA-51-1", "51(1)", "51", "definition", ACT,
        "Where a taxpayer acquires a share of a corporation from the corporation in exchange for capital property that is (a) another share of the corporation or (b) a bond, debenture or note of the corporation whose terms confer the right to make the exchange ('convertible property'), and receives no other consideration: (c) except for ss. 20(21), 44.1(6), 44.1(7) and 94(2)(m), the exchange is deemed not a disposition; (d) the cost of all shares of a particular class acquired is deemed to be A * B / C (prior ACB times class FMV divided by all acquired shares' FMV; prose formula because Expr has no division by variable C); (d.1) and (d.2) deduct and add A * B / C of prior s. 53(2)(g.1) deductions per acquired share; (e) for ss. 74.4 and 74.5, the exchange is deemed a transfer to the corporation; and (f) if the convertible property was taxable Canadian property, the acquired share is deemed taxable Canadian property for 60 months after the exchange.",
        conditions=[
            "a share of the capital stock of a corporation is acquired by the taxpayer from the corporation in exchange for capital property that is (a) another share of the corporation, or (b) a bond, debenture or note of the corporation whose terms confer the right to make the exchange",
            "no consideration other than the share is received by the taxpayer for the convertible property",
            "neither s. 51(2) nor s. 51(4) (ss. 85(1), 85(2), 86) displaces s. 51(1)",
        ],
        overrides=[
            edge("exception", "ss. 20(21), 44.1(6), 44.1(7) and 94(2)(m)",
                 "except for the purposes of subsections 20(21) and 44.1(6) and (7) and paragraph 94(2)(m)",
                 "non-disposition rollover does not apply for those four provisions."),
            edge("deeming", "convertible property exchange deemed not a disposition",
                 "the exchange is deemed not to be a disposition of the convertible property",
                 "para. (c) rollover."),
            edge("deeming", "deemed cost allocation across classes of acquired shares",
                 "the cost to the taxpayer of all the shares of a particular class acquired by the taxpayer on the exchange shall be deemed to be the amount determined by the formula",
                 "para. (d) proportional ACB rollover."),
            edge("deeming", "exchange deemed a transfer for ss. 74.4 and 74.5 corporate attribution",
                 "the exchange shall be deemed to be a transfer of the convertible property by the taxpayer to the corporation",
                 "para. (e) attribution rule."),
            edge("deeming", "acquired share deemed taxable Canadian property for 60 months",
                 "the share acquired by the taxpayer on the exchange is deemed to be, at any time that is within 60 months after the exchange, taxable Canadian property of the taxpayer",
                 "para. (f) 60-month TCP taint."),
        ],
        amounts=[("taxable Canadian property deeming period in months", 60, 1)],
        quote="except for the purposes of subsections 20(21) and 44.1(6) and (7) and paragraph 94(2)(m), the exchange is deemed not to be a disposition of the convertible property",
    ),
    rule(
        "ITA-51-2D", "51(2)", "51", "definition", ACT,
        "Notwithstanding s. 51(1), where a conversion would otherwise fall under s. 51(1), the fair market value of the convertible property immediately before the exchange exceeds the fair market value of the acquired shares immediately after, and it is reasonable to regard any portion of that excess ('gift portion') as a benefit the taxpayer desired to confer on a related person, then under s. 51(2)(d) the taxpayer is deemed to have disposed of the convertible property for proceeds equal to the lesser of (i) its adjusted cost base immediately before the exchange plus the gift portion, and (ii) its fair market value immediately before the exchange.",
        conditions=[
            "shares were acquired in exchange for convertible property in circumstances where s. 51(1) would otherwise apply",
            "the FMV of the convertible property immediately before the exchange exceeds the FMV of the shares immediately after the exchange",
            "it is reasonable to regard a portion of that excess (the gift portion) as a benefit the taxpayer desired to have conferred on a person related to the taxpayer",
            "s. 51(4) (ss. 85(1), 85(2), 86) does not exclude s. 51(2)",
        ],
        overrides=[
            edge("notwithstanding", "51(1)",
                 "Notwithstanding subsection 51(1)",
                 "displaces the s. 51(1) non-disposition rollover when an indirect gift is conferred on a related person."),
            edge("deeming", "deemed proceeds of disposition of convertible property with related-person gift portion",
                 "the taxpayer shall be deemed to have disposed of the convertible property for proceeds of disposition equal to the lesser of",
                 "para. (d) deemed proceeds."),
        ],
        formula=lesser(add(var("acb"), var("giftPortion")), var("fmvOld")),
        quote="Notwithstanding subsection 51(1), where",
    ),
    rule(
        "ITA-51-2EF", "51(2)(f)", "51", "definition", ACT,
        "Where s. 51(2) applies to a conversion with a related-person gift portion: under s. 51(2)(e) the taxpayer's capital loss from the disposition of the convertible property is deemed to be nil; and under s. 51(2)(f) the cost of all shares of a particular class acquired is deemed to be that class's FMV proportion of the lesser of (i) the convertible property's ACB immediately before the exchange and (ii) the FMV of all acquired shares plus the capital loss disallowed by para. (e). In the typed formula, classFmvFraction supplies the ratio (classNewFmv / totalNewFmv) as one exact rational amount.",
        conditions=[
            "the conditions of s. 51(2)(a)-(c) apply and s. 51(4) does not exclude s. 51(2)",
        ],
        overrides=[
            edge("deeming", "capital loss on s. 51(2) conversion deemed nil",
                 "the taxpayer’s capital loss from the disposition of the convertible property shall be deemed to be nil",
                 "para. (e) denies any capital loss from the benefit-conferring conversion."),
            edge("deeming", "deemed cost of each class of shares acquired on s. 51(2) conversion",
                 "the cost to the taxpayer of all the shares of a particular class acquired in exchange for the convertible property shall be deemed to be that proportion of the lesser of",
                 "para. (f) allocates the capped cost base across acquired share classes."),
        ],
        formula=mul(var("classFmvFraction"), lesser(var("acb"), add(var("totalNewFmv"), var("disallowedLoss")))),
        quote="the cost to the taxpayer of all the shares of a particular class acquired in exchange for the convertible property shall be deemed to be that proportion of the lesser of",
    ),
    rule(
        "ITA-51-3A", "51(3)(a)", "51", "definition", ACT,
        "Where s. 51(1) applies to an exchange of old shares (s. 51(1)(a)), in computing the paid-up capital of a particular class of shares of the corporation at or after the exchange, there must be deducted the amount determined by the formula (A - B) * C / A, where A is the total paid-up capital increase across all classes without reference to s. 51(3), B is the paid-up capital of the old shares immediately before the exchange, and C is the paid-up capital increase of the particular class. Because this is an algebraic formula, s. 257 (encoded in ita-capital-gains-core) floors negative results to nil; in the typed formula, pucIncreaseRatio supplies C / A as one exact rational amount.",
        conditions=[
            "s. 51(1) applies to an exchange of convertible property described in s. 51(1)(a) ('old shares')",
            "computed at the time of, or any time after, the exchange",
        ],
        formula=mul(excess(var("totalPucIncrease"), var("oldPuc")), var("pucIncreaseRatio")),
        quote="Where subsection 51(1) applies to the exchange of convertible property described in paragraph 51(1)(a)",
    ),
    rule(
        "ITA-51-3B", "51(3)(b)", "51", "definition", ACT,
        "Where s. 51(1) applies to an exchange of old shares, in computing the paid-up capital of a particular class of shares at or after the exchange, there must be added the lesser of (i) the excess, if any, of total s. 84(3), 84(4) or 84(4.1) deemed dividends paid on that class before that time over the total that would have been deemed without s. 51(3)(a), and (ii) the total amounts required by s. 51(3)(a) to be deducted in respect of that class before that time.",
        conditions=[
            "s. 51(1) applied to an exchange of old shares under s. 51(1)(a)",
            "computed at the time of, or any time after, the exchange",
        ],
        formula=lesser(
            excess(var("actualDeemedDividends"), var("hypotheticalDeemedDividends")),
            var("priorPucReductions"),
        ),
        quote="there shall be added an amount equal to the lesser of",
    ),
    rule(
        "ITA-51-4", "51(4)", "51", "definition", ACT,
        "Application gate (carried as a definition per docs/rule-shape.md): s. 51(1) and s. 51(2) do not apply to any exchange to which s. 85(1), s. 85(2) or s. 86 applies.",
        conditions=[
            "s. 85(1), s. 85(2) or s. 86 applies to the exchange",
        ],
        overrides=[
            edge("subjectTo", "51(1)",
                 "Subsections 51(1) and 51(2) do not apply to any exchange to which subsection 85(1) or 85(2) or section 86 applies",
                 "application gate (subjectTo per docs/rule-shape.md): s. 85 and s. 86 take priority over s. 51(1)."),
            edge("subjectTo", "51(2)",
                 "Subsections 51(1) and 51(2) do not apply to any exchange to which subsection 85(1) or 85(2) or section 86 applies",
                 "application gate (subjectTo per docs/rule-shape.md): s. 85 and s. 86 take priority over s. 51(2)."),
        ],
        quote="Subsections 51(1) and 51(2) do not apply to any exchange to which subsection 85(1) or 85(2) or section 86 applies.",
    ),

    # =====================================================================
    # Section 51.1: Conversion of debt obligation
    # =====================================================================
    rule(
        "ITA-51.1-DEBT", "51.1", "51.1", "definition", ACT,
        "Where a taxpayer acquires a bond, debenture or note of a debtor ('new obligation') in exchange for capital property that is another bond, debenture or note of the same debtor ('convertible obligation'), the convertible obligation's terms conferred the right to make the exchange, and the principal amount of the new obligation equals the principal amount of the convertible obligation, both the cost of the new obligation and the proceeds of disposition of the convertible obligation are deemed equal to the convertible obligation's adjusted cost base immediately before the exchange.",
        conditions=[
            "the taxpayer acquires a bond, debenture or note of a debtor in exchange for capital property that is another bond, debenture or note of the same debtor",
            "the terms of the convertible obligation conferred on the holder the right to make the exchange",
            "the principal amount of the new obligation equals the principal amount of the convertible obligation",
        ],
        overrides=[
            edge("deeming", "deemed cost of new debt obligation and deemed proceeds of convertible obligation",
                 "the cost to the taxpayer of the new obligation and the proceeds of disposition of the convertible obligation shall be deemed to be equal to the adjusted cost base",
                 "provides a tax-deferred rollover on same-debtor, equal-principal convertible debt exchanges."),
        ],
        quote="the cost to the taxpayer of the new obligation and the proceeds of disposition of the convertible obligation shall be deemed to be equal to the adjusted cost base to the taxpayer of the convertible obligation immediately before the exchange.",
    ),

    # =====================================================================
    # Section 52: Cost of certain property
    # Note: ss. 52(1.1) and 52(6) are repealed; s. 52(5) does not exist in XML.
    # =====================================================================
    rule(
        "ITA-52-1", "52(1)", "52", "definition", ACT,
        "In applying Subdivision c, a particular amount in respect of a property's value must be added in computing its cost to a taxpayer if (a) acquired after 1971, (b) the amount was not otherwise added to cost or included in ACB at or before that time, (c) the property is not an annuity contract, a trust beneficiary's right to enforce payment, property governed by s. 52(2) or s. 52(3), or property acquired from a trust in satisfaction of a capital interest, and (d) the amount was (i) included (otherwise than under s. 7) in taxable income / taxable income earned in Canada (while non-resident) or income (while resident throughout the year), or (ii) included in an amount paid or credited for Part XIII tax.",
        conditions=[
            "the taxpayer acquired the property after 1971",
            "the particular amount was not at or before that time otherwise added to the cost or included in the ACB of the property",
            "the property is not an annuity contract, a beneficiary's right to enforce payment from a trust, property to which s. 52(2) or s. 52(3) applies, or property acquired from a trust in satisfaction of all or part of a capital interest",
            "the particular amount in respect of the property's value was included (otherwise than under s. 7) in computing income/taxable income/taxable income earned in Canada, or included in a Part XIII paid or credited amount",
        ],
        overrides=[
            edge("subjectTo", "52(2)",
                 "property acquired in circumstances to which subsection (2) or (3) applies",
                 "s. 52(1) yields to s. 52(2) for dividends in kind."),
            edge("subjectTo", "52(3)",
                 "property acquired in circumstances to which subsection (2) or (3) applies",
                 "s. 52(1) yields to s. 52(3) for stock dividends."),
            edge("exception", "s. 7 employee stock-option inclusions",
                 "otherwise than under section 7",
                 "s. 7 inclusions are added to ACB via s. 53(1)(j), not s. 52(1)."),
        ],
        quote="In applying this Subdivision, an amount equal to the particular amount described by paragraph (d) shall be added in computing the cost at any time to a taxpayer of a property",
    ),
    rule(
        "ITA-52-2", "52(2)", "52", "definition", ACT,
        "Where any property has after 1971 been received by a shareholder of a corporation as, on account of, in lieu of payment of, or in satisfaction of a dividend payable in kind (other than a stock dividend) on a share, the shareholder is deemed to have acquired the property at a cost equal to its fair market value at that time, and the corporation is deemed to have disposed of the property at that time for proceeds equal to that fair market value.",
        conditions=[
            "property was received after 1971 by a shareholder of a corporation as, on account of, in lieu of payment of, or in satisfaction of a dividend payable in kind",
            "the dividend is not a stock dividend",
        ],
        overrides=[
            edge("exception", "stock dividend",
                 "other than a stock dividend",
                 "stock dividends are governed by s. 52(3) instead of s. 52(2)."),
            edge("deeming", "shareholder deemed cost of dividend-in-kind property at FMV",
                 "the shareholder shall be deemed to have acquired the property at a cost to the shareholder equal to its fair market value at that time",
                 "shareholder-side FMV cost."),
            edge("deeming", "corporation deemed proceeds of disposition of dividend-in-kind property at FMV",
                 "the corporation shall be deemed to have disposed of the property at that time for proceeds equal to that fair market value",
                 "corporation-side FMV disposition."),
        ],
        quote="Where any property has, after 1971, been received by a shareholder of a corporation at any time as, on account or in lieu of payment of, or in satisfaction of, a dividend payable in kind (other than a stock dividend)",
    ),
    rule(
        "ITA-52-3A", "52(3)", "52", "definition", ACT,
        "Where a shareholder receives a stock dividend after 1971 on a share of a corporation, the shareholder is deemed to have acquired the stock-dividend share(s) at a cost equal to the total of: for an individual shareholder where the stock dividend is a dividend (para. (a)(i)), the amount of the stock dividend — or under para. (a.1), nil if the stock dividend is not a dividend — plus under para. (b) any amount included in the shareholder's income under s. 15(1.1). Non-individual shareholders receiving a taxable stock dividend are governed by s. 52(3)(a)(ii) (encoded at ITA-52-3B). In the typed formula, supply stockDividendAmount = 0 when para. (a.1) applies.",
        conditions=[
            "a shareholder of a corporation received a stock dividend after 1971 on a share owned by the shareholder",
            "either the shareholder is an individual receiving a stock dividend that is a dividend (para. (a)(i)), or the stock dividend is not a dividend (para. (a.1), where stockDividendAmount is nil)",
        ],
        overrides=[
            edge("deeming", "deemed cost of stock dividend shares to an individual or for a non-dividend stock dividend",
                 "the shareholder shall be deemed to have acquired the share or shares received by the shareholder as a stock dividend at a cost to the shareholder equal to the total of",
                 "fixes the cost base of stock dividend shares."),
        ],
        formula=add(var("stockDividendAmount"), var("s15_1_1Inclusion")),
        quote="Where a shareholder of a corporation has, after 1971, received a stock dividend in respect of a share owned by the shareholder of the capital stock of the corporation",
    ),
    rule(
        "ITA-52-3B", "52(3)(a)(ii)", "52", "definition", ACT,
        "Where a non-individual shareholder (such as a corporation) receives after 1971 a stock dividend that is a dividend, the shareholder is deemed under s. 52(3)(a)(ii) and (b) to acquire the share(s) at a cost equal to the sum of: clause (A), the excess, if any, of lesser(amount of stock dividend, FMV of stock dividend) over the net s. 112(1) deductible portion (excluding safe-income-protected portions not subject to s. 55(2)); clause (B), the deemed s. 55(2)(c) gain plus the excess, if any, of the s. 55(2.3)(b) reduction over clause (A); and para. (b), any s. 15(1.1) income inclusion.",
        conditions=[
            "a non-individual shareholder received after 1971 a stock dividend that is a dividend",
            "netDeductible112 excludes any portion of the s. 112(1) deduction attributable to post-1971 safe income that would not be subject to s. 55(2)",
        ],
        overrides=[
            edge("exception", "safe-income portion of s. 112(1) deductible dividend",
                 "except any portion of the dividend that, if paid as a separate dividend, would not be subject to subsection 55(2)",
                 "preserves cost base for the safe-income portion of a corporate stock dividend."),
            edge("deeming", "deemed cost of stock dividend shares to a non-individual shareholder",
                 "the shareholder shall be deemed to have acquired the share or shares received by the shareholder as a stock dividend at a cost to the shareholder equal to the total of",
                 "coordinates stock-dividend cost base with s. 112(1) and s. 55(2)."),
        ],
        formula=add(
            add(
                excess(lesser(var("stockDividendAmount"), var("stockDividendFmv")), var("netDeductible112")),
                add(
                    var("deemedGain55_2c"),
                    excess(
                        var("reduction55_2_3b"),
                        excess(lesser(var("stockDividendAmount"), var("stockDividendFmv")), var("netDeductible112")),
                    ),
                ),
            ),
            var("s15_1_1Inclusion"),
        ),
        quote="the amount that is the lesser of the amount of the stock dividend and its fair market value",
    ),
    rule(
        "ITA-52-4", "52(4)", "52", "definition", ACT,
        "Where any property has been acquired by a taxpayer at any time after 1971 as a prize in connection with a lottery scheme, the taxpayer is deemed to have acquired the property at a cost equal to its fair market value at that time.",
        conditions=[
            "property was acquired by the taxpayer after 1971 as a prize in connection with a lottery scheme",
        ],
        overrides=[
            edge("deeming", "deemed FMV cost of property acquired as a lottery prize",
                 "the taxpayer shall be deemed to have acquired the property at a cost to the taxpayer equal to its fair market value at that time",
                 "prevents taxing windfall lottery prizes as capital gains on subsequent sale."),
        ],
        quote="Where any property has been acquired by a taxpayer at any time after 1971 as a prize in connection with a lottery scheme, the taxpayer shall be deemed to have acquired the property at a cost to the taxpayer equal to its fair market value at that time.",
    ),
    rule(
        "ITA-52-7", "52(7)", "52", "definition", ACT,
        "Notwithstanding any other provision of the Act, where a corporation disposes of property to another corporation in a transaction to which s. 219(1)(l) applies (branch-tax incorporation), the cost to it of any share of a particular class of the other corporation received as consideration is deemed to be the lesser of its cost otherwise determined immediately after the disposition and the paid-up capital increase of that class resulting from issuing the share.",
        conditions=[
            "a corporation disposes of property to another corporation in a transaction to which s. 219(1)(l) applies",
            "the corporation receives a share of a particular class of the other corporation as consideration",
        ],
        overrides=[
            edge("notwithstanding", "any other provision of this Act",
                 "Notwithstanding any other provision of this Act",
                 "caps the share cost base at paid-up capital increase regardless of rollover rules."),
            edge("deeming", "deemed cost of subsidiary shares received in a s. 219(1)(l) transaction",
                 "the cost to it of any share of a particular class of the capital stock of the other corporation received by it as consideration for the property is deemed to be the lesser of",
                 "limits share cost base to the lesser of otherwise-determined cost and PUC increase."),
        ],
        formula=lesser(var("costOtherwiseDetermined"), var("pucIncrease")),
        quote="Notwithstanding any other provision of this Act, where a corporation disposes of property to another corporation in a transaction to which paragraph 219(1)(l) applies",
    ),
    rule(
        "ITA-52-8", "52(8)", "52", "definition", ACT,
        "Notwithstanding any other provision of the Act, where at any time a corporation becomes resident in Canada, the cost to any shareholder who is not resident in Canada at that time of any share of the corporation — other than a share that was taxable Canadian property immediately before that time — is deemed to be equal to the fair market value of the share at that time.",
        conditions=[
            "a corporation becomes resident in Canada at a given time",
            "the shareholder is not resident in Canada at that time",
            "the share was not taxable Canadian property immediately before that time",
        ],
        overrides=[
            edge("notwithstanding", "any other provision of this Act",
                 "Notwithstanding any other provision of this Act",
                 "overrides historical cost base for non-resident shareholders upon corporate immigration."),
            edge("exception", "shares that were taxable Canadian property immediately before immigration",
                 "other than a share that was taxable Canadian property immediately before that time",
                 "preserves Canadian tax jurisdiction over accrued gains on pre-existing TCP shares."),
            edge("deeming", "deemed FMV cost of immigrant corporation shares to non-resident shareholder",
                 "is deemed to be equal to the fair market value of the share at that time",
                 "bumps cost base to FMV upon corporate immigration."),
        ],
        quote="Notwithstanding any other provision of this Act, where at any time a corporation becomes resident in Canada, the cost to any shareholder who is not at that time resident in Canada",
    ),

    # =====================================================================
    # Section 53: Adjustments to adjusted cost base
    # Note: s. 53(3) is repealed (2001, c. 17, s. 36(13)).
    # =====================================================================
    rule(
        "ITA-53-1A", "53(1)", "53", "definition", ACT,
        "In computing the adjusted cost base of property to a taxpayer at any time, applicable positive adjustments under s. 53(1) (corporate, share, stop-loss, option, real-property, wash and derivative-forward paragraphs) must be added to cost: (a) s. 40(3) negative-ACB deemed gain; (b) s. 84(1) deemed dividends on resident-corporation shares exceeding net s. 112(1) deductions (excluding safe-income portions not subject to s. 55(2)); (b.1) s. 128.1(1)(c.2) immigration deemed dividends while resident; (c) post-1971 capital contributions to a corporation (excluding loans, s. 85.1(3)/95(2)(c) foreign affiliate transfers, and subject to s. 53(1.1) s. 85 elections), proportional to FMV increase and excluding related-person benefits; (d) s. 92 foreign affiliate share additions; (d.01) s. 139.1(16)(l) demutualization additions; (d.3) s. 18(2)/(3.1) disallowed land/building expenses of a specified shareholder; (f) superficial-loss add-back on substituted property net of s. 112(3)/(3.1)/(3.2) reductions; (f.1), (f.11), (f.12) and (f.2) stop-loss add-backs under s. 40(2)(e.1)/(e.2), s. 40(3.6)(b) and pre-1996 predecessors; (j) s. 7 employee security benefit inclusions (including post-Feb 27, 2000 deferred benefits ignoring s. 7(1.1)/(8)); (n) reasonable non-deducted surveying or valuation costs; (o) s. 43.1(2)(b) life-interest real property additions; (q) wash add-backs under s. 53(4)(b), 53(5)(b) [statutory reference; substantive add-back sits at s. 53(5)(f)], 53(6)(b), 47(1)(d), 49(3.01)(b), 51(1)(d.2) [FR: 51(1)b.2)], 86(4)(b), 87(5.1)(b)/(6.1)(b); and (s)-(t) s. 12(1)(z.7)(i)/(ii) derivative forward agreement inclusions. Prose formulas only: the floored subtractions in paras. (b) and (f) and the proportion in para. (f.12) are carried in prose because this rule aggregates 18 adjustment paragraphs. Remaining s. 53(1) paragraphs are encoded at ITA-53-1B.",
        conditions=[
            "para. (b): the property is a share of a corporation resident in Canada",
            "para. (c): post-1971 non-loan capital contribution to a corporation, excluding s. 85.1(3)/95(2)(c) foreign affiliate dispositions, s. 85 elected dispositions (subject to s. 53(1.1)), and any part reasonably regarded as a benefit conferred on a related person other than the corporation",
            "para. (f.1): both transferor and transferee are taxable Canadian corporations, para. 53(1)(f.2) does not apply, and the capital loss was deemed nil under s. 40(2)(e.1) (or pre-1996 predecessor)",
            "para. (f.11): transferor is neither non-resident nor tax-exempt under Part I (or is an eligible Canadian partnership under s. 80(1)), neither para. (f.1) nor (f.2) applies, and the capital loss was deemed nil under s. 40(2)(e.1) (or pre-1996 s. 85(4)(a))",
            "para. (n): surveying/valuation costs were not deducted in computing income for any taxation year and are not attributable to any other property",
            "each other listed paragraph applies to the specific property class and timing condition stated in s. 53(1)",
        ],
        overrides=[
            edge("exception", "safe-income portion of s. 112(1) deductible deemed dividend under s. 53(1)(b)",
                 "except any portion of the dividend that, if paid as a separate dividend, would not be subject to subsection 55(2)",
                 "para. (b)(ii) preserves ACB addition for safe-income-protected s. 84(1) dividends."),
            edge("subjectTo", "53(1.1)",
                 "subject to subsection 53(1.1)",
                 "para. (c) yields to s. 53(1.1) for pre-May 7, 1974 s. 85 elections without share consideration."),
        ],
        quote="In computing the adjusted cost base to a taxpayer of property at any time, there shall be added to the cost to the taxpayer of the property such of the following amounts in respect of the property as are applicable:",
        def_links=["ITA-53-1.1"],
    ),
    rule(
        "ITA-53-1B", "53(1)", "53", "definition", ACT,
        "In computing the adjusted cost base of property at any time, applicable positive adjustments under the remaining paragraphs of s. 53(1) (partnerships, trusts, funds, flow-through entities, debt, land, farming and expropriation) must be added to cost: (d.1) s. 91(1)/(3) FAPI trust-interest inclusions; (d.2) s. 132.1(2) mutual fund trust unit additions; (e) partnership-interest additions across subparas. (i)-(xiii) (income shares without capital-gains fractions and listed exclusions, capital/life-insurance dividends, net life-insurance death proceeds including post-March 21, 2016 rules where clause (D) reads ACB in the absence of s. 257 [note: FR chapeau omits clause (D)], non-loan capital contributions excluding related-partner benefits, s. 80.2(1) non-deductible payments, s. 70(2) rights/things at death excluding s. 96(1.5) interests, s. 40(3.1)/98(1)(c)/98.1(1)(c) deemed gains, resource-pool adjustments, net resource assistance excluding s. 12(11) excluded loans, s. 97 additions, 10%-partner s. 18(2)/(3.1) land/building costs, s. 110.6(23)(a) additions, and ITC/clean-economy recapture under ss. 127(30), 127.45(17), 127.48, 127.49(17), 127.491, 211.92; subpara. (xiv) repealed); (g)-(g.1) s. 16(2)/(3) debt discounts and s. 16(6)(a)(i) indexed debt inclusions; (h) s. 18(2) disallowed land interest and property taxes; (i) s. 31 restricted farm losses not deducted in taxable income for the disposition year or any preceding year, capped at property taxes/interest included in the loss and at remaining capital gain; (k) s. 80.1(2)(b) expropriation asset additions; (l) s. 138.1 segregated fund trust additions; (m) s. 94.1(1) / s. 95(1) offshore investment fund inclusions; and (p) and (r) post-2004 and pre-2005 flow-through entity exempt capital gains balance allocations (A * B / C, where para. (r) reduces A by s. 39.1 capital-gain reductions and twice s. 39.1 taxable-capital-gain or business-income reductions). Prose formulas only: the floored subtractions in paras. (e)(iii), (e)(iii)(D), (e)(ix) and (g), and the variable-divisor ratios in paras. (p) and (r), are carried in prose because this rule aggregates 12 adjustment paragraphs.",
        conditions=[
            "para. (e)(i): excludes partnership income shares under s. 96(1.1) agreements and computes without listed capital-gains fractions and provisions",
            "para. (e)(ix): excludes assistance received as an excluded loan as defined in s. 12(11)",
            "para. (e)(xi): the taxpayer's share of partnership income or loss was at any time 10% or more",
            "para. (i): land used in a farming business; loss was non-deductible under s. 31, was not deducted in computing taxable income for the disposition year or any preceding year, does not exceed property taxes and interest included in the loss, and does not exceed remaining proceeds over ACB",
            "para. (p): time is after 2004; para. (r): time is before 2005, the flow-through entity is described in paras. (a)-(f) or (h) of the s. 39.1(1) definition, and the taxpayer disposes of all interests and shares in the entity immediately after that time",
            "each other listed paragraph applies to the specific property class and timing condition stated in s. 53(1)",
        ],
        overrides=[
            edge("exception", "257",
                 "in the absence of section 257",
                 "para. (e)(iii)(D) suspends the s. 257 nil floor when measuring negative life-insurance policy ACB."),
            edge("exception", "excluded loans under s. 12(11)",
                 "other than an amount that is received as an excluded loan as defined in subsection 12(11)",
                 "para. (e)(ix)(A) excludes s. 12(11) excluded loans from resource-assistance ACB additions."),
        ],
        amounts=[
            ("partnership share threshold for s. 53(1)(e)(xi) land costs", 10, 100),
            ("twice s. 39.1 taxable-capital-gain or business-income reduction in s. 53(1)(r)(ii)", 2, 1),
        ],
        quote="where the property is an interest in a partnership",
        def_links=["ITA-53-1.2"],
    ),
    rule(
        "ITA-53-1.1", "53(1.1)", "53", "definition", ACT,
        "For the purposes of s. 53(1)(c), where property was disposed of before May 7, 1974 under a s. 85 election between the taxpayer and the corporation and the consideration received did not include shares of the corporation, the disposition is deemed to be a contribution of capital equal to the excess, if any, of the elected amount over the fair market value at disposition of any consideration received.",
        conditions=[
            "property was disposed of before May 7, 1974",
            "the taxpayer and the corporation made a s. 85 election in respect of the property",
            "the consideration received by the taxpayer did not include shares of the corporation's capital stock",
        ],
        overrides=[
            edge("deeming", "pre-May 7, 1974 non-share s. 85 disposition deemed a capital contribution",
                 "the disposition of property shall be deemed to be a contribution of capital equal to the amount, if any, by which",
                 "feeds into the s. 53(1)(c) share ACB addition."),
        ],
        formula=excess(var("electedAmount"), var("fmvConsideration")),
        quote="For the purposes of paragraph 53(1)(c), where there has been a disposition of property before May 7, 1974",
    ),
    rule(
        "ITA-53-1.2", "53(1.2)", "53", "definition", ACT,
        "For the purposes of s. 53(1)(r), if the fair market value of all of a taxpayer's interests in and shares of a flow-through entity is nil when the taxpayer disposes of them before 2005, the fair market value of each such interest or share at that time is deemed to be $1 (avoiding 0/0 division in the s. 53(1)(r) formula).",
        conditions=[
            "applied for the purposes of s. 53(1)(r) (pre-2005 complete disposition of flow-through entity interests/shares)",
            "the total fair market value of all the taxpayer's interests in and shares of the flow-through entity is nil at disposition",
        ],
        overrides=[
            edge("deeming", "FMV of each nil-value flow-through entity interest or share deemed $1",
                 "the fair market value of each such interest or share at that time is deemed to be $1",
                 "enables equal allocation of remaining exempt capital gains balance when total FMV is nil."),
        ],
        amounts=[("deemed FMV per flow-through entity interest or share", 1, 1)],
        quote="For the purposes of paragraph (1)(r), if the fair market value of all of a taxpayer’s interests in, and shares of the capital stock of, a flow-through entity is nil",
    ),
    rule(
        "ITA-53-2A", "53(2)", "53", "definition", ACT,
        "In computing the adjusted cost base of property to a taxpayer at any time, applicable negative adjustments under s. 53(2) (shares, loss restriction, part dispositions, resource shares, debt forgiveness, wash, employee rights, 1994 election and derivative forward agreements) must be deducted: (a) resident-corporation shares: non-taxable/non-capital dividends, PUC reductions not deemed dividends under s. 84(4)/(4.1), pre-May 23, 1985 s. 84.1 deductions, s. 84(8) excluded amounts, and s. 44.1(2)(b) rollover reductions; (b) non-resident-corporation shares: s. 80.1(4)(d)/s. 92 foreign affiliate deductions, pre-Aug 20, 2011 or qualifying post-Aug 19, 2011 PUC returns, and non-FA PUC reductions; (b.2) s. 111(4)(c) loss-restriction-event write-downs; (d) s. 43 ACB of previously disposed part; (e), (f), (f.1) and (f.2) pre-Aug 1976 resource shares, pre-April 20, 1983 joint exploration corporation payments/contributions, and s. 66(10.4)(a) deductions; (g) s. 80 prescribed debt-forgiveness reductions; (g.1) wash deductions under s. 53(4)(a), 53(5)(a) [statutory reference; substantive deduction sits at s. 53(5)(e)], 53(6)(a), 47(1)(c), 49(3.01)(a), 51(1)(d.1) [FR: 51(1)b.1)], 86(4)(a), 87(5.1)(a)/(6.1)(a) and s. 80(9)-(11) debt-forgiveness reductions; (t) s. 164(6.1)(b) estate right reductions; (u) s. 110.6(21)(b) reductions for non-qualifying real property at the end of February 22, 1994; (v) s. 110.6(22) reductions following a s. 110.6(19) election; and (w)-(x) s. 20(1)(xx) derivative forward agreement deductions. Remaining s. 53(2) paragraphs are encoded at ITA-53-2B.",
        conditions=[
            "para. (a)(i): dividends received after 1971 other than taxable dividends or full s. 83(2)/(2.1) elected dividends",
            "para. (b)(i)(B): PUC returns received on a foreign affiliate share on or before August 19, 2011, or after August 19, 2011 where a qualifying return of capital under s. 90(3)",
            "para. (e): share or right acquired before August 1976; para. (f): payment or loan made before April 20, 1983 to a joint exploration corporation",
            "para. (u): property was at the end of February 22, 1994 a non-qualifying real property within s. 110.6(1) for 1994; para. (v): taxpayer elected under s. 110.6(19)",
            "each other listed paragraph applies to the specific property class and timing condition stated in s. 53(2)",
        ],
        overrides=[
            edge("exception", "PUC reductions deemed dividends under s. 84(4) or 84(4.1)",
                 "except to the extent that the amount is deemed by subsection 84(4) or 84(4.1) to be a dividend received by the taxpayer",
                 "para. (a)(ii) prevents double taxation where a PUC return is already taxed as a deemed dividend."),
        ],
        quote="In computing the adjusted cost base to a taxpayer of property at any time, there shall be deducted such of the following amounts in respect of the property as are applicable:",
        def_links=["ITA-47-1", "ITA-49-3.01", "ITA-51-1", "ITA-53-4", "ITA-53-5", "ITA-53-6"],
    ),
    rule(
        "ITA-53-2B", "53(2)", "53", "definition", ACT,
        "In computing the adjusted cost base of property at any time, applicable negative adjustments under the remaining paragraphs of s. 53(2) (partnerships, trusts, segregated funds, government assistance, debt obligations, deductible cost, expropriation and s. 53(2.1) elections) must be deducted: (b.1) s. 91(2)/(4) FAPI trust deductions; (c) partnership-interest deductions across subparas. (i)-(xiii) (loss shares excluding limited partnership losses, deducted limited partnership losses, s. 40(3.12) losses, limited-recourse debt, s. 34.2(11) transitional deductions, resource expenses, charitable gift shares, s. 97 deductions, post-1971 profit/capital distributions [note: FR (c)(v) omits '1971', reading 'après et avant ce moment'], ITC and clean-economy credits under ss. 127(5), 127.44(3), 127.45(6), 127.48(3), 127.49(6), 127.491(10), share-purchase tax credits, 50% of s. 127.3(4) scientific research tax credits, s. 13(7.2) assistance, s. 20(1)(e)(vi) financing fees, s. 110.6(23)(b) reductions, s. 20.01(1) deductions, and s. 247(13)(a) transfer-pricing dividend reductions; subpara. (i)(A.1) repealed); (h) trust capital-interest distributions and credit allocations (50% of s. 127.3(3)), excluding an interest in a personal trust never acquired for consideration and an interest in a trust described in s. 108(1) paras. (a)-(e.1); (i)-(j) non-resident trust/unit-trust 50%-Canadian-resource/TCP unrealized gain adjustments; (k) post-1971 government assistance and s. 127(5)/(6) ITCs net of repayments (excluding listed items (A)-(E)); (l)-(l.1) s. 20(14) accrued bond interest and s. 16(6)(a)(ii)/53(1)(g.1) indexed debt adjustments; (m) cost otherwise deductible (other than under Subdivision c or s. 8(1)(r)); (n) s. 80.1(2)(b) expropriation deductions; (o) s. 98.2(a)/100(3)(a) partnership-property right receipts; (p) pre-May 23, 1985 s. 84.1 / s. 84.2(2) corporate debt deductions; (q) s. 138.1(3)/(4) segregated fund losses; and (s) s. 53(2.1) elected cost reductions net of legally obligated repayments (note: ITA-53-2.1 is kind permission and therefore cannot appear in definition-only defLinks). Prose formulas only: the floored subtractions in paras. (i), (j), (k) and (s) and the 50% rates in (c)(viii) and (h)(iv) are carried in prose because this rule aggregates 14 adjustment paragraphs.",
        conditions=[
            "para. (h): capital interest in a trust, OTHER THAN an interest in a personal trust that has never been acquired for consideration or an interest in a trust described in s. 108(1) paras. (a) to (e.1); under subpara. (i.1), post-1987 payable amounts are deducted only except to the extent included under s. 104(13), subject to Part XIII under s. 212(1)(c), deemed a dividend under s. 104(16), designated by a resident trust under s. 104(20)/(21), or an assessable distribution under s. 218.3(1)",
            "paras. (i) and (j): capital interest in a non-resident trust (or unit of a non-resident unit trust) purchased after 1971 from a non-resident when not TCP and when listed Canadian properties were at least 50% of the FMV of all trust property at purchase time",
            "para. (k): property acquired after 1971; excludes assistance under s. 37(1)(d), s. 65 allowances, prescribed venture-capital/stock-savings assistance, amounts included in income under s. 12(1)(u) or 56(1)(s), and s. 12(11) excluded loans",
            "para. (m): cost deductible otherwise than because of Subdivision c or s. 8(1)(r) for a taxation year ending after 1971",
            "each other listed paragraph applies to the specific property class and timing condition stated in s. 53(2)",
        ],
        overrides=[
            edge("exception", "personal trust interests never acquired for consideration and s. 108(1) paras. (a)-(e.1) trusts",
                 "other than an interest in a personal trust that has never been acquired for consideration or an interest of a taxpayer in a trust described in any of paragraphs (a) to (e.1) of the definition trust in subsection 108(1)",
                 "para. (h) excludes those trust interests from capital-distribution ACB reductions."),
            edge("exception", "listed excluded assistance items in s. 53(2)(k)(i)(A)-(E)",
                 "other than (A) an amount described in paragraph 37(1)(d)",
                 "para. (k)(i)(A)-(E) carves out five categories of assistance from ACB reduction."),
        ],
        amounts=[
            ("scientific research tax credit ACB deduction rate (paras. (c)(viii) and (h)(iv))", 50, 100),
            ("non-resident trust Canadian-property FMV threshold (paras. (i) and (j))", 50, 100),
        ],
        quote="where the property is a capital interest of the taxpayer in a trust",
    ),
    rule(
        "ITA-53-2.1", "53(2.1)", "53", "permission", TAXPAYER,
        "For the purpose of s. 53(2)(s), where a taxpayer receives an amount in a taxation year that would otherwise be included in income under s. 12(1)(x) in respect of the cost of non-depreciable property acquired in the year, the 3 preceding taxation years, or the following taxation year, the taxpayer may elect on or before the filing-due date for the year (or for the following year if acquired then) to reduce the property's cost by a specified amount not exceeding the least of (a) the ACB at acquisition without s. 53(2)(s), (b) the amount received, and (c) nil if the taxpayer disposed of the property before the year. The typed formula encodes the ceiling when the property was not disposed of before the year; when disposed of before the year, para. (c) fixes the ceiling at nil.",
        conditions=[
            "the taxpayer receives an amount in the taxation year that would, but for s. 53(2.1), be included in income under s. 12(1)(x) in respect of the cost of property other than depreciable property",
            "the property was acquired in the year, in the 3 preceding taxation years, or in the following taxation year",
            "the taxpayer elects on or before the Part I return due date for the year (or for the following year if the property is acquired in the following year)",
            "where the taxpayer disposed of the property before the year, the maximum reducible amount is nil under para. (c) (not reflected in the non-disposed typed formula)",
        ],
        overrides=[
            edge("exception", "depreciable property",
                 "other than depreciable property",
                 "depreciable property assistance reduces capital cost under s. 13(7.1), not s. 53(2.1)."),
        ],
        formula=lesser(var("acbAtAcquisition"), var("amountReceived")),
        amounts=[("preceding-year lookback window in years", 3, 1)],
        quote="For the purpose of paragraph 53(2)(s), where in a taxation year a taxpayer receives an amount that would, but for this subsection, be included in the taxpayer’s income under paragraph 12(1)(x)",
    ),
    rule(
        "ITA-53-4", "53(4)", "53", "definition", ACT,
        "If a vendor (person or partnership) disposes of a specified property with proceeds determined under s. 48.1(1)(c) [French: alinéa 48.1(1)a)], s. 70, s. 73, s. 85(1), s. 87(4)(a)/(c), s. 88(1)(a), s. 97(2), s. 98(2), s. 98(3)(f)/(5)(f), s. 104(4), s. 107(2)(a)/(2.1)(a), s. 107.4(3)(a), s. 111(4)(e) or s. 128.1, then (a) there must be deducted after that time in computing the transferee's ACB of the property the excess, if any, of (i) total s. 53(2)(g.1) deductions in computing the vendor's ACB immediately before disposition over (ii) what the vendor's capital gain would be without s. 40(1)(a)(iii) and s. 100(2), and (b) that same amount must be added after that time in computing the transferee's ACB (carrying forward s. 53(2)(g.1) debt-forgiveness/cost-reduction history).",
        conditions=[
            "a person or partnership ('vendor') disposes of a specified property in a taxation year",
            "proceeds of disposition are determined under one of the listed rollover or deemed-disposition provisions (including s. 48.1(1)(c), ss. 70, 73, 85(1), 87(4)(a)/(c), 88(1)(a), 97(2), 98(2), 98(3)(f)/(5)(f), 104(4), 107(2)(a)/(2.1)(a), 107.4(3)(a), 111(4)(e), or 128.1)",
            "a transferee acquires or reacquires the property at or immediately after that time",
        ],
        formula=excess(var("vendorG1Total"), var("vendorGainWithoutReserve")),
        quote="If at any time in a taxation year a person or partnership (in this subsection referred to as the",
    ),
    rule(
        "ITA-53-5", "53(5)", "53", "definition", ACT,
        "Where (a) a vendor disposes of a specified property to a transferee, (b) immediately before disposition they do not deal at arm's length (or would not if s. 80(2)(j) applied), (c) para. (b) would still apply ignoring transferee rights under s. 251(5)(b) to acquire the specified property or other property in the series, and (d) proceeds are not determined under any provision listed in s. 53(4), then (e) there must be deducted after that time in computing the transferee's ACB the excess, if any, of total s. 53(2)(g.1) deductions in the vendor's ACB immediately before disposition over what the vendor's capital gain would be without s. 40(1)(a)(iii) and s. 100(2), and (f) that same amount must be added after that time in computing the transferee's ACB.",
        conditions=[
            "a vendor disposes of a specified property to a transferee in a taxation year",
            "immediately before disposition, vendor and transferee do not deal at arm's length (with s. 80(2)(j), ignoring transferee's s. 251(5)(b) acquisition rights in the series)",
            "proceeds of disposition are not determined under any provision referred to in s. 53(4)",
        ],
        overrides=[
            edge("subjectTo", "53(4)",
                 "the proceeds of the disposition are not determined under any of the provisions referred to in subsection 53(4)",
                 "s. 53(5) is residual to s. 53(4) and yields whenever s. 53(4) governs the transfer."),
        ],
        formula=excess(var("vendorG1Total"), var("vendorGainWithoutReserve")),
        quote="the proceeds of the disposition are not determined under any of the provisions referred to in subsection 53(4)",
    ),
    rule(
        "ITA-53-6", "53(6)", "53", "definition", ACT,
        "Where capital property that is a specified property is acquired by a new corporate entity on an amalgamation or merger of 2 or more predecessor corporations, (a) the total of all amounts deducted under s. 53(2)(g.1) in computing a predecessor corporation's ACB immediately before amalgamation must be deducted in computing the new entity's ACB (unless already otherwise deducted under s. 53(2)(g.1) by the new entity), and (b) the amount deducted under para. (a) must be added in computing the new entity's ACB.",
        conditions=[
            "capital property that is a specified property is acquired by a new corporate entity as a result of the amalgamation or merger of 2 or more predecessor corporations",
            "the predecessor's s. 53(2)(g.1) deductions are not otherwise deducted under s. 53(2)(g.1) in computing the new entity's ACB",
        ],
        overrides=[
            edge("exception", "amounts already deducted under s. 53(2)(g.1) by the new entity",
                 "unless those amounts are otherwise deducted under that paragraph in computing the adjusted cost base to the new entity of the property",
                 "avoids double-counting s. 53(2)(g.1) history on amalgamation."),
        ],
        amounts=[("minimum number of amalgamating predecessor corporations", 2, 1)],
        quote="Where a capital property that is a specified property is acquired by a new corporate entity at any time as a result of the amalgamation or merger of 2 or more predecessor corporations",
    ),
]

# Combination-edge theorems verified by kernel decide.
COMBOS = [
    ("ITA-45-1D", "45(1)(a)", "exception"),
    ("ITA-45-1D", "45(1)(b)", "exception"),
    ("ITA-45-1D", "45(1)(c)", "exception"),
    ("ITA-45-2", "45(1)(a)", "exception"),
    ("ITA-45-2", "45(1)(c)", "exception"),
    ("ITA-45-3", "45(1)(a)", "exception"),
    ("ITA-45-3", "45(1)(c)", "exception"),
    ("ITA-45-4", "45(3)", "notwithstanding"),
    ("ITA-47-2", "47(1)", "exception"),
    ("ITA-49-1", "49(3)", "subjectTo"),
    ("ITA-49-1", "49(3.1)", "subjectTo"),
    ("ITA-49-3.2", "49(3)", "exception"),
    ("ITA-49-5", "49(4)", "exception"),
    ("ITA-51-2D", "51(1)", "notwithstanding"),
    ("ITA-51-4", "51(1)", "subjectTo"),
    ("ITA-51-4", "51(2)", "subjectTo"),
    ("ITA-52-1", "52(2)", "subjectTo"),
    ("ITA-52-1", "52(3)", "subjectTo"),
    ("ITA-53-1A", "53(1.1)", "subjectTo"),
    ("ITA-53-5", "53(4)", "subjectTo"),
]

EVALUATOR = '''
/-! ## Evaluators for the 17 typed formulas -/

private def d (n : Int) : Amount := Amount.ofInt n

/-- Extract a rule's formula, defaulting to zero (unused on formula rules). -/
def ruleFormula (r : Rule) : Expr := r.formula.getD (Expr.lit ⟨0, 1⟩)

/-- s. 46(2)(a): deemed ACB of disposed part of personal-use property. -/
def pupPartAcb (partAcb partAcbFraction : Amount) : Amount :=
  evalExpr [("partAcb", partAcb), ("partAcbFraction", partAcbFraction)]
    (ruleFormula rule_ITA_46_2A)

/-- s. 46(2)(b): deemed proceeds of disposed part of personal-use property. -/
def pupPartProceeds (partProceeds partAcbFraction : Amount) : Amount :=
  evalExpr [("partProceeds", partProceeds), ("partAcbFraction", partAcbFraction)]
    (ruleFormula rule_ITA_46_2B)

/-- s. 48.1(1): deemed proceeds and reacquisition cost on SBC going-public election. -/
def sbcGoPublicProceeds (acb fmv designated : Amount) : Amount :=
  evalExpr [("acb", acb), ("fmv", fmv), ("designated", designated)]
    (ruleFormula rule_ITA_48_1_1)

/-- s. 48.1(4): late-filed election penalty. -/
def sbcLatePenalty (proceeds acb monthsLate : Amount) : Amount :=
  evalExpr [("proceeds48_1", proceeds), ("acb", acb), ("monthsLate", monthsLate)]
    (ruleFormula rule_ITA_48_1_4)

/-- s. 48.1(5): unpaid balance of assessed late-filing penalty. -/
def sbcPenaltyBalance (assessed paid : Amount) : Amount :=
  evalExpr [("assessedPenalty", assessed), ("previouslyPaid", paid)]
    (ruleFormula rule_ITA_48_1_5)

/-- s. 50(2): deemed proceeds and reacquisition cost of arm's-length PUP bad debt. -/
def pupBadDebtProceeds (debtAcb pupGain : Amount) : Amount :=
  evalExpr [("debtAcb", debtAcb), ("pupDispositionGain", pupGain)]
    (ruleFormula rule_ITA_50_2)

/-- s. 51(2)(d): deemed proceeds on convertible-property exchange with related-person gift. -/
def convGiftProceeds (acb giftPortion fmvOld : Amount) : Amount :=
  evalExpr [("acb", acb), ("giftPortion", giftPortion), ("fmvOld", fmvOld)]
    (ruleFormula rule_ITA_51_2D)

/-- s. 51(2)(f): deemed cost of a class of shares acquired on a s. 51(2) conversion. -/
def convGiftNewShareCost (classFrac acb totalNewFmv disallowedLoss : Amount) : Amount :=
  evalExpr [("classFmvFraction", classFrac), ("acb", acb),
            ("totalNewFmv", totalNewFmv), ("disallowedLoss", disallowedLoss)]
    (ruleFormula rule_ITA_51_2EF)

/-- s. 51(3)(a): paid-up capital reduction on s. 51(1) share conversion (s. 257 floored). -/
def convPucReduction (totalPucInc oldPuc ratio : Amount) : Amount :=
  evalExpr [("totalPucIncrease", totalPucInc), ("oldPuc", oldPuc),
            ("pucIncreaseRatio", ratio)]
    (ruleFormula rule_ITA_51_3A)

/-- s. 51(3)(b): paid-up capital add-back on subsequent s. 84(3)/(4)/(4.1) deemed dividends. -/
def convPucAddBack (actualDivs hypoDivs priorRed : Amount) : Amount :=
  evalExpr [("actualDeemedDividends", actualDivs),
            ("hypotheticalDeemedDividends", hypoDivs),
            ("priorPucReductions", priorRed)]
    (ruleFormula rule_ITA_51_3B)

/-- s. 52(3)(a)(i)/(a.1)/(b): cost of stock dividend to an individual (or non-dividend stock dividend). -/
def stockDivCostInd (divAmt inc15 : Amount) : Amount :=
  evalExpr [("stockDividendAmount", divAmt), ("s15_1_1Inclusion", inc15)]
    (ruleFormula rule_ITA_52_3A)

/-- s. 52(3)(a)(ii)/(b): cost of stock dividend to a non-individual shareholder. -/
def stockDivCostCorp (divAmt divFmv net112 gain55 red55 inc15 : Amount) : Amount :=
  evalExpr [("stockDividendAmount", divAmt), ("stockDividendFmv", divFmv),
            ("netDeductible112", net112), ("deemedGain55_2c", gain55),
            ("reduction55_2_3b", red55), ("s15_1_1Inclusion", inc15)]
    (ruleFormula rule_ITA_52_3B)

/-- s. 52(7): deemed cost of subsidiary shares in a s. 219(1)(l) branch incorporation. -/
def branchIncShareCost (costOther pucInc : Amount) : Amount :=
  evalExpr [("costOtherwiseDetermined", costOther), ("pucIncrease", pucInc)]
    (ruleFormula rule_ITA_52_7)

/-- s. 53(1.1): deemed capital contribution on pre-May 7, 1974 non-share s. 85 election. -/
def pre1974CapContrib (elected fmvConsid : Amount) : Amount :=
  evalExpr [("electedAmount", elected), ("fmvConsideration", fmvConsid)]
    (ruleFormula rule_ITA_53_1_1)

/-- s. 53(2.1): maximum elected cost reduction for s. 12(1)(x) assistance (property not disposed before year). -/
def assistanceCostRedCap (acbAcq amtRec : Amount) : Amount :=
  evalExpr [("acbAtAcquisition", acbAcq), ("amountReceived", amtRec)]
    (ruleFormula rule_ITA_53_2_1)

/-- s. 53(4): negative-ACB g.1 wash amount carried to transferee on rollover/deemed disposition. -/
def rolloverG1Carryover (vendorG1 vendorGain : Amount) : Amount :=
  evalExpr [("vendorG1Total", vendorG1), ("vendorGainWithoutReserve", vendorGain)]
    (ruleFormula rule_ITA_53_4)

/-- s. 53(5): negative-ACB g.1 wash amount carried to transferee on other non-arm's-length transfer. -/
def nalG1Carryover (vendorG1 vendorGain : Amount) : Amount :=
  evalExpr [("vendorG1Total", vendorG1), ("vendorGainWithoutReserve", vendorGain)]
    (ruleFormula rule_ITA_53_5)
'''

# Hand-worked golden fact patterns computed directly from the statutory text.
GOLDEN = [
    # FP1: s. 46(2) part disposition of a $1,200 ACB set (1/4 part, ACB $300, proceeds $200) -> floor is 1/4 * $1,000 = $250
    ("golden_fp1_pup_part_acb_above_floor",
     "amountEq (pupPartAcb (d 300) ⟨1, 4⟩) (d 300) = true"),
    ("golden_fp1_pup_part_proceeds_floored",
     "amountEq (pupPartProceeds (d 200) ⟨1, 4⟩) (d 250) = true"),
    # FP2: s. 46(2) low-cost PUP part (1/2 part, ACB $200, proceeds $700) -> floor is $500
    ("golden_fp2_pup_part_acb_floored",
     "amountEq (pupPartAcb (d 200) ⟨1, 2⟩) (d 500) = true"),
    ("golden_fp2_pup_part_proceeds_above_floor",
     "amountEq (pupPartProceeds (d 700) ⟨1, 2⟩) (d 700) = true"),
    # FP3: s. 48.1(1) SBC goes public: ACB $10,000, FMV $500,000, designated $400,000 -> $400,000
    ("golden_fp3_sbc_designated_between_acb_fmv",
     "amountEq (sbcGoPublicProceeds (d 10000) (d 500000) (d 400000)) (d 400000) = true"),
    # Designated above FMV capped at FMV; designated below ACB floored at ACB
    ("golden_fp3_sbc_capped_at_fmv",
     "amountEq (sbcGoPublicProceeds (d 10000) (d 500000) (d 700000)) (d 500000) = true"),
    ("golden_fp3_sbc_floored_at_acb",
     "amountEq (sbcGoPublicProceeds (d 10000) (d 500000) (d 5000)) (d 10000) = true"),
    # FP4: s. 48.1(4) & (5) late-filed election penalty
    # Gain $20,000, 6 months late: 0.25% * $20,000 * 6 = $300 < $100 * 6 = $600 -> $300
    ("golden_fp4_sbc_penalty_rate_binds",
     "amountEq (sbcLatePenalty (d 30000) (d 10000) (d 6)) (d 300) = true"),
    # Gain $200,000, 6 months late: 0.25% * $200,000 * 6 = $3,000 > $600 -> $600 cap binds
    ("golden_fp4_sbc_penalty_cap_binds",
     "amountEq (sbcLatePenalty (d 210000) (d 10000) (d 6)) (d 600) = true"),
    ("golden_fp4_sbc_penalty_balance_due",
     "amountEq (sbcPenaltyBalance (d 600) (d 250)) (d 350) = true"),
    ("golden_fp4_sbc_penalty_overpaid_floor",
     "amountEq (sbcPenaltyBalance (d 300) (d 400)) (d 0) = true"),
    # FP5: s. 50(2) PUP bad debt (debt ACB $5,000, prior PUP gain $1,200 -> proceeds $3,800)
    ("golden_fp5_pup_bad_debt_partial",
     "amountEq (pupBadDebtProceeds (d 5000) (d 1200)) (d 3800) = true"),
    ("golden_fp5_pup_bad_debt_floor",
     "amountEq (pupBadDebtProceeds (d 1000) (d 1500)) (d 0) = true"),
    # FP6: s. 51(2)(d) & (f) convertible property gift to related person
    ("golden_fp6_conv_gift_proceeds",
     "amountEq (convGiftProceeds (d 100000) (d 40000) (d 200000)) (d 140000) = true"),
    ("golden_fp6_conv_gift_new_share_cost",
     "amountEq (convGiftNewShareCost ⟨1, 2⟩ (d 100000) (d 80000) (d 10000)) (d 45000) = true"),
    # FP7: s. 51(3)(a) & (b) PUC reduction and subsequent s. 84 add-back
    ("golden_fp7_conv_puc_reduction",
     "amountEq (convPucReduction (d 500000) (d 200000) ⟨1, 2⟩) (d 150000) = true"),
    ("golden_fp7_conv_puc_reduction_s257_floor",
     "amountEq (convPucReduction (d 100000) (d 200000) ⟨1, 2⟩) (d 0) = true"),
    ("golden_fp7_conv_puc_addback",
     "amountEq (convPucAddBack (d 180000) (d 100000) (d 150000)) (d 80000) = true"),
    # FP8: s. 52(3) stock dividend cost (individual vs corporate) and s. 52(7)
    ("golden_fp8_stock_div_ind",
     "amountEq (stockDivCostInd (d 25000) (d 5000)) (d 30000) = true"),
    ("golden_fp8_stock_div_corp_safe_income",
     "amountEq (stockDivCostCorp (d 100000) (d 90000) (d 40000) (d 10000) (d 60000) (d 0)) (d 70000) = true"),
    ("golden_fp8_branch_inc_share_cost",
     "amountEq (branchIncShareCost (d 500000) (d 300000)) (d 300000) = true"),
    # FP9: s. 53(1.1), 53(2.1), 53(4), 53(5)
    ("golden_fp9_pre1974_cap_contrib",
     "amountEq (pre1974CapContrib (d 80000) (d 50000)) (d 30000) = true"),
    ("golden_fp9_assistance_cost_red_cap",
     "amountEq (assistanceCostRedCap (d 40000) (d 60000)) (d 40000) = true"),
    ("golden_fp9_rollover_g1_carryover",
     "amountEq (rolloverG1Carryover (d 75000) (d 25000)) (d 50000) = true"),
    ("golden_fp9_nal_g1_carryover_zero",
     "amountEq (nalG1Carryover (d 20000) (d 35000)) (d 0) = true"),
]

INTERACTIONS = [
    ("combo_sbc_penalty_after_going_public",
     "amountEq (sbcLatePenalty (sbcGoPublicProceeds (d 10000) (d 500000) (d 50000)) (d 10000) (d 3)) (d 300) = true"),
    ("combo_rollover_and_nal_g1_agree",
     "amountEq (rolloverG1Carryover (d 75000) (d 25000)) (nalG1Carryover (d 75000) (d 25000)) = true"),
]


def strip_tags(s):
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def section_texts(path):
    xml = open(path, encoding="utf-8").read()
    out = {}
    for m in re.finditer(r"<Section [^>]*>(.*?)</Section>", xml, re.S):
        body = m.group(1)
        lm = re.search(r"<Label>([^<]+)</Label>", body)
        if lm:
            label = lm.group(1).strip()
            if label not in out:
                out[label] = strip_tags(body)
    return out


def lean_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def lean_name(rid):
    return "rule_" + rid.replace("-", "_").replace(".", "_")


def parse_rate(s):
    a, b = s.split("/")
    if "." in a:
        ip, fp = a.split(".")
        scale = 10 ** len(fp)
        return (int(ip) * scale + int(fp), int(b) * scale)
    return (int(a), int(b))


def parse_lit(s):
    if "/" in s:
        return parse_rate(s)
    return (int(s), 1)


def render_expr(e):
    (k, v), = e.items()
    if k == "lit":
        n, d = parse_lit(v)
        return f"Expr.lit ⟨{n}, {d}⟩"
    if k == "var":
        return f"Expr.var {lean_str(v)}"
    if k == "rate":
        n, d = parse_rate(v[0])
        return f"Expr.rate ⟨{n}, {d}⟩ ({render_expr(v[1])})"
    a, b = v
    return f"Expr.{k} ({render_expr(a)}) ({render_expr(b)})"


def check_expr(e, rid, failures):
    if not isinstance(e, dict) or len(e) != 1:
        failures.append(f"{rid}: malformed formula node {e!r}")
        return
    (k, v), = e.items()
    if k == "lit":
        try:
            parse_lit(v)
        except Exception:
            failures.append(f"{rid}: bad lit {v!r}")
    elif k == "var":
        if v not in VARS:
            failures.append(f"{rid}: undeclared variable {v!r}")
    elif k == "rate":
        if not isinstance(v, list) or len(v) != 2:
            failures.append(f"{rid}: malformed rate {v!r}")
            return
        try:
            parse_rate(v[0])
        except Exception:
            failures.append(f"{rid}: bad rate {v[0]!r}")
        check_expr(v[1], rid, failures)
    elif k in ("add", "sub", "mul", "excess", "lesser", "greater"):
        if not isinstance(v, list) or len(v) != 2:
            failures.append(f"{rid}: malformed {k} {v!r}")
            return
        check_expr(v[0], rid, failures)
        check_expr(v[1], rid, failures)
    else:
        failures.append(f"{rid}: unknown formula node {k!r}")


ACB_FACTS = {
    "acquiredOtherCommencedIncome",
    "acquiredIncomeCommencedOther",
    "regularlyUsedPartIncomePartOther",
    "propertyDisposedOf",
    "relationIncomeOtherUseChanged",
    "nonResidentTaxpayer",
    "electsInPartIReturn",
    "s45_1a_iOr13_7bApplies",
    "s45_1c_iiOr13_7d_iApplies",
    "rescindsElectionInSubsequentReturn",
    "acquiredInWholeOrPartForIncome",
    "ceasesIncomeBecomesPrincipalResidence",
    "ministerialDemandSent",
    "notifiedOnOrBeforeFilingDueDate",
    "ccaAllowedToTaxpayerSpouseOrTrust",
    "disposedPartOfPupRetainedPart",
    "excludedGiftPupUnder46_5",
    "pupOrdinarilyDisposedAsSet",
    "multiDispToOnePersonOrNonArmLengthGroup",
    "pupFmvDecreaseInCorpPartnershipOrTrust",
    "reasonablyRegardedAffectsShareOrInterestGainLoss",
    "ownsIdenticalAndAcquiresNewIdentical",
    "identicalDebtObligationsOfDebtor",
    "s7_7Security",
    "s7_1_1Or1_5Or8Or147_10_1Applies",
    "s7_1_31Applies",
    "applying47_1_27Or28Consistent",
    "former47_1_10fAppliedPre1986IsipTerm",
    "isipParticipantOnJan1_1986",
    "individualOwnsCapitalShare",
    "sbcCeasesBecauseListedOnDesignatedExchange",
    "electsInPrescribedForm48_1",
    "elected48_1ForYear",
    "notElectedByFilingDueDate",
    "paidEstimatedPenaltyWithLateElection",
    "lateFiled48_1_3aElection",
    "noticeOfAssessmentForUnpaidExcess",
    "grantsOption",
    "optionForPrincipalResidence",
    "corpOptionToIssueOwnSharesOrDebt",
    "trustOptionToIssueOwnUnits",
    "s49_1bOptionExpires",
    "armLengthAtGrantAndExpiry",
    "resourceExpenseConsiderationAgreement",
    "s49_1cOptionExpires",
    "nonArmLengthWithTrustAtExpiryOrGrant",
    "optionToAcquireExercised",
    "exercisesOptionToAcquireSpecifiedProperty",
    "optionToDisposeExercised",
    "individualOtherThanTrust",
    "disposesPropertyOnOptionExercise",
    "electsInDispositionYearReturn",
    "optionGrantedInitialExercisedSubsequentYear",
    "filedInitialYearReturnUnder150",
    "filedAmendedInitialReturnBySubsequentDeadline",
    "grantedOriginalOptionUnder49_1Or2Or2_1",
    "grantsExtensionOrRenewalOfOriginalOption",
    "nonPupBadDebtAtYearEnd",
    "nonPupShareCorpBankrupt",
    "nonPupShareWuraS6InsolventWindingUp",
    "nonPupShareInsolventNoBizNilFmvExpectedDissolution",
    "elects50_1InReturn",
    "deemedDisposedUnder50_1b_iii",
    "ownsShareWhenCorpOrControlledResumesBusiness",
    "pupDebtArmLengthDebtorAtYearEnd",
    "establishedBadDebtInYear",
    "trustGovernedByRhospEndOf1985",
    "acquiresShareInExchangeForCorpShare",
    "acquiresShareInExchangeForConvertibleCorpDebt",
    "receivedNonShareConsideration",
    "s51_2Applies",
    "s51_4Applies",
    "s51_1WouldOtherwiseApply",
    "excessRegardedAsBenefitToRelatedPerson",
    "s51_2ConditionsACApply",
    "s51_1AppliesToOldShareExchange",
    "atOrAfterExchangeTime",
    "s85_1Or85_2Or86Applies",
    "exchangesDebtorDebtForSameDebtorDebtWithRight",
    "amountNotPreviouslyAddedToCostOrAcb",
    "excludedPropertyUnder52_1",
    "amountIncludedInIncomeOrPartXIII",
    "shareholderReceivedDividendInKind",
    "isStockDividend",
    "shareholderReceivedStockDividend",
    "shareholderIsIndividual",
    "stockDividendIsDividend",
    "acquiredAsLotteryPrize",
    "corpDisposesUnder219_1lReceivesShare",
    "corpBecomesResidentInCanada",
    "shareholderNonResidentAtTime",
    "shareWasTcpImmediatelyBefore",
    "s53_1aBranchApplies",
    "s53_1bBranchApplies",
    "s85ElectionMadeForProperty",
    "considerationIncludedCorpShares",
    "appliedForS53_1rPre2005FlowThrough",
    "totalFmvOfFlowThroughInterestsIsNil",
    "s53_2aBranchApplies",
    "s53_2bBranchApplies",
    "receivesS12_1xAmountForNonDepreciableProperty",
    "elects53_2_1ByReturnDueDate",
    "disposedPropertyBeforeYear",
    "vendorDisposesSpecifiedProperty",
    "proceedsUnderListed53_4Rollover",
    "transfereeAcquiresOrReacquiresProperty",
    "vendorTransfereeNonArmLengthBeforeDisp",
    "amalgamatedCorpAcquiresSpecifiedProperty",
    "predecessor53_2g1NotOtherwiseDeducted",
}


def af(x):
    return {"hasFact": x}


def aand(a, b):
    return {"and": [a, b]}


def aor(a, b):
    return {"or": [a, b]}


def anot(a):
    return {"not": a}


def aall(*xs):
    res = xs[0]
    for x in xs[1:]:
        res = aand(res, x)
    return res


def aany(*xs):
    res = xs[0]
    for x in xs[1:]:
        res = aor(res, x)
    return res


# Stage 4a typed AcbCond predicates for all 59 conditional rules (0 string atoms).
ACB_CONDS = {
    "ITA-45-1A": aor(af("acquiredOtherCommencedIncome"), af("acquiredIncomeCommencedOther")),
    "ITA-45-1B": aand(af("regularlyUsedPartIncomePartOther"), af("propertyDisposedOf")),
    "ITA-45-1C": af("relationIncomeOtherUseChanged"),
    "ITA-45-1D": af("nonResidentTaxpayer"),
    "ITA-45-2": aand(
        af("electsInPartIReturn"),
        aany(af("s45_1a_iOr13_7bApplies"), af("s45_1c_iiOr13_7d_iApplies"), af("rescindsElectionInSubsequentReturn")),
    ),
    "ITA-45-3": aall(
        af("acquiredInWholeOrPartForIncome"),
        af("ceasesIncomeBecomesPrincipalResidence"),
        af("notifiedOnOrBeforeFilingDueDate"),
        aor(anot(af("ministerialDemandSent")), {"daysAfterDemandAtMost": 90}),
    ),
    "ITA-45-4": aand({"ccaYearEndAfter": 1984}, af("ccaAllowedToTaxpayerSpouseOrTrust")),
    "ITA-46-2A": aand(af("disposedPartOfPupRetainedPart"), anot(af("excludedGiftPupUnder46_5"))),
    "ITA-46-2B": aand(af("disposedPartOfPupRetainedPart"), anot(af("excludedGiftPupUnder46_5"))),
    "ITA-46-3": aall(af("pupOrdinarilyDisposedAsSet"), af("multiDispToOnePersonOrNonArmLengthGroup"), {"pupSetFmvAbove": 1000}),
    "ITA-46-4": aand(af("pupFmvDecreaseInCorpPartnershipOrTrust"), af("reasonablyRegardedAffectsShareOrInterestGainLoss")),
    "ITA-47-1": aand({"eventYearAfter": 1971}, af("ownsIdenticalAndAcquiresNewIdentical")),
    "ITA-47-2": af("identicalDebtObligationsOfDebtor"),
    "ITA-47-3": aall(
        af("s7_7Security"),
        {"eventDateAfter": 20000227},
        aor(af("s7_1_1Or1_5Or8Or147_10_1Applies"), af("s7_1_31Applies")),
    ),
    "ITA-47.1-26.1": af("applying47_1_27Or28Consistent"),
    "ITA-47.1-27": af("former47_1_10fAppliedPre1986IsipTerm"),
    "ITA-47.1-28": af("isipParticipantOnJan1_1986"),
    "ITA-48.1-1": aall(af("individualOwnsCapitalShare"), af("sbcCeasesBecauseListedOnDesignatedExchange"), af("electsInPrescribedForm48_1")),
    "ITA-48.1-2": af("elected48_1ForYear"),
    "ITA-48.1-3": aall(
        af("notElectedByFilingDueDate"),
        {"yearsAfterFilingDueDateAtMost": 2},
        af("electsInPrescribedForm48_1"),
        af("paidEstimatedPenaltyWithLateElection"),
    ),
    "ITA-48.1-4": aand(af("lateFiled48_1_3aElection"), {"monthsLatePositive": True}),
    "ITA-48.1-5": aand(af("lateFiled48_1_3aElection"), af("noticeOfAssessmentForUnpaidExcess")),
    "ITA-49-1": aall(
        af("grantsOption"),
        anot(af("optionForPrincipalResidence")),
        anot(af("corpOptionToIssueOwnSharesOrDebt")),
        anot(af("trustOptionToIssueOwnUnits")),
    ),
    "ITA-49-2": aall(
        af("s49_1bOptionExpires"),
        anot(af("armLengthAtGrantAndExpiry")),
        anot(af("resourceExpenseConsiderationAgreement")),
    ),
    "ITA-49-2.1": aand(af("s49_1cOptionExpires"), af("nonArmLengthWithTrustAtExpiryOrGrant")),
    "ITA-49-3": af("optionToAcquireExercised"),
    "ITA-49-3.01": af("exercisesOptionToAcquireSpecifiedProperty"),
    "ITA-49-3.1": af("optionToDisposeExercised"),
    "ITA-49-3.2": aall(
        af("individualOtherThanTrust"),
        af("disposesPropertyOnOptionExercise"),
        {"eventDateBefore": 19940223},
        af("electsInDispositionYearReturn"),
    ),
    "ITA-49-4": aall(
        af("optionGrantedInitialExercisedSubsequentYear"),
        af("filedInitialYearReturnUnder150"),
        af("filedAmendedInitialReturnBySubsequentDeadline"),
    ),
    "ITA-49-5": aand(af("grantedOriginalOptionUnder49_1Or2Or2_1"), af("grantsExtensionOrRenewalOfOriginalOption")),
    "ITA-50-1": aand(
        af("elects50_1InReturn"),
        aany(
            af("nonPupBadDebtAtYearEnd"),
            af("nonPupShareCorpBankrupt"),
            af("nonPupShareWuraS6InsolventWindingUp"),
            af("nonPupShareInsolventNoBizNilFmvExpectedDissolution"),
        ),
    ),
    "ITA-50-1.1": aall(
        af("deemedDisposedUnder50_1b_iii"),
        {"monthsSinceDeemedDispAtMost": 24},
        af("ownsShareWhenCorpOrControlledResumesBusiness"),
    ),
    "ITA-50-2": aand(af("pupDebtArmLengthDebtorAtYearEnd"), af("establishedBadDebtInYear")),
    "ITA-50-3": af("trustGovernedByRhospEndOf1985"),
    "ITA-51-1": aall(
        aor(af("acquiresShareInExchangeForCorpShare"), af("acquiresShareInExchangeForConvertibleCorpDebt")),
        anot(af("receivedNonShareConsideration")),
        anot(af("s51_2Applies")),
        anot(af("s51_4Applies")),
    ),
    "ITA-51-2D": aall(
        af("s51_1WouldOtherwiseApply"),
        {"fmvBeforeExceedsAfter": True},
        af("excessRegardedAsBenefitToRelatedPerson"),
        anot(af("s51_4Applies")),
    ),
    "ITA-51-2EF": aand(af("s51_2ConditionsACApply"), anot(af("s51_4Applies"))),
    "ITA-51-3A": aand(af("s51_1AppliesToOldShareExchange"), af("atOrAfterExchangeTime")),
    "ITA-51-3B": aand(af("s51_1AppliesToOldShareExchange"), af("atOrAfterExchangeTime")),
    "ITA-51-4": af("s85_1Or85_2Or86Applies"),
    "ITA-51.1-DEBT": aand(af("exchangesDebtorDebtForSameDebtorDebtWithRight"), {"principalAmountsEqual": True}),
    "ITA-52-1": aall(
        {"eventYearAfter": 1971},
        af("amountNotPreviouslyAddedToCostOrAcb"),
        anot(af("excludedPropertyUnder52_1")),
        af("amountIncludedInIncomeOrPartXIII"),
    ),
    "ITA-52-2": aall({"eventYearAfter": 1971}, af("shareholderReceivedDividendInKind"), anot(af("isStockDividend"))),
    "ITA-52-3A": aall(
        {"eventYearAfter": 1971},
        af("shareholderReceivedStockDividend"),
        aor(aand(af("shareholderIsIndividual"), af("stockDividendIsDividend")), anot(af("stockDividendIsDividend"))),
    ),
    "ITA-52-3B": aall(
        {"eventYearAfter": 1971},
        af("shareholderReceivedStockDividend"),
        anot(af("shareholderIsIndividual")),
        af("stockDividendIsDividend"),
    ),
    "ITA-52-4": aand({"eventYearAfter": 1971}, af("acquiredAsLotteryPrize")),
    "ITA-52-7": af("corpDisposesUnder219_1lReceivesShare"),
    "ITA-52-8": aall(
        af("corpBecomesResidentInCanada"),
        af("shareholderNonResidentAtTime"),
        anot(af("shareWasTcpImmediatelyBefore")),
    ),
    "ITA-53-1A": af("s53_1aBranchApplies"),
    "ITA-53-1B": af("s53_1bBranchApplies"),
    "ITA-53-1.1": aall(
        {"eventDateBefore": 19740507},
        af("s85ElectionMadeForProperty"),
        anot(af("considerationIncludedCorpShares")),
    ),
    "ITA-53-1.2": aand(af("appliedForS53_1rPre2005FlowThrough"), af("totalFmvOfFlowThroughInterestsIsNil")),
    "ITA-53-2A": af("s53_2aBranchApplies"),
    "ITA-53-2B": af("s53_2bBranchApplies"),
    "ITA-53-2.1": aall(
        af("receivesS12_1xAmountForNonDepreciableProperty"),
        {"acqWithin3PriorOrFollowingYear": True},
        af("elects53_2_1ByReturnDueDate"),
        anot(af("disposedPropertyBeforeYear")),
    ),
    "ITA-53-4": aall(
        af("vendorDisposesSpecifiedProperty"),
        af("proceedsUnderListed53_4Rollover"),
        af("transfereeAcquiresOrReacquiresProperty"),
    ),
    "ITA-53-5": aall(
        af("vendorDisposesSpecifiedProperty"),
        af("vendorTransfereeNonArmLengthBeforeDisp"),
        anot(af("proceedsUnderListed53_4Rollover")),
    ),
    "ITA-53-6": aand(af("amalgamatedCorpAcquiresSpecifiedProperty"), af("predecessor53_2g1NotOtherwiseDeducted")),
}

# Kernel-checked decide theorems covering all 59 lifted rules + boundary thresholds.
COND_CASES = [
    # s. 45 change in use
    ("cond_acb_45_1a_other_to_income", "evalRuleAcbCond rule_ITA_45_1A { facts := [.acquiredOtherCommencedIncome] } = true"),
    ("cond_acb_45_1a_income_to_other", "evalRuleAcbCond rule_ITA_45_1A { facts := [.acquiredIncomeCommencedOther] } = true"),
    ("cond_acb_45_1a_no_change", "evalRuleAcbCond rule_ITA_45_1A {} = false"),
    ("cond_acb_45_1b_part_use_disposed", "evalRuleAcbCond rule_ITA_45_1B { facts := [.regularlyUsedPartIncomePartOther, .propertyDisposedOf] } = true"),
    ("cond_acb_45_1b_not_disposed", "evalRuleAcbCond rule_ITA_45_1B { facts := [.regularlyUsedPartIncomePartOther] } = false"),
    ("cond_acb_45_1c_relation_changed", "evalRuleAcbCond rule_ITA_45_1C { facts := [.relationIncomeOtherUseChanged] } = true"),
    ("cond_acb_45_1c_unchanged", "evalRuleAcbCond rule_ITA_45_1C {} = false"),
    ("cond_acb_45_1d_non_resident", "evalRuleAcbCond rule_ITA_45_1D { facts := [.nonResidentTaxpayer] } = true"),
    ("cond_acb_45_1d_resident", "evalRuleAcbCond rule_ITA_45_1D {} = false"),
    ("cond_acb_45_2_para_a", "evalRuleAcbCond rule_ITA_45_2 { facts := [.electsInPartIReturn, .s45_1a_iOr13_7bApplies] } = true"),
    ("cond_acb_45_2_para_c_rescind", "evalRuleAcbCond rule_ITA_45_2 { facts := [.electsInPartIReturn, .rescindsElectionInSubsequentReturn] } = true"),
    ("cond_acb_45_2_no_election", "evalRuleAcbCond rule_ITA_45_2 { facts := [.s45_1a_iOr13_7bApplies] } = false"),
    ("cond_acb_45_3_within_90_days", "evalRuleAcbCond rule_ITA_45_3 { daysAfterDemand := 90, facts := [.acquiredInWholeOrPartForIncome, .ceasesIncomeBecomesPrincipalResidence, .notifiedOnOrBeforeFilingDueDate, .ministerialDemandSent] } = true"),
    ("cond_acb_45_3_day_91_late", "evalRuleAcbCond rule_ITA_45_3 { daysAfterDemand := 91, facts := [.acquiredInWholeOrPartForIncome, .ceasesIncomeBecomesPrincipalResidence, .notifiedOnOrBeforeFilingDueDate, .ministerialDemandSent] } = false"),
    ("cond_acb_45_3_no_demand", "evalRuleAcbCond rule_ITA_45_3 { daysAfterDemand := 120, facts := [.acquiredInWholeOrPartForIncome, .ceasesIncomeBecomesPrincipalResidence, .notifiedOnOrBeforeFilingDueDate] } = true"),
    ("cond_acb_45_4_cca_1985_bars", "evalRuleAcbCond rule_ITA_45_4 { ccaYearEnd := 1985, facts := [.ccaAllowedToTaxpayerSpouseOrTrust] } = true"),
    ("cond_acb_45_4_cca_1984_no_bar", "evalRuleAcbCond rule_ITA_45_4 { ccaYearEnd := 1984, facts := [.ccaAllowedToTaxpayerSpouseOrTrust] } = false"),
    # s. 46(2)-(4) PUP
    ("cond_acb_46_2a_part_pup", "evalRuleAcbCond rule_ITA_46_2A { facts := [.disposedPartOfPupRetainedPart] } = true"),
    ("cond_acb_46_2a_excluded_gift", "evalRuleAcbCond rule_ITA_46_2A { facts := [.disposedPartOfPupRetainedPart, .excludedGiftPupUnder46_5] } = false"),
    ("cond_acb_46_2b_part_pup", "evalRuleAcbCond rule_ITA_46_2B { facts := [.disposedPartOfPupRetainedPart] } = true"),
    ("cond_acb_46_2b_excluded_gift", "evalRuleAcbCond rule_ITA_46_2B { facts := [.disposedPartOfPupRetainedPart, .excludedGiftPupUnder46_5] } = false"),
    ("cond_acb_46_3_set_over_1000", "evalRuleAcbCond rule_ITA_46_3 { pupSetFmvDollars := 1001, facts := [.pupOrdinarilyDisposedAsSet, .multiDispToOnePersonOrNonArmLengthGroup] } = true"),
    ("cond_acb_46_3_set_at_1000_false", "evalRuleAcbCond rule_ITA_46_3 { pupSetFmvDollars := 1000, facts := [.pupOrdinarilyDisposedAsSet, .multiDispToOnePersonOrNonArmLengthGroup] } = false"),
    ("cond_acb_46_4_pup_fmv_decrease", "evalRuleAcbCond rule_ITA_46_4 { facts := [.pupFmvDecreaseInCorpPartnershipOrTrust, .reasonablyRegardedAffectsShareOrInterestGainLoss] } = true"),
    ("cond_acb_46_4_no_effect", "evalRuleAcbCond rule_ITA_46_4 { facts := [.pupFmvDecreaseInCorpPartnershipOrTrust] } = false"),
    # s. 47 / 47.1 identical properties & ISIP
    ("cond_acb_47_1_post_1971", "evalRuleAcbCond rule_ITA_47_1 { eventYear := 1972, facts := [.ownsIdenticalAndAcquiresNewIdentical] } = true"),
    ("cond_acb_47_1_1971_false", "evalRuleAcbCond rule_ITA_47_1 { eventYear := 1971, facts := [.ownsIdenticalAndAcquiresNewIdentical] } = false"),
    ("cond_acb_47_2_identical_debt", "evalRuleAcbCond rule_ITA_47_2 { facts := [.identicalDebtObligationsOfDebtor] } = true"),
    ("cond_acb_47_2_non_debt", "evalRuleAcbCond rule_ITA_47_2 {} = false"),
    ("cond_acb_47_3_post_feb27_2000", "evalRuleAcbCond rule_ITA_47_3 { eventYyyymmdd := 20000228, facts := [.s7_7Security, .s7_1_1Or1_5Or8Or147_10_1Applies] } = true"),
    ("cond_acb_47_3_on_feb27_2000_false", "evalRuleAcbCond rule_ITA_47_3 { eventYyyymmdd := 20000227, facts := [.s7_7Security, .s7_1_31Applies] } = false"),
    ("cond_acb_47_1_26_1_consistent", "evalRuleAcbCond rule_ITA_47_1_26_1 { facts := [.applying47_1_27Or28Consistent] } = true"),
    ("cond_acb_47_1_26_1_false", "evalRuleAcbCond rule_ITA_47_1_26_1 {} = false"),
    ("cond_acb_47_1_27_pre1986", "evalRuleAcbCond rule_ITA_47_1_27 { facts := [.former47_1_10fAppliedPre1986IsipTerm] } = true"),
    ("cond_acb_47_1_27_false", "evalRuleAcbCond rule_ITA_47_1_27 {} = false"),
    ("cond_acb_47_1_28_participant", "evalRuleAcbCond rule_ITA_47_1_28 { facts := [.isipParticipantOnJan1_1986] } = true"),
    ("cond_acb_47_1_28_false", "evalRuleAcbCond rule_ITA_47_1_28 {} = false"),
    # s. 48.1 SBC going public
    ("cond_acb_48_1_1_eligible", "evalRuleAcbCond rule_ITA_48_1_1 { facts := [.individualOwnsCapitalShare, .sbcCeasesBecauseListedOnDesignatedExchange, .electsInPrescribedForm48_1] } = true"),
    ("cond_acb_48_1_1_no_election", "evalRuleAcbCond rule_ITA_48_1_1 { facts := [.individualOwnsCapitalShare, .sbcCeasesBecauseListedOnDesignatedExchange] } = false"),
    ("cond_acb_48_1_2_elected", "evalRuleAcbCond rule_ITA_48_1_2 { facts := [.elected48_1ForYear] } = true"),
    ("cond_acb_48_1_2_false", "evalRuleAcbCond rule_ITA_48_1_2 {} = false"),
    ("cond_acb_48_1_3_year_2_valid", "evalRuleAcbCond rule_ITA_48_1_3 { yearsAfterFilingDueDate := 2, facts := [.notElectedByFilingDueDate, .electsInPrescribedForm48_1, .paidEstimatedPenaltyWithLateElection] } = true"),
    ("cond_acb_48_1_3_year_3_late", "evalRuleAcbCond rule_ITA_48_1_3 { yearsAfterFilingDueDate := 3, facts := [.notElectedByFilingDueDate, .electsInPrescribedForm48_1, .paidEstimatedPenaltyWithLateElection] } = false"),
    ("cond_acb_48_1_4_one_month_late", "evalRuleAcbCond rule_ITA_48_1_4 { monthsLate := 1, facts := [.lateFiled48_1_3aElection] } = true"),
    ("cond_acb_48_1_4_zero_months_false", "evalRuleAcbCond rule_ITA_48_1_4 { monthsLate := 0, facts := [.lateFiled48_1_3aElection] } = false"),
    ("cond_acb_48_1_5_assessment_due", "evalRuleAcbCond rule_ITA_48_1_5 { facts := [.lateFiled48_1_3aElection, .noticeOfAssessmentForUnpaidExcess] } = true"),
    ("cond_acb_48_1_5_no_notice", "evalRuleAcbCond rule_ITA_48_1_5 { facts := [.lateFiled48_1_3aElection] } = false"),
    # s. 49 options
    ("cond_acb_49_1_ordinary_option", "evalRuleAcbCond rule_ITA_49_1 { facts := [.grantsOption] } = true"),
    ("cond_acb_49_1_principal_res_excluded", "evalRuleAcbCond rule_ITA_49_1 { facts := [.grantsOption, .optionForPrincipalResidence] } = false"),
    ("cond_acb_49_1_corp_own_shares_excluded", "evalRuleAcbCond rule_ITA_49_1 { facts := [.grantsOption, .corpOptionToIssueOwnSharesOrDebt] } = false"),
    ("cond_acb_49_2_non_arm_length_expiry", "evalRuleAcbCond rule_ITA_49_2 { facts := [.s49_1bOptionExpires] } = true"),
    ("cond_acb_49_2_arm_length_excluded", "evalRuleAcbCond rule_ITA_49_2 { facts := [.s49_1bOptionExpires, .armLengthAtGrantAndExpiry] } = false"),
    ("cond_acb_49_2_1_trust_non_arm_length", "evalRuleAcbCond rule_ITA_49_2_1 { facts := [.s49_1cOptionExpires, .nonArmLengthWithTrustAtExpiryOrGrant] } = true"),
    ("cond_acb_49_2_1_trust_arm_length", "evalRuleAcbCond rule_ITA_49_2_1 { facts := [.s49_1cOptionExpires] } = false"),
    ("cond_acb_49_3_acquire_exercised", "evalRuleAcbCond rule_ITA_49_3 { facts := [.optionToAcquireExercised] } = true"),
    ("cond_acb_49_3_false", "evalRuleAcbCond rule_ITA_49_3 {} = false"),
    ("cond_acb_49_3_01_specified_prop", "evalRuleAcbCond rule_ITA_49_3_01 { facts := [.exercisesOptionToAcquireSpecifiedProperty] } = true"),
    ("cond_acb_49_3_01_false", "evalRuleAcbCond rule_ITA_49_3_01 {} = false"),
    ("cond_acb_49_3_1_dispose_exercised", "evalRuleAcbCond rule_ITA_49_3_1 { facts := [.optionToDisposeExercised] } = true"),
    ("cond_acb_49_3_1_false", "evalRuleAcbCond rule_ITA_49_3_1 {} = false"),
    ("cond_acb_49_3_2_pre_feb23_1994", "evalRuleAcbCond rule_ITA_49_3_2 { eventYyyymmdd := 19940222, facts := [.individualOtherThanTrust, .disposesPropertyOnOptionExercise, .electsInDispositionYearReturn] } = true"),
    ("cond_acb_49_3_2_on_feb23_1994_false", "evalRuleAcbCond rule_ITA_49_3_2 { eventYyyymmdd := 19940223, facts := [.individualOtherThanTrust, .disposesPropertyOnOptionExercise, .electsInDispositionYearReturn] } = false"),
    ("cond_acb_49_3_2_zero_date_false", "evalRuleAcbCond rule_ITA_49_3_2 { eventYyyymmdd := 0, facts := [.individualOtherThanTrust, .disposesPropertyOnOptionExercise, .electsInDispositionYearReturn] } = false"),
    ("cond_acb_49_4_amended_return", "evalRuleAcbCond rule_ITA_49_4 { facts := [.optionGrantedInitialExercisedSubsequentYear, .filedInitialYearReturnUnder150, .filedAmendedInitialReturnBySubsequentDeadline] } = true"),
    ("cond_acb_49_4_not_amended", "evalRuleAcbCond rule_ITA_49_4 { facts := [.optionGrantedInitialExercisedSubsequentYear, .filedInitialYearReturnUnder150] } = false"),
    ("cond_acb_49_5_extension", "evalRuleAcbCond rule_ITA_49_5 { facts := [.grantedOriginalOptionUnder49_1Or2Or2_1, .grantsExtensionOrRenewalOfOriginalOption] } = true"),
    ("cond_acb_49_5_no_extension", "evalRuleAcbCond rule_ITA_49_5 { facts := [.grantedOriginalOptionUnder49_1Or2Or2_1] } = false"),
    # s. 50 bad debts, insolvent shares, RHOSP
    ("cond_acb_50_1_bad_debt", "evalRuleAcbCond rule_ITA_50_1 { facts := [.elects50_1InReturn, .nonPupBadDebtAtYearEnd] } = true"),
    ("cond_acb_50_1_bankrupt_share", "evalRuleAcbCond rule_ITA_50_1 { facts := [.elects50_1InReturn, .nonPupShareCorpBankrupt] } = true"),
    ("cond_acb_50_1_no_election", "evalRuleAcbCond rule_ITA_50_1 { facts := [.nonPupBadDebtAtYearEnd] } = false"),
    ("cond_acb_50_1_1_month_24_resumes", "evalRuleAcbCond rule_ITA_50_1_1 { monthsSinceDeemedDisp := 24, facts := [.deemedDisposedUnder50_1b_iii, .ownsShareWhenCorpOrControlledResumesBusiness] } = true"),
    ("cond_acb_50_1_1_month_25_false", "evalRuleAcbCond rule_ITA_50_1_1 { monthsSinceDeemedDisp := 25, facts := [.deemedDisposedUnder50_1b_iii, .ownsShareWhenCorpOrControlledResumesBusiness] } = false"),
    ("cond_acb_50_2_pup_bad_debt", "evalRuleAcbCond rule_ITA_50_2 { facts := [.pupDebtArmLengthDebtorAtYearEnd, .establishedBadDebtInYear] } = true"),
    ("cond_acb_50_2_not_bad", "evalRuleAcbCond rule_ITA_50_2 { facts := [.pupDebtArmLengthDebtorAtYearEnd] } = false"),
    ("cond_acb_50_3_rhosp_1985", "evalRuleAcbCond rule_ITA_50_3 { facts := [.trustGovernedByRhospEndOf1985] } = true"),
    ("cond_acb_50_3_false", "evalRuleAcbCond rule_ITA_50_3 {} = false"),
    # s. 51 / 51.1 convertible property & debt
    ("cond_acb_51_1_share_for_share", "evalRuleAcbCond rule_ITA_51_1 { facts := [.acquiresShareInExchangeForCorpShare] } = true"),
    ("cond_acb_51_1_boot_disqualifies", "evalRuleAcbCond rule_ITA_51_1 { facts := [.acquiresShareInExchangeForCorpShare, .receivedNonShareConsideration] } = false"),
    ("cond_acb_51_1_s51_4_displaces", "evalRuleAcbCond rule_ITA_51_1 { facts := [.acquiresShareInExchangeForConvertibleCorpDebt, .s51_4Applies] } = false"),
    ("cond_acb_51_2d_benefit_excess", "evalRuleAcbCond rule_ITA_51_2D { fmvBeforeCents := 100000, fmvAfterCents := 80000, facts := [.s51_1WouldOtherwiseApply, .excessRegardedAsBenefitToRelatedPerson] } = true"),
    ("cond_acb_51_2d_equal_fmv_false", "evalRuleAcbCond rule_ITA_51_2D { fmvBeforeCents := 100000, fmvAfterCents := 100000, facts := [.s51_1WouldOtherwiseApply, .excessRegardedAsBenefitToRelatedPerson] } = false"),
    ("cond_acb_51_2ef_applies", "evalRuleAcbCond rule_ITA_51_2EF { facts := [.s51_2ConditionsACApply] } = true"),
    ("cond_acb_51_2ef_excluded_by_51_4", "evalRuleAcbCond rule_ITA_51_2EF { facts := [.s51_2ConditionsACApply, .s51_4Applies] } = false"),
    ("cond_acb_51_3a_old_shares", "evalRuleAcbCond rule_ITA_51_3A { facts := [.s51_1AppliesToOldShareExchange, .atOrAfterExchangeTime] } = true"),
    ("cond_acb_51_3a_false", "evalRuleAcbCond rule_ITA_51_3A { facts := [.s51_1AppliesToOldShareExchange] } = false"),
    ("cond_acb_51_3b_old_shares", "evalRuleAcbCond rule_ITA_51_3B { facts := [.s51_1AppliesToOldShareExchange, .atOrAfterExchangeTime] } = true"),
    ("cond_acb_51_3b_false", "evalRuleAcbCond rule_ITA_51_3B {} = false"),
    ("cond_acb_51_4_s85_86_gate", "evalRuleAcbCond rule_ITA_51_4 { facts := [.s85_1Or85_2Or86Applies] } = true"),
    ("cond_acb_51_4_false", "evalRuleAcbCond rule_ITA_51_4 {} = false"),
    ("cond_acb_51_1_debt_equal_principal", "evalRuleAcbCond rule_ITA_51_1_DEBT { oldPrincipalCents := 500000, newPrincipalCents := 500000, facts := [.exchangesDebtorDebtForSameDebtorDebtWithRight] } = true"),
    ("cond_acb_51_1_debt_diff_principal_false", "evalRuleAcbCond rule_ITA_51_1_DEBT { oldPrincipalCents := 500000, newPrincipalCents := 600000, facts := [.exchangesDebtorDebtForSameDebtorDebtWithRight] } = false"),
    # s. 52 cost of certain property
    ("cond_acb_52_1_income_inclusion", "evalRuleAcbCond rule_ITA_52_1 { eventYear := 2025, facts := [.amountNotPreviouslyAddedToCostOrAcb, .amountIncludedInIncomeOrPartXIII] } = true"),
    ("cond_acb_52_1_excluded_prop", "evalRuleAcbCond rule_ITA_52_1 { eventYear := 2025, facts := [.amountNotPreviouslyAddedToCostOrAcb, .amountIncludedInIncomeOrPartXIII, .excludedPropertyUnder52_1] } = false"),
    ("cond_acb_52_2_dividend_in_kind", "evalRuleAcbCond rule_ITA_52_2 { eventYear := 2025, facts := [.shareholderReceivedDividendInKind] } = true"),
    ("cond_acb_52_2_stock_div_excluded", "evalRuleAcbCond rule_ITA_52_2 { eventYear := 2025, facts := [.shareholderReceivedDividendInKind, .isStockDividend] } = false"),
    ("cond_acb_52_3a_indiv_stock_div", "evalRuleAcbCond rule_ITA_52_3A { eventYear := 2025, facts := [.shareholderReceivedStockDividend, .shareholderIsIndividual, .stockDividendIsDividend] } = true"),
    ("cond_acb_52_3a_non_dividend_stock_div", "evalRuleAcbCond rule_ITA_52_3A { eventYear := 2025, facts := [.shareholderReceivedStockDividend] } = true"),
    ("cond_acb_52_3a_corp_dividend_false", "evalRuleAcbCond rule_ITA_52_3A { eventYear := 2025, facts := [.shareholderReceivedStockDividend, .stockDividendIsDividend] } = false"),
    ("cond_acb_52_3b_corp_stock_div", "evalRuleAcbCond rule_ITA_52_3B { eventYear := 2025, facts := [.shareholderReceivedStockDividend, .stockDividendIsDividend] } = true"),
    ("cond_acb_52_3b_indiv_false", "evalRuleAcbCond rule_ITA_52_3B { eventYear := 2025, facts := [.shareholderReceivedStockDividend, .shareholderIsIndividual, .stockDividendIsDividend] } = false"),
    ("cond_acb_52_4_lottery_prize", "evalRuleAcbCond rule_ITA_52_4 { eventYear := 2025, facts := [.acquiredAsLotteryPrize] } = true"),
    ("cond_acb_52_4_pre_1972_false", "evalRuleAcbCond rule_ITA_52_4 { eventYear := 1971, facts := [.acquiredAsLotteryPrize] } = false"),
    ("cond_acb_52_7_branch_incorporation", "evalRuleAcbCond rule_ITA_52_7 { facts := [.corpDisposesUnder219_1lReceivesShare] } = true"),
    ("cond_acb_52_7_false", "evalRuleAcbCond rule_ITA_52_7 {} = false"),
    ("cond_acb_52_8_immigration_non_tcp", "evalRuleAcbCond rule_ITA_52_8 { facts := [.corpBecomesResidentInCanada, .shareholderNonResidentAtTime] } = true"),
    ("cond_acb_52_8_tcp_excluded", "evalRuleAcbCond rule_ITA_52_8 { facts := [.corpBecomesResidentInCanada, .shareholderNonResidentAtTime, .shareWasTcpImmediatelyBefore] } = false"),
    # s. 53 ACB adjustments
    ("cond_acb_53_1a_applies", "evalRuleAcbCond rule_ITA_53_1A { facts := [.s53_1aBranchApplies] } = true"),
    ("cond_acb_53_1a_false", "evalRuleAcbCond rule_ITA_53_1A {} = false"),
    ("cond_acb_53_1b_applies", "evalRuleAcbCond rule_ITA_53_1B { facts := [.s53_1bBranchApplies] } = true"),
    ("cond_acb_53_1b_false", "evalRuleAcbCond rule_ITA_53_1B {} = false"),
    ("cond_acb_53_1_1_pre_may7_1974", "evalRuleAcbCond rule_ITA_53_1_1 { eventYyyymmdd := 19740506, facts := [.s85ElectionMadeForProperty] } = true"),
    ("cond_acb_53_1_1_on_may7_1974_false", "evalRuleAcbCond rule_ITA_53_1_1 { eventYyyymmdd := 19740507, facts := [.s85ElectionMadeForProperty] } = false"),
    ("cond_acb_53_1_1_shares_received_false", "evalRuleAcbCond rule_ITA_53_1_1 { eventYyyymmdd := 19740506, facts := [.s85ElectionMadeForProperty, .considerationIncludedCorpShares] } = false"),
    ("cond_acb_53_1_2_nil_fmv", "evalRuleAcbCond rule_ITA_53_1_2 { facts := [.appliedForS53_1rPre2005FlowThrough, .totalFmvOfFlowThroughInterestsIsNil] } = true"),
    ("cond_acb_53_1_2_false", "evalRuleAcbCond rule_ITA_53_1_2 { facts := [.appliedForS53_1rPre2005FlowThrough] } = false"),
    ("cond_acb_53_2a_applies", "evalRuleAcbCond rule_ITA_53_2A { facts := [.s53_2aBranchApplies] } = true"),
    ("cond_acb_53_2a_false", "evalRuleAcbCond rule_ITA_53_2A {} = false"),
    ("cond_acb_53_2b_applies", "evalRuleAcbCond rule_ITA_53_2B { facts := [.s53_2bBranchApplies] } = true"),
    ("cond_acb_53_2b_false", "evalRuleAcbCond rule_ITA_53_2B {} = false"),
    ("cond_acb_53_2_1_prior_3_years_valid", "evalRuleAcbCond rule_ITA_53_2_1 { receiptYear := 2025, acqYear := 2022, facts := [.receivesS12_1xAmountForNonDepreciableProperty, .elects53_2_1ByReturnDueDate] } = true"),
    ("cond_acb_53_2_1_following_year_valid", "evalRuleAcbCond rule_ITA_53_2_1 { receiptYear := 2025, acqYear := 2026, facts := [.receivesS12_1xAmountForNonDepreciableProperty, .elects53_2_1ByReturnDueDate] } = true"),
    ("cond_acb_53_2_1_4_years_prior_false", "evalRuleAcbCond rule_ITA_53_2_1 { receiptYear := 2025, acqYear := 2021, facts := [.receivesS12_1xAmountForNonDepreciableProperty, .elects53_2_1ByReturnDueDate] } = false"),
    ("cond_acb_53_2_1_disposed_before_false", "evalRuleAcbCond rule_ITA_53_2_1 { receiptYear := 2025, acqYear := 2025, facts := [.receivesS12_1xAmountForNonDepreciableProperty, .elects53_2_1ByReturnDueDate, .disposedPropertyBeforeYear] } = false"),
    ("cond_acb_53_4_rollover_grind", "evalRuleAcbCond rule_ITA_53_4 { facts := [.vendorDisposesSpecifiedProperty, .proceedsUnderListed53_4Rollover, .transfereeAcquiresOrReacquiresProperty] } = true"),
    ("cond_acb_53_4_not_rollover", "evalRuleAcbCond rule_ITA_53_4 { facts := [.vendorDisposesSpecifiedProperty, .transfereeAcquiresOrReacquiresProperty] } = false"),
    ("cond_acb_53_5_non_arm_length_non_rollover", "evalRuleAcbCond rule_ITA_53_5 { facts := [.vendorDisposesSpecifiedProperty, .vendorTransfereeNonArmLengthBeforeDisp] } = true"),
    ("cond_acb_53_5_excluded_by_53_4", "evalRuleAcbCond rule_ITA_53_5 { facts := [.vendorDisposesSpecifiedProperty, .vendorTransfereeNonArmLengthBeforeDisp, .proceedsUnderListed53_4Rollover] } = false"),
    ("cond_acb_53_6_amalgamation", "evalRuleAcbCond rule_ITA_53_6 { facts := [.amalgamatedCorpAcquiresSpecifiedProperty, .predecessor53_2g1NotOtherwiseDeducted] } = true"),
    ("cond_acb_53_6_already_deducted", "evalRuleAcbCond rule_ITA_53_6 { facts := [.amalgamatedCorpAcquiresSpecifiedProperty] } = false"),
]


def render_acb_cond(c):
    (k, v), = c.items()
    if k == "hasFact":
        return f"AcbCond.hasFact .{v}"
    if k in ("daysAfterDemandAtMost", "ccaYearEndAfter", "pupSetFmvAbove",
             "eventYearAfter", "eventDateAfter", "eventDateBefore",
             "yearsAfterFilingDueDateAtMost", "monthsSinceDeemedDispAtMost"):
        return f"AcbCond.{k} {v}"
    if k in ("monthsLatePositive", "fmvBeforeExceedsAfter",
             "principalAmountsEqual", "acqWithin3PriorOrFollowingYear"):
        return f"AcbCond.{k}"
    if k == "not":
        return f"AcbCond.not ({render_acb_cond(v)})"
    a, b = v
    return f"AcbCond.{k} ({render_acb_cond(a)}) ({render_acb_cond(b)})"


def check_acb_cond(c, rid, failures):
    if not isinstance(c, dict) or len(c) != 1:
        failures.append(f"{rid}: malformed acbCond node {c!r}")
        return
    (k, v), = c.items()
    if k == "hasFact":
        if v not in ACB_FACTS:
            failures.append(f"{rid}: unknown AcbFact {v!r}")
    elif k in ("daysAfterDemandAtMost", "ccaYearEndAfter", "pupSetFmvAbove",
               "eventYearAfter", "eventDateAfter", "eventDateBefore",
               "yearsAfterFilingDueDateAtMost", "monthsSinceDeemedDispAtMost"):
        if not isinstance(v, int) or isinstance(v, bool) or v < 0:
            failures.append(f"{rid}: bad numeric bound for {k}: {v!r}")
    elif k in ("monthsLatePositive", "fmvBeforeExceedsAfter",
               "principalAmountsEqual", "acqWithin3PriorOrFollowingYear"):
        if v is not True:
            failures.append(f"{rid}: {k} must be True, got {v!r}")
    elif k == "not":
        check_acb_cond(v, rid, failures)
    elif k in ("and", "or"):
        if not isinstance(v, list) or len(v) != 2:
            failures.append(f"{rid}: malformed {k} {v!r}")
            return
        check_acb_cond(v[0], rid, failures)
        check_acb_cond(v[1], rid, failures)
    else:
        failures.append(f"{rid}: unknown acbCond node {k!r}")


def render(rules, labels, definition_ids, combos, path):
    lines = [
        f"-- Generated by tools/rules_{BLOCK}.py from its encoded rule data. Do not edit by hand.",
        "-- Income Tax Act (I-3.3): rules block ita-capital-gains-acb, Capital gains: change in use and adjusted cost base",
        "-- (Subdivision c in part: s. 45, s. 46(2)-(4), ss. 47, 47.1, 48.1, 49, 50, 51, 51.1, 52, 53; s. 48, 52(1.1), 52(6), 53(3) repealed).",
        "import CaLaw.Rules",
        "",
        "set_option maxRecDepth 8192",
        "set_option maxHeartbeats 0",
        "",
        f"namespace {NAMESPACE}",
        "",
        "open CaLaw.Rules",
        "",
        f"def sectionLabels : List String := [{', '.join(lean_str(x) for x in labels)}]",
        "",
        f"def definitionIds : List String := [{', '.join(lean_str(x) for x in definition_ids)}]",
        "",
    ]
    names = []
    for r in rules:
        name = lean_name(r["id"])
        names.append(name)
        lines.append(f"def {name} : Rule :=")
        lines.append(f"  {{ id := {lean_str(r['id'])},")
        lines.append(f"    provision := {lean_str(r['provision'])},")
        lines.append(f"    sectionLabel := {lean_str(r['section'])},")
        lines.append(f"    kind := .{r['kind']},")
        lines.append(f"    actor := {lean_str(r['actor'])},")
        lines.append(f"    statement := {lean_str(r['statement'])},")
        conds = ", ".join(lean_str(c) for c in r["conditions"])
        lines.append(f"    conditions := [{conds}],")
        if r["overrides"]:
            lines.append("    overrides := [")
            for o in r["overrides"]:
                lines.append(
                    f"      {{ kind := .{o['kind']}, "
                    f"target := {lean_str(o['target'])}, "
                    f"targetEncoded := {'true' if o['targetEncoded'] else 'false'}, "
                    f"words := {lean_str(o['words'])}, "
                    f"note := {lean_str(o['note'])} }},")
            lines.append("    ],")
        else:
            lines.append("    overrides := [],")
        lines.append(f"    quote := {lean_str(r['quote'])},")
        if r["formula"] is not None:
            lines.append(f"    formula := some ({render_expr(r['formula'])}),")
        else:
            lines.append("    formula := none,")
        amts = ", ".join(
            f"({lean_str(a[0])}, ⟨{a[1]}, {a[2]}⟩)" for a in r["amounts"])
        lines.append(f"    amounts := [{amts}],")
        links = ", ".join(lean_str(x) for x in r["defLinks"])
        if r.get("acbCond") is not None:
            lines.append(f"    defLinks := [{links}],")
            lines.append(f"    acbCond := some ({render_acb_cond(r['acbCond'])}) }}")
        else:
            lines.append(f"    defLinks := [{links}] }}")
        lines.append("")
    lines.append(f"def rules : List Rule := [{', '.join(names)}]")
    lines.append("")
    lines += [
        "theorem ids_unique : idsUnique rules = true := by decide",
        "theorem sections_exist : sectionsExist sectionLabels rules = true := by decide",
        "theorem provisions_match_sections : provisionsMatchSections rules = true := by decide",
        "theorem quotes_present : quotesPresent rules = true := by decide",
        "theorem overrides_resolve : overridesResolve rules = true := by decide",
        "theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide",
        "",
    ]
    for i, (rid, target, kind) in enumerate(combos):
        lines.append(
            f"theorem combo_edge_{i + 1} : edgeExists rules {lean_str(rid)} "
            f"{lean_str(target)} .{kind} = true := by decide")
    lines.append(EVALUATOR)
    for name, stmt in GOLDEN:
        lines.append(f"theorem {name} : {stmt} := by decide")
    lines.append("")
    for name, stmt in INTERACTIONS:
        lines.append(f"theorem {name} : {stmt} := by decide")
    lines.append("")
    lines.append(
        "theorem all_conditional_rules_lifted : "
        "rules.all (fun r => r.conditions.isEmpty || r.acbCond.isSome) = true := by decide"
    )
    for name, stmt in COND_CASES:
        lines.append(f"theorem {name} : {stmt} := by decide")
    lines += ["", f"end {NAMESPACE}", ""]
    formula_names = [lean_name(r["id"]) for r in rules if r["formula"] is not None]
    if formula_names:
        lines.append("namespace CaLaw.Rules")
        lines.append(f"export {NAMESPACE} ({' '.join(formula_names)})")
        lines.append("end CaLaw.Rules")
        lines.append("")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def main():
    cache = json.load(open(CACHE, encoding="utf-8"))
    acts = {inst["chapter"]: inst for inst in cache["en-acts"]}
    inst = acts[CHAPTER]
    labels = [s["label"] for s in inst["sections"] if s["ctx"] == "body"]
    texts = section_texts(os.path.join(XML_DIR, inst["file"]))
    rules = DATA
    failures = []
    ids = [r["id"] for r in rules]
    if len(ids) != len(set(ids)):
        failures.append("duplicate rule ids")
    names = [lean_name(r["id"]) for r in rules]
    if len(names) != len(set(names)):
        failures.append("duplicate Lean definition names")
    definition_ids = [r["id"] for r in rules if r["kind"] == "definition"]
    provisions = {r["provision"] for r in rules}
    for r in rules:
        if r["kind"] not in KINDS:
            failures.append(f"{r['id']}: bad kind {r['kind']}")
        if r["section"] not in labels:
            failures.append(f"{r['id']}: section {r['section']} not in structural layer for {CHAPTER}")
        if not (r["provision"] == r["section"] or r["provision"].startswith(r["section"] + "(")):
            failures.append(f"{r['id']}: provision {r['provision']} does not match section {r['section']}")
        text = texts.get(r["section"])
        if text is None:
            failures.append(f"{r['id']}: no XML text for section {r['section']}")
            continue
        if not r["quote"] or r["quote"] not in text:
            failures.append(f"{r['id']}: quote is not a verbatim substring of s. {r['section']} text")
        for o in r["overrides"]:
            if o["kind"] not in OKINDS:
                failures.append(f"{r['id']}: bad override kind {o['kind']}")
            if o["words"] not in text:
                failures.append(f"{r['id']}: override words for target {o['target']} not a verbatim substring of s. {r['section']} text")
            o["targetEncoded"] = (o["kind"] != "deeming" and o["target"] in provisions)
        for link in r["defLinks"]:
            if link not in definition_ids:
                failures.append(f"{r['id']}: defLink {link} is not an encoded definition rule")
        if r["formula"] is not None:
            check_expr(r["formula"], r["id"], failures)
        for a in r["amounts"]:
            if len(a) != 3 or not isinstance(a[1], int) or not isinstance(a[2], int) or a[2] <= 0:
                failures.append(f"{r['id']}: bad amounts entry {a!r}")
        ac = ACB_CONDS.get(r["id"])
        r["acbCond"] = ac
        if ac is not None:
            check_acb_cond(ac, r["id"], failures)
        elif r["conditions"]:
            failures.append(f"{r['id']}: conditional rule missing acbCond")
    for rid, target, kind in COMBOS:
        if not any(r["id"] == rid and any(o["target"] == target and o["kind"] == kind for o in r["overrides"]) for r in rules):
            failures.append(f"combo {rid} -> {target} ({kind}): no such edge")
    if failures:
        print(f"{len(failures)} CHECK FAILURES:")
        for x in failures:
            print(" -", x)
        sys.exit(1)
    os.makedirs(os.path.dirname(SLICE), exist_ok=True)
    render(rules, labels, definition_ids, COMBOS, SLICE)
    with open(EXPORT, "w", encoding="utf-8") as f:
        json.dump(rules, f, indent=1, ensure_ascii=False)
        f.write("\n")
    edges = [o for r in rules for o in r["overrides"]]
    resolved = sum(1 for o in edges if o["targetEncoded"])
    formulas = sum(1 for r in rules if r["formula"] is not None)
    lifted = sum(1 for r in rules if r.get("acbCond") is not None)
    print(
        f"{CHAPTER} {BLOCK}: {len(rules)} rules ({len(definition_ids)} definitions, {formulas} formulas), "
        f"{len(edges)} override edges ({resolved} resolved inside the block, "
        f"{len(edges) - resolved} marked unencoded), {len(COMBOS)} combination theorems, "
        f"{lifted} lifted conditions ({len(COND_CASES)} cond cases + coverage theorem)"
    )
    print("all quote, override-words, section, and acbCond checks pass")


if __name__ == "__main__":
    main()
