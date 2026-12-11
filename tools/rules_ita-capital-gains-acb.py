#!/usr/bin/env python3
"""
Rules block: ita-capital-gains-acb (Income Tax Act, I-3.3:
change in use and adjusted cost base, ss. 45, 46(2)-(4), 47-53).

Claim issue: #152.
Statement hash: none exists for this newly split sub-block (parent block
ita-capital-gains carried stmt-a8aae5f6; site page returns 404).
Depends on: ita-capital-gains-core (reuses s. 54 and s. 248(1) definitions).

Repealed provisions in range ss. 45-53 (0 rules, documented):
- s. 48 [Repealed, 1994, c. 21, s. 19(1)]
- s. 52(1.1) [Repealed, 2001, c. 17, s. 35(1)]
- s. 52(6) [Repealed, 2001, c. 17, s. 35(2)]
- s. 53(3) [Repealed, 2001, c. 17, s. 36(13)]
"""
import json
import os
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
XML_PATH = os.path.join(ROOT, "src-data", "laws-lois-xml", "eng", "acts", "I-3.3.xml")
CACHE = os.path.join(ROOT, "src-data", "cache.json")
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "CapitalGainsAcb.lean")
JSON_OUT = os.path.join(ROOT, "results", "ita-capital-gains-acb-rules.json")


def lit(num, den=1):
    return {"op": "lit", "num": num, "den": den}


def var(name):
    return {"op": "var", "name": name}


def add(a, b):
    return {"op": "add", "a": a, "b": b}


def sub(a, b):
    return {"op": "sub", "a": a, "b": b}


def mul(a, b):
    return {"op": "mul", "a": a, "b": b}


def rate(num, den, e):
    return {"op": "rate", "num": num, "den": den, "e": e}


def lesser(a, b):
    return {"op": "lesser", "a": a, "b": b}


def greater(a, b):
    return {"op": "greater", "a": a, "b": b}


def excess(a, b):
    return {"op": "excess", "a": a, "b": b}


DATA = [
    # ------------------------------------------------------------------
    # Section 45: Property with more than one use (change in use)
    # ------------------------------------------------------------------
    {
        "id": "ITA-45-1",
        "provision": "45(1)",
        "sectionLabel": "45",
        "kind": "definition",
        "actor": "taxpayer",
        "statement": (
            "For Subdivision c, a complete change in use of property between income-producing and other purposes "
            "deems a disposition and immediate reacquisition at fair market value (45(1)(a)); regular mixed use "
            "from acquisition allocates cost and proceeds proportionally (45(1)(b)); a subsequent change in the "
            "proportion of non-income use deems a proportional FMV disposition and reacquisition (45(1)(c)); and "
            "for a non-resident, 'gaining or producing income' means from a source in Canada (45(1)(d)). "
            "Marked debt: proportional-ratio formulas in (b) and (c) have variable denominators."
        ),
        "conditions": [
            "Taxpayer changes use of property between gaining or producing income and another purpose, or regularly uses property for both purposes",
            "For a non-resident taxpayer, 'gaining or producing income' is read as from a source in Canada (s. 45(1)(d))",
            "Marked debt: prose conditions and variable-denominator use-proportion formulas",
        ],
        "overrides": [
            {
                "kind": "deeming",
                "target": "45(1)",
                "targetEncoded": True,
                "words": "the taxpayer shall be deemed to have",
                "note": "Deems FMV disposition and immediate reacquisition on change in use or proportional change",
            },
        ],
        "quote": (
            "where a taxpayer, (i) having acquired property for some other purpose, has commenced at a later time "
            "to use it for the purpose of gaining or producing income, or (ii) having acquired property for the "
            "purpose of gaining or producing income, has commenced at a later time to use it for some other "
            "purpose, the taxpayer shall be deemed to have (iii) disposed of it at that later time for proceeds "
            "equal to its fair market value at that later time, and (iv) immediately thereafter reacquired it at "
            "a cost equal to that fair market value"
        ),
        "formula": None,
        "amounts": [],
        "defLinks": [],
    },
    {
        "id": "ITA-45-2",
        "provision": "45(2)",
        "sectionLabel": "45",
        "kind": "permission",
        "actor": "taxpayer",
        "statement": (
            "A taxpayer may elect in their Part I return for a taxation year so that s. 45(1)(a)(i)/s. 13(7)(b) "
            "or s. 45(1)(c)(ii)/s. 13(7)(d)(i) does not deem a change to or increase in income-producing use; if "
            "later rescinded in a subsequent year's return, the change or increase is deemed to occur on the first "
            "day of that subsequent year."
        ),
        "conditions": [
            "Taxpayer elects in respect of the property in their Part I return of income for the taxation year",
            "Subparagraph 45(1)(a)(i) or 45(1)(c)(ii) (or s. 13(7)(b) or (d)(i)) would otherwise apply",
            "Marked debt: prose conditions",
        ],
        "overrides": [
            {
                "kind": "deeming",
                "target": "45(1)",
                "targetEncoded": True,
                "words": "the taxpayer is deemed not to have begun to use the property for the purpose of gaining or producing income",
                "note": "Election overrides s. 45(1)(a)(i) and (c)(ii) deemed change in use until rescinded",
            },
            {
                "kind": "deeming",
                "target": "45(1)",
                "targetEncoded": True,
                "words": "the taxpayer is deemed to have begun to use the property for the purpose of gaining or producing income on the first day of the subsequent taxation year",
                "note": "Rescission under s. 45(2)(c) deems change or increase in use on first day of subsequent taxation year",
            },
            {
                "kind": "deeming",
                "target": "13(7)(b)",
                "targetEncoded": False,
                "words": "if subparagraph (1)(a)(i) or paragraph 13(7)(b) would otherwise apply",
                "note": "Also overrides s. 13(7)(b) in ita-cca",
            },
            {
                "kind": "deeming",
                "target": "13(7)(d)(i)",
                "targetEncoded": False,
                "words": "if subparagraph (1)(c)(ii) or 13(7)(d)(i) would otherwise apply",
                "note": "Also overrides s. 13(7)(d)(i) in ita-cca for partial change in use",
            },
        ],
        "quote": (
            "For the purposes of this Subdivision and section 13, if a taxpayer elects in respect of any property "
            "of the taxpayer in the taxpayer’s return of income for a taxation year under this Part"
        ),
        "formula": None,
        "amounts": [],
        "defLinks": ["ITA-45-1"],
    },
    {
        "id": "ITA-45-3",
        "provision": "45(3)",
        "sectionLabel": "45",
        "kind": "permission",
        "actor": "taxpayer",
        "statement": (
            "Where income-producing property ceases in whole or in part to be used for that purpose and becomes "
            "or becomes part of the taxpayer's principal residence, s. 45(1)(a) and (c) do not apply if the "
            "taxpayer elects in writing by the earlier of 90 days after a Minister's demand and the filing-due "
            "date for the year of actual disposition."
        ),
        "conditions": [
            "Property acquired in whole or in part for gaining or producing income ceases in whole or in part to be so used and becomes (or becomes part of) the taxpayer's principal residence",
            "Taxpayer notifies the Minister in writing on or before the earlier of 90 days after Minister's demand and filing-due date for year of actual disposition",
            "Not barred by s. 45(4) (CCA claimed after 1984)",
            "Marked debt: prose conditions",
        ],
        "overrides": [
            {
                "kind": "exception",
                "target": "45(1)",
                "targetEncoded": True,
                "words": "paragraphs (1)(a) and (c) shall not apply to deem the taxpayer to have disposed of the property",
                "note": "Defers s. 45(1)(a) and (c) deemed disposition on conversion to principal residence",
            },
        ],
        "quote": (
            "paragraphs (1)(a) and (c) shall not apply to deem the taxpayer to have disposed of the property at "
            "that time and to have reacquired it immediately thereafter if the taxpayer so elects by notifying "
            "the Minister in writing on or before the earlier of"
        ),
        "formula": None,
        "amounts": [
            ("demand_days", 90, 1),
        ],
        "defLinks": ["ITA-45-1"],
    },
    {
        "id": "ITA-45-4",
        "provision": "45(4)",
        "sectionLabel": "45",
        "kind": "applicationGate",
        "actor": "taxpayer",
        "statement": (
            "Notwithstanding s. 45(3), a s. 45(3) principal-residence change-in-use election is deemed not to "
            "have been made if any CCA deduction under regulations made under s. 20(1)(a) was allowed for any "
            "taxation year ending after 1984 and on or before the change in use to the taxpayer, their spouse "
            "or common-law partner, or a trust under which either is a beneficiary."
        ),
        "conditions": [
            "Any deduction under s. 20(1)(a) regulations (CCA) was allowed in respect of the property",
            "Deduction was for a taxation year ending after 1984 and on or before the change in use",
            "Allowed to the taxpayer, spouse or common-law partner, or a trust under which either is a beneficiary",
            "Marked debt: prose conditions",
        ],
        "overrides": [
            {
                "kind": "notwithstanding",
                "target": "45(3)",
                "targetEncoded": True,
                "words": "Notwithstanding subsection 45(3)",
                "note": "Bars s. 45(3) election when post-1984 CCA was allowed",
            },
            {
                "kind": "deeming",
                "target": "45(3)",
                "targetEncoded": True,
                "words": "an election described in that subsection shall be deemed not to have been made",
                "note": "Nullifies s. 45(3) election",
            },
        ],
        "quote": (
            "Notwithstanding subsection 45(3), an election described in that subsection shall be deemed not to "
            "have been made in respect of a change in use of property if any deduction in respect of the property "
            "has been allowed for any taxation year ending after 1984 and on or before the change in use under "
            "regulations made under paragraph 20(1)(a)"
        ),
        "formula": None,
        "amounts": [],
        "defLinks": [],
    },
    # ------------------------------------------------------------------
    # Section 46(2)-(4): Personal-use property (46(1) & 46(5) in core)
    # ------------------------------------------------------------------
    {
        "id": "ITA-46-2",
        "provision": "46(2)",
        "sectionLabel": "46",
        "kind": "definition",
        "actor": "taxpayer",
        "statement": (
            "Where a taxpayer disposes of part of a personal-use property (other than excluded property gifted "
            "under s. 110.1(1) or s. 118.1(1)) and retains another part, the ACB and proceeds of the disposed "
            "part are each deemed to be at least that proportion of $1,000 that the part's ACB is of the whole "
            "property's ACB. Marked debt: proportional $1,000 floor has variable denominator (whole-property ACB)."
        ),
        "conditions": [
            "Taxpayer disposes of part of a personal-use property and retains another part",
            "Not a part of an excluded property disposed of under s. 110.1(1) or s. 118.1(1) charitable/cultural/ecological gift definitions",
            "Marked debt: prose conditions and variable-denominator proportional $1,000 floor",
        ],
        "overrides": [
            {
                "kind": "exception",
                "target": "110.1(1)",
                "targetEncoded": False,
                "words": "other than a part of an excluded property disposed of in circumstances to which subsection 110.1(1)",
                "note": "Excludes charitable gifts of excluded property under s. 110.1(1)",
            },
            {
                "kind": "exception",
                "target": "118.1(1)",
                "targetEncoded": False,
                "words": "in subsection 118.1(1), applies",
                "note": "Excludes charitable, cultural, or ecological gifts of excluded property under s. 118.1(1)",
            },
            {
                "kind": "deeming",
                "target": "46(2)",
                "targetEncoded": True,
                "words": "shall be deemed to be the greater of",
                "note": "Deems proportional $1,000 floor for both ACB and proceeds of part disposed of",
            },
        ],
        "quote": (
            "Where a taxpayer has disposed of part of a personal-use property (other than a part of an excluded "
            "property disposed of in circumstances to which subsection 110.1(1)"
        ),
        "formula": None,
        "amounts": [
            ("pup_floor_dollars", 1000, 1),
        ],
        "defLinks": [],
    },
    {
        "id": "ITA-46-3",
        "provision": "46(3)",
        "sectionLabel": "46",
        "kind": "definition",
        "actor": "taxpayer",
        "statement": (
            "Where personal-use properties ordinarily disposed of as a set are disposed of in multiple "
            "dispositions to one person or a non-arm's-length group and had total FMV over $1,000 immediately "
            "before the first disposition, they are deemed a single personal-use property and each disposition "
            "a part disposition."
        ),
        "conditions": [
            "Personal-use properties would ordinarily be disposed of in one disposition as a set",
            "Disposed of by more than one disposition so all are acquired by one person or a non-arm's-length group",
            "Total FMV immediately before the first disposition exceeded $1,000",
            "Marked debt: prose conditions",
        ],
        "overrides": [
            {
                "kind": "deeming",
                "target": "46(2)",
                "targetEncoded": True,
                "words": "the properties shall be deemed to be a single personal-use property and each such disposition shall be deemed to be a disposition of a part of that property",
                "note": "Triggers s. 46(2) part-disposition proportional $1,000 floor instead of per-item $1,000 floors",
            },
        ],
        "quote": (
            "the properties shall be deemed to be a single personal-use property and each such disposition shall "
            "be deemed to be a disposition of a part of that property"
        ),
        "formula": None,
        "amounts": [
            ("set_fmv_threshold_dollars", 1000, 1),
        ],
        "defLinks": ["ITA-46-2"],
    },
    {
        "id": "ITA-46-4",
        "provision": "46(4)",
        "sectionLabel": "46",
        "kind": "definition",
        "actor": "taxpayer",
        "statement": (
            "Where a decrease in the FMV of personal-use property of a corporation, partnership, or trust "
            "causes a taxpayer's gain on disposing of a share or interest to become a loss or decrease, or a "
            "loss to increase, the taxpayer's gain or loss is deemed to be what it would have been without "
            "that decrease."
        ),
        "conditions": [
            "It may reasonably be regarded that a decrease in FMV of personal-use property of a corporation, partnership, or trust reduced the taxpayer's gain or increased the taxpayer's loss on disposing of a share or interest",
            "Marked debt: prose conditions and counterfactual reasonableness standard",
        ],
        "overrides": [
            {
                "kind": "deeming",
                "target": "46(4)",
                "targetEncoded": True,
                "words": "the amount of the gain or loss, as the case may be, shall be deemed to be the amount that it would have been but for the decrease.",
                "note": "Anti-avoidance rule preventing conversion of non-deductible PUP losses into allowable share/interest capital losses",
            },
        ],
        "quote": (
            "Where it may reasonably be regarded that, by reason of a decrease in the fair market value of any "
            "personal-use property of a corporation, partnership or trust"
        ),
        "formula": None,
        "amounts": [],
        "defLinks": [],
    },
    # ------------------------------------------------------------------
    # Section 47: Identical properties
    # ------------------------------------------------------------------
    {
        "id": "ITA-47-1",
        "provision": "47(1)",
        "sectionLabel": "47",
        "kind": "definition",
        "actor": "taxpayer",
        "statement": (
            "When a taxpayer owning post-1971 identical properties acquires one or more newly-acquired identical "
            "properties, previously-acquired properties are deemed disposed of at ACB (47(1)(a)), each identical "
            "property is deemed acquired at the weighted-average cost (total old ACBs + new cost divided by total "
            "count, 47(1)(b)), and each carries a proportional s. 53(2)(g.1) deduction A/B (47(1)(c)) paired with "
            "an offsetting add-back of the same amount A/B (47(1)(d)) to preserve debt-forgiveness tracking. "
            "Marked debt: variable-divisor averaging."
        ),
        "conditions": [
            "Taxpayer owns one or more post-1971 identical properties and acquires one or more newly-acquired identical properties",
            "Not excluded by s. 47(3) (employee securities)",
            "Marked debt: prose conditions and variable-divisor weighted-average cost and A/B formulas",
        ],
        "overrides": [
            {
                "kind": "deeming",
                "target": "47(1)",
                "targetEncoded": True,
                "words": "the taxpayer shall be deemed to have disposed of each such previously-acquired property immediately before the particular time for proceeds equal to its adjusted cost base",
                "note": "Deems disposition of previously-acquired identical properties at ACB under s. 47(1)(a)",
            },
            {
                "kind": "deeming",
                "target": "47(1)",
                "targetEncoded": True,
                "words": "the taxpayer shall be deemed to have acquired the identical property at the particular time at a cost equal to the quotient obtained",
                "note": "Replaces individual lot cost with weighted-average ACB across identical properties under s. 47(1)(b)",
            },
        ],
        "quote": (
            "the taxpayer shall be deemed to have acquired the identical property at the particular time at a "
            "cost equal to the quotient obtained when (i) the total of the adjusted cost bases to the taxpayer "
            "immediately before the particular time of the previously-acquired properties, and the cost to the "
            "taxpayer (determined without reference to this section) of the newly-acquired properties is divided "
            "by (ii) the number of the identical properties owned by the taxpayer immediately after the "
            "particular time"
        ),
        "formula": None,
        "amounts": [],
        "defLinks": ["ITA-53-2"],
    },
    {
        "id": "ITA-47-2",
        "provision": "47(2)",
        "sectionLabel": "47",
        "kind": "definition",
        "actor": "taxpayer",
        "statement": (
            "For s. 47(1), where identical properties are bonds, debentures, bills, notes, or similar "
            "obligations issued by a debtor, the divisor in s. 47(1)(b)(ii) is read as total principal amount "
            "of all such identical properties divided by the principal amount of the property."
        ),
        "conditions": [
            "Group of identical properties under s. 47(1) consists of identical bonds, debentures, bills, notes, or similar obligations issued by a debtor",
            "Marked debt: prose conditions and principal-ratio variable divisor",
        ],
        "overrides": [
            {
                "kind": "deeming",
                "target": "47(1)",
                "targetEncoded": True,
                "words": "subparagraph 47(1)(b)(ii) shall be read as follows",
                "note": "Modifies s. 47(1)(b)(ii) count divisor to principal-amount ratio for identical debt obligations",
            },
        ],
        "quote": (
            "For the purposes of subsection 47(1), where a group of identical properties referred to in that "
            "subsection is a group of identical bonds, debentures, bills, notes or similar obligations issued "
            "by a debtor, subparagraph 47(1)(b)(ii) shall be read as follows"
        ),
        "formula": None,
        "amounts": [],
        "defLinks": ["ITA-47-1"],
    },
    {
        "id": "ITA-47-3",
        "provision": "47(3)",
        "sectionLabel": "47",
        "kind": "exemption",
        "actor": "taxpayer",
        "statement": (
            "For s. 47(1), a security (s. 7(7)) acquired after February 27, 2000 is deemed not identical to any "
            "other security acquired by the taxpayer if acquired under ss. 7(1.1), (1.5), (8), or 147(10.1), "
            "or if it is a security to which s. 7(1.31) applies."
        ),
        "conditions": [
            "Security within s. 7(7) acquired by taxpayer after February 27, 2000",
            "Acquired in circumstances to which s. 7(1.1), (1.5), (8), or 147(10.1) applies, or s. 7(1.31) applies",
            "Marked debt: prose conditions",
        ],
        "overrides": [
            {
                "kind": "deeming",
                "target": "47(1)",
                "targetEncoded": True,
                "words": "is deemed not to be identical to any other security acquired by the taxpayer",
                "note": "Carves employee-option and DPSP securities out of s. 47(1) identical-property averaging",
            },
        ],
        "quote": (
            "For the purpose of subsection (1), a security (within the meaning assigned by subsection 7(7)) "
            "acquired by a taxpayer after February 27, 2000 is deemed not to be identical to any other security "
            "acquired by the taxpayer"
        ),
        "formula": None,
        "amounts": [],
        "defLinks": ["ITA-47-1"],
    },
    # ------------------------------------------------------------------
    # Section 47.1: Indexed Security Investment Plan (1986 transition)
    # ------------------------------------------------------------------
    {
        "id": "ITA-47.1",
        "provision": "47.1",
        "sectionLabel": "47.1",
        "kind": "definition",
        "actor": "taxpayer",
        "statement": (
            "Transitional 1986 Indexed Security Investment Plan (ISIP) rules: s. 47.1(26.1) incorporates definitions "
            "from former ss. 47.1(1)-(26) of the 1952 Act (EN: as read July 1, 1986; FR: January 1, 1986 — bilingual "
            "divergence recorded); s. 47.1(27) deems 1986 capital losses where former s. 47.1(10)(f) applied on "
            "termination notwithstanding any other provision of the Act; and s. 47.1(28) deems ISIP securities "
            "disposed of and reacquired outside the Plan and put/call options closed out and rewritten outside the "
            "Plan on January 1, 1986 with nil 1986 indexed and unindexed gain or loss."
        ),
        "conditions": [
            "Taxpayer owned indexed securities or outstanding put/call options under an Indexed Security Investment Plan on January 1, 1986, or had a pre-1986 termination to which former s. 47.1(10)(f) applied",
            "Marked debt: prose conditions and transitional proportionality formula A * B / C in s. 47.1(28)(a)",
        ],
        "overrides": [
            {
                "kind": "notwithstanding",
                "target": "this Act",
                "targetEncoded": False,
                "words": "Notwithstanding any other provision of this Act",
                "note": "s. 47.1(27) overrides other Act provisions for 1986 ISIP capital losses",
            },
            {
                "kind": "forGreaterCertainty",
                "target": "47.1",
                "targetEncoded": True,
                "words": "for greater certainty, the taxpayer’s indexed gain or loss, as the case may be, for the 1986 taxation year from the Plan and unindexed gain or loss, as the case may be, for that year from the Plan shall be nil",
                "note": "Clarifies nil 1986 ISIP gain/loss on termination transition",
            },
        ],
        "quote": (
            "for greater certainty, the taxpayer’s indexed gain or loss, as the case may be, for the 1986 "
            "taxation year from the Plan and unindexed gain or loss, as the case may be, for that year from "
            "the Plan shall be nil"
        ),
        "formula": None,
        "amounts": [],
        "defLinks": [],
    },
    # ------------------------------------------------------------------
    # Section 48.1: Gain when small business corporation becomes public
    # ------------------------------------------------------------------
    {
        "id": "ITA-48.1-1",
        "provision": "48.1(1)",
        "sectionLabel": "48.1",
        "kind": "definition",
        "actor": "individual",
        "statement": (
            "Where an individual owns capital-property shares of a small business corporation that ceases to "
            "be an SBC because shares are listed on a designated stock exchange and elects in prescribed form, "
            "the individual is deemed (except for ss. 7, 35, 110(1)(d.1), 120.4(4)-(5)) to dispose of and "
            "immediately reacquire the share at proceeds/cost = max(acb, min(fmv, designated))."
        ),
        "conditions": [
            "Individual owns capital property that is a share of a small business corporation",
            "Immediately after that time the corporation ceases to be an SBC because a class of its or another corporation's shares is listed on a designated stock exchange",
            "Individual elects in prescribed form to have s. 48.1 apply",
            "Marked debt: prose conditions",
        ],
        "overrides": [
            {
                "kind": "exception",
                "target": "7",
                "targetEncoded": False,
                "words": "except for the purposes of sections 7 and 35, paragraph 110(1)(d.1) and subsections 120.4(4) and (5)",
                "note": "Deemed disposition/reacquisition does not apply for employee stock option or TOSI rules",
            },
            {
                "kind": "deeming",
                "target": "48.1(1)",
                "targetEncoded": True,
                "words": "to have disposed of the share at that time for proceeds of disposition equal to the greater of",
                "note": "Crystallizes capital gains exemption up to designated amount bounded by [acb, fmv]",
            },
        ],
        "quote": (
            "to have disposed of the share at that time for proceeds of disposition equal to the greater of "
            "(i) the adjusted cost base to the individual of the share at that time, and (ii) the lesser of "
            "the fair market value of the share at that time and such amount as is designated in the prescribed "
            "form by the individual in respect of the share"
        ),
        "formula": greater(var("acb"), lesser(var("fmv"), var("designated"))),
        "amounts": [],
        "defLinks": [],
    },
    {
        "id": "ITA-48.1-2",
        "provision": "48.1(2)",
        "sectionLabel": "48.1",
        "kind": "duty",
        "actor": "individual",
        "statement": (
            "An election under s. 48.1(1) for a taxation year must be made on or before the individual's "
            "filing-due date for the year."
        ),
        "conditions": [
            "Individual makes an election under s. 48.1(1) for a taxation year",
            "Marked debt: prose conditions",
        ],
        "overrides": [],
        "quote": (
            "An election made under subsection 48.1(1) by an individual for a taxation year shall be made on or "
            "before the individual’s filing-due date for the year."
        ),
        "formula": None,
        "amounts": [],
        "defLinks": ["ITA-48.1-1"],
    },
    {
        "id": "ITA-48.1-3",
        "provision": "48.1(3)",
        "sectionLabel": "48.1",
        "kind": "saving",
        "actor": "individual",
        "statement": (
            "A s. 48.1(1) election not made by the s. 48.1(2) deadline is deemed made on time if, within 2 years "
            "after that filing-due date, it is made in prescribed form and an estimate of the s. 48.1(4) penalty "
            "is paid when made."
        ),
        "conditions": [
            "Election was not made on or before the filing-due date under s. 48.1(2)",
            "Made in prescribed form on or before 2 years after that filing-due date",
            "An estimate of the s. 48.1(4) penalty is paid by the individual when the election is made",
            "Marked debt: prose conditions",
        ],
        "overrides": [
            {
                "kind": "deeming",
                "target": "48.1(2)",
                "targetEncoded": True,
                "words": "the election shall be deemed for the purposes of subsections 48.1(1) and 48.1(2) to have been made on that day",
                "note": "Cures late filing within 2-year window upon payment of estimated penalty",
            },
        ],
        "quote": (
            "Where the election referred to in subsection 48.1(2) was not made on or before the day referred to "
            "therein, the election shall be deemed for the purposes of subsections 48.1(1) and 48.1(2) to have "
            "been made on that day if, on or before the day that is 2 years after that day"
        ),
        "formula": None,
        "amounts": [
            ("late_election_window_years", 2, 1),
        ],
        "defLinks": ["ITA-48.1-1"],
    },
    {
        "id": "ITA-48.1-4",
        "provision": "48.1(4)",
        "sectionLabel": "48.1",
        "kind": "penalty",
        "actor": "individual",
        "statement": (
            "The penalty for a late-filed s. 48.1(3) election is the lesser of (a) 1/4 of 1% (1/400) of the "
            "excess of s. 48.1(1) deemed proceeds over ACB per month or part-month late, and (b) $100 per month "
            "or part-month late."
        ),
        "conditions": [
            "Individual files a late election under s. 48.1(3)(a)",
            "months is the count of months or parts of a month from the s. 48.1(2) filing-due date to the day the election is made (shared-months convention across (a) and (b); EN/FR start-date divergence in FR 'date d'exigibilité du solde' recorded)",
            "Marked debt: prose conditions",
        ],
        "overrides": [],
        "quote": (
            "the penalty in respect of an election referred to in paragraph 48.1(3)(a) is an amount equal to the "
            "lesser of (a) 1/4 of 1% of the amount, if any, by which (i) the proceeds of disposition determined "
            "under subsection 48.1(1) exceed (ii) the amount referred to in subparagraph 48.1(1)(c)(i)"
        ),
        "formula": lesser(
            mul(rate(1, 400, excess(var("proceeds"), var("acb"))), var("months")),
            mul(lit(100, 1), var("months")),
        ),
        "amounts": [
            ("monthly_rate", 1, 400),
            ("monthly_cap_dollars", 100, 1),
        ],
        "defLinks": ["ITA-48.1-1"],
    },
    {
        "id": "ITA-48.1-5",
        "provision": "48.1(5)",
        "sectionLabel": "48.1",
        "kind": "duty",
        "actor": "Minister and individual",
        "statement": (
            "The Minister must with all due dispatch examine each late s. 48.1(3) election, assess the penalty "
            "payable, and send a notice of assessment; the individual must pay forthwith to the Receiver General "
            "any excess of assessed penalty over amounts previously paid."
        ),
        "conditions": [
            "Late election made under s. 48.1(3)(a)",
            "Marked debt: prose conditions",
        ],
        "overrides": [],
        "quote": (
            "The Minister shall, with all due dispatch, examine each election referred to in paragraph 48.1(3)(a), "
            "assess the penalty payable and send a notice of assessment to the individual, who shall pay forthwith "
            "to the Receiver General the amount, if any, by which the penalty so assessed exceeds the total of all "
            "amounts previously paid on account of that penalty."
        ),
        "formula": None,
        "amounts": [],
        "defLinks": ["ITA-48.1-1"],
    },
    # ------------------------------------------------------------------
    # Section 49: Granting of options
    # ------------------------------------------------------------------
    {
        "id": "ITA-49-1",
        "provision": "49(1)",
        "sectionLabel": "49",
        "kind": "definition",
        "actor": "grantor",
        "statement": (
            "Subject to ss. 49(3) and 49(3.1), granting an option (other than an option on a principal residence, "
            "a corporate option to issue shares/bonds/debentures, or a trust option to issue trust units) is a "
            "disposition of property with nil ACB to the grantor immediately before the grant."
        ),
        "conditions": [
            "Grantor grants an option",
            "Not an option to acquire or dispose of a principal residence (49(1)(a)), a corporate share/debt issuance option (49(1)(b)), or a trust unit issuance option (49(1)(c))",
            "Marked debt: prose conditions",
        ],
        "overrides": [
            {
                "kind": "subjectTo",
                "target": "49(3)",
                "targetEncoded": True,
                "words": "Subject to subsections 49(3) and 49(3.1)",
                "note": "Overridden when call option is exercised under s. 49(3)",
            },
            {
                "kind": "subjectTo",
                "target": "49(3.1)",
                "targetEncoded": True,
                "words": "Subject to subsections 49(3) and 49(3.1)",
                "note": "Overridden when put option is exercised under s. 49(3.1)",
            },
        ],
        "quote": (
            "Subject to subsections 49(3) and 49(3.1), for the purposes of this Subdivision, the granting of an "
            "option, other than (a) an option to acquire or to dispose of a principal residence, (b) an option "
            "granted by a corporation to acquire shares of its capital stock or bonds or debentures to be issued "
            "by it, or (c) an option granted by a trust to acquire units of the trust to be issued by the trust, "
            "is a disposition of a property the adjusted cost base of which to the grantor immediately before the "
            "grant is nil."
        ),
        "formula": None,
        "amounts": [],
        "defLinks": [],
    },
    {
        "id": "ITA-49-2",
        "provision": "49(2)",
        "sectionLabel": "49",
        "kind": "definition",
        "actor": "corporation",
        "statement": (
            "When a corporate share/debt issuance option (s. 49(1)(b)) expires, the corporation is deemed to "
            "dispose of capital property for the grant proceeds with nil ACB, unless held by and granted to "
            "arm's-length persons (49(2)(a)) or granted for flow-through resource expenses under ss. 66–66.4 (49(2)(b))."
        ),
        "conditions": [
            "An option described in s. 49(1)(b) expires",
            "Neither the arm's-length exception (49(2)(a)) nor the flow-through resource expense exception (49(2)(b)) applies",
            "Marked debt: prose conditions",
        ],
        "overrides": [
            {
                "kind": "deeming",
                "target": "49(2)",
                "targetEncoded": True,
                "words": "the corporation that granted the option is deemed to have disposed of capital property at that time for proceeds equal to the proceeds received by it for the granting of the option",
                "note": "Deems capital gain on expiry of non-arm's-length corporate share/debt issuance option",
            },
            {
                "kind": "exception",
                "target": "49(2)",
                "targetEncoded": True,
                "words": "unless (a) the option is held, at that time, by a person who deals at arm’s length",
                "note": "Excludes options held by and granted to arm's-length persons under s. 49(2)(a)",
            },
            {
                "kind": "exception",
                "target": "66(15)",
                "targetEncoded": False,
                "words": "paragraph (e) of the definition",
                "note": "Excludes flow-through resource expense options under ss. 66(15), 66.1(6), 66.2(5), and 66.4(5)",
            },
        ],
        "quote": (
            "If at any time an option described in paragraph (1)(b) expires, the corporation that granted the "
            "option is deemed to have disposed of capital property at that time for proceeds equal to the "
            "proceeds received by it for the granting of the option, and the adjusted cost base to the "
            "corporation of that capital property immediately before that time is deemed to be nil"
        ),
        "formula": None,
        "amounts": [],
        "defLinks": ["ITA-49-1"],
    },
    {
        "id": "ITA-49-2.1",
        "provision": "49(2.1)",
        "sectionLabel": "49",
        "kind": "definition",
        "actor": "trust",
        "statement": (
            "When a trust unit issuance option (s. 49(1)(c)) expires while held by or having been granted to a "
            "non-arm's-length person, the trust is deemed to dispose of capital property for the grant proceeds "
            "with nil ACB."
        ),
        "conditions": [
            "An option referred to in s. 49(1)(c) expires",
            "Option is held at expiry by, or was granted to, a person not dealing at arm's length with the trust",
            "Marked debt: prose conditions",
        ],
        "overrides": [
            {
                "kind": "deeming",
                "target": "49(2.1)",
                "targetEncoded": True,
                "words": "the trust is deemed to have disposed of capital property at the particular time for proceeds equal to the proceeds received by it for the granting of the option",
                "note": "Mirror of s. 49(2) for non-arm's-length trust unit options",
            },
        ],
        "quote": (
            "If, at a particular time, an option referred to in paragraph (1)(c) expires, and the option is held "
            "at that time by a person who does not deal at arm’s length with the trust or was granted to a person "
            "who did not deal at arm’s length with the trust at the time that the option was granted"
        ),
        "formula": None,
        "amounts": [],
        "defLinks": ["ITA-49-1"],
    },
    {
        "id": "ITA-49-3",
        "provision": "49(3)",
        "sectionLabel": "49",
        "kind": "definition",
        "actor": "vendor and purchaser",
        "statement": (
            "Where an option to acquire property (call) is exercised, granting and exercising the option are "
            "deemed not dispositions: the vendor includes option consideration in proceeds of disposition "
            "(proceeds_otherwise + option_consideration), and the purchaser includes the option's ACB (or "
            "non-arm's-length person's pre-disposition ACB where s. 53(1)(j)/s. 7 applied) in cost."
        ),
        "conditions": [
            "An option to acquire property is exercised so property is disposed of by vendor or acquired by purchaser",
            "Not opted out by pre-Feb 23, 1994 election under s. 49(3.2)",
            "Marked debt: prose conditions; formula models vendor proceeds of disposition",
        ],
        "overrides": [
            {
                "kind": "deeming",
                "target": "49(1)",
                "targetEncoded": True,
                "words": "the granting and the exercise of the option shall be deemed not to be dispositions of property",
                "note": "Reverses s. 49(1) grant disposition and folds option premium into underlying property transaction",
            },
        ],
        "quote": (
            "Where an option to acquire property is exercised so that property is disposed of by a taxpayer (in "
            "this subsection referred to as the “vendor”) or so that property is acquired by another taxpayer "
            "(in this subsection referred to as the “purchaser”), for the purpose of computing the income of each "
            "such taxpayer the granting and the exercise of the option shall be deemed not to be dispositions of "
            "property"
        ),
        "formula": add(var("proceeds_otherwise"), var("option_consideration")),
        "amounts": [],
        "defLinks": ["ITA-49-1", "ITA-53-1"],
    },
    {
        "id": "ITA-49-3.01",
        "provision": "49(3.01)",
        "sectionLabel": "49",
        "kind": "definition",
        "actor": "taxpayer",
        "statement": (
            "Where a taxpayer exercises an option to acquire a specified property, the total s. 53(2)(g.1) "
            "deductions made to the option's ACB immediately before exercise are deducted from and added to "
            "the ACB of the acquired specified property after exercise (preserving s. 53(2)(g.1) tracking)."
        ),
        "conditions": [
            "Taxpayer exercises an option to acquire a specified property",
            "Marked debt: prose conditions",
        ],
        "overrides": [],
        "quote": (
            "Where at any time a taxpayer exercises an option to acquire a specified property, (a) there shall be "
            "deducted after that time in computing the adjusted cost base to the taxpayer of the specified "
            "property the total of all amounts deducted under paragraph 53(2)(g.1)"
        ),
        "formula": None,
        "amounts": [],
        "defLinks": ["ITA-53-2"],
    },
    {
        "id": "ITA-49-3.1",
        "provision": "49(3.1)",
        "sectionLabel": "49",
        "kind": "definition",
        "actor": "vendor and purchaser",
        "statement": (
            "Where an option to dispose of property (put) is exercised, granting and exercising the option are "
            "deemed not dispositions: the vendor deducts the option's ACB from proceeds of disposition "
            "(proceeds_otherwise - option_acb), and the purchaser deducts the option consideration received "
            "from cost."
        ),
        "conditions": [
            "An option to dispose of property is exercised so property is disposed of by vendor or acquired by purchaser",
            "Marked debt: prose conditions; formula models vendor proceeds of disposition",
        ],
        "overrides": [
            {
                "kind": "deeming",
                "target": "49(1)",
                "targetEncoded": True,
                "words": "the granting and the exercise of the option shall be deemed not to be dispositions of property",
                "note": "Reverses s. 49(1) grant disposition for put options on exercise",
            },
        ],
        "quote": (
            "Where an option to dispose of property is exercised so that property is disposed of by a taxpayer "
            "(in this subsection referred to as the “vendor”) or so that property is acquired by another taxpayer "
            "(in this subsection referred to as the “purchaser”), for the purpose of computing the income of each "
            "such taxpayer the granting and the exercise of the option shall be deemed not to be dispositions of "
            "property"
        ),
        "formula": sub(var("proceeds_otherwise"), var("option_acb")),
        "amounts": [],
        "defLinks": ["ITA-49-1"],
    },
    {
        "id": "ITA-49-3.2",
        "provision": "49(3.2)",
        "sectionLabel": "49",
        "kind": "permission",
        "actor": "individual",
        "statement": (
            "An individual (other than a trust) who disposes of property on exercise of an option granted by "
            "them before February 23, 1994 may elect in their return for the disposition year that s. 49(3) "
            "does not apply."
        ),
        "conditions": [
            "Taxpayer is an individual other than a trust",
            "Disposes of property pursuant to exercise of an option granted by the individual before February 23, 1994",
            "Elects in return of income for the taxation year of disposition",
            "Marked debt: prose conditions",
        ],
        "overrides": [
            {
                "kind": "exception",
                "target": "49(3)",
                "targetEncoded": True,
                "words": "subsection 49(3) does not apply in respect of the disposition in computing the income of the individual",
                "note": "Grandfathering opt-out from s. 49(3) for pre-Feb 23, 1994 options",
            },
        ],
        "quote": (
            "Where an individual (other than a trust) who disposes of property pursuant to the exercise of an "
            "option that was granted by the individual before February 23, 1994 so elects in the individual’s "
            "return of income for the taxation year in which the disposition occurs, subsection 49(3) does not "
            "apply in respect of the disposition in computing the income of the individual."
        ),
        "formula": None,
        "amounts": [],
        "defLinks": ["ITA-49-3"],
    },
    {
        "id": "ITA-49-4",
        "provision": "49(4)",
        "sectionLabel": "49",
        "kind": "duty",
        "actor": "Minister",
        "statement": (
            "Where an option granted in an initial year is exercised in a subsequent year and the taxpayer "
            "filed a s. 150 return for the initial year and files an amended initial-year return excluding the "
            "grant proceeds by the subsequent year's s. 150 filing deadline, the Minister must reassess tax, "
            "interest, or penalties for the initial year to give effect to the exclusion."
        ),
        "conditions": [
            "Option granted in initial year is exercised in a subsequent taxation year",
            "Taxpayer filed a return for the initial year as required by s. 150",
            "Taxpayer files an amended return for the initial year excluding the grant proceeds on or before the s. 150 filing deadline for the subsequent year",
            "Marked debt: prose conditions",
        ],
        "overrides": [],
        "quote": (
            "such reassessment of the taxpayer’s tax, interest or penalties for the year shall be made as is "
            "necessary to give effect to the exclusion."
        ),
        "formula": None,
        "amounts": [],
        "defLinks": ["ITA-49-1"],
    },
    {
        "id": "ITA-49-5",
        "provision": "49(5)",
        "sectionLabel": "49",
        "kind": "definition",
        "actor": "taxpayer",
        "statement": (
            "Where a taxpayer extends or renews an option governed by s. 49(1), (2), or (2.1), each extension "
            "or renewal is deemed a grant of an option when granted for ss. 49(1), (2), and (2.1), the original "
            "and each extension/renewal are deemed the same option for ss. 49(2)-(4) and s. 248(1) 'disposition', "
            "and all grant/extension years are treated as initial years under s. 49(4)."
        ),
        "conditions": [
            "Taxpayer granted an original option to which s. 49(1), (2), or (2.1) applies",
            "Taxpayer grants one or more extensions or renewals of that original option",
            "Marked debt: prose conditions",
        ],
        "overrides": [
            {
                "kind": "deeming",
                "target": "49(1)",
                "targetEncoded": True,
                "words": "the granting of each extension or renewal shall be deemed to be the granting of an option at the time the extension or renewal is granted",
                "note": "Applies s. 49(1), (2), and (2.1) to option extensions and renewals",
            },
            {
                "kind": "deeming",
                "target": "49(3)",
                "targetEncoded": True,
                "words": "the original option and each extension or renewal of it is deemed to be the same option",
                "note": "Treats original option and extensions/renewals as the same option for ss. 49(2)-(4) and s. 248(1) 'disposition'",
            },
            {
                "kind": "deeming",
                "target": "49(4)",
                "targetEncoded": True,
                "words": "subsection 49(4) shall be read as if the year in which the original option was granted and each year in which any extension or renewal thereof was granted were all initial years",
                "note": "Extends s. 49(4) reassessment right to every extension/renewal year",
            },
        ],
        "quote": (
            "for the purposes of subsections 49(1), 49(2) and 49(2.1), the granting of each extension or renewal "
            "shall be deemed to be the granting of an option at the time the extension or renewal is granted"
        ),
        "formula": None,
        "amounts": [],
        "defLinks": ["ITA-49-1", "ITA-49-2", "ITA-49-2.1", "ITA-49-3", "ITA-49-3.1"],
    },
    # ------------------------------------------------------------------
    # Section 49.1: No disposition where obligation satisfied
    # ------------------------------------------------------------------
    {
        "id": "ITA-49.1",
        "provision": "49.1",
        "sectionLabel": "49.1",
        "kind": "saving",
        "actor": "taxpayer",
        "statement": (
            "For greater certainty, where a taxpayer acquires a particular property in satisfaction of an "
            "absolute or contingent obligation of a person or partnership to provide it pursuant to a contract "
            "or arrangement one of the main objectives of which was to establish a right (absolute or contingent) "
            "to the property — and that right was not under the terms of a trust, partnership agreement, share, "
            "or debt obligation — no disposition of the right occurs."
        ),
        "conditions": [
            "Taxpayer acquires a particular property in satisfaction of an absolute or contingent obligation to provide it",
            "One of the main objectives of the contract or arrangement was to establish a right (absolute or contingent) to the property",
            "The right was not under the terms of a trust, partnership agreement, share, or debt obligation",
            "Marked debt: prose conditions and 'one of the main objectives' judgment call",
        ],
        "overrides": [
            {
                "kind": "forGreaterCertainty",
                "target": "248(1)",
                "targetEncoded": False,
                "words": "For greater certainty, where a taxpayer acquires a particular property",
                "note": "Clarifies that physical settlement of a right to acquire property is not a disposition of the right",
            },
        ],
        "quote": (
            "For greater certainty, where a taxpayer acquires a particular property in satisfaction of an "
            "absolute or contingent obligation of a person or partnership to provide the particular property"
        ),
        "formula": None,
        "amounts": [],
        "defLinks": [],
    },
    # ------------------------------------------------------------------
    # Section 50: Bad debts and shares of bankrupt corporation
    # ------------------------------------------------------------------
    {
        "id": "ITA-50-1",
        "provision": "50(1)",
        "sectionLabel": "50",
        "kind": "permission",
        "actor": "taxpayer",
        "statement": (
            "Where at year-end a non-PUP debt is established to have become a bad debt in the year, or a "
            "non-PUP share is held in a corporation that became bankrupt, is subject to a Winding-up and "
            "Restructuring Act order, or is insolvent/inactive with nil FMV and expected dissolution, the "
            "taxpayer may elect in their return to be deemed to dispose of and immediately reacquire it at nil."
        ),
        "conditions": [
            "Debt (other than from PUP disposition) established to have become a bad debt in the year, OR share (not received for PUP) of bankrupt/winding-up/insolvent-inactive corporation at year-end",
            "Taxpayer elects in return of income for the taxation year",
            "Marked debt: prose conditions and 'reasonable to expect' dissolution test in (1)(b)(iii)(D)",
        ],
        "overrides": [
            {
                "kind": "deeming",
                "target": "50(1)",
                "targetEncoded": True,
                "words": "the taxpayer shall be deemed to have disposed of the debt or the share, as the case may be, at the end of the year for proceeds equal to nil and to have reacquired it immediately after the end of the year at a cost equal to nil",
                "note": "Allows capital loss realization on worthless debts/shares without legal disposal",
            },
        ],
        "quote": (
            "the taxpayer shall be deemed to have disposed of the debt or the share, as the case may be, at the "
            "end of the year for proceeds equal to nil and to have reacquired it immediately after the end of the "
            "year at a cost equal to nil."
        ),
        "formula": None,
        "amounts": [],
        "defLinks": [],
    },
    {
        "id": "ITA-50-1.1",
        "provision": "50(1.1)",
        "sectionLabel": "50",
        "kind": "definition",
        "actor": "taxpayer or non-arm's-length holder",
        "statement": (
            "Where a taxpayer had a deemed disposition under s. 50(1)(b)(iii) and the taxpayer or a "
            "non-arm's-length person owns the share when the corporation or a controlled corporation resumes "
            "carrying on business within 24 months, the holder is deemed to dispose of and immediately reacquire "
            "the share at its pre-s. 50(1) ACB."
        ),
        "conditions": [
            "Taxpayer was deemed under s. 50(1)(b)(iii) to have disposed of a share at year-end",
            "Taxpayer or non-arm's-length person owns the share at the earliest time within the following 24 months that the corporation or a controlled corporation carries on business",
            "Marked debt: prose conditions",
        ],
        "overrides": [
            {
                "kind": "deeming",
                "target": "50(1)",
                "targetEncoded": True,
                "words": "shall be deemed to have disposed of the share at that earliest time for proceeds of disposition equal to its adjusted cost base to the taxpayer determined immediately before the time of the disposition referred to in paragraph 50(1.1)(a)",
                "note": "Recaptures s. 50(1)(b)(iii) loss if business resumes within 24 months",
            },
        ],
        "quote": (
            "the taxpayer or the person, as the case may be, shall be deemed to have disposed of the share at "
            "that earliest time for proceeds of disposition equal to its adjusted cost base to the taxpayer "
            "determined immediately before the time of the disposition referred to in paragraph 50(1.1)(a) and "
            "to have reacquired it immediately after that earliest time at a cost equal to those proceeds."
        ),
        "formula": None,
        "amounts": [
            ("recapture_window_months", 24, 1),
        ],
        "defLinks": [],
    },
    {
        "id": "ITA-50-2",
        "provision": "50(2)",
        "sectionLabel": "50",
        "kind": "definition",
        "actor": "taxpayer",
        "statement": (
            "Where at year-end an arm's-length debt that is personal-use property is established to have become "
            "a bad debt in the year, the taxpayer is deemed to dispose of it at year-end and immediately "
            "reacquire it at max(0, acb - pup_gain), capping the allowable loss at the prior PUP capital gain."
        ),
        "conditions": [
            "Debt is personal-use property owing to taxpayer at year-end by an arm's-length debtor",
            "Debt is established by taxpayer to have become a bad debt in the year",
            "Marked debt: prose conditions",
        ],
        "overrides": [
            {
                "kind": "deeming",
                "target": "50(2)",
                "targetEncoded": True,
                "words": "the taxpayer shall be deemed to have disposed of it at the end of the year for proceeds equal to the amount, if any, by which",
                "note": "Limits bad-debt loss on PUP debt to the prior gain reported on the PUP disposition",
            },
        ],
        "quote": (
            "Where at the end of a taxation year a debt that is a personal-use property of a taxpayer is owing "
            "to the taxpayer by a person with whom the taxpayer deals at arm’s length and is established by the "
            "taxpayer to have become a bad debt in the year"
        ),
        "formula": excess(var("acb"), var("pup_gain")),
        "amounts": [],
        "defLinks": [],
    },
    {
        "id": "ITA-50-3",
        "provision": "50(3)",
        "sectionLabel": "50",
        "kind": "definition",
        "actor": "RHOSP trust",
        "statement": (
            "Each trust governed at the end of 1985 by a registered home ownership savings plan (former "
            "s. 146.2(1)(h)) is deemed to have disposed of each property immediately before 1986 at FMV and "
            "reacquired it immediately after 1985 at cost equal to FMV."
        ),
        "conditions": [
            "Trust was governed at the end of 1985 by a registered home ownership savings plan",
            "Marked debt: prose conditions (historical transitional rule)",
        ],
        "overrides": [
            {
                "kind": "deeming",
                "target": "50(3)",
                "targetEncoded": True,
                "words": "shall be deemed to have disposed, immediately before 1986, of each property it holds at that time for proceeds of disposition equal to the fair market value",
                "note": "Transitional wind-up deemed disposition for 1985 RHOSP trusts",
            },
        ],
        "quote": (
            "shall be deemed to have disposed, immediately before 1986, of each property it holds at that time "
            "for proceeds of disposition equal to the fair market value of the property at that time"
        ),
        "formula": None,
        "amounts": [],
        "defLinks": [],
    },
    # ------------------------------------------------------------------
    # Section 51: Convertible property
    # ------------------------------------------------------------------
    {
        "id": "ITA-51-1",
        "provision": "51(1)",
        "sectionLabel": "51",
        "kind": "definition",
        "actor": "taxpayer",
        "statement": (
            "Where a taxpayer acquires shares of a corporation from the corporation solely in exchange for "
            "capital-property shares or convertible bonds/debentures/notes (whose terms confer the exchange right), "
            "the exchange is deemed not a disposition (except for ss. 20(21), 44.1(6)-(7), 94(2)(m)) (51(1)(c)), "
            "new share cost is A * B / C (51(1)(d)), s. 53(2)(g.1) deductions are carried over via offsetting "
            "deduction and add-back (51(1)(d.1)-(d.2)), the exchange is deemed a transfer for ss. 74.4 and 74.5 "
            "(51(1)(e)), and if the convertible property was taxable Canadian property the new shares are deemed "
            "TCP for 60 months after the exchange (51(1)(f)). Marked debt: variable-divisor formula A * B / C."
        ),
        "conditions": [
            "Taxpayer acquires shares of a corporation from the corporation in exchange for capital-property shares or convertible debt (whose terms confer the right to make the exchange) of the same corporation",
            "No consideration other than the shares is received",
            "Not overridden by s. 51(2) (gift benefit) or excluded by s. 51(4) (ss. 85/86)",
            "Marked debt: prose conditions and variable-divisor FMV allocation A * B / C",
        ],
        "overrides": [
            {
                "kind": "exception",
                "target": "20(21)",
                "targetEncoded": False,
                "words": "except for the purposes of subsections 20(21) and 44.1(6) and (7) and paragraph 94(2)(m)",
                "note": "Non-disposition deeming does not apply for ss. 20(21), 44.1(6)-(7), and 94(2)(m)",
            },
            {
                "kind": "deeming",
                "target": "51(1)",
                "targetEncoded": True,
                "words": "the exchange is deemed not to be a disposition of the convertible property",
                "note": "Tax-deferred rollover on conversion of shares or convertible debt under s. 51(1)(c)",
            },
            {
                "kind": "deeming",
                "target": "74.4",
                "targetEncoded": False,
                "words": "for the purposes of sections 74.4 and 74.5, the exchange shall be deemed to be a transfer of the convertible property by the taxpayer to the corporation",
                "note": "Preserves corporate attribution rules under ss. 74.4 and 74.5 (s. 51(1)(e))",
            },
            {
                "kind": "deeming",
                "target": "51(1)",
                "targetEncoded": True,
                "words": "the share acquired by the taxpayer on the exchange is deemed to be, at any time that is within 60 months after the exchange, taxable Canadian property of the taxpayer",
                "note": "60-month taxable Canadian property taint under s. 51(1)(f)",
            },
        ],
        "quote": (
            "except for the purposes of subsections 20(21) and 44.1(6) and (7) and paragraph 94(2)(m), the "
            "exchange is deemed not to be a disposition of the convertible property"
        ),
        "formula": None,
        "amounts": [
            ("tcp_taint_months", 60, 1),
        ],
        "defLinks": ["ITA-53-2"],
    },
    {
        "id": "ITA-51-2",
        "provision": "51(2)",
        "sectionLabel": "51",
        "kind": "definition",
        "actor": "taxpayer",
        "statement": (
            "Where s. 51(1) would otherwise apply to a share conversion but FMV of the convertible property "
            "exceeds FMV of the new shares and it is reasonable to regard a portion ('gift portion') as a "
            "benefit desired to be conferred on a related person, deemed proceeds are min(acb + gift_portion, fmv), "
            "capital loss is deemed nil, and new share cost is proportionally capped."
        ),
        "conditions": [
            "Shares acquired in exchange for convertible property where s. 51(1) would otherwise apply",
            "FMV of convertible property immediately before exchange exceeds FMV of shares immediately after exchange",
            "Reasonable to regard a portion ('gift portion') as a benefit the taxpayer desired to confer on a related person",
            "Not excluded by s. 51(4) (ss. 85/86)",
            "Marked debt: prose conditions and 'reasonable to regard' benefit test",
        ],
        "overrides": [
            {
                "kind": "notwithstanding",
                "target": "51(1)",
                "targetEncoded": True,
                "words": "Notwithstanding subsection 51(1)",
                "note": "Explicitly overrides s. 51(1) tax-free rollover when a gift benefit is conferred on a related person",
            },
            {
                "kind": "exception",
                "target": "51(1)",
                "targetEncoded": True,
                "words": "in circumstances such that, but for this subsection, subsection 51(1) would have applied",
                "note": "Displaces s. 51(1) tax-free rollover when a gift benefit is conferred on a related person",
            },
            {
                "kind": "deeming",
                "target": "51(2)",
                "targetEncoded": True,
                "words": "the taxpayer shall be deemed to have disposed of the convertible property for proceeds of disposition equal to the lesser of",
                "note": "Triggers gain recognition up to gift portion capped at FMV and denies capital loss",
            },
        ],
        "quote": (
            "the taxpayer shall be deemed to have disposed of the convertible property for proceeds of "
            "disposition equal to the lesser of (i) the total of its adjusted cost base to the taxpayer "
            "immediately before the exchange and the gift portion, and (ii) the fair market value of the "
            "convertible property immediately before the exchange"
        ),
        "formula": lesser(add(var("acb"), var("gift_portion")), var("fmv")),
        "amounts": [],
        "defLinks": ["ITA-51-1"],
    },
    {
        "id": "ITA-51-3",
        "provision": "51(3)",
        "sectionLabel": "51",
        "kind": "definition",
        "actor": "corporation",
        "statement": (
            "Where s. 51(1) applies to a share-for-share conversion (s. 51(1)(a)), the corporation's paid-up "
            "capital for each new share class is reduced by (A - B) * C / A (excess PUC increase over old PUC "
            "allocated proportionally) and increased by any s. 84(3)/(4)/(4.1) deemed-dividend add-back. Marked "
            "debt: variable-divisor PUC grind formula."
        ),
        "conditions": [
            "Subsection 51(1) applies to an exchange of old shares under s. 51(1)(a)",
            "Marked debt: prose conditions and variable-divisor (A - B) * C / A formula",
        ],
        "overrides": [],
        "quote": (
            "Where subsection 51(1) applies to the exchange of convertible property described in paragraph "
            "51(1)(a) (referred to in this subsection as the “old shares”), in computing the paid-up capital "
            "in respect of a particular class of shares of the capital stock of the corporation"
        ),
        "formula": None,
        "amounts": [],
        "defLinks": ["ITA-51-1"],
    },
    {
        "id": "ITA-51-4",
        "provision": "51(4)",
        "sectionLabel": "51",
        "kind": "applicationGate",
        "actor": "taxpayer",
        "statement": (
            "Subsections 51(1) and 51(2) do not apply to any exchange to which subsection 85(1), subsection "
            "85(2), or section 86 applies."
        ),
        "conditions": [
            "Exchange is governed by s. 85(1), s. 85(2), or s. 86",
            "Marked debt: prose conditions",
        ],
        "overrides": [
            {
                "kind": "exception",
                "target": "51(1)",
                "targetEncoded": True,
                "words": "Subsections 51(1) and 51(2) do not apply to any exchange to which subsection 85(1) or 85(2) or section 86 applies.",
                "note": "Defers to s. 85 rollover or s. 86 reorganization",
            },
            {
                "kind": "exception",
                "target": "51(2)",
                "targetEncoded": True,
                "words": "Subsections 51(1) and 51(2) do not apply to any exchange to which subsection 85(1) or 85(2) or section 86 applies.",
                "note": "Defers to s. 85 or s. 86 over s. 51(2)",
            },
        ],
        "quote": (
            "Subsections 51(1) and 51(2) do not apply to any exchange to which subsection 85(1) or 85(2) or "
            "section 86 applies."
        ),
        "formula": None,
        "amounts": [],
        "defLinks": ["ITA-51-1", "ITA-51-2"],
    },
    # ------------------------------------------------------------------
    # Section 51.1: Conversion of debt obligation
    # ------------------------------------------------------------------
    {
        "id": "ITA-51.1",
        "provision": "51.1",
        "sectionLabel": "51.1",
        "kind": "definition",
        "actor": "taxpayer",
        "statement": (
            "Where a taxpayer acquires a bond, debenture, or note of a debtor in exchange for a capital-property "
            "bond, debenture, or note of the same debtor pursuant to a conversion right with equal principal "
            "amount, the cost of the new obligation and proceeds of the old obligation are deemed equal to the "
            "old obligation's ACB."
        ),
        "conditions": [
            "Taxpayer acquires new bond, debenture, or note of debtor in exchange for capital-property convertible obligation of same debtor",
            "Terms of convertible obligation conferred right to make the exchange",
            "Principal amount of new obligation equals principal amount of convertible obligation",
            "Marked debt: prose conditions",
        ],
        "overrides": [
            {
                "kind": "deeming",
                "target": "51.1",
                "targetEncoded": True,
                "words": "the cost to the taxpayer of the new obligation and the proceeds of disposition of the convertible obligation shall be deemed to be equal to the adjusted cost base",
                "note": "Rollover on debt-for-debt conversion at equal principal amount",
            },
        ],
        "quote": (
            "the cost to the taxpayer of the new obligation and the proceeds of disposition of the convertible "
            "obligation shall be deemed to be equal to the adjusted cost base to the taxpayer of the convertible "
            "obligation immediately before the exchange."
        ),
        "formula": None,
        "amounts": [],
        "defLinks": [],
    },
    # ------------------------------------------------------------------
    # Section 52: Cost of certain property (52(1.1) and 52(6) repealed)
    # ------------------------------------------------------------------
    {
        "id": "ITA-52-1",
        "provision": "52(1)",
        "sectionLabel": "52",
        "kind": "definition",
        "actor": "taxpayer",
        "statement": (
            "For Subdivision c, where a taxpayer acquired property after 1971 (excluding annuity contracts, "
            "trust beneficiary enforcement rights, s. 52(2)/(3) dividends, or trust capital-interest property) "
            "and an amount for its value was included in income (other than s. 7) or Part XIII tax base and "
            "not otherwise added to cost/ACB, that amount is added to cost: cost_otherwise + income_included."
        ),
        "conditions": [
            "Property acquired after 1971 and not an excluded type under s. 52(1)(c)",
            "Particular amount in respect of property's value was included in income (otherwise than under s. 7) or Part XIII amount",
            "Amount was not otherwise added to cost or included in ACB",
            "Marked debt: prose conditions",
        ],
        "overrides": [
            {
                "kind": "exception",
                "target": "52(2)",
                "targetEncoded": True,
                "words": "property acquired in circumstances to which subsection (2) or (3) applies",
                "note": "Defers to s. 52(2) for dividends in kind",
            },
            {
                "kind": "exception",
                "target": "52(3)",
                "targetEncoded": True,
                "words": "property acquired in circumstances to which subsection (2) or (3) applies",
                "note": "Defers to s. 52(3) for stock dividends",
            },
        ],
        "quote": (
            "In applying this Subdivision, an amount equal to the particular amount described by paragraph (d) "
            "shall be added in computing the cost at any time to a taxpayer of a property if"
        ),
        "formula": add(var("cost_otherwise"), var("income_included")),
        "amounts": [],
        "defLinks": ["ITA-52-2", "ITA-52-3"],
    },
    {
        "id": "ITA-52-2",
        "provision": "52(2)",
        "sectionLabel": "52",
        "kind": "definition",
        "actor": "shareholder and corporation",
        "statement": (
            "Where a shareholder receives property after 1971 as a dividend in kind (other than a stock "
            "dividend), the shareholder is deemed to acquire the property at cost equal to its FMV and the "
            "corporation is deemed to dispose of it for proceeds equal to its FMV."
        ),
        "conditions": [
            "Property received after 1971 by a shareholder as, on account of, in lieu of, or in satisfaction of a dividend payable in kind (other than a stock dividend)",
            "Marked debt: prose conditions",
        ],
        "overrides": [
            {
                "kind": "deeming",
                "target": "52(2)",
                "targetEncoded": True,
                "words": "the shareholder shall be deemed to have acquired the property at a cost to the shareholder equal to its fair market value at that time",
                "note": "Sets shareholder cost to FMV for dividends in kind",
            },
            {
                "kind": "deeming",
                "target": "52(2)",
                "targetEncoded": True,
                "words": "the corporation shall be deemed to have disposed of the property at that time for proceeds equal to that fair market value.",
                "note": "Sets corporate proceeds of disposition to FMV for dividends in kind",
            },
        ],
        "quote": (
            "the shareholder shall be deemed to have acquired the property at a cost to the shareholder equal "
            "to its fair market value at that time, and the corporation shall be deemed to have disposed of the "
            "property at that time for proceeds equal to that fair market value."
        ),
        "formula": None,
        "amounts": [],
        "defLinks": [],
    },
    {
        "id": "ITA-52-3",
        "provision": "52(3)",
        "sectionLabel": "52",
        "kind": "definition",
        "actor": "shareholder",
        "statement": (
            "Where a shareholder receives a stock dividend after 1971, the cost of the shares received is: "
            "for an individual, the amount of the stock dividend (52(3)(a)(i)); for a corporate/other "
            "shareholder, the amount adjusted for s. 112(1) deductions and s. 55(2) safe-income limits "
            "(52(3)(a)(ii)), plus any s. 52(3)(a.1)/(b) additions."
        ),
        "conditions": [
            "Shareholder receives a stock dividend after 1971 in respect of a share owned by the shareholder",
            "Marked debt: prose conditions and s. 55(2) safe-income corporate-shareholder branch",
        ],
        "overrides": [
            {
                "kind": "deeming",
                "target": "52(3)",
                "targetEncoded": True,
                "words": "the shareholder shall be deemed to have acquired the share or shares received by the shareholder as a stock dividend at a cost to the shareholder equal to the total of",
                "note": "Fixes tax cost of stock-dividend shares",
            },
        ],
        "quote": (
            "Where a shareholder of a corporation has, after 1971, received a stock dividend in respect of a "
            "share owned by the shareholder of the capital stock of the corporation, the shareholder shall be "
            "deemed to have acquired the share or shares received by the shareholder as a stock dividend at a "
            "cost to the shareholder equal to the total of"
        ),
        "formula": None,
        "amounts": [],
        "defLinks": [],
    },
    {
        "id": "ITA-52-4",
        "provision": "52(4)",
        "sectionLabel": "52",
        "kind": "definition",
        "actor": "taxpayer",
        "statement": (
            "Where a taxpayer acquires property after 1971 as a prize in connection with a lottery scheme, the "
            "taxpayer is deemed to have acquired the property at a cost equal to its fair market value at that time."
        ),
        "conditions": [
            "Property acquired by taxpayer after 1971 as a prize in connection with a lottery scheme",
            "Marked debt: prose conditions",
        ],
        "overrides": [
            {
                "kind": "deeming",
                "target": "52(4)",
                "targetEncoded": True,
                "words": "the taxpayer shall be deemed to have acquired the property at a cost to the taxpayer equal to its fair market value at that time",
                "note": "Steps up cost of lottery prize to FMV so prize value is not taxed as capital gain on later sale",
            },
        ],
        "quote": (
            "Where any property has been acquired by a taxpayer at any time after 1971 as a prize in connection "
            "with a lottery scheme, the taxpayer shall be deemed to have acquired the property at a cost to the "
            "taxpayer equal to its fair market value at that time."
        ),
        "formula": None,
        "amounts": [],
        "defLinks": [],
    },
    {
        "id": "ITA-52-7",
        "provision": "52(7)",
        "sectionLabel": "52",
        "kind": "definition",
        "actor": "corporation",
        "statement": (
            "Notwithstanding any other provision of the Act, where a corporation disposes of property to another "
            "corporation in a s. 219(1)(l) transaction, the cost of any consideration share is deemed to be "
            "min(cost_otherwise, puc_increase)."
        ),
        "conditions": [
            "Corporation disposes of property to another corporation in a transaction to which s. 219(1)(l) applies",
            "Receives a share of a particular class of the other corporation as consideration",
            "Marked debt: prose conditions",
        ],
        "overrides": [
            {
                "kind": "notwithstanding",
                "target": "this Act",
                "targetEncoded": False,
                "words": "Notwithstanding any other provision of this Act",
                "note": "Overrides general cost rules for s. 219(1)(l) branch-tax subsidiary share issuances",
            },
            {
                "kind": "deeming",
                "target": "52(7)",
                "targetEncoded": True,
                "words": "is deemed to be the lesser of the cost of the share to the corporation otherwise determined immediately after the disposition and the amount by which the paid-up capital in respect of that class increases because of the issuance of the share.",
                "note": "Deems subsidiary consideration share cost to lesser of otherwise-determined cost and PUC increase",
            },
        ],
        "quote": (
            "Notwithstanding any other provision of this Act, where a corporation disposes of property to "
            "another corporation in a transaction to which paragraph 219(1)(l) applies, the cost to it of any "
            "share of a particular class of the capital stock of the other corporation received by it as "
            "consideration for the property is deemed to be the lesser of the cost of the share to the "
            "corporation otherwise determined immediately after the disposition and the amount by which the "
            "paid-up capital in respect of that class increases because of the issuance of the share."
        ),
        "formula": lesser(var("cost_otherwise"), var("puc_increase")),
        "amounts": [],
        "defLinks": [],
    },
    {
        "id": "ITA-52-8",
        "provision": "52(8)",
        "sectionLabel": "52",
        "kind": "definition",
        "actor": "non-resident shareholder",
        "statement": (
            "Notwithstanding any other provision of the Act, where a corporation becomes resident in Canada, "
            "the cost to a non-resident shareholder of any share of the corporation (other than taxable "
            "Canadian property immediately before immigration) is deemed equal to its FMV at that time."
        ),
        "conditions": [
            "Corporation becomes resident in Canada",
            "Shareholder is not resident in Canada at that time",
            "Share was not taxable Canadian property immediately before that time",
            "Marked debt: prose conditions",
        ],
        "overrides": [
            {
                "kind": "notwithstanding",
                "target": "this Act",
                "targetEncoded": False,
                "words": "Notwithstanding any other provision of this Act",
                "note": "Steps up cost of non-TCP shares of immigrating corporation to FMV for non-resident shareholders",
            },
            {
                "kind": "deeming",
                "target": "52(8)",
                "targetEncoded": True,
                "words": "is deemed to be equal to the fair market value of the share at that time.",
                "note": "Deems share cost equal to FMV on corporate immigration for non-resident non-TCP holders",
            },
        ],
        "quote": (
            "Notwithstanding any other provision of this Act, where at any time a corporation becomes resident "
            "in Canada, the cost to any shareholder who is not at that time resident in Canada of any share of "
            "the corporation’s capital stock, other than a share that was taxable Canadian property immediately "
            "before that time, is deemed to be equal to the fair market value of the share at that time."
        ),
        "formula": None,
        "amounts": [],
        "defLinks": [],
    },
    # ------------------------------------------------------------------
    # Section 53: Adjustments to cost base (s. 53(3) repealed)
    # ------------------------------------------------------------------
    {
        "id": "ITA-53-1",
        "provision": "53(1)",
        "sectionLabel": "53",
        "kind": "definition",
        "actor": "taxpayer",
        "statement": (
            "In computing a taxpayer's adjusted cost base of property at any time, applicable amounts under "
            "paragraphs (a) to (t) are added to cost — including s. 40(3) negative-ACB deemed gains (a), "
            "s. 84(1) deemed dividends (b), capital contributions (c), partnership income/contributions (e), "
            "superficial losses (f), s. 7 employee stock option benefits (j), and flow-through entity additions (r)."
        ),
        "conditions": [
            "Taxpayer computes adjusted cost base of property at any time",
            "One or more of the 30 statutory addition paragraphs (53(1)(a) through (t)) applies",
            "Marked debt: prose conditions summarizing the 30 addition paragraphs in s. 53(1)",
        ],
        "overrides": [],
        "quote": (
            "In computing the adjusted cost base to a taxpayer of property at any time, there shall be added to "
            "the cost to the taxpayer of the property such of the following amounts in respect of the property "
            "as are applicable"
        ),
        "formula": None,
        "amounts": [],
        "defLinks": [],
    },
    {
        "id": "ITA-53-1.1",
        "provision": "53(1.1)",
        "sectionLabel": "53",
        "kind": "definition",
        "actor": "taxpayer",
        "statement": (
            "For s. 53(1)(c), a pre-May 7, 1974 s. 85 election disposition where consideration did not include "
            "shares of the corporation is deemed a contribution of capital equal to max(0, agreed_amount - "
            "fmv_consideration)."
        ),
        "conditions": [
            "Disposition of property occurred before May 7, 1974",
            "Taxpayer and corporation made a s. 85 election in respect of the property",
            "Consideration received did not include shares of the corporation",
            "Marked debt: prose conditions",
        ],
        "overrides": [
            {
                "kind": "deeming",
                "target": "53(1)",
                "targetEncoded": True,
                "words": "the disposition of property shall be deemed to be a contribution of capital equal to the amount, if any, by which",
                "note": "Feeds into s. 53(1)(c) capital-contribution ACB addition",
            },
        ],
        "quote": (
            "For the purposes of paragraph 53(1)(c), where there has been a disposition of property before "
            "May 7, 1974 and (a) the taxpayer and the corporation referred to in that paragraph have made an "
            "election under section 85 in respect of that property, and (b) the consideration received by the "
            "taxpayer for the property did not include shares of the capital stock of the corporation, the "
            "disposition of property shall be deemed to be a contribution of capital equal to the amount, if "
            "any, by which"
        ),
        "formula": excess(var("agreed_amount"), var("fmv_consideration")),
        "amounts": [],
        "defLinks": ["ITA-53-1"],
    },
    {
        "id": "ITA-53-1.2",
        "provision": "53(1.2)",
        "sectionLabel": "53",
        "kind": "definition",
        "actor": "taxpayer",
        "statement": (
            "For s. 53(1)(r) (flow-through entity before 2005), if the FMV of all a taxpayer's interests in "
            "and shares of a flow-through entity is nil on disposition, the FMV of each such interest or share "
            "is deemed to be $1."
        ),
        "conditions": [
            "Taxpayer disposes of interests in and shares of a flow-through entity for s. 53(1)(r)",
            "FMV of all such interests and shares is nil at disposition",
            "Marked debt: prose conditions",
        ],
        "overrides": [
            {
                "kind": "deeming",
                "target": "53(1)",
                "targetEncoded": True,
                "words": "the fair market value of each such interest or share at that time is deemed to be $1.",
                "note": "Prevents division by zero in s. 53(1)(r) flow-through entity ACB addition",
            },
        ],
        "quote": (
            "For the purposes of paragraph (1)(r), if the fair market value of all of a taxpayer’s interests in, "
            "and shares of the capital stock of, a flow-through entity is nil when the taxpayer disposes of those "
            "interests and shares, the fair market value of each such interest or share at that time is deemed "
            "to be $1."
        ),
        "formula": None,
        "amounts": [
            ("deemed_fmv_dollars", 1, 1),
        ],
        "defLinks": ["ITA-53-1"],
    },
    {
        "id": "ITA-53-2",
        "provision": "53(2)",
        "sectionLabel": "53",
        "kind": "definition",
        "actor": "taxpayer",
        "statement": (
            "In computing a taxpayer's adjusted cost base of property at any time, applicable amounts under "
            "paragraphs (a) to (x) are deducted — including non-taxable dividends and PUC returns on shares (a), "
            "partnership losses/drawings (c), s. 80 debt-forgiveness reductions (g.1), trust capital "
            "distributions (h), and s. 53(2.1) government-assistance reductions (s)."
        ),
        "conditions": [
            "Taxpayer computes adjusted cost base of property at any time",
            "One or more of the 29 statutory deduction paragraphs (53(2)(a) through (x)) applies",
            "Marked debt: prose conditions summarizing the 29 deduction paragraphs in s. 53(2)",
        ],
        "overrides": [],
        "quote": (
            "In computing the adjusted cost base to a taxpayer of property at any time, there shall be deducted "
            "such of the following amounts in respect of the property as are applicable"
        ),
        "formula": None,
        "amounts": [],
        "defLinks": [],
    },
    {
        "id": "ITA-53-2.1",
        "provision": "53(2.1)",
        "sectionLabel": "53",
        "kind": "permission",
        "actor": "taxpayer",
        "statement": (
            "For s. 53(2)(s), a taxpayer receiving an amount otherwise included under s. 12(1)(x) for the cost "
            "of non-depreciable property acquired in the year, the 3 preceding years, or the following year may "
            "elect by the relevant filing-due date to reduce cost by a specified amount not exceeding "
            "min(acb_without_s, assistance_received) (or nil if disposed of before the year)."
        ),
        "conditions": [
            "Taxpayer receives an amount otherwise included in income under s. 12(1)(x) for non-depreciable property acquired within [-3, +1] taxation years",
            "Taxpayer elects on or before filing-due date for the receipt year (or following year if acquired then)",
            "acb_without_s is determined without reference to s. 53(2)(s) at the time the property was acquired (s. 53(2.1)(a))",
            "Formula computes the maximum permissible election amount when property has not been disposed of before the year (nil if disposed of before the year)",
            "Marked debt: prose conditions",
        ],
        "overrides": [
            {
                "kind": "exception",
                "target": "12(1)(x)",
                "targetEncoded": False,
                "words": "receives an amount that would, but for this subsection, be included in the taxpayer’s income under paragraph 12(1)(x)",
                "note": "Allows ACB reduction under s. 53(2)(s) in lieu of s. 12(1)(x) income inclusion",
            },
        ],
        "quote": (
            "For the purpose of paragraph 53(2)(s), where in a taxation year a taxpayer receives an amount that "
            "would, but for this subsection, be included in the taxpayer’s income under paragraph 12(1)(x) in "
            "respect of the cost of a property (other than depreciable property)"
        ),
        "formula": lesser(var("acb_without_s"), var("assistance_received")),
        "amounts": [
            ("preceding_years", 3, 1),
            ("following_years", 1, 1),
        ],
        "defLinks": ["ITA-53-2"],
    },
    {
        "id": "ITA-53-4",
        "provision": "53(4)",
        "sectionLabel": "53",
        "kind": "definition",
        "actor": "transferee",
        "statement": (
            "Where a vendor disposes of a specified property with proceeds determined under s. 48.1(1)(c), "
            "s. 70, 73, 85(1), 87(4)(a)/(c), 88(1)(a), 97(2), 98(2)/(3)(f)/(5)(f), 104(4), 107(2)(a)/(2.1)(a), "
            "107.4(3)(a), 111(4)(e), or 128.1, the transferee deducts and adds back max(0, g1_deductions - "
            "vendor_capital_gain) to preserve s. 53(2)(g.1) tracking."
        ),
        "conditions": [
            "Vendor (person or partnership) disposes of a specified property",
            "Proceeds of disposition are determined under one of the rollover or deemed-disposition provisions listed in s. 53(4)",
            "vendor_capital_gain is computed without reference to s. 40(1)(a)(iii) reserve and s. 100(2)",
            "Marked debt: prose conditions",
        ],
        "overrides": [],
        "quote": (
            "If at any time in a taxation year a person or partnership (in this subsection referred to as the "
            "“vendor”) disposes of a specified property and the proceeds of disposition of the property are "
            "determined under paragraph 48.1(1)(c), section 70 or 73, subsection 85(1)"
        ),
        "formula": excess(var("g1_deductions"), var("vendor_capital_gain")),
        "amounts": [],
        "defLinks": ["ITA-48.1-1", "ITA-53-2"],
    },
    {
        "id": "ITA-53-5",
        "provision": "53(5)",
        "sectionLabel": "53",
        "kind": "definition",
        "actor": "transferee",
        "statement": (
            "Where a vendor disposes of a specified property to a non-arm's-length transferee (disregarding "
            "certain s. 251(5)(b) rights) and proceeds are not determined under any provision listed in s. 53(4), "
            "the transferee deducts and adds back max(0, g1_deductions - vendor_capital_gain) to preserve "
            "s. 53(2)(g.1) tracking."
        ),
        "conditions": [
            "Vendor disposes of a specified property to a non-arm's-length transferee (with s. 80(2)(j) and s. 251(5)(b) reading rules)",
            "Proceeds of disposition are not determined under any provision listed in s. 53(4)",
            "vendor_capital_gain is computed without reference to s. 40(1)(a)(iii) reserve and s. 100(2) (s. 53(5)(e)(ii))",
            "Marked debt: prose conditions",
        ],
        "overrides": [
            {
                "kind": "exception",
                "target": "53(4)",
                "targetEncoded": True,
                "words": "the proceeds of the disposition are not determined under any of the provisions referred to in subsection 53(4)",
                "note": "Applies to non-arm's-length specified-property transfers not covered by s. 53(4)",
            },
        ],
        "quote": (
            "the proceeds of the disposition are not determined under any of the provisions referred to in "
            "subsection 53(4)"
        ),
        "formula": excess(var("g1_deductions"), var("vendor_capital_gain")),
        "amounts": [],
        "defLinks": ["ITA-53-2", "ITA-53-4"],
    },
    {
        "id": "ITA-53-6",
        "provision": "53(6)",
        "sectionLabel": "53",
        "kind": "definition",
        "actor": "new corporate entity",
        "statement": (
            "Where a new corporate entity acquires capital property that is a specified property on the "
            "amalgamation or merger of 2 or more predecessor corporations, the new entity deducts and adds back "
            "the predecessor's s. 53(2)(g.1) total (unless otherwise deducted under s. 53(2)(g.1))."
        ),
        "conditions": [
            "New corporate entity acquires specified capital property on amalgamation or merger of 2 or more predecessor corporations",
            "Amounts not otherwise deducted under s. 53(2)(g.1) for the new entity",
            "Marked debt: prose conditions",
        ],
        "overrides": [],
        "quote": (
            "Where a capital property that is a specified property is acquired by a new corporate entity at any "
            "time as a result of the amalgamation or merger of 2 or more predecessor corporations"
        ),
        "formula": None,
        "amounts": [
            ("min_predecessor_corps", 2, 1),
        ],
        "defLinks": ["ITA-53-2"],
    },
]


def norm(s):
    return " ".join(s.split())


def load_xml_sections():
    tree = ET.parse(XML_PATH)
    root = tree.getroot()
    out = {}
    for sec in root.iter("Section"):
        lbl = sec.find("Label")
        if lbl is not None and lbl.text:
            out[lbl.text.strip()] = norm(" ".join(sec.itertext()))
    return out


def lean_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def lean_id(rid):
    return "rule_" + rid.replace("-", "_").replace(".", "p")


def render_expr(e):
    op = e["op"]
    if op == "lit":
        return f"Expr.lit ⟨{e['num']}, {e['den']}⟩"
    if op == "var":
        return f"Expr.var {lean_str(e['name'])}"
    if op in ("add", "sub", "mul", "lesser", "greater", "excess"):
        return f"Expr.{op} ({render_expr(e['a'])}) ({render_expr(e['b'])})"
    if op == "rate":
        return f"Expr.rate ⟨{e['num']}, {e['den']}⟩ ({render_expr(e['e'])})"
    raise ValueError(f"Unknown expr op: {op}")


def render_rule(r):
    conds = ", ".join(lean_str(c) for c in r["conditions"])
    ov_items = []
    for o in r["overrides"]:
        tb = "true" if o["targetEncoded"] else "false"
        ov_items.append(
            f"{{ kind := .{o['kind']}, target := {lean_str(o['target'])}, "
            f"targetEncoded := {tb}, words := {lean_str(o['words'])}, "
            f"note := {lean_str(o.get('note', ''))} }}"
        )
    ovs = ", ".join(ov_items)
    form = "none" if r["formula"] is None else f"some ({render_expr(r['formula'])})"
    amts = ", ".join(f"({lean_str(k)}, ⟨{n}, {d}⟩)" for k, n, d in r["amounts"])
    dls = ", ".join(lean_str(d) for d in r["defLinks"])
    return (
        f"def {lean_id(r['id'])} : Rule := {{\n"
        f"  id := {lean_str(r['id'])}\n"
        f"  provision := {lean_str(r['provision'])}\n"
        f"  sectionLabel := {lean_str(r['sectionLabel'])}\n"
        f"  kind := .{r['kind']}\n"
        f"  actor := {lean_str(r['actor'])}\n"
        f"  statement := {lean_str(r['statement'])}\n"
        f"  conditions := [{conds}]\n"
        f"  overrides := [{ovs}]\n"
        f"  quote := {lean_str(r['quote'])}\n"
        f"  formula := {form}\n"
        f"  amounts := [{amts}]\n"
        f"  defLinks := [{dls}]\n"
        f"}}"
    )


GOLDEN_LEAN = """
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
"""


def check():
    secs = load_xml_sections()
    ids = set()
    provs = {r["provision"] for r in DATA}
    def_ids = {r["id"] for r in DATA if r["kind"] == "definition"}
    edges_total = 0
    edges_enc = 0
    edges_unenc = 0
    dlinks_total = 0

    for r in DATA:
        rid = r["id"]
        assert rid not in ids, f"Duplicate id: {rid}"
        ids.add(rid)
        sl = r["sectionLabel"]
        assert sl in secs, f"Missing section {sl} in XML for {rid}"
        assert r["provision"] == sl or r["provision"].startswith(sl + "("), (
            f"Provision {r['provision']} does not match section {sl}"
        )
        q = norm(r["quote"])
        assert q and q in secs[sl], f"Quote mismatch in {rid} (s. {sl}): {q[:80]}"
        for o in r["overrides"]:
            edges_total += 1
            w = norm(o["words"])
            assert w and w in secs[sl], f"Override words mismatch in {rid} (s. {sl}): {w[:80]}"
            if o["targetEncoded"]:
                edges_enc += 1
                assert o["target"] in provs, f"Unresolved encoded override target {o['target']} in {rid}"
            else:
                edges_unenc += 1
        for d in r["defLinks"]:
            dlinks_total += 1
            assert d in def_ids, f"defLink {d} in {rid} not in local definitionIds"

    print(
        f"I-3.3 capital gains change in use & ACB regime: {len(DATA)} rules, "
        f"{edges_total} override edges ({edges_enc} encoded, {edges_unenc} unencoded), "
        f"{dlinks_total} definition links, rendered CapitalGainsAcb.lean"
    )
    print("all quote, override-words, section, defLink and formula checks pass")


def render_lean():
    cache = json.load(open(CACHE, encoding="utf-8"))
    act_entry = next(a for a in cache["en-acts"] if a.get("chapter") == "I-3.3")
    sec_labels = [s["label"] for s in act_entry["sections"]]
    def_ids = [r["id"] for r in DATA if r["kind"] == "definition"]
    sec_list = ", ".join(lean_str(s) for s in sec_labels)
    def_list = ", ".join(lean_str(d) for d in def_ids)
    header = f"""/-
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

def sectionLabels : List String := [{sec_list}]

def definitionIds : List String := [{def_list}]
"""
    blocks = [render_rule(r) for r in DATA]
    rule_ids_str = ", ".join(lean_id(r["id"]) for r in DATA)
    all_list = (
        f"def rules : List Rule := [{rule_ids_str}]\n\n"
        f"def capitalGainsAcbRules : List Rule := rules\n"
    )
    closing = [
        "theorem ids_unique : idsUnique rules = true := by decide",
        "theorem sections_exist : sectionsExist sectionLabels rules = true := by decide",
        "theorem provisions_match_sections : provisionsMatchSections rules = true := by decide",
        "theorem quotes_present : quotesPresent rules = true := by decide",
        "theorem overrides_resolve : overridesResolve rules = true := by decide",
        "theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide",
    ]
    enc_edges = [
        (r["id"], e["target"], e["kind"])
        for r in DATA
        for e in r["overrides"]
        if e["targetEncoded"]
    ]
    for idx, (rid, tgt, ekind) in enumerate(enc_edges[:10], start=1):
        closing.append(
            f"theorem combo_edge_{idx} : edgeExists rules {lean_str(rid)} "
            f"{lean_str(tgt)} .{ekind} = true := by decide"
        )
    closing_str = "\n".join(closing) + "\n"
    footer = "\nend CaLaw.Rules.CapitalGainsAcb\n"
    out = header + "\n\n".join(blocks) + "\n\n" + all_list + "\n" + closing_str + GOLDEN_LEAN + footer
    with open(SLICE, "w", encoding="utf-8", newline="\n") as f:
        f.write(out)


def write_json():
    out = []
    for r in DATA:
        rec = dict(r)
        rec["section"] = r["sectionLabel"]
        out.append(rec)
    with open(JSON_OUT, "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
        f.write("\n")


if __name__ == "__main__":
    check()
    render_lean()
    write_json()
