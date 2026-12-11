#!/usr/bin/env python3
"""Rules layer: Income Tax Act (I-3.3), block ita-capital-gains-definitions:
Capital gains: remaining definitions, s. 54.2 and s. 55
(Division B, Subdivision c: remaining active s. 54 definitions not in
ita-capital-gains-core, s. 54.2, and s. 55 dividend stripping and safe income).

Statement hash: stmt-4e9afa92 (Claim #650).
Depends on: ita-capital-gains-core (the 7 core s. 54 definitions — adjusted cost
base, capital property, listed personal property, personal-use property, principal
residence, proceeds of disposition, superficial loss — live in CaLaw/Rules/CapitalGains.lean
and are referenced rather than duplicated here).

Repealed tombstones carrying no rule:
- s. 54 "disposition" [Repealed, 2001, c. 17, s. 37]
- s. 54 "eligible capital property" [Repealed, 2016, c. 12, s. 17]

Design Plan v2 (Dec 10, 2026) marked debt:
- Stage: prose-encoded. Every prose condition in `conditions` is marked debt
  pending Stage 4a (`Cond` type) lifting under docs/design-plan.md.
- Formulas omitted due to `Expr` lacking general division: s. 55(1) `distribution`
  (`A * B / C`) and s. 55(1) `permitted exchange` (`(A * B / C) + D`).

Definition closure (named gaps):
- Encoded inside this block (13 definitions): s. 54 `exemption threshold`,
  `flow-through share class of property`, `fresh-start date`, `specified property`;
  s. 55(1) `distribution`, `permitted acquisition`, `permitted exchange`,
  `permitted redemption`, `qualified person`, `safe-income determination time`,
  `specified class`, `specified corporation`, `specified wholly-owned corporation`.
- Encoded in dependency `ita-capital-gains-core` (reused, not duplicated):
  s. 54 `adjusted cost base`, `capital property`, `proceeds of disposition`.
- Named external gaps outside the closure: s. 248(1) (`amount`, `capital gain`,
  `cost amount`, `designated stock exchange`, `disposition`, `personal trust`,
  `public corporation`, `registered charity`, `specified shareholder`,
  `subsidiary wholly-owned corporation`, `taxable Canadian property`,
  `taxable dividend`, `taxpayer`), s. 66(15) (`flow-through share`), s. 89(1)
  (`capital dividend account`, `paid-up capital`, `private corporation`),
  s. 110.6(1) (`qualified small business corporation share`, `share of the
  capital stock of a family farm or fishing corporation`), s. 251 (`arm's length`,
  `related persons`), s. 256 (`control`), and Income Tax Regulations ss. 5905(5.5)-(5.6).

Run: python3 tools/rules_ita-capital-gains-definitions.py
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
BLOCK = "ita-capital-gains-definitions"
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "CapitalGainsDefinitions.lean")
NAMESPACE = "CaLaw.Rules.CapitalGainsDefinitions"
EXPORT = os.path.join(ROOT, "results", f"{BLOCK}-rules.json")

VARS = {
    # s. 54 exemption threshold
    "ftsCostAndAcbTotal", "priorExemptedGains",
    # s. 55(2.2) stock dividend amount
    "pucIncrease", "stockDividendFmv",
    # s. 55(2.3)(a) stock dividend safe-income portion
    "stockDividendAmount", "safeIncome",
    # s. 55(2.5) adjusted FMV of share
    "shareFmvBefore", "dividendFmv",
    # s. 55(5)(b) non-private corp safe income
    "baseIncome", "capitalGains", "taxableCapitalGains",
    "capitalLosses", "allowableCapitalLosses",
    "preFeb2000Inclusion", "ecpMid2000", "badDebtMid2000",
    "ecpPostOct2000", "badDebtPostOct2000",
    # s. 55(5)(d) foreign affiliate safe income
    "taxFreeSurplusBalance", "affiliateSharesFmv",
    # s. 55(5)(f) separate taxable dividends
    "taxablePart",
}

KINDS = {
    "duty", "prohibition", "permission", "power", "definition",
    "penalty", "exemption", "applicationGate", "saving",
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
        "amounts": [list(a) for a in amounts],
        "defLinks": list(def_links),
    }


DATA = [
    # =========================================================================
    # SECTION 54 — Remaining active definitions not in ita-capital-gains-core
    # =========================================================================
    rule(
        "ITA-54-ET", "54", "54", "definition", "the Act",
        "The exemption threshold of a taxpayer at a particular time for a flow-through share class of property equals A minus B, where A is the total of (a) costs of post-fresh-start-date flow-through shares (excluding pre-March 22, 2011 obligations, computed without s. 66.3(3)) and (b) qualifying partnership-interest adjusted cost bases (computed without s. 53(1)(e)(vii.1) and s. 53(2)(c)(ii)(C)-(D) where over 50% of partnership asset FMV is flow-through share class property), and B is the total of prior lesser-of capital gains (other than s. 38.1(a)) and prior exemption thresholds.",
        conditions=(
            "at a particular time in respect of a flow-through share class of property",
            "for para. (a): flow-through share issued on or after fresh-start date and not obligated before March 22, 2011 under a flow-through share agreement",
            "for para. (b): partnership interest acquired on or after fresh-start date (excluding pre-August 16, 2011 written obligation) or capital contribution made on or after August 16, 2011, with subsequent s. 66(18) deemed outlay/expense and >50% of partnership asset FMV attributable to a flow-through share class of property",
        ),
        overrides=(
            edge("exception", "66.3(3)", "computed without reference to subsection 66.3(3)",
                 "Cost of flow-through shares in A(a) disregards s. 66.3(3) nil-cost deeming."),
            edge("exception", "53(1)(e)(vii.1) and 53(2)(c)(ii)(C)-(D)",
                 "computed as if subparagraph 53(1)(e)(vii.1) and clauses 53(2)(c)(ii)(C) and (D) did not apply",
                 "Partnership-interest ACB in A(b) disregards s. 53(1)(e)(vii.1) and s. 53(2)(c)(ii)(C)-(D)."),
            edge("exception", "38.1(a)", "other than a capital gain referred to in paragraph 38.1(a)",
                 "Capital gains under s. 38.1(a) are excluded from B(a)."),
        ),
        quote="exemption threshold, of a taxpayer at a particular time in respect of a flow-through share class of property, means the amount determined by the formula",
        formula=sub(var("ftsCostAndAcbTotal"), var("priorExemptedGains")),
        amounts=(("partnershipFtsThreshold", 1, 2),),
        def_links=("ITA-54-FTSCP", "ITA-54-FSD"),
    ),
    rule(
        "ITA-54-FTSCP", "54", "54", "definition", "the Act",
        "A flow-through share class of property is a group of properties consisting either of (a) shares of a class of a corporation's capital stock, rights to acquire such shares, or identical properties where any share of the class or right is at any time a flow-through share to any person, or (b) partnership interests where at any time more than 50% of the fair market value of the partnership's assets is attributable to property in a flow-through share class of property.",
        conditions=(
            "for para. (a): any share of the class or right to acquire a share of the class is at any time a flow-through share to any person",
            "for para. (b): at any time more than 50% of the fair market value of the partnership's assets is attributable to property included in a flow-through share class of property",
        ),
        quote="flow-through share class of property means a group of properties,",
        amounts=(("partnershipFtsThreshold", 1, 2),),
    ),
    rule(
        "ITA-54-FSD", "54", "54", "definition", "the Act",
        "The fresh-start date of a taxpayer at a particular time for a flow-through share class of property is (a) for a partnership interest, the later of August 16, 2011 and the last day before the particular time on which the taxpayer held an interest in the partnership, and (b) for any other property, the later of March 22, 2011 and the last day before the particular time on which the taxpayer disposed of all property in the flow-through share class of property.",
        conditions=(
            "at a particular time in respect of a flow-through share class of property",
        ),
        quote="fresh-start date, of a taxpayer at a particular time in respect of a flow-through share class of property, means",
        def_links=("ITA-54-FTSCP",),
    ),
    rule(
        "ITA-54-SP", "54", "54", "definition", "the Act",
        "Specified property of a taxpayer is capital property of the taxpayer that is (a) a share, (b) a capital interest in a trust, (c) an interest in a partnership, or (d) an option to acquire specified property of the taxpayer.",
        conditions=(
            "property is capital property of the taxpayer",
        ),
        quote="specified property of a taxpayer is capital property of the taxpayer that is",
    ),

    # =========================================================================
    # SECTION 54.2 — Certain shares deemed to be capital property
    # =========================================================================
    rule(
        "ITA-54.2", "54.2", "54.2", "definition", "the Act",
        "Where any person disposes of property consisting of all or substantially all of the assets used in an active business carried on by that person to a corporation for consideration that includes shares of the corporation, those shares are deemed to be capital property of the person.",
        conditions=(
            "person disposed of property consisting of all or substantially all of the assets used in an active business carried on by that person",
            "disposition was to a corporation for consideration that included shares of the corporation",
        ),
        overrides=(
            edge("deeming", "capital property", "the shares shall be deemed to be capital property of the person",
                 "Deems consideration shares to be capital property (s. 54 definition in ita-capital-gains-core)."),
        ),
        quote="Where any person has disposed of property that consisted of all or substantially all of the assets used in an active business carried on by that person to a corporation for consideration that included shares of the corporation, the shares shall be deemed to be capital property of the person.",
    ),

    # =========================================================================
    # SECTION 55(1) — Definitions
    # =========================================================================
    rule(
        "ITA-55-1-DIST", "55(1)", "55", "definition", "the Act",
        "For section 55, a distribution is a direct or indirect transfer of property of a distributing corporation to one or more transferee corporations where, for each type of property owned immediately before the transfer, each transferee receives property of that type with FMV equal to or approximating A * B / C (type-property FMV times transferee's distributing-corporation share FMV divided by all issued distributing-corporation share FMV).",
        conditions=(
            "applies in section 55",
            "direct or indirect transfer of property of a distributing corporation to one or more transferee corporations",
            "for each type of property owned immediately before the transfer, each transferee receives property of that type with FMV equal to or approximating A * B / C (division omitted from typed Expr as named gap)",
        ),
        quote="distribution means a direct or indirect transfer of property of a corporation (referred to in this section as the “distributing corporation”) to one or more corporations (each of which is referred to in this section as a “transferee corporation”)",
    ),
    rule(
        "ITA-55-1-PA", "55(1)", "55", "definition", "the Act",
        "For section 55, a permitted acquisition in relation to a distribution by a distributing corporation is an acquisition of property by a person or partnership on or as part of (a) a distribution, or (b) a permitted exchange or permitted redemption in relation to a distribution by another distributing corporation.",
        conditions=(
            "applies in section 55 in relation to a distribution by a distributing corporation",
        ),
        quote="permitted acquisition, in relation to a distribution by a distributing corporation, means an acquisition of property by a person or partnership on, or as part of,",
        def_links=("ITA-55-1-DIST", "ITA-55-1-PE", "ITA-55-1-PR"),
    ),
    rule(
        "ITA-55-1-PE", "55(1)", "55", "definition", "the Act",
        "For section 55, a permitted exchange in relation to a distribution is either (a) a share-for-share exchange of the distributing corporation's shares to which s. 51(1) or 86(1) applies (or would apply if capital property) without an acquisition of control, or (b) a share exchange by participants for shares of an acquiror in contemplation of the distribution where only participants hold acquiror shares (excluding directors' qualifying shares) and either the acquiror owns all participants' distributing-corporation shares or each participant's acquiror share FMV equals or approximates (A * B / C) + D.",
        conditions=(
            "applies in section 55 in relation to a distribution by a distributing corporation",
            "for para. (a): no acquisition of control of the distributing corporation by any person or group of persons",
            "for para. (b): in contemplation of the distribution; only participants hold acquiror shares (other than directors' qualifying shares); and either (b)(ii) or (b)(iii) (formula (A * B / C) + D omitted from typed Expr as division gap)",
        ),
        overrides=(
            edge("exception", "acquisition of control", "other than an exchange that resulted in an acquisition of control of the distributing corporation",
                 "Excludes control-acquiring exchanges from para. (a)."),
        ),
        quote="permitted exchange, in relation to a distribution by a distributing corporation, means",
        def_links=("ITA-55-1-DIST", "ITA-55-1-SC"),
    ),
    rule(
        "ITA-55-1-PR", "55(1)", "55", "definition", "the Act",
        "For section 55, a permitted redemption in relation to a distribution is a redemption or purchase for cancellation of (a) all distributing-corporation shares owned immediately before the distribution by a transferee corporation, (b) all shares of a transferee corporation or its subsidiary wholly-owned corporation acquired by the distributing corporation as consideration for the transferred property, or (c) all distributing-corporation shares of a specified class issued at FMV cost (or exchanged therefor in contemplation of the distribution).",
        conditions=(
            "applies in section 55 in relation to a distribution by a distributing corporation",
            "for paras. (a) and (b): as part of the reorganization in which the distribution was made",
            "for para. (c): in contemplation of the distribution",
        ),
        quote="permitted redemption, in relation to a distribution by a distributing corporation, means",
        def_links=("ITA-55-1-DIST", "ITA-55-1-SC"),
    ),
    rule(
        "ITA-55-1-QP", "55(1)", "55", "definition", "the Act",
        "For section 55, a qualified person in relation to a distribution is a person or partnership dealing at arm's length with the distributing corporation throughout the series where all listed non-voting exchanged shares causing specified-shareholder status are exchanged under para. (a) of permitted exchange or amended into listed non-voting shares of a specified class with redemption entitlement capped at issue FMV plus unpaid dividends (other than an early-redemption premium).",
        conditions=(
            "applies in section 55 in relation to a distribution",
            "deals at arm's length with the distributing corporation at all times during the series",
            "conditions (a) through (f) of the definition are satisfied (listed on a designated stock exchange before and after, non-voting except on default, and redemption cap)",
        ),
        quote="qualified person, in relation to a distribution, means a person or partnership with whom the distributing corporation deals at arm’s length at all times during the course of the series of transactions or events that includes the distribution",
        def_links=("ITA-55-1-DIST", "ITA-55-1-PE", "ITA-55-1-SC"),
    ),
    rule(
        "ITA-55-1-SIDT", "55(1)", "55", "definition", "the Act",
        "For section 55, the safe-income determination time for a transaction, event, or series is the earlier of (a) immediately after the earliest disposition or increase in interest described in any of s. 55(3)(a)(i) to (v) resulting from the transaction, event, or series, and (b) immediately before the earliest time a dividend is paid as part of the transaction, event, or series.",
        conditions=(
            "applies in section 55 for a transaction or event or a series of transactions or events",
        ),
        quote="safe-income determination time for a transaction or event or a series of transactions or events means the time that is the earlier of",
    ),
    rule(
        "ITA-55-1-SC", "55(1)", "55", "definition", "the Act",
        "For section 55, a specified class is a class of shares of a distributing corporation where (a) paid-up capital immediately before the series was at least issue consideration FMV, (b) shares are not convertible or exchangeable except into specified-class or transferee shares, (c) redemption/cancellation entitlement does not exceed issue consideration FMV plus unpaid dividends (other than early-redemption premium), and (d) shares are non-voting for director elections except on default.",
        conditions=(
            "applies in section 55 to a class of shares of the capital stock of a distributing corporation",
            "paragraphs (a) through (d) are all satisfied",
        ),
        quote="specified class means a class of shares of the capital stock of a distributing corporation where",
        def_links=("ITA-55-1-DIST",),
    ),
    rule(
        "ITA-55-1-SCORP", "55(1)", "55", "definition", "the Act",
        "For section 55, a specified corporation in relation to a distribution is a public corporation or specified wholly-owned corporation of a public corporation whose shares are exchanged under a para. (b)(iii) permitted exchange with an acquiror, where neither it (to a non-acquiror) nor any acquiror makes a distribution after 1998 and within three years after the exchange; amalgamated corporations and s. 88(1) parents are deemed continuations for paras. (c) and (d).",
        conditions=(
            "applies in section 55 in relation to a distribution",
            "paragraphs (a) through (d) are satisfied (3-year post-exchange non-distribution restriction after 1998)",
        ),
        overrides=(
            edge("deeming", "continuation on amalgamation", "deemed to be the same corporation as, and a continuation of, each of the other corporations",
                 "Para. (e) continuation deeming for paras. (c) and (d)."),
            edge("deeming", "continuation on s. 88(1) winding-up", "the parent is deemed to be the same corporation as, and a continuation of, the subsidiary",
                 "Para. (f) continuation deeming for paras. (c) and (d)."),
        ),
        quote="specified corporation in relation to a distribution means a distributing corporation",
        amounts=(("noDistributionYears", 3, 1),),
        def_links=("ITA-55-1-DIST", "ITA-55-1-PE", "ITA-55-1-SWOC"),
    ),
    rule(
        "ITA-55-1-SWOC", "55(1)", "55", "definition", "the Act",
        "For section 55, a specified wholly-owned corporation of a public corporation is a corporation all of whose outstanding shares (other than directors' qualifying shares and shares of a specified class) are held by the public corporation, another specified wholly-owned corporation of it, or any combination thereof.",
        conditions=(
            "applies in section 55",
            "excludes directors' qualifying shares and shares of a specified class",
        ),
        quote="specified wholly-owned corporation of a public corporation means a corporation all of the outstanding shares of the capital stock of which (other than directors’ qualifying shares and shares of a specified class) are held by",
        def_links=("ITA-55-1-SC",),
    ),

    # =========================================================================
    # SECTION 55(2) to 55(2.5) — Dividend recharacterization & stock dividends
    # =========================================================================
    rule(
        "ITA-55-2", "55(2)", "55", "definition", "the Act",
        "Where s. 55(2) applies to a taxable dividend received by a dividend recipient, notwithstanding any other provision of the Act, the dividend (excluding any portion subject to Part IV tax not refunded as a consequence of a dividend paid in the s. 55(2.1) series) is deemed (a) not to be a dividend, (b) proceeds of disposition on a s. 84(2) or (3) redemption/acquisition/cancellation (except as otherwise included), and (c) otherwise a capital gain for the year of receipt.",
        conditions=(
            "subsection 55(2) applies under subsection 55(2.1) and is not excluded by subsection 55(3)",
            "excludes the portion of the dividend subject to Part IV tax not refunded as a consequence of a dividend payment that is part of the s. 55(2.1) series",
        ),
        overrides=(
            edge("notwithstanding", "this Act", "notwithstanding any other provision of this Act",
                 "Overrides ordinary dividend treatment across the Act."),
            edge("deeming", "not a dividend", "not to be a dividend received by the dividend recipient",
                 "Para. (a): deems the taxable dividend not to be a dividend."),
            edge("deeming", "proceeds of disposition", "to be proceeds of disposition of the share that is redeemed, acquired or cancelled",
                 "Para. (b): deems s. 84(2)/(3) redemption/acquisition/cancellation dividend to be proceeds of disposition."),
            edge("deeming", "capital gain", "to be a gain of the dividend recipient, for the year in which the dividend was received, from the disposition of a capital property",
                 "Para. (c): otherwise deems the dividend to be a capital gain for the year of receipt."),
        ),
        quote="If this subsection applies to a taxable dividend received by a dividend recipient, notwithstanding any other provision of this Act, the amount of the dividend",
    ),
    rule(
        "ITA-55-2.1", "55(2.1)", "55", "applicationGate", "the Act",
        "Subsection 55(2) applies to a taxable dividend received by a corporation resident in Canada as part of a transaction, event, or series if (a) the recipient is entitled to a deduction under s. 112(1), 112(2), or 138(6), (b) a purpose (or result for a s. 84(3) dividend) is a significant reduction in capital gain on any share, or (for non-s. 84(2)/(3) dividends on capital-property shares) a significant reduction in share FMV or significant increase in total cost amount of properties, and (c) the dividend exceeds safe income earned or realized after 1971 and before the safe-income determination time.",
        conditions=(
            "taxable dividend received by a corporation resident in Canada as part of a transaction, event, or series",
            "entitled to a deduction under subsection 112(1) or (2) or 138(6)",
            "purpose/result test in paragraph (2.1)(b)(i) or (ii) is met",
            "dividend amount exceeds safe income earned or realized after 1971 and before the safe-income determination time contributing to the capital gain on the share",
        ),
        overrides=(
            edge("subjectTo", "55(2)", "Subsection (2) applies to a taxable dividend received by a corporation resident in Canada",
                 "Application gate fixing when s. 55(2) recharacterization applies."),
        ),
        quote="Subsection (2) applies to a taxable dividend received by a corporation resident in Canada (in subsections (2) to (2.2) and (2.4) referred to as the dividend recipient) as part of a transaction or event or a series of transactions or events if",
        def_links=("ITA-55-1-SIDT",),
    ),
    rule(
        "ITA-55-2.2", "55(2.2)", "55", "definition", "the Act",
        "For applying ss. 55(2), (2.1), (2.3), and (2.4), the amount of a stock dividend and the recipient's entitlement to a s. 112(1), 112(2), or 138(6) deduction are determined as if para. (b) of the s. 248(1) definition of amount were the greater of (i) the paid-up capital increase and (ii) the fair market value of the stock-dividend shares at payment.",
        conditions=(
            "applies for the purpose of subsections (2), (2.1), (2.3) and (2.4)",
            "stock dividend paid by a corporation",
        ),
        overrides=(
            edge("deeming", "248(1) amount(b)", "are to be determined as if paragraph (b) of the definition amount in subsection 248(1) read as follows:",
                 "Modifies the s. 248(1) stock-dividend amount rule to use greater of PUC increase and FMV."),
        ),
        quote="For the purpose of applying subsections (2), (2.1), (2.3) and (2.4), the amount of a stock dividend and the dividend recipient’s entitlement to a deduction under subsection 112(1) or (2) or 138(6) in respect of the amount of that dividend are to be determined as if paragraph (b) of the definition amount in subsection 248(1) read as follows:",
        formula=greater(var("pucIncrease"), var("stockDividendFmv")),
    ),
    rule(
        "ITA-55-2.3-a", "55(2.3)(a)", "55", "definition", "the Act",
        "Where s. 55(2.3) applies to a stock dividend, the stock dividend is deemed for s. 55(2) to be a separate taxable dividend to the extent of the portion that does not exceed the safe income earned or realized after 1971 and before the safe-income determination time contributing to the share's capital gain (lesser of stock dividend amount and safe income).",
        conditions=(
            "subsection (2.3) applies under subsection (2.4)",
        ),
        overrides=(
            edge("deeming", "55(2)", "is deemed for the purpose of subsection (2) to be a separate taxable dividend",
                 "Splits off the safe-income portion of a high-FMV/low-PUC stock dividend."),
        ),
        quote="the amount of the stock dividend is deemed for the purpose of subsection (2) to be a separate taxable dividend to the extent of the portion of the amount that does not exceed the amount of the income earned or realized by any corporation",
        formula=lesser(var("stockDividendAmount"), var("safeIncome")),
        def_links=("ITA-55-1-SIDT",),
    ),
    rule(
        "ITA-55-2.3-b", "55(2.3)(b)", "55", "definition", "the Act",
        "Where s. 55(2.3) applies to a stock dividend, the separate taxable dividend deemed under s. 55(2.3)(a) is deemed to reduce the safe income earned or realized after 1971 and before the safe-income determination time contributing to the share's capital gain.",
        conditions=(
            "subsection (2.3) applies under subsection (2.4)",
        ),
        overrides=(
            edge("deeming", "safe income", "is deemed to reduce the amount of the income earned or realized by any corporation",
                 "Reduces available safe income by the separate taxable dividend in para. (a)."),
        ),
        quote="the amount of the separate taxable dividend referred to in paragraph (a) is deemed to reduce the amount of the income earned or realized by any corporation",
        def_links=("ITA-55-1-SIDT",),
    ),
    rule(
        "ITA-55-2.4", "55(2.4)", "55", "applicationGate", "the Act",
        "Subsection 55(2.3) applies to a stock dividend if (a) a dividend recipient holds a share on which it receives the stock dividend, (b) the FMV of the stock-dividend shares exceeds the paid-up capital increase, and (c) s. 55(2) would apply if s. 55(2.1) were read without paragraph (2.1)(c).",
        conditions=(
            "dividend recipient holds a share upon which it receives the stock dividend",
            "FMV of shares issued as stock dividend exceeds the PUC increase",
            "subsection (2) would apply if subsection (2.1) were read without paragraph (c)",
        ),
        overrides=(
            edge("subjectTo", "55(2.3)(a)", "Subsection (2.3) applies in respect of a stock dividend if",
                 "Application gate fixing when s. 55(2.3)(a) applies."),
            edge("subjectTo", "55(2.3)(b)", "Subsection (2.3) applies in respect of a stock dividend if",
                 "Application gate fixing when s. 55(2.3)(b) applies."),
        ),
        quote="Subsection (2.3) applies in respect of a stock dividend if",
    ),
    rule(
        "ITA-55-2.5", "55(2.5)", "55", "definition", "the Act",
        "For applying s. 55(2.1)(b)(ii)(A), whether a dividend causes a significant reduction in the FMV of any share is determined as if the share's pre-dividend FMV were increased by the excess, if any, of the dividend's FMV over the share's FMV.",
        conditions=(
            "applies for the purpose of clause (2.1)(b)(ii)(A)",
        ),
        overrides=(
            edge("deeming", "55(2.1)", "is to be determined as if the fair market value of the share, immediately before the dividend, was increased by an amount equal to the amount, if any, by which the fair market value of the dividend received on the share exceeds the fair market value of the share.",
                 "Deems pre-dividend share FMV up to dividend FMV when dividend FMV exceeds share FMV."),
        ),
        quote="For the purpose of applying clause (2.1)(b)(ii)(A), whether a dividend causes a significant reduction in the fair market value of any share is to be determined as if the fair market value of the share, immediately before the dividend, was increased by an amount equal to the amount, if any, by which the fair market value of the dividend received on the share exceeds the fair market value of the share.",
        formula=add(var("shareFmvBefore"), excess(var("dividendFmv"), var("shareFmvBefore"))),
    ),

    # =========================================================================
    # SECTION 55(3) to 55(3.5) — Exemptions & anti-avoidance denials
    # =========================================================================
    rule(
        "ITA-55-3-a", "55(3)(a)", "55", "exemption", "the Act",
        "Subsection 55(2) does not apply to a dividend received on a s. 84(2) or (3) share redemption, acquisition, or cancellation if, as part of the transaction, event, or series, none of the five unrelated-person triggering events in subparagraphs (3)(a)(i) to (v) occurred (non-FMV property disposition, significant direct-interest increase, disposition of dividend-payer or >10%-derived property, post-dividend disposition of dividend-recipient or >10%-derived property, or significant increase in direct interests in the dividend payer).",
        conditions=(
            "dividend received on a redemption, acquisition or cancellation of a share by the issuing corporation to which subsection 84(2) or (3) applies",
            "none of subparagraphs 55(3)(a)(i) to (v) occurred at any particular time as part of the transaction, event, or series",
        ),
        overrides=(
            edge("exception", "55(2)", "Subsection 55(2) does not apply to any dividend received by a corporation",
                 "Related-party reorganization exemption from s. 55(2)."),
        ),
        quote="Subsection 55(2) does not apply to any dividend received by a corporation",
        amounts=(("derivedFmvThreshold", 1, 10),),
        def_links=("ITA-55-3.01-a",),
    ),
    rule(
        "ITA-55-3-b", "55(3)(b)", "55", "exemption", "the Act",
        "Subsection 55(2) does not apply to a dividend received in the course of a butterfly reorganization in which a distributing corporation made a distribution to one or more transferee corporations and was wound up or all of its shares owned by each transferee were redeemed/cancelled (outside s. 51(1), 85(1), or 86(1)), and the dividend was received on a permitted redemption or on the winding-up.",
        conditions=(
            "received in the course of a reorganization meeting subparagraph (3)(b)(i)",
            "received on a permitted redemption in relation to the distribution or on the winding-up of the distributing corporation",
            "not denied by subsection 55(3.1)",
        ),
        overrides=(
            edge("exception", "55(2)", "Subsection 55(2) does not apply to any dividend received by a corporation",
                 "Butterfly reorganization exemption from s. 55(2), subject to denial in s. 55(3.1)."),
        ),
        quote="in the course of a reorganization in which",
        def_links=("ITA-55-1-DIST", "ITA-55-1-PR"),
    ),
    rule(
        "ITA-55-3.01-a", "55(3.01)(a)", "55", "definition", "the Act",
        "For paragraph 55(3)(a), an unrelated person means a person (other than the dividend recipient) not related to the dividend recipient, or a partnership any member of which (other than the dividend recipient) is not related to the dividend recipient.",
        conditions=(
            "applies for the purposes of paragraph 55(3)(a)",
        ),
        quote="an unrelated person means a person (other than the dividend recipient) to whom the dividend recipient is not related or a partnership any member of which (other than the dividend recipient) is not related to the dividend recipient;",
    ),
    rule(
        "ITA-55-3.01-bc", "55(3.01)(b)", "55", "definition", "the Act",
        "For paragraph 55(3)(a), an amalgamated corporation is deemed to be the same corporation as and a continuation of each predecessor corporation (para. (b)), and on a s. 88(1) winding-up the parent is deemed to be the same corporation as and a continuation of the subsidiary (para. (c)).",
        conditions=(
            "applies for the purposes of paragraph 55(3)(a)",
        ),
        overrides=(
            edge("deeming", "amalgamation continuation", "is deemed to be the same corporation as, and a continuation of, each of the other corporations",
                 "Para. (b): amalgamated corporation deemed continuation of each predecessor."),
            edge("deeming", "s. 88(1) winding-up continuation", "the parent is deemed to be the same corporation as, and a continuation of, the subsidiary",
                 "Para. (c): parent deemed continuation of subsidiary on s. 88(1) winding-up."),
        ),
        quote="a corporation that is formed by an amalgamation of 2 or more other corporations is deemed to be the same corporation as, and a continuation of, each of the other corporations;",
    ),
    rule(
        "ITA-55-3.01-d", "55(3.01)(d)", "55", "definition", "the Act",
        "For paragraph 55(3)(a), proceeds of disposition are determined without reference to subparagraph (j)(i) of the s. 54 definition of proceeds of disposition and without reference to section 93.",
        conditions=(
            "applies for the purposes of paragraph 55(3)(a)",
        ),
        overrides=(
            edge("exception", "54 proceeds of disposition(j)(i)", "subparagraph (j)(i) of the definition proceeds of disposition in section 54",
                 "Disregards s. 54 proceeds of disposition para. (j)(i) (encoded in ita-capital-gains-core)."),
            edge("exception", "93", "section 93",
                 "Disregards s. 93 stop-loss/election adjustments."),
        ),
        quote="proceeds of disposition are to be determined without reference to",
    ),
    rule(
        "ITA-55-3.01-e", "55(3.01)(e)", "55", "definition", "the Act",
        "For paragraph 55(3)(a), notwithstanding any other provision of the Act, a non-resident person who disposes of property whose gain or loss is not included in taxable income earned in Canada is deemed to have disposed of it for less than FMV unless the home country's income tax laws compute and recognize the gain or loss at not less than FMV.",
        conditions=(
            "applies for the purposes of paragraph 55(3)(a)",
            "non-resident disposes of property whose gain or loss is not included in taxable income earned in Canada",
            "unless foreign residence tax law computes and recognizes gain or loss at not less than FMV",
        ),
        overrides=(
            edge("notwithstanding", "this Act", "notwithstanding any other provision of this Act",
                 "Overrides other proceeds rules for non-resident dispositions."),
            edge("deeming", "proceeds less than FMV", "is deemed to have disposed of the property for proceeds of disposition that are less than its fair market value",
                 "Triggers s. 55(3)(a)(i) unless foreign FMV recognition applies."),
        ),
        quote="notwithstanding any other provision of this Act, where a non-resident person disposes of a property in a taxation year and the gain or loss from the disposition is not included in computing the person’s taxable income earned in Canada for the year, the person is deemed to have disposed of the property for proceeds of disposition that are less than its fair market value",
    ),
    rule(
        "ITA-55-3.01-fgh", "55(3.01)(f)", "55", "saving", "the Act",
        "For paragraph 55(3)(a), three carve-outs deem transactions not to be triggering events: (f) shares issued solely for money and redeemed/cancelled before the dividend are not a (3)(a)(ii) increase; (g) pre-dividend share dispositions/acquisitions within a related group where dividend payer and recipient remain related and commonly owned are not (3)(a)(i) or (ii) events; and (h) a s. 88(1) winding-up or s. 87(11) vertical amalgamation does not cause a significant increase in direct interests.",
        conditions=(
            "applies for the purposes of paragraph 55(3)(a)",
            "meets conditions of paragraph (f), (g), or (h)",
        ),
        overrides=(
            edge("deeming", "55(3)(a)(ii)", "is deemed not to be described in that subparagraph",
                 "Para. (f): money-only shares redeemed before dividend deemed not to trigger (3)(a)(ii)."),
            edge("deeming", "55(3)(a)(i) and (ii)", "is deemed not to be described in those subparagraphs",
                 "Para. (g): intra-group pre-dividend share dispositions/acquisitions deemed not to trigger (3)(a)(i) or (ii)."),
            edge("deeming", "55(3)(a)(ii) and (v)", "is deemed not to result in a significant increase in the total direct interest, or in the total of all direct interests, in the subsidiary or subsidiaries, as the case may be.",
                 "Para. (h): s. 88(1) winding-up or s. 87(11) vertical amalgamation deemed not to cause a significant direct-interest increase."),
        ),
        quote="a significant increase in the total direct interest in a corporation that would, but for this paragraph, be described in subparagraph (3)(a)(ii) is deemed not to be described in that subparagraph",
    ),
    rule(
        "ITA-55-3.02", "55(3.02)", "55", "definition", "the Act",
        "For the s. 55(1) definition of distribution, where the transfer is by a specified corporation to an acquiror described in the definition of specified corporation, references to 'each type of property' and 'property of that type' are read as 'property' (removing the three-type pro-rata requirement).",
        conditions=(
            "transfer is by a specified corporation to an acquiror described in the definition specified corporation in subsection (1)",
        ),
        overrides=(
            edge("deeming", "55(1)", "shall be read as",
                 "Relaxes the type-of-property test in s. 55(1) distribution for specified corporations."),
        ),
        quote="For the purposes of the definition distribution in subsection (1), where the transfer referred to in that definition is by a specified corporation to an acquiror described in the definition specified corporation in subsection (1)",
        def_links=("ITA-55-1-DIST", "ITA-55-1-SCORP"),
    ),
    rule(
        "ITA-55-3.1-a", "55(3.1)(a)", "55", "applicationGate", "the Act",
        "Notwithstanding s. 55(3), a dividend otherwise exempt under s. 55(3)(b) is not excluded from s. 55(2) if, in contemplation of and before a distribution (other than by a specified corporation), property became property of the distributing corporation, a controlled corporation, or a predecessor otherwise than through the permitted related-party amalgamations, butterfly reorganizations, intra-group dispositions, or cash/non-convertible-debt dispositions in subparagraphs (i) to (iv).",
        conditions=(
            "property became property of the distributing corporation, a controlled corporation, or a predecessor in contemplation of and before a distribution (other than by a specified corporation)",
            "not within subparagraphs (3.1)(a)(i) to (iv)",
        ),
        overrides=(
            edge("notwithstanding", "55(3)(b)", "Notwithstanding subsection 55(3)",
                 "Denies the s. 55(3)(b) butterfly exemption when pre-distribution property stuffing occurs."),
        ),
        quote="Notwithstanding subsection 55(3), a dividend to which subsection 55(2) would, but for paragraph 55(3)(b), apply is not excluded from the application of subsection 55(2) where",
        def_links=("ITA-55-1-DIST", "ITA-55-1-SCORP"),
    ),
    rule(
        "ITA-55-3.1-b", "55(3.1)(b)", "55", "applicationGate", "the Act",
        "Notwithstanding s. 55(3), a dividend otherwise exempt under s. 55(3)(b) is not excluded from s. 55(2) if the dividend was received as part of a series in which (i) a specified shareholder (other than a qualified person) disposed of distributing or transferee shares (or >=10%-derived property) acquired by an unrelated person or partnership outside a permitted acquisition/exchange/redemption, (ii) control of the distributing or transferee corporation was acquired outside a permitted acquisition/exchange/redemption, or (iii) distributing-corporation shares were acquired in contemplation of the distribution by specified persons.",
        conditions=(
            "dividend received as part of a series meeting subparagraph (3.1)(b)(i), (ii), or (iii)",
        ),
        overrides=(
            edge("notwithstanding", "55(3)(b)", "Notwithstanding subsection 55(3)",
                 "Denies the s. 55(3)(b) butterfly exemption on prohibited share dispositions, acquisitions of control, or pre-distribution share acquisitions."),
        ),
        quote="the dividend was received as part of a series of transactions or events in which",
        amounts=(("derivedFmvThreshold", 1, 10),),
        def_links=("ITA-55-1-DIST", "ITA-55-1-PA", "ITA-55-1-PE", "ITA-55-1-PR", "ITA-55-1-QP"),
    ),
    rule(
        "ITA-55-3.1-c", "55(3.1)(c)", "55", "applicationGate", "the Act",
        "Notwithstanding s. 55(3), a dividend received by a transferee corporation from a distributing corporation not related to it immediately after the reorganization is not excluded from s. 55(2) under s. 55(3)(b) if an unrelated person or partnership acquires (outside ordinary course, pre-distribution cash/debt sale, permitted acquisition, or related amalgamation) distributed or >10%-derived property totaling more than 10% of the FMV of all non-cash/debt property received by the transferee on the distribution.",
        conditions=(
            "dividend received by a transferee corporation from a distributing corporation not related to it immediately after the reorganization",
            "total acquisition-time FMV of prohibited property exceeds 10% of the distribution-time FMV of all non-money, non-indebtedness property received by the transferee on the distribution",
        ),
        overrides=(
            edge("notwithstanding", "55(3)(b)", "Notwithstanding subsection 55(3)",
                 "Denies the s. 55(3)(b) butterfly exemption on >10% post-butterfly sale of transferee property."),
        ),
        quote="the dividend was received by a transferee corporation from a distributing corporation that, immediately after the reorganization in the course of which a distribution was made and the dividend was received, was not related to the transferee corporation",
        amounts=(("propertySaleThreshold", 1, 10),),
        def_links=("ITA-55-1-DIST", "ITA-55-1-PA"),
    ),
    rule(
        "ITA-55-3.1-d", "55(3.1)(d)", "55", "applicationGate", "the Act",
        "Notwithstanding s. 55(3), a dividend received by a distributing corporation from a transferee corporation not related to it immediately after the reorganization is not excluded from s. 55(2) under s. 55(3)(b) if an unrelated person or partnership acquires (outside ordinary course, pre-distribution cash/debt sale, permitted acquisition, or related amalgamation) retained or >10%-derived property totaling more than 10% of the FMV of all non-cash/debt property retained by the distributing corporation on the distribution.",
        conditions=(
            "dividend received by a distributing corporation from a transferee corporation not related to it immediately after the reorganization",
            "total acquisition-time FMV of prohibited property exceeds 10% of the distribution-time FMV of all non-money, non-indebtedness property owned immediately before and retained by the distributing corporation",
        ),
        overrides=(
            edge("notwithstanding", "55(3)(b)", "Notwithstanding subsection 55(3)",
                 "Denies the s. 55(3)(b) butterfly exemption on >10% post-butterfly sale of distributing-corporation retained property."),
        ),
        quote="the dividend was received by a distributing corporation that, immediately after the reorganization in the course of which a distribution was made and the dividend was received, was not related to the transferee corporation that paid the dividend",
        amounts=(("propertySaleThreshold", 1, 10),),
        def_links=("ITA-55-1-DIST", "ITA-55-1-PA"),
    ),
    rule(
        "ITA-55-3.2-ab", "55(3.2)(a)", "55", "definition", "the Act",
        "For paragraph 55(3.1)(b), in determining whether a vendor is a specified shareholder, 'taxpayer' in s. 248(1) specified shareholder is read as 'person or partnership' (para. (a)), and an amalgamated corporation is deemed to be the same corporation as and a continuation of each predecessor corporation (para. (b)).",
        conditions=(
            "applies for the purpose of paragraph 55(3.1)(b)",
        ),
        overrides=(
            edge("deeming", "248(1) specified shareholder", "shall be read as",
                 "Extends specified-shareholder vendor test to partnerships."),
            edge("deeming", "amalgamation continuation", "shall be deemed to be the same corporation as, and a continuation of, each of the predecessor corporations",
                 "Para. (b) continuation deeming."),
        ),
        quote="in determining whether the vendor referred to in subparagraph 55(3.1)(b)(i) is at any time a specified shareholder of a transferee corporation or of a distributing corporation",
        def_links=("ITA-55-1-DIST",),
    ),
    rule(
        "ITA-55-3.2-c", "55(3.2)(c)", "55", "definition", "the Act",
        "For paragraph 55(3.1)(b), subject to paragraph 55(3.2)(d), each particular person who acquired a share of the capital stock of a distributing corporation in contemplation of a distribution is deemed unrelated to the transferor in respect of that acquisition unless the person acquired all the transferor's distributing-corporation shares or was related to the distributing corporation immediately after the reorganization.",
        conditions=(
            "applies for the purpose of paragraph 55(3.1)(b)",
            "unless subparagraph (c)(i) or (c)(ii) applies",
        ),
        overrides=(
            edge("subjectTo", "55(3.2)(d)", "subject to paragraph 55(3.2)(d)",
                 "Yields to the personal-trust beneficiary rule in s. 55(3.2)(d)."),
            edge("deeming", "related status", "shall be deemed, in respect of that acquisition, not to be related to the person from whom the particular person acquired the share",
                 "Deems pre-distribution share acquiror unrelated unless (i), (ii), or para. (d) applies."),
        ),
        quote="subject to paragraph 55(3.2)(d), each particular person who acquired a share of the capital stock of a distributing corporation in contemplation of a distribution by the distributing corporation shall be deemed, in respect of that acquisition, not to be related",
        def_links=("ITA-55-1-DIST",),
    ),
    rule(
        "ITA-55-3.2-d", "55(3.2)(d)", "55", "saving", "the Act",
        "For paragraph 55(3.1)(b), where a share is acquired by an individual from a personal trust in satisfaction of all or part of the individual's capital interest in the trust, the individual is deemed in respect of that acquisition to be related to the trust.",
        conditions=(
            "applies for the purpose of paragraph 55(3.1)(b)",
            "share acquired by an individual from a personal trust in satisfaction of all or part of the individual's capital interest in the trust",
        ),
        overrides=(
            edge("deeming", "related status", "the individual shall be deemed, in respect of that acquisition, to be related to the trust",
                 "Deems personal-trust beneficiary related to trust on capital-interest share distribution."),
        ),
        quote="where a share is acquired by an individual from a personal trust in satisfaction of all or a part of the individual’s capital interest in the trust, the individual shall be deemed, in respect of that acquisition, to be related to the trust;",
    ),
    rule(
        "ITA-55-3.2-e", "55(3.2)(e)", "55", "definition", "the Act",
        "For paragraph 55(3.1)(b), subject to paragraph 55(3.2)(f), where a share of a corporation is redeemed or cancelled (otherwise than on a share-only amalgamation), the corporation is deemed to have acquired the share at that time.",
        conditions=(
            "applies for the purpose of paragraph 55(3.1)(b)",
            "other than on an amalgamation where the only consideration is shares of the amalgamated corporation",
        ),
        overrides=(
            edge("subjectTo", "55(3.2)(f)", "subject to paragraph 55(3.2)(f)",
                 "Yields to the statutory-dissent carve-out in s. 55(3.2)(f)."),
            edge("deeming", "share acquisition", "the corporation shall be deemed to have acquired the share at that time",
                 "Deems redemption or cancellation to be a share acquisition by the corporation."),
        ),
        quote="subject to paragraph 55(3.2)(f), where at any time a share of the capital stock of a corporation is redeemed or cancelled",
    ),
    rule(
        "ITA-55-3.2-f", "55(3.2)(f)", "55", "saving", "the Act",
        "For paragraph 55(3.1)(b), where a share of a corporation is redeemed, acquired, or cancelled by the corporation pursuant to the exercise of a statutory right of dissent by the holder, the corporation is deemed not to have acquired the share.",
        conditions=(
            "applies for the purpose of paragraph 55(3.1)(b)",
            "redeemed, acquired, or cancelled pursuant to the exercise of a statutory right of dissent by the holder",
        ),
        overrides=(
            edge("deeming", "share acquisition", "the corporation shall be deemed not to have acquired the share",
                 "Carves out statutory-dissent redemptions/cancellations from s. 55(3.2)(e)."),
        ),
        quote="where a share of the capital stock of a corporation is redeemed, acquired or cancelled by the corporation pursuant to the exercise of a statutory right of dissent by the holder of the share, the corporation shall be deemed not to have acquired the share;",
    ),
    rule(
        "ITA-55-3.2-gh", "55(3.2)(g)", "55", "definition", "the Act",
        "For paragraph 55(3.1)(b), control is deemed not to have been acquired solely by incorporation or acquiring directors' qualifying shares (para. (g)); and each corporate shareholder that is a specified shareholder (other than a qualified person) of the distributing corporation during the series is deemed to be a transferee corporation (para. (h)).",
        conditions=(
            "applies for the purpose of paragraph 55(3.1)(b)",
        ),
        overrides=(
            edge("deeming", "acquisition of control", "control of a corporation shall be deemed not to have been acquired",
                 "Para. (g) carve-out for incorporation and directors' qualifying shares."),
            edge("deeming", "transferee corporation", "is deemed to be a transferee corporation in relation to the distributing corporation",
                 "Para. (h) deems corporate specified shareholders (other than qualified persons) to be transferee corporations."),
        ),
        quote="control of a corporation shall be deemed not to have been acquired by a person or group of persons where it is so acquired solely because of",
        def_links=("ITA-55-1-DIST", "ITA-55-1-QP"),
    ),
    rule(
        "ITA-55-3.3", "55(3.3)", "55", "definition", "the Act",
        "For subparagraph 55(3.1)(b)(i) and paragraph 55(3.2)(h), the reference in s. 248(1) specified shareholder to 'or of any other corporation that is related to the corporation' is read as requiring that the related corporation also have a significant direct or indirect interest in any issued shares of the corporation.",
        conditions=(
            "applies for the purposes of subparagraph 55(3.1)(b)(i) and paragraph 55(3.2)(h)",
        ),
        overrides=(
            edge("deeming", "248(1) specified shareholder", "shall be read as",
                 "Narrows the related-corporation limb of specified shareholder."),
        ),
        quote="In determining whether a person is a specified shareholder of a corporation for the purposes of subparagraph 55(3.1)(b)(i) and paragraph 55(3.2)(h)",
    ),
    rule(
        "ITA-55-3.4", "55(3.4)", "55", "definition", "the Act",
        "For the definition qualified person in s. 55(1), subparagraph 55(3.1)(b)(i), and paragraph 55(3.2)(h) as applied to 55(3.1)(b)(iii), the 10% share ownership threshold in s. 248(1) specified shareholder excludes shares of a specified class (within s. 55(1)).",
        conditions=(
            "applies for qualified person, subparagraph (3.1)(b)(i), and paragraph (3.2)(h) as applied to subparagraph (3.1)(b)(iii)",
        ),
        overrides=(
            edge("deeming", "248(1) specified shareholder", "is to be read as",
                 "Excludes specified-class shares from the 10% specified-shareholder threshold."),
        ),
        quote="In determining whether a person is a specified shareholder of a corporation for the purposes of the definition qualified person in subsection (1), subparagraph (3.1)(b)(i) and paragraph (3.2)(h) as it applies for the purpose of subparagraph (3.1)(b)(iii)",
        amounts=(("specifiedShareholderThreshold", 1, 10),),
        def_links=("ITA-55-1-QP", "ITA-55-1-SC"),
    ),
    rule(
        "ITA-55-3.5", "55(3.5)", "55", "definition", "the Act",
        "For paragraphs 55(3.1)(c) and (d), a corporation formed by an amalgamation of two or more corporations that were related to each other immediately before the amalgamation is deemed to be the same corporation as and a continuation of each predecessor corporation.",
        conditions=(
            "applies for the purposes of paragraphs (3.1)(c) and (d)",
            "predecessor corporations were related to each other immediately before the amalgamation",
        ),
        overrides=(
            edge("deeming", "amalgamation continuation", "is deemed to be the same corporation as, and a continuation of, each of the predecessor corporations",
                 "Preserves continuity on related-party amalgamations for the 10% property-sale tests."),
        ),
        quote="For the purposes of paragraphs (3.1)(c) and (d), a corporation formed by an amalgamation of two or more corporations (each of which is referred to in this subsection as a “predecessor corporation”) that were related to each other immediately before the amalgamation, is deemed to be the same corporation as, and a continuation of, each of the predecessor corporations.",
    ),

    # =========================================================================
    # SECTION 55(4) — Anti-avoidance: engineered relatedness or control
    # =========================================================================
    rule(
        "ITA-55-4", "55(4)", "55", "definition", "the Act",
        "For section 55, where one of the main purposes of one or more transactions or events was to cause two or more persons to be related or a corporation to control another corporation so that s. 55(2) would not apply to a dividend, those persons are deemed not to be related or the corporation is deemed not to control the other corporation.",
        conditions=(
            "applies for the purposes of section 55",
            "can reasonably be considered that one of the main purposes of one or more transactions or events was to cause relatedness or control so that subsection 55(2) would not apply to a dividend",
        ),
        overrides=(
            edge("deeming", "related / control", "those persons shall be deemed not to be related to each other or the corporation shall be deemed not to control the other corporation, as the case may be.",
                 "Anti-avoidance deeming nullifying engineered relatedness or control."),
        ),
        quote="For the purposes of this section, where it can reasonably be considered that one of the main purposes of one or more transactions or events was to cause 2 or more persons to be related to each other or to cause a corporation to control another corporation, so that subsection 55(2) would, but for this subsection, not apply to a dividend",
    ),

    # =========================================================================
    # SECTION 55(5) — Safe-income computation, relationship & separate-dividend rules
    # =========================================================================
    rule(
        "ITA-55-5-a", "55(5)(a)", "55", "definition", "the Act",
        "For section 55, where a s. 55(2) dividend is received as part of a transaction, event, or series, the portion of a capital gain attributable to any income expected to be earned or realized after the safe-income determination time is deemed to be attributable to anything other than income.",
        conditions=(
            "applies for the purposes of section 55",
            "dividend referred to in subsection 55(2) received as part of a transaction, event, or series",
        ),
        overrides=(
            edge("deeming", "capital gain attributable to other than income", "is deemed to be a portion of a capital gain attributable to anything other than income",
                 "Excludes post-safe-income-determination-time expected income from safe income."),
        ),
        quote="the portion of a capital gain attributable to any income expected to be earned or realized by a corporation after the safe-income determination time for the transaction, event or series is deemed to be a portion of a capital gain attributable to anything other than income;",
        def_links=("ITA-55-1-SIDT",),
    ),
    rule(
        "ITA-55-5-b", "55(5)(b)", "55", "definition", "the Act",
        "For section 55, the income earned or realized by a corporation for a period throughout which it was resident in Canada and not a private corporation is deemed to be the total of (i) its income otherwise determined without s. 37.1 or 1952 Act s. 20(1)(gg), (ii) net non-taxable capital gains over non-allowable capital losses, (iii) pre-Feb 28, 2000 inclusions, (iv) 1/2 of Feb 28–Oct 17, 2000 s. 14(1)(b) inclusions over the s. 20(4.2) bad-debt adjustment (V + W), and (v) post-Oct 17, 2000 s. 14(1)(b) inclusions over the s. 20(4.2) bad-debt adjustment (X + Y).",
        conditions=(
            "applies for the purposes of section 55",
            "corporation resident in Canada and not a private corporation throughout the period",
        ),
        overrides=(
            edge("deeming", "income earned or realized", "shall be deemed to be the total of",
                 "Deems safe-income computation for non-private Canadian-resident corporations."),
        ),
        quote="the income earned or realized by a corporation for a period throughout which it was resident in Canada and not a private corporation shall be deemed to be the total of",
        formula=add(
            add(
                add(
                    add(
                        var("baseIncome"),
                        excess(
                            excess(var("capitalGains"), var("taxableCapitalGains")),
                            excess(var("capitalLosses"), var("allowableCapitalLosses")),
                        ),
                    ),
                    var("preFeb2000Inclusion"),
                ),
                excess(rate("1/2", var("ecpMid2000")), var("badDebtMid2000")),
            ),
            excess(var("ecpPostOct2000"), var("badDebtPostOct2000")),
        ),
        amounts=(("mid2000EcpFraction", 1, 2), ("badDebtBFraction", 1, 3)),
    ),
    rule(
        "ITA-55-5-c", "55(5)(c)", "55", "definition", "the Act",
        "For section 55, the income earned or realized by a corporation for a period throughout which it was a private corporation is deemed to be its income otherwise determined assuming (i) no deductions under s. 37.1 (pre-1995) or 1952 Act s. 20(1)(gg), and (ii) any amount deductible under s. 113 and included in the capital dividend account under para. (h) of s. 89(1) was not included in income.",
        conditions=(
            "applies for the purposes of section 55",
            "corporation was a private corporation throughout the period",
        ),
        overrides=(
            edge("deeming", "income earned or realized", "is deemed to be its income for the period otherwise determined on the assumption that",
                 "Deems safe-income computation for private corporations."),
        ),
        quote="the income earned or realized by a corporation for a period throughout which it was a private corporation is deemed to be its income for the period otherwise determined on the assumption that",
    ),
    rule(
        "ITA-55-5-d", "55(5)(d)", "55", "definition", "the Act",
        "For section 55, the income earned or realized by a foreign affiliate for a period ending when it was a foreign affiliate of another corporation is deemed to be the lesser of (i) its tax-free surplus balance under Regulations s. 5905(5.5) (read without s. 5905(5.6)) and (ii) the fair market value at that time of all its issued and outstanding shares.",
        conditions=(
            "applies for the purposes of section 55",
            "period ending at a time when the affiliate was a foreign affiliate of another corporation",
        ),
        overrides=(
            edge("deeming", "income earned or realized", "is deemed to be the lesser of",
                 "Caps foreign-affiliate safe income at the lesser of tax-free surplus balance and total share FMV."),
            edge("exception", "ITR 5905(5.6)", "if the Income Tax Regulations were read without reference to their subsection 5905(5.6)",
                 "Disregards Income Tax Regulations s. 5905(5.6) when computing tax-free surplus balance."),
        ),
        quote="the income earned or realized by a corporation (referred to in this paragraph as the “affiliate”) for a period ending at a time when the affiliate was a foreign affiliate of another corporation is deemed to be the lesser of",
        formula=lesser(var("taxFreeSurplusBalance"), var("affiliateSharesFmv")),
    ),
    rule(
        "ITA-55-5-e", "55(5)(e)", "55", "definition", "the Act",
        "For section 55, in determining relatedness, specified-shareholder status, and acquisition of control: (i) siblings are deemed unrelated and at arm's length except for dividends involving a qualified small business corporation or family farm/fishing corporation under s. 110.6(1); (ii) a person related to every non-charity beneficiary of a trust is deemed related to the trust (and a person is deemed related to themselves); (iii) a trust and a person are otherwise deemed unrelated unless s. 55(3.2)(d), s. 55(5)(e)(ii), or trust control applies; and (iv) the Act is read without s. 251(3) and s. 251(5)(b).",
        conditions=(
            "applies for the purposes of section 55 in determining relatedness, specified-shareholder status, and acquisition of control",
        ),
        overrides=(
            edge("deeming", "sibling arm's length", "a person shall be deemed to be dealing with another person at arm’s length and not to be related to the other person if the person is the brother or sister of the other person",
                 "Subpara. (i): deems siblings unrelated except for QSBC / family farm or fishing corporation shares."),
            edge("deeming", "trust-beneficiary relatedness", "the person and the trust shall be deemed to be related at that time to each other and, for this purpose, a person shall be deemed to be related to himself, herself or itself",
                 "Subpara. (ii): deems person related to all non-charity beneficiaries to be related to the trust (and self)."),
            edge("deeming", "trust non-relatedness", "a trust and a person shall be deemed not to be related to each other",
                 "Subpara. (iii): default deeming that trust and person are unrelated unless s. 55(3.2)(d), s. 55(5)(e)(ii), or trust control applies."),
            edge("exception", "251(3)", "this Act shall be read without reference to subsection 251(3) and paragraph 251(5)(b)",
                 "Subpara. (iv): disregards s. 251(3) for section 55."),
            edge("exception", "251(5)(b)", "paragraph 251(5)(b)",
                 "Subpara. (iv): disregards s. 251(5)(b) option/right deeming for section 55."),
        ),
        quote="in determining whether 2 or more persons are related to each other, in determining whether a person is at any time a specified shareholder of a corporation and in determining whether control of a corporation has been acquired by a person or group of persons,",
    ),
    rule(
        "ITA-55-5-f-i", "55(5)(f)(i)", "55", "definition", "the Act",
        "For section 55, unless s. 55(2.3) applies, where a corporation receives a dividend with a taxable part as part of a transaction, event, or series, a portion equal to the lesser of (A) the taxable part and (B) the safe income earned or realized after 1971 and before the safe-income determination time contributing to the share's capital gain is deemed to be a separate taxable dividend.",
        conditions=(
            "applies for the purposes of section 55 unless subsection (2.3) applies",
            "corporation received a dividend any portion of which is a taxable dividend as part of a transaction, event, or series",
        ),
        overrides=(
            edge("subjectTo", "55(2.3)(a)", "unless subsection (2.3) applies",
                 "Yields to the stock-dividend separate-dividend rule in s. 55(2.3)."),
            edge("deeming", "separate taxable dividend", "a portion of the dividend is deemed to be a separate taxable dividend equal to the lesser of",
                 "Automatic safe-income carving into a separate taxable dividend."),
        ),
        quote="unless subsection (2.3) applies, if a corporation has received a dividend any portion of which is a taxable dividend (such a portion referred to as the taxable part in this paragraph), as part of a transaction or event or series of transactions or events",
        formula=lesser(var("taxablePart"), var("safeIncome")),
        def_links=("ITA-55-1-SIDT",),
    ),
    rule(
        "ITA-55-5-f-ii", "55(5)(f)(ii)", "55", "definition", "the Act",
        "For section 55, unless s. 55(2.3) applies, the amount, if any, by which the taxable part of the dividend exceeds the safe-income separate taxable dividend under s. 55(5)(f)(i) is deemed to be a separate taxable dividend.",
        conditions=(
            "applies for the purposes of section 55 unless subsection (2.3) applies",
            "corporation received a dividend any portion of which is a taxable dividend as part of a transaction, event, or series",
        ),
        overrides=(
            edge("subjectTo", "55(2.3)(a)", "unless subsection (2.3) applies",
                 "Yields to the stock-dividend separate-dividend rule in s. 55(2.3)."),
            edge("deeming", "separate taxable dividend", "is deemed to be a separate taxable dividend.",
                 "Isolates the excess over safe income as a separate taxable dividend subject to s. 55(2)."),
        ),
        quote="the amount, if any, by which the taxable part exceeds the portion referred to in subparagraph (i) is deemed to be a separate taxable dividend.",
        formula=excess(var("taxablePart"), lesser(var("taxablePart"), var("safeIncome"))),
    ),

    # =========================================================================
    # SECTION 55(6) — Unlisted reorganization shares deemed listed
    # =========================================================================
    rule(
        "ITA-55-6", "55(6)", "55", "saving", "the Act",
        "A reorganization share issued by a public corporation in exchange for an old listed non-TCP share and exchanged for a new listed share in a para. (b)(iii) permitted exchange during a s. 55(3)(b) butterfly reorganization is deemed, for s. 116(6) and the s. 248(1) definition of taxable Canadian property, to be listed on a designated stock exchange.",
        conditions=(
            "dividend to which subsection (2) does not apply because of paragraph (3)(b) is received in the course of a reorganization",
            "reorganization share issued by public corporation for old share and exchanged for new share in a para. (b)(iii) permitted exchange",
            "immediately before the exchange, old share is listed on a designated stock exchange and is not taxable Canadian property of the taxpayer",
            "new share is listed on a designated stock exchange",
        ),
        overrides=(
            edge("deeming", "116(6)", "is deemed, for the purposes of subsection 116(6) and the definition taxable Canadian property in subsection 248(1), to be listed on a designated stock exchange",
                 "Preserves listed-share exclusion for temporary unlisted butterfly reorganization shares."),
        ),
        quote="A share (in this subsection referred to as the “reorganization share”) is deemed, for the purposes of subsection 116(6) and the definition taxable Canadian property in subsection 248(1), to be listed on a designated stock exchange if",
        def_links=("ITA-55-1-PE",),
    ),
]

COMBOS = [
    ("ITA-55-2.1", "55(2)", "subjectTo"),
    ("ITA-55-2.4", "55(2.3)(a)", "subjectTo"),
    ("ITA-55-2.4", "55(2.3)(b)", "subjectTo"),
    ("ITA-55-3-a", "55(2)", "exception"),
    ("ITA-55-3-b", "55(2)", "exception"),
    ("ITA-55-3.1-a", "55(3)(b)", "notwithstanding"),
    ("ITA-55-3.1-b", "55(3)(b)", "notwithstanding"),
    ("ITA-55-3.1-c", "55(3)(b)", "notwithstanding"),
    ("ITA-55-3.1-d", "55(3)(b)", "notwithstanding"),
    ("ITA-55-3.2-c", "55(3.2)(d)", "subjectTo"),
    ("ITA-55-3.2-e", "55(3.2)(f)", "subjectTo"),
    ("ITA-55-5-f-i", "55(2.3)(a)", "subjectTo"),
    ("ITA-55-5-f-ii", "55(2.3)(a)", "subjectTo"),
]

EVALUATOR = """
def evalRule (r : Rule) (env : List (String × Amount)) : Option Amount :=
  r.formula.map (evalExpr env)

def amountIs (o : Option Amount) (n : Int) (d : Nat) : Bool :=
  match o with
  | some a => amountEq a ⟨n, d⟩
  | none => false
"""

GOLDEN = [
    # Golden 1: s. 54 exemption threshold (A = $100,000, B = $35,000 => $65,000)
    ("golden_exemption_threshold_positive",
     'amountIs (evalRule ita54Et [("ftsCostAndAcbTotal", Amount.ofInt 100000), ("priorExemptedGains", Amount.ofInt 35000)]) 65000 1 = true'),
    # Golden 2: s. 55(2.2) stock dividend amount (PUC $1, FMV $500,000 => $500,000)
    ("golden_stock_dividend_high_fmv",
     'amountIs (evalRule ita5522 [("pucIncrease", Amount.ofInt 1), ("stockDividendFmv", Amount.ofInt 500000)]) 500000 1 = true'),
    # Golden 3: s. 55(2.2) stock dividend amount (PUC $120,000, FMV $80,000 => $120,000)
    ("golden_stock_dividend_high_puc",
     'amountIs (evalRule ita5522 [("pucIncrease", Amount.ofInt 120000), ("stockDividendFmv", Amount.ofInt 80000)]) 120000 1 = true'),
    # Golden 4: s. 55(2.3)(a) stock dividend safe-income carve-out ($500,000 dividend, $180,000 safe income => $180,000)
    ("golden_stock_dividend_safe_income_cap",
     'amountIs (evalRule ita5523A [("stockDividendAmount", Amount.ofInt 500000), ("safeIncome", Amount.ofInt 180000)]) 180000 1 = true'),
    # Golden 5: s. 55(2.5) adjusted FMV when dividend FMV exceeds share FMV (share $100, div $250 => $250)
    ("golden_fmv_adjustment_excess",
     'amountIs (evalRule ita5525 [("shareFmvBefore", Amount.ofInt 100), ("dividendFmv", Amount.ofInt 250)]) 250 1 = true'),
    # Golden 6: s. 55(2.5) adjusted FMV when dividend FMV <= share FMV (share $400, div $150 => $400)
    ("golden_fmv_adjustment_no_excess",
     'amountIs (evalRule ita5525 [("shareFmvBefore", Amount.ofInt 400), ("dividendFmv", Amount.ofInt 150)]) 400 1 = true'),
    # Golden 7: s. 55(5)(d) foreign affiliate safe income (surplus $900,000, share FMV $600,000 => $600,000)
    ("golden_foreign_affiliate_fmv_cap",
     'amountIs (evalRule ita555D [("taxFreeSurplusBalance", Amount.ofInt 900000), ("affiliateSharesFmv", Amount.ofInt 600000)]) 600000 1 = true'),
    # Golden 8: s. 55(5)(b) non-private corp safe income worked fact pattern
    # baseIncome $1,000,000 + non-taxable CG ($200k - $100k = $100k) - non-allowable CL ($40k - $20k = $20k) => $80k
    # + preFeb2000 $10,000 + excess(1/2 * $60,000, $10,000) = $20,000 + excess($50,000, $15,000) = $35,000
    # Total = 1,000,000 + 80,000 + 10,000 + 20,000 + 35,000 = $1,145,000
    ("golden_non_private_safe_income",
     'amountIs (evalRule ita555B [("baseIncome", Amount.ofInt 1000000), ("capitalGains", Amount.ofInt 200000), ("taxableCapitalGains", Amount.ofInt 100000), ("capitalLosses", Amount.ofInt 40000), ("allowableCapitalLosses", Amount.ofInt 20000), ("preFeb2000Inclusion", Amount.ofInt 10000), ("ecpMid2000", Amount.ofInt 60000), ("badDebtMid2000", Amount.ofInt 10000), ("ecpPostOct2000", Amount.ofInt 50000), ("badDebtPostOct2000", Amount.ofInt 15000)]) 1145000 1 = true'),
]

INTERACTIONS = [
    # Worked fact pattern 1: $500,000 taxable dividend with $320,000 safe income splits cleanly under s. 55(5)(f)(i) & (ii) into $320,000 safe + $180,000 excess
    ("interaction_55_5_f_safe_part",
     'amountIs (evalRule ita555FI [("taxablePart", Amount.ofInt 500000), ("safeIncome", Amount.ofInt 320000)]) 320000 1 = true'),
    ("interaction_55_5_f_excess_part",
     'amountIs (evalRule ita555FIi [("taxablePart", Amount.ofInt 500000), ("safeIncome", Amount.ofInt 320000)]) 180000 1 = true'),
    # Worked fact pattern 2: $200,000 taxable dividend fully covered by $320,000 safe income => $200,000 safe + $0 excess
    ("interaction_55_5_f_fully_covered_safe",
     'amountIs (evalRule ita555FI [("taxablePart", Amount.ofInt 200000), ("safeIncome", Amount.ofInt 320000)]) 200000 1 = true'),
    ("interaction_55_5_f_fully_covered_excess",
     'amountIs (evalRule ita555FIi [("taxablePart", Amount.ofInt 200000), ("safeIncome", Amount.ofInt 320000)]) 0 1 = true'),
]


def section_texts(xml_path):
    """Extract normalized section text from <Body> only (ignoring RelatedProvisions)."""
    import xml.etree.ElementTree as ET
    tree = ET.parse(xml_path)
    root = tree.getroot()
    body = root.find("Body")
    out = {}
    for sec in body.iter("Section"):
        lbl_el = sec.find("Label")
        if lbl_el is None or not lbl_el.text:
            continue
        lbl = lbl_el.text.strip()
        if lbl not in out:
            out[lbl] = " ".join("".join(sec.itertext()).split())
    return out


def lean_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n") + '"'


def lean_name(rid):
    parts = re.split(r"[^A-Za-z0-9]+", rid)
    first = parts[0].lower()
    rest = [p[:1].upper() + p[1:].lower() if p else "" for p in parts[1:]]
    return first + "".join(rest)


def check_expr(e, rid, failures):
    if "lit" in e:
        return
    if "var" in e:
        if e["var"] not in VARS:
            failures.append(f"{rid}: unknown formula var {e['var']}")
        return
    if "rate" in e:
        r, sub_e = e["rate"]
        if not (isinstance(r, str) and re.fullmatch(r"-?\d+/\d+", r) and int(r.split("/")[1]) > 0):
            failures.append(f"{rid}: bad rate {r!r}")
        check_expr(sub_e, rid, failures)
        return
    for op in ("add", "sub", "mul", "excess", "lesser", "greater"):
        if op in e:
            a, b = e[op]
            check_expr(a, rid, failures)
            check_expr(b, rid, failures)
            return
    failures.append(f"{rid}: unknown expr {e!r}")


def render_expr(e):
    if "lit" in e:
        n = int(e["lit"])
        return f"Expr.lit (Amount.ofInt {n})"
    if "var" in e:
        return f"Expr.var {lean_str(e['var'])}"
    if "rate" in e:
        r, sub_e = e["rate"]
        num, den = r.split("/")
        return f"Expr.rate ⟨{int(num)}, {int(den)}⟩ ({render_expr(sub_e)})"
    for op in ("add", "sub", "mul", "excess", "lesser", "greater"):
        if op in e:
            a, b = e[op]
            return f"Expr.{op} ({render_expr(a)}) ({render_expr(b)})"
    raise ValueError(f"Unsupported expr: {e}")


def render(rules, labels, definition_ids, combos, path):
    lines = [
        f"-- Generated by tools/rules_{BLOCK}.py from its encoded rule data. Do not edit by hand.",
        "-- Income Tax Act (I-3.3): rules block ita-capital-gains-definitions,",
        "-- Capital gains: remaining definitions, s. 54.2 and s. 55 (dividend stripping and safe income).",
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
    formula_aliases = []
    for r in rules:
        if r["formula"] is not None:
            alias = "rule_" + re.sub(r"[^A-Za-z0-9]", "_", r["id"])
            formula_aliases.append(alias)
            lines.append(f"abbrev {alias} : Rule := {lean_name(r['id'])}")
    lines += ["", f"end {NAMESPACE}", ""]
    formula_names = [lean_name(r["id"]) for r in rules if r["formula"] is not None] + formula_aliases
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
    def_links = sum(len(r["defLinks"]) for r in rules)
    print(
        f"{CHAPTER} {BLOCK}: {len(rules)} rules ({len(definition_ids)} definitions, {formulas} formulas), "
        f"{len(edges)} override edges ({resolved} resolved inside the block, "
        f"{len(edges) - resolved} marked unencoded), {def_links} definition links, "
        f"{len(COMBOS)} combination theorems"
    )
    print("all quote, override-words, section, defLink and formula checks pass")


if __name__ == "__main__":
    main()
