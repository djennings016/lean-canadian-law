#!/usr/bin/env python3
# Drafter: Google Gemini (google/gemini-4-neon)
# Reader: Google Gemini (google/gemini-4-neon, blind bilingual second-reading subagent)
"""Rules layer: Excise Tax Act (E-15), block eta-admin-relief-penalties:
Part IX, Division VIII, Subdivision B (ss. 281-285.1) — extension of time
for returns (s. 281), waiving or cancelling interest and penalties (s. 281.1),
demand for return and failure penalties (ss. 282-284.01), reporting institution
penalties and waiver (s. 284.1), false statements or omissions penalty (s. 285),
electronic suppression of sales device penalties (s. 285.01), evasion by false
information/registration evidence (s. 285.02), section 325 avoidance planning
penalties (s. 285.03), and third-party civil penalties for false statements in
tax planning and participation (s. 285.1).

Block id: eta-admin-relief-penalties. Claim issue #1193 (Ref #883).
Statement hash: stmt-cb1b0747.
Source: E-15.xml (EN and FR), lims:pit-date 2026-10-29.

Inventory: 12 live sections in ss. 281-285.1 (0 repealed subsections),
yielding 57 live operative rules (20 local definitions split 1 per term
across ss. 285.01(1), 285.03(1), and 285.1(1), plus 37 operative rules).
10 rules carry typed Expr formulas for closed-form statutory penalties,
with golden theorems in EtaAdminReliefPenalties.lean and universal
algebraic proofs in EtaAdminReliefPenaltiesProperties.lean.

Run: python3 tools/rules_eta-admin-relief-penalties.py
Then: lake build CaLaw.Rules.EtaAdminReliefPenalties CaLaw.Rules.EtaAdminReliefPenaltiesProperties
"""

import html
import json
import os
import re
import sys
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "src-data", "cache.json")
XML_PATH = os.path.join(ROOT, "src-data", "laws-lois-xml", "eng", "acts", "E-15.xml")
CHAPTER = "E-15"
BLOCK = "eta-admin-relief-penalties"
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "EtaAdminReliefPenalties.lean")
NAMESPACE = "CaLaw.Rules.EtaAdminReliefPenalties"
EXPORT = os.path.join(ROOT, "results", f"{BLOCK}-rules.json")

KINDS = {
    "duty", "prohibition", "permission", "power", "definition",
    "penalty", "exemption", "applicationGate", "saving",
}
OKINDS = {
    "subjectTo", "notwithstanding", "forGreaterCertainty",
    "exception", "deeming",
}


def norm_text(s: str) -> str:
    s = html.unescape(s)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"\s+([.,;:])", r"\1", s)
    return s


def load_section_texts():
    tree = ET.parse(XML_PATH)
    root = tree.getroot()
    body = root.find("Body")
    texts = {}
    for sec in body.findall(".//Section"):
        lbl_el = sec.find("Label")
        if lbl_el is None or not lbl_el.text:
            continue
        lbl = lbl_el.text.strip()
        if lbl not in texts:
            texts[lbl] = norm_text(" ".join(sec.itertext()))
    return texts


def load_structural_labels():
    with open(CACHE, encoding="utf-8") as f:
        cache = json.load(f)
    for act in cache["en-acts"]:
        if act["chapter"] == CHAPTER:
            return {s["label"] for s in act["sections"]}
    raise RuntimeError(f"Chapter {CHAPTER} not found in cache.json")


def rule(
    rid, section, provision, kind, subject, statement,
    conditions=(), exceptions=(), amounts=(), overrides=(),
    quote="", def_links=(), formula=None,
):
    return {
        "id": rid,
        "section": section,
        "provision": provision,
        "kind": kind,
        "subject": subject,
        "statement": statement,
        "conditions": list(conditions),
        "exceptions": list(exceptions),
        "amounts": [list(a) for a in amounts],
        "overrides": [
            {"kind": k, "target": t, "words": w, "targetEncoded": False}
            for (k, t, w) in overrides
        ],
        "quote": quote,
        "defLinks": list(def_links),
        "formula": formula,
    }


# Lean Expr strings for typed formulas
F_283 = "Expr.lit ⟨250, 1⟩"
F_284 = "Expr.lit ⟨100, 1⟩"
F_284_1_1 = (
    'Expr.lesser (Expr.lit ⟨1000, 1⟩) '
    '(Expr.rate ⟨1, 100⟩ '
    '(Expr.add (Expr.excess (Expr.var "actualAmount") (Expr.var "reportedAmount")) '
    '(Expr.excess (Expr.var "reportedAmount") (Expr.var "actualAmount"))))'
)
F_284_1_2 = (
    'Expr.lesser (Expr.lit ⟨1000, 1⟩) '
    '(Expr.rate ⟨1, 100⟩ '
    '(Expr.add (Expr.var "divIITaxCollectibleOrCollected") (Expr.var "divVItcClaimed")))'
)
F_285 = (
    'Expr.greater (Expr.lit ⟨250, 1⟩) '
    '(Expr.rate ⟨25, 100⟩ '
    '(Expr.add (Expr.add (Expr.sub (Expr.var "actualNetTax") (Expr.var "reportedNetTax")) '
    '(Expr.excess (Expr.var "actualTaxPayable") (Expr.var "reportedTaxPayable"))) '
    '(Expr.excess (Expr.var "reportedRebate") (Expr.var "actualRebate"))))'
)
F_285_02 = (
    'Expr.greater (Expr.lit ⟨250, 1⟩) '
    '(Expr.rate ⟨50, 100⟩ (Expr.var "taxEvadedOrAttempted"))'
)
F_285_03_2 = (
    'Expr.lesser (Expr.rate ⟨50, 100⟩ (Expr.var "avoidedLiabilityAmount")) '
    '(Expr.add (Expr.lit ⟨100000, 1⟩) (Expr.var "grossEntitlements"))'
)
F_285_1_3 = 'Expr.greater (Expr.lit ⟨1000, 1⟩) (Expr.var "grossEntitlements")'
F_285_1_5 = (
    'Expr.greater (Expr.lit ⟨1000, 1⟩) '
    '(Expr.lesser (Expr.add (Expr.lit ⟨100000, 1⟩) (Expr.var "grossCompensation")) '
    '(Expr.rate ⟨50, 100⟩ '
    '(Expr.add (Expr.add (Expr.sub (Expr.var "actualNetTax") (Expr.var "nonFalseNetTax")) '
    '(Expr.excess (Expr.var "actualTaxPayable") (Expr.var "nonFalseTaxPayable"))) '
    '(Expr.excess (Expr.var "nonFalseRebate") (Expr.var "actualRebate")))))'
)
F_285_1_14 = 'Expr.greater (Expr.var "totalSub2Penalties") (Expr.var "totalSub4Penalties")'


DATA = [
    # --- s. 281: Extension for returns ---
    rule(
        "ARP-281-1", "281", "281(1)", "power",
        "Minister",
        "May at any time extend in writing the time for filing a return, or providing information, under Part IX.",
        quote="The Minister may at any time extend in writing the time for filing a return, or providing information, under this Part.",
    ),
    rule(
        "ARP-281-2", "281", "281(2)", "applicationGate",
        "person granted an extension under subsection 281(1)",
        "If the Minister extends the time for filing a return or providing information: (a) the return shall be filed or information provided within the extended time; (b) any tax or net tax payable required to be reported in the return shall be paid or remitted within the extended time; (c) interest under s. 280 is calculated as though the tax or net tax were required to be paid on or before the day the extended time expires; and (d) any penalty under s. 280.1 is calculated as though the return were required to be filed on or before the day the extended time expires.",
        conditions=[
            "The Minister extends the time within which a return of a person is to be filed or information is to be provided by a person",
        ],
        overrides=[
            ("deeming", "280", "calculated as though the tax or net tax were required to be paid on or before the day on which the extended time expires"),
            ("deeming", "280.1", "calculated as though the return were required to be filed on or before the day on which the extended time expires"),
        ],
        quote="If the Minister extends the time within which a return of a person is to be filed or information is to be provided by a person, (a) the return shall be filed, or information shall be provided, within the time as so extended; (b) any tax or net tax payable that the person is required to report in the return shall be paid or remitted within the time so extended; (c) any interest payable under section 280 on any tax or net tax payable that the person is required to report in the return shall be calculated as though the tax or net tax were required to be paid on or before the day on which the extended time expires; and (d) any penalty payable under section 280.1 in respect of the return shall be calculated as though the return were required to be filed on or before the day on which the extended time expires.",
    ),

    # --- s. 281.1: Waiving or cancelling interest and penalties ---
    rule(
        "ARP-281.1-1", "281.1", "281.1(1)", "power",
        "Minister",
        "May, on or before the day that is 10 calendar years after the end of a reporting period of a person, or on application by the person on or before that day, waive or cancel interest payable by the person under s. 280 on an amount required to be remitted or paid under Part IX in respect of the reporting period.",
        conditions=[
            "Exercised on or before 10 calendar years after the end of the reporting period, or on application by the person on or before that day",
        ],
        quote="The Minister may, on or before the day that is 10 calendar years after the end of a reporting period of a person, or on application by the person on or before that day, waive or cancel interest payable by the person under section 280 on an amount that is required to be remitted or paid by the person under this Part in respect of the reporting period.",
    ),
    rule(
        "ARP-281.1-2", "281.1", "281.1(2)", "power",
        "Minister",
        "May, on or before 10 calendar years after the end of a reporting period of a person, or on application by the person on or before that day, waive or cancel all or any portion of (a) any penalty that became payable under s. 280 before April 1, 2007 in respect of the reporting period; and (b) any penalty payable under s. 280.1, 280.11, or 284.01 in respect of a return for the reporting period.",
        conditions=[
            "Exercised on or before 10 calendar years after the end of the reporting period, or on application by the person on or before that day",
        ],
        quote="The Minister may, on or before the day that is 10 calendar years after the end of a reporting period of a person, or on application by the person on or before that day, waive or cancel all or any portion of any (a) penalty that became payable by the person under section 280 before April 1, 2007, in respect of the reporting period; and (b) penalty payable by the person under section 280.1, 280.11 or 284.01 in respect of a return for the reporting period.",
    ),

    # --- ss. 282-284.01: Demand for return & information failure penalties ---
    rule(
        "ARP-282", "282", "282", "power",
        "Minister",
        "May, on demand sent by the Minister, require any person to file, within any reasonable time stipulated in the demand, a return under Part IX for any period or transaction designated in the demand.",
        quote="The Minister may, on demand sent by the Minister, require any person to file, within any reasonable time stipulated in the demand, a return under this Part for any period or transaction designated in the demand.",
    ),
    rule(
        "ARP-283", "283", "283", "penalty",
        "every person who fails to file a return when required pursuant to a demand issued under section 282",
        "Liable to a penalty equal to $250.",
        conditions=[
            "The person fails to file a return when required pursuant to a demand issued under section 282",
        ],
        amounts=[("demandFailurePenalty", 250, 1)],
        formula=F_283,
        quote="Every person who fails to file a return when required pursuant to a demand issued under section 282 is liable to a penalty equal to $250.",
    ),
    rule(
        "ARP-284", "284", "284", "penalty",
        "every person who fails to provide any information or document when and as required under Part IX or its regulations",
        "Except where the Minister waives the penalty, liable to a penalty of $100 for every failure, unless in the case of information required in respect of another person a reasonable effort was made by the person to obtain the information.",
        conditions=[
            "The person fails to provide any information or document when and as required under Part IX or under a regulation made under Part IX",
        ],
        exceptions=[
            "The Minister waives the penalty",
            "In the case of information required in respect of another person, a reasonable effort was made by the person to obtain the information",
        ],
        amounts=[("infoFailurePenaltyPerFailure", 100, 1)],
        formula=F_284,
        quote="Every person who fails to provide any information or document when and as required under this Part or under a regulation made under this Part is, except where the Minister waives the penalty, liable to a penalty of $100 for every failure unless, in the case of information required in respect of another person, a reasonable effort was made by the person to obtain the information.",
    ),
    rule(
        "ARP-284.01", "284.01", "284.01", "penalty",
        "every person that fails to report or misstates a prescribed amount or prescribed information in a prescribed return",
        "In addition to any other penalty under Part IX, liable to pay a penalty equal to an amount determined in prescribed manner for each failure to report a prescribed amount or provide prescribed information as and when required in a prescribed return, or for each misstatement thereof.",
        conditions=[
            "The person fails to report an amount prescribed by regulation, or to provide information prescribed by regulation, as and when required in a prescribed return, OR misstates such an amount or information in such a return",
        ],
        quote="Every person that fails to report an amount prescribed by regulation, or to provide information prescribed by regulation, as and when required in a return prescribed by regulation, or that misstates such an amount or such information in such a return, is liable to pay a penalty, in addition to any other penalty under this Part, equal to an amount determined in prescribed manner for each such failure or misstatement by the person.",
    ),

    # --- s. 284.1: Reporting institution penalties ---
    rule(
        "ARP-284.1-1", "284.1", "284.1(1)", "penalty",
        "reporting institution that fails to report or misstates an actual amount in a s. 273.2(3) information return without due diligence",
        "In addition to any other penalty under Part IX, liable for each failure or misstatement of an actual amount (other than one for which a reasonable estimate is allowed under s. 273.2(5)) to a penalty equal to the lesser of $1,000 and 1% of the absolute value of the difference between the actual amount and (a) zero if not reported, or (b) the reported amount if misstated.",
        conditions=[
            "Reporting institution fails to report an actual amount when and as required in a subsection 273.2(3) information return, or misstates it",
            "Does not exercise due diligence in attempting to report the actual amount",
        ],
        exceptions=[
            "An actual amount for which the reporting institution is allowed to provide a reasonable estimate pursuant to subsection 273.2(5)",
        ],
        overrides=[
            ("exception", "273.2(5)", "other than an actual amount for which the reporting institution is allowed to provide a reasonable estimate pursuant to subsection 273.2(5)"),
        ],
        amounts=[("maxPenaltyPerFailure", 1000, 1), ("penaltyRate", 1, 100)],
        formula=F_284_1_1,
        quote="In addition to any other penalty under this Part, every reporting institution that fails to report an actual amount (other than an actual amount for which the reporting institution is allowed to provide a reasonable estimate pursuant to subsection 273.2(5)) when and as required in an information return required to be filed under subsection 273.2(3), or that misstates such an actual amount in the information return, and that does not exercise due diligence in attempting to report the actual amount is liable to a penalty, for each such failure or misstatement, equal to the lesser of $1,000 and 1% of the absolute value of the difference between the actual amount and (a) if the reporting institution failed to report the actual amount when and as required, zero; or (b) if the reporting institution misstated the actual amount, the amount reported by the reporting institution in the information return.",
    ),
    rule(
        "ARP-284.1-2", "284.1", "284.1(2)", "penalty",
        "reporting institution that fails to provide a reasonable estimate in a s. 273.2(3) information return without due diligence",
        "In addition to any other penalty under Part IX, liable for each failure to provide a reasonable estimate (for a non-actual amount or an actual amount under s. 273.2(5)) in a s. 273.2(3) information return for a fiscal year, without due diligence, to a penalty equal to the lesser of $1,000 and 1% of the total of (a) all amounts collectible or collected as or on account of Division II tax in a reporting period in the fiscal year, and (b) all amounts claimed as input tax credits in a Division V return for a reporting period in the fiscal year.",
        conditions=[
            "Reporting institution fails to provide a reasonable estimate for a non-actual amount or an actual amount allowed under subsection 273.2(5) in a subsection 273.2(3) information return for a fiscal year",
            "Does not exercise due diligence in attempting to report such a reasonable estimate",
        ],
        amounts=[("maxPenaltyPerFailure", 1000, 1), ("penaltyRate", 1, 100)],
        formula=F_284_1_2,
        quote="In addition to any other penalty under this Part, every reporting institution that fails to provide a reasonable estimate for an amount that is not an actual amount, or for an actual amount for which the reporting institution is allowed to provide a reasonable estimate pursuant to subsection 273.2(5), when and as required in an information return required to be filed under subsection 273.2(3) for a fiscal year and that does not exercise due diligence in attempting to report such a reasonable estimate is liable to a penalty, for each such failure, equal to the lesser of $1,000 and 1% of the total of (a) all amounts, each of which is an amount that became collectible by the reporting institution, or that was collected by the reporting institution, as or on account of tax under Division II in a reporting period in the fiscal year; and (b) all amounts, each of which is an amount that the reporting institution claimed as an input tax credit in a return under Division V filed by the reporting institution for a reporting period in the fiscal year.",
    ),
    rule(
        "ARP-284.1-3", "284.1", "284.1(3)", "power",
        "Minister",
        "May waive or cancel all or any portion of a penalty payable under s. 284.1.",
        quote="The Minister may waive or cancel all or any portion of a penalty payable under this section.",
    ),

    # --- s. 285: False statements or omissions ---
    rule(
        "ARP-285", "285", "285", "penalty",
        "every person who knowingly or under circumstances amounting to gross negligence makes, participates in, assents to, or acquiesces in a false statement or omission",
        "Liable to a penalty of the greater of $250 and 25% of the total of: (a) if relevant to net tax for a reporting period, A - B (actual net tax minus net tax determined from the return); (b) if relevant to tax payable, the excess (if any) of actual tax payable over tax payable determined from the return; and (c) if relevant to a Part IX rebate, the excess (if any) of the rebate determined from the return over the actual rebate payable.",
        conditions=[
            "The person knowingly, or under circumstances amounting to gross negligence, makes or participates in, assents to or acquiesces in the making of a false statement or omission in a return, application, form, certificate, statement, invoice or answer made in respect of a reporting period or transaction",
        ],
        amounts=[("minPenalty", 250, 1), ("penaltyRate", 25, 100)],
        formula=F_285,
        quote="Every person who knowingly, or under circumstances amounting to gross negligence, makes or participates in, assents to or acquiesces in the making of a false statement or omission in a return, application, form, certificate, statement, invoice or answer (each of which is in this section referred to as a “return”) made in respect of a reporting period or transaction is liable to a penalty of the greater of $250 and 25% of the total of (a) if the false statement or omission is relevant to the determination of the net tax of the person for a reporting period, the amount determined by the formula A - B where A is the net tax of the person for the period, and B is the amount that would be the net tax of the person for the period if the net tax were determined on the basis of the information provided in the return, (b) if the false statement or omission is relevant to the determination of an amount of tax payable by the person, the amount, if any, by which (i) that tax payable exceeds (ii) the amount that would be the tax payable by the person if the tax were determined on the basis of the information provided in the return, and (c) if the false statement or omission is relevant to the determination of a rebate under this Part, the amount, if any, by which (i) the amount that would be the rebate payable to the person if the rebate were determined on the basis of the information provided in the return exceeds (ii) the amount of the rebate payable to the person.",
    ),

    # --- s. 285.01: Electronic suppression of sales devices ---
    rule(
        "ARP-285.01-1-ECR", "285.01", "285.01(1)", "definition",
        "the Act",
        'Defines "electronic cash register" for s. 285.01 as a device that keeps a register or supporting documents through an electronic device or computer system designed to record transaction data or any other electronic point-of-sale system.',
        quote="electronic cash register means a device that keeps a register or supporting documents through the means of an electronic device or computer system designed to record transaction data or any other electronic point-of-sale system.",
    ),
    rule(
        "ARP-285.01-1-ESSD", "285.01", "285.01(1)", "definition",
        "the Act",
        'Defines "electronic suppression of sales device" for s. 285.01 as (a) a software program that falsifies records of electronic cash registers (including transaction data and reports), or (b) a hidden programming option (preinstalled or installed later) embedded in the operating system or hardwired into an electronic cash register that may create a virtual second till or eliminate/manipulate transaction records.',
        def_links=["ARP-285.01-1-ECR"],
        quote="electronic suppression of sales device means (a) a software program that falsifies the records of electronic cash registers, including transaction data and transaction reports; or (b) a hidden programming option, whether preinstalled or installed at a later time, embedded in the operating system of an electronic cash register or hardwired into the electronic cash register that (i) may be used to create a virtual second till, or (ii) may eliminate or manipulate transaction records, which may or may not be preserved in digital formats, in order to represent the actual or manipulated record of transactions in the electronic cash register.",
    ),
    rule(
        "ARP-285.01-2", "285.01", "285.01(2)", "penalty",
        "every person that uses, or knowingly or through neglect, carelessness or wilful default participates in, assents to or acquiesces in the use of, an electronic suppression of sales device or a similar device or software",
        "Liable to a penalty of (a) $5,000 unless para. (b) applies; or (b) $50,000 if the action occurs after the Minister has assessed a penalty payable by the person under s. 285.01 or s. 163.3 of the Income Tax Act.",
        conditions=[
            "The person uses, or knowingly or under circumstances attributable to neglect, carelessness or wilful default participates in, assents to or acquiesces in the use of, an electronic suppression of sales device or similar device or software in relation to records required to be kept under section 286",
        ],
        amounts=[("firstOffencePenalty", 5000, 1), ("repeatOffencePenalty", 50000, 1)],
        def_links=["ARP-285.01-1-ESSD"],
        quote="Every person that uses, or that knowingly, or under circumstances attributable to neglect, carelessness or wilful default, participates in, assents to or acquiesces in the use of, an electronic suppression of sales device or a similar device or software in relation to records that are required to be kept by any person under section 286 is liable to a penalty of (a) unless paragraph (b) applies, $5,000; or (b) $50,000 if the action of the person occurs after the Minister has assessed a penalty payable by the person under this section or section 163.3 of the Income Tax Act.",
    ),
    rule(
        "ARP-285.01-3", "285.01", "285.01(3)", "penalty",
        "every person that acquires or possesses an electronic suppression of sales device or a right in respect of one",
        "Liable to a penalty of (a) $5,000 unless para. (b) applies; or (b) $50,000 if the action occurs after the Minister has assessed a penalty payable by the person under s. 285.01 or s. 163.3 of the Income Tax Act.",
        conditions=[
            "The person acquires or possesses an electronic suppression of sales device (or a right in respect of one) that is, or is intended to be, capable of being used in relation to records required to be kept under section 286",
        ],
        amounts=[("firstOffencePenalty", 5000, 1), ("repeatOffencePenalty", 50000, 1)],
        def_links=["ARP-285.01-1-ESSD"],
        quote="Every person that acquires or possesses an electronic suppression of sales device or a right in respect of an electronic suppression of sales device that is, or is intended to be, capable of being used in relation to records that are required to be kept by any person under section 286 is liable to a penalty of (a) unless paragraph (b) applies, $5,000; or (b) $50,000 if the action of the person occurs after the Minister has assessed a penalty payable by the person under this section or section 163.3 of the Income Tax Act.",
    ),
    rule(
        "ARP-285.01-4", "285.01", "285.01(4)", "penalty",
        "every person that designs, develops, manufactures, possesses for sale, offers for sale, sells, transfers, makes available, or supplies installation/upgrade/maintenance services for an electronic suppression of sales device",
        "Liable to a penalty of (a) $10,000 unless para. (b) or (c) applies; (b) $50,000 (unless para. (c) applies) if the action occurs after assessment of a penalty under s. 285.01(2) or (3) or ITA s. 163.3(2) or (3); or (c) $100,000 if the action occurs after assessment of a penalty under s. 285.01(4) or ITA s. 163.3(4).",
        conditions=[
            "The person designs, develops, manufactures, possesses for sale, offers for sale, sells, transfers or otherwise makes available to another person, or supplies installation, upgrade or maintenance services for, an electronic suppression of sales device capable (or intended to be capable) of being used in relation to section 286 records",
        ],
        amounts=[("firstTierPenalty", 10000, 1), ("secondTierPenalty", 50000, 1), ("thirdTierPenalty", 100000, 1)],
        def_links=["ARP-285.01-1-ESSD"],
        quote="Every person that designs, develops, manufactures, possesses for sale, offers for sale, sells, transfers or otherwise makes available to another person, or that supplies installation, upgrade or maintenance services for, an electronic suppression of sales device that is, or is intended to be, capable of being used in relation to records that are required to be kept by any person under section 286 is liable to a penalty of (a) unless paragraph (b) or (c) applies, $10,000; (b) unless paragraph (c) applies, $50,000 if the action of the person occurs after the Minister has assessed a penalty payable by the person under subsection (2) or (3) or subsection 163.3(2) or (3) of the Income Tax Act; or (c) $100,000 if the action of the person occurs after the Minister has assessed a penalty payable by the person under this subsection or subsection 163.3(4) of the Income Tax Act.",
    ),
    rule(
        "ARP-285.01-5", "285.01", "285.01(5)", "prohibition",
        "Minister",
        "Despite s. 296, if at any time the Minister assesses a penalty payable by a person under s. 285.01, the Minister is not to assess, at or after that time, another penalty payable by the person under s. 285.01 in respect of an action of the person that occurred before that time.",
        conditions=[
            "The Minister assesses a penalty payable by a person under section 285.01 at any time",
        ],
        overrides=[
            ("notwithstanding", "296", "Despite section 296"),
        ],
        quote="Despite section 296, if at any time the Minister assesses a penalty payable by a person under this section, the Minister is not to assess, at or after that time, another penalty payable by the person under this section that is in respect of an action of the person that occurred before that time.",
    ),
    rule(
        "ARP-285.01-6", "285.01", "285.01(6)", "prohibition",
        "person assessed a penalty under section 285.01",
        "Except as otherwise provided in s. 285.01(7), a person does not have a defence in relation to a penalty assessed under s. 285.01 by reason that the person exercised due diligence to prevent the action from occurring.",
        exceptions=[
            "As otherwise provided in subsection 285.01(7)",
        ],
        overrides=[
            ("exception", "285.01(7)", "Except as otherwise provided in subsection (7)"),
        ],
        quote="Except as otherwise provided in subsection (7), a person does not have a defence in relation to a penalty assessed under this section by reason that the person exercised due diligence to prevent the action from occurring.",
    ),
    rule(
        "ARP-285.01-7", "285.01", "285.01(7)", "exemption",
        "person otherwise liable under subsection 285.01(3) or (4)",
        "Not liable for a penalty under s. 285.01(3) or (4) in respect of an action if the person exercised the degree of care, diligence and skill that a reasonably prudent person would have exercised in comparable circumstances to prevent the action from occurring.",
        conditions=[
            "The person exercised the degree of care, diligence and skill that a reasonably prudent person would have exercised in comparable circumstances to prevent the action from occurring",
        ],
        overrides=[
            ("exception", "285.01(3)", "not liable for a penalty under subsection (3) or (4)"),
            ("exception", "285.01(4)", "not liable for a penalty under subsection (3) or (4)"),
        ],
        quote="A person is not liable for a penalty under subsection (3) or (4) in respect of an action of the person if the person exercised the degree of care, diligence and skill that a reasonably prudent person would have exercised in comparable circumstances to prevent the action from occurring.",
    ),
    rule(
        "ARP-285.01-8", "285.01", "285.01(8)", "applicationGate",
        "vacated assessment of a penalty under section 285.01",
        "For the purposes of s. 285.01, if an assessment of a penalty under s. 285.01 is vacated, the penalty is deemed to have never been assessed.",
        conditions=[
            "An assessment of a penalty under section 285.01 is vacated",
        ],
        overrides=[
            ("deeming", "285.01(2)", "the penalty is deemed to have never been assessed"),
            ("deeming", "285.01(3)", "the penalty is deemed to have never been assessed"),
            ("deeming", "285.01(4)", "the penalty is deemed to have never been assessed"),
            ("deeming", "285.01(5)", "the penalty is deemed to have never been assessed"),
        ],
        quote="For the purposes of this section, if an assessment of a penalty under this section is vacated, the penalty is deemed to have never been assessed.",
    ),

    # --- s. 285.02: Evasion by false information / registration evidence ---
    rule(
        "ARP-285.02", "285.02", "285.02", "penalty",
        "recipient of a supply of property or a service that evades or attempts to evade Division II tax by false information or registration evidence",
        "In addition to any other penalty under Part IX, liable to pay a penalty equal to the greater of $250 and 50% of the amount of tax that has been evaded or attempted to be evaded.",
        conditions=[
            "Recipient evades or attempts to evade payment or collection of Division II tax in respect of the supply",
            "Done by providing false information to a person registered or required to be registered under Subdivision E of Division II, OR (if a consumer) by providing evidence that the recipient is registered under Subdivision D of Division V",
        ],
        amounts=[("minPenalty", 250, 1), ("penaltyRate", 50, 100)],
        formula=F_285_02,
        quote="In addition to any other penalty under this Part, the recipient of a supply of property or a service that evades or attempts to evade the payment or collection of tax payable by the recipient under Division II in respect of the supply by providing false information to a particular person that is registered or required to be registered under Subdivision E of Division II or, if the recipient is a consumer of the property or service, by providing to the particular person evidence that the recipient is registered under Subdivision D of Division V is liable to pay a penalty equal to the greater of $250 and 50% of the amount of tax that has been evaded or attempted to be evaded.",
    ),

    # --- s. 285.03: Section 325 avoidance planning ---
    rule(
        "ARP-285.03-1-GE", "285.03", "285.03(1)", "definition",
        "the Act",
        'Defines "gross entitlements" for s. 285.03 in respect of a planning activity of a person at any time as all amounts to which the person, or another person not dealing at arm’s length with the person, is entitled (before or after that time, absolutely or contingently) to receive or obtain in respect of the activity.',
        def_links=["ARP-285.03-1-PA"],
        quote="gross entitlements of a person at any time, in respect of a planning activity of the person, means all amounts to which the person, or another person not dealing at arm’s length with the person, is entitled, either before or after that time and either absolutely or contingently, to receive or obtain in respect of the activity.",
    ),
    rule(
        "ARP-285.03-1-PA", "285.03", "285.03(1)", "definition",
        "the Act",
        'Defines "planning activity" for s. 285.03 as having the same meaning as in s. 285.1(1).',
        def_links=["ARP-285.1-1-PA"],
        quote="planning activity has the same meaning as in subsection 285.1(1).",
    ),
    rule(
        "ARP-285.03-1-AP", "285.03", "285.03(1)", "definition",
        "the Act",
        'Defines "section 325 avoidance planning" for s. 285.03 as a planning activity in respect of a transaction or series of transactions that (a) is or is part of a section 325 avoidance transaction, and (b) has as one of its purposes to (i) reduce a transferee’s joint and several, or solidary, liability under s. 325 for an amount payable or remittable by a transferor (or that would be payable or remittable but for a transaction/series using an amount relevant to an arm’s-length person’s Part IX obligations/entitlements to provide a tax benefit for the transferor or transferee), or (ii) reduce the person or another person’s ability to pay any amount payable or remittable, or that may become payable or remittable, under Part IX.',
        def_links=["ARP-285.03-1-PA", "ARP-285.03-1-AT", "ARP-285.03-1-TB", "ARP-285.03-1-TX"],
        quote="section 325 avoidance planning, by a person, means a planning activity in respect of a transaction or series of transactions that meets the following conditions: (a) the transaction or series of transactions is, or is part of, a section 325 avoidance transaction; and (b) one of the purposes of the transaction or series of transactions is to (i) reduce a transferee’s joint and several, or solidary, liability under section 325 for an amount payable or remittable under this Part by a transferor or for an amount that would be payable or remittable by the transferor but for a transaction or series of transactions in which an amount, that is or may be relevant in determining any obligations or entitlements under this Part of a person that dealt at arm’s length with the transferor or transferee immediately before the transaction or series of transactions, is used directly or indirectly to provide a tax benefit for the transferor or transferee, or (ii) reduce the person or another person’s ability to pay any amount payable or remittable, or that may become payable or remittable, under this Part.",
    ),
    rule(
        "ARP-285.03-1-AT", "285.03", "285.03(1)", "definition",
        "the Act",
        'Defines "section 325 avoidance transaction" for s. 285.03 as a transaction or series of transactions where (a) the conditions in para. 325(5)(a) or (b) are met, or (b) if s. 325(5) applied, the amount under subpara. 325(5)(c)(ii) would exceed the amount under subpara. 325(5)(c)(i).',
        def_links=["ARP-285.03-1-TX"],
        quote="section 325 avoidance transaction means a transaction or series of transactions in respect of which (a) the conditions in paragraph 325(5)(a) or (b) are met; or (b) if subsection 325(5) applied to the transaction or series of transactions, the amount determined under subparagraph 325(5)(c)(ii) would exceed the amount determined under subparagraph 325(5)(c)(i).",
    ),
    rule(
        "ARP-285.03-1-TB", "285.03", "285.03(1)", "definition",
        "the Act",
        'Defines "tax benefit" for s. 285.03 as having the same meaning as in s. 285.1(1).',
        def_links=["ARP-285.1-1-TB"],
        quote="tax benefit has the same meaning as in subsection 285.1(1).",
    ),
    rule(
        "ARP-285.03-1-TX", "285.03", "285.03(1)", "definition",
        "the Act",
        'Defines "transaction" for s. 285.03 to include an arrangement or event.',
        quote="transaction includes an arrangement or event.",
    ),
    rule(
        "ARP-285.03-2", "285.03", "285.03(2)", "penalty",
        "every person that engages in, participates in, assents to, or acquiesces in section 325 avoidance planning knowingly or with gross negligence",
        "Liable to a penalty equal to the lesser of (a) 50% of the Part IX amount payable or remittable in respect of which joint and several or solidary liability was sought to be avoided, and (b) $100,000 plus the person's gross entitlements in respect of the planning at the time notice of assessment of the penalty is sent.",
        conditions=[
            "The person engages in, participates in, assents to or acquiesces in a planning activity",
            "The person knows, or would reasonably be expected to know but for circumstances amounting to gross negligence, that it is section 325 avoidance planning",
        ],
        amounts=[("avoidedLiabilityRate", 50, 100), ("fixedCapBase", 100000, 1)],
        def_links=["ARP-285.03-1-PA", "ARP-285.03-1-AP", "ARP-285.03-1-GE"],
        formula=F_285_03_2,
        quote="Every person that engages in, participates in, assents to or acquiesces in a planning activity that they know is section 325 avoidance planning, or would reasonably be expected to know is section 325 avoidance planning, but for circumstances amounting to gross negligence, is liable to a penalty equal to the lesser of (a) 50% of the amount payable or remittable under this Part in respect of which the joint and several, or solidary, liability was sought to be avoided through the planning, and (b) the total of $100,000 and the person’s gross entitlements in respect of the planning at the time at which the notice of assessment of the penalty is sent to the person in respect of the planning.",
    ),
    rule(
        "ARP-285.03-3", "285.03", "285.03(3)", "exemption",
        "person providing solely clerical or secretarial services",
        "Subsection 285.03(2) does not apply to a person solely because the person provided clerical services or secretarial services with respect to the planning.",
        conditions=[
            "The person's involvement with the planning consisted solely of providing clerical services or secretarial services",
        ],
        overrides=[
            ("exception", "285.03(2)", "Subsection (2) does not apply to a person solely because the person provided clerical services or secretarial services with respect to the planning"),
        ],
        quote="Subsection (2) does not apply to a person solely because the person provided clerical services or secretarial services with respect to the planning.",
    ),

    # --- s. 285.1: Third-party civil penalties ---
    rule(
        "ARP-285.1-1-CC", "285.1", "285.1(1)", "definition",
        "the Act",
        'Defines "culpable conduct" for s. 285.1 as conduct (act or failure to act) that (a) is tantamount to intentional conduct, (b) shows indifference as to whether Part IX is complied with, or (c) shows wilful, reckless or wanton disregard of the law.',
        quote="culpable conduct means conduct, whether an act or a failure to act, that (a) is tantamount to intentional conduct; (b) shows an indifference as to whether this Part is complied with; or (c) shows a wilful, reckless or wanton disregard of the law.",
    ),
    rule(
        "ARP-285.1-1-EN", "285.1", "285.1(1)", "definition",
        "the Act",
        'Defines "entity" for s. 285.1 to include an association, corporation, fund, joint venture, organization, partnership, syndicate, and trust.',
        quote="entity includes an association, a corporation, a fund, a joint venture, an organization, a partnership, a syndicate and a trust.",
    ),
    rule(
        "ARP-285.1-1-EA", "285.1", "285.1(1)", "definition",
        "the Act",
        'Defines "excluded activity" for s. 285.1 in respect of a false statement as (a) promoting or selling an arrangement, entity, plan, property or scheme where one of the main purposes for participation is to obtain a tax benefit, or (b) accepting consideration in respect of the promotion or sale of an arrangement.',
        def_links=["ARP-285.1-1-FS", "ARP-285.1-1-EN", "ARP-285.1-1-PR", "ARP-285.1-1-TB"],
        quote="excluded activity, in respect of a false statement, means the activity of (a) promoting or selling (whether as principal or agent or directly or indirectly) an arrangement, an entity, a plan, a property or a scheme (in this definition referred to as the “arrangement”) where it can reasonably be considered that one of the main purposes for a person’s participation in the arrangement is to obtain a tax benefit; or (b) accepting (whether as principal or agent or directly or indirectly) consideration in respect of the promotion or sale of an arrangement.",
    ),
    rule(
        "ARP-285.1-1-FS", "285.1", "285.1(1)", "definition",
        "the Act",
        'Defines "false statement" for s. 285.1 to include a statement that is misleading because of an omission from the statement.',
        quote="false statement includes a statement that is misleading because of an omission from the statement.",
    ),
    rule(
        "ARP-285.1-1-GC", "285.1", "285.1(1)", "definition",
        "the Act",
        'Defines "gross compensation" for s. 285.1 of a particular person at any time, in respect of a false statement that could be used by or on behalf of another person, as all amounts to which the person or a non-arm’s-length person is entitled (before or after that time, absolutely or contingently) to receive or obtain in respect of that statement.',
        def_links=["ARP-285.1-1-FS"],
        quote="gross compensation of a particular person at any time, in respect of a false statement that could be used by or on behalf of another person, means all amounts to which the particular person, or any person not dealing at arm’s length with the particular person, is entitled, either before or after that time and either absolutely or contingently, to receive or obtain in respect of that statement.",
    ),
    rule(
        "ARP-285.1-1-GE", "285.1", "285.1(1)", "definition",
        "the Act",
        'Defines "gross entitlements" for s. 285.1 of a person at any time, in respect of a planning activity or valuation activity, as all amounts to which the person or a non-arm’s-length person is entitled (before or after that time, absolutely or contingently) to receive or obtain in respect of the activity.',
        def_links=["ARP-285.1-1-PA", "ARP-285.1-1-VA"],
        quote="gross entitlements of a person at any time, in respect of a planning activity or a valuation activity of the person, means all amounts to which the person, or another person not dealing at arm’s length with the person, is entitled, either before or after that time and either absolutely or contingently, to receive or obtain in respect of the activity.",
    ),
    rule(
        "ARP-285.1-1-PT", "285.1", "285.1(1)", "definition",
        "the Act",
        'Defines "participate" for s. 285.1 to include (a) causing a subordinate to act or omit information, and (b) knowing of, and not making a reasonable attempt to prevent, participation by a subordinate in an act or omission of information.',
        def_links=["ARP-285.1-1-SB"],
        quote="participate includes (a) to cause a subordinate to act or to omit information; and (b) to know of, and to not make a reasonable attempt to prevent, the participation by a subordinate in an act or an omission of information.",
    ),
    rule(
        "ARP-285.1-1-PA", "285.1", "285.1(1)", "definition",
        "the Act",
        'Defines "planning activity" for s. 285.1 to include (a) organizing or creating, or assisting in organizing or creating, an arrangement, entity, plan or scheme, and (b) participating directly or indirectly in selling an interest in, or promoting, an arrangement, entity, plan, property or scheme.',
        def_links=["ARP-285.1-1-EN", "ARP-285.1-1-PT", "ARP-285.1-1-PR"],
        quote="planning activity includes (a) organizing or creating, or assisting in the organization or creation of, an arrangement, an entity, a plan or a scheme; and (b) participating, directly or indirectly, in the selling of an interest in, or in the promotion of, an arrangement, an entity, a plan, a property or a scheme.",
    ),
    rule(
        "ARP-285.1-1-PR", "285.1", "285.1(1)", "definition",
        "the Act",
        'Defines "property" for s. 285.1 as having the meaning assigned by s. 248(1) of the Income Tax Act.',
        quote="property has the meaning assigned by subsection 248(1) of the Income Tax Act.",
    ),
    rule(
        "ARP-285.1-1-SB", "285.1", "285.1(1)", "definition",
        "the Act",
        'Defines "subordinate" for s. 285.1 to include any other person over whose activities the particular person has direction, supervision or control (whether or not an employee), except that a person is not a subordinate of a partner solely because the particular person is a member of the partnership.',
        exceptions=[
            "If the particular person is a member of a partnership, the other person is not a subordinate solely because the particular person is a member of the partnership",
        ],
        quote="subordinate, in respect of a particular person, includes any other person over whose activities the particular person has direction, supervision or control whether or not the other person is an employee of the particular person or of another person, except that, if the particular person is a member of a partnership, the other person is not a subordinate of the particular person solely because the particular person is a member of the partnership.",
    ),
    rule(
        "ARP-285.1-1-TB", "285.1", "285.1(1)", "definition",
        "the Act",
        'Defines "tax benefit" for s. 285.1 as a reduction, avoidance or deferral of tax, net tax or other amount payable under Part IX or an increase in a refund or rebate under Part IX.',
        quote="tax benefit means a reduction, avoidance or deferral of tax, net tax or other amount payable under this Part or an increase in a refund or rebate under this Part.",
    ),
    rule(
        "ARP-285.1-1-VA", "285.1", "285.1(1)", "definition",
        "the Act",
        'Defines "valuation activity" for s. 285.1 as anything done by a person in determining the value of a property or a service.',
        def_links=["ARP-285.1-1-PR"],
        quote="valuation activity of a person means anything done by the person in determining the value of a property or a service.",
    ),
    rule(
        "ARP-285.1-2", "285.1", "285.1(2)", "penalty",
        "every person who makes, furnishes, participates in making, or causes another to make or furnish a false statement usable by another person for Part IX",
        "Liable to a penalty in respect of the false statement if the person knows, or would reasonably be expected to know but for circumstances amounting to culpable conduct, that it is a false statement that could be used by another person for a purpose of Part IX.",
        conditions=[
            "The person makes or furnishes, participates in the making of, or causes another person to make or furnish a statement",
            "The person knows, or would reasonably be expected to know but for culpable conduct, that it is a false statement that could be used by another person for a purpose of Part IX",
        ],
        def_links=["ARP-285.1-1-PT", "ARP-285.1-1-CC", "ARP-285.1-1-FS"],
        quote="Every person who makes or furnishes, participates in the making of or causes another person to make or furnish a statement that the person knows, or would reasonably be expected to know but for circumstances amounting to culpable conduct, is a false statement that could be used by another person (in subsections (6) and (15) referred to as the “other person”) for a purpose of this Part is liable to a penalty in respect of the false statement.",
    ),
    rule(
        "ARP-285.1-3", "285.1", "285.1(3)", "penalty",
        "person liable to a penalty under subsection 285.1(2)",
        "The penalty under s. 285.1(2) is (a) if the statement is made in the course of a planning activity or valuation activity, the greater of $1,000 and the person's total gross entitlements in respect of the planning and valuation activities at the time notice of assessment of the penalty is sent; and (b) in any other case, $1,000.",
        conditions=[
            "The person is liable to a penalty under subsection 285.1(2)",
            "Typed formula encodes paragraph (a) (greater of $1,000 and total planning/valuation gross entitlements); paragraph (b) applies in any other case as flat $1,000 (equivalent to grossEntitlements = 0)",
        ],
        amounts=[("minPenalty", 1000, 1)],
        def_links=["ARP-285.1-1-FS", "ARP-285.1-1-PA", "ARP-285.1-1-VA", "ARP-285.1-1-GE"],
        formula=F_285_1_3,
        quote="The penalty to which a person is liable under subsection (2) in respect of a false statement is (a) if the statement is made in the course of a planning activity or a valuation activity, the greater of $1,000 and the total of the person’s gross entitlements, at the time at which the notice of assessment of the penalty is sent to the person, in respect of the planning activity and the valuation activity; and (b) in any other case, $1,000.",
    ),
    rule(
        "ARP-285.1-4", "285.1", "285.1(4)", "penalty",
        "every person who makes, participates in, assents to or acquiesces in a false statement to, by, or on behalf of another person",
        "Liable to a penalty in respect of the false statement if the person knows, or would reasonably be expected to know but for circumstances amounting to culpable conduct, that it is a false statement that could be used by or on behalf of the other person for a purpose of Part IX.",
        conditions=[
            "The person makes, or participates in, assents to or acquiesces in the making of, a statement to, or by or on behalf of, another person",
            "The person knows, or would reasonably be expected to know but for culpable conduct, that it is a false statement that could be used by or on behalf of the other person for a purpose of Part IX",
        ],
        def_links=["ARP-285.1-1-PT", "ARP-285.1-1-CC", "ARP-285.1-1-FS"],
        quote="Every person who makes, or participates in, assents to or acquiesces in the making of, a statement to, or by or on behalf of, another person (in this subsection, subsections (5) and (6), paragraph (12)(c) and subsection (15) referred to as the “other person”) that the person knows, or would reasonably be expected to know but for circumstances amounting to culpable conduct, is a false statement that could be used by or on behalf of the other person for a purpose of this Part is liable to a penalty in respect of the false statement.",
    ),
    rule(
        "ARP-285.1-5", "285.1", "285.1(5)", "penalty",
        "person liable to a penalty under subsection 285.1(4)",
        "The penalty under s. 285.1(4) is the greater of (a) $1,000, and (b) the lesser of (i) $100,000 plus the person's gross compensation at the time notice of assessment is sent, and (ii) 50% of the total of (A) net tax difference A - B, (B) excess of actual tax payable over non-false tax payable, and (C) excess of non-false rebate over actual rebate payable.",
        conditions=[
            "The person is liable to a penalty under subsection 285.1(4)",
        ],
        amounts=[("minPenalty", 1000, 1), ("capBase", 100000, 1), ("understatementRate", 50, 100)],
        def_links=["ARP-285.1-1-FS", "ARP-285.1-1-GC"],
        formula=F_285_1_5,
        quote="The penalty to which a person is liable under subsection (4) in respect of a false statement is the greater of (a) $1,000, and (b) the lesser of (i) the total of $100,000 and the person’s gross compensation, at the time at which the notice of assessment of the penalty is sent to the person, in respect of the false statement that could be used by or on behalf of the other person, and (ii) 50% of the total of all amounts each of which is (A) if the false statement is relevant to the determination of net tax of the other person for a reporting period, the amount determined by the formula A - B where A is the net tax of the other person for the period, and B is the amount that would be the net tax of the other person for the period if the statement were not a false statement, (B) if the false statement is relevant to the determination of an amount of tax payable by the other person, the amount, if any, by which (I) that tax payable exceeds (II) the amount that would be the tax payable by the other person if the statement were not a false statement, and (C) if the false statement is relevant to the determination of a rebate under this Part, the amount, if any, by which (I) the amount that would be the rebate payable to the other person if the statement were not a false statement exceeds (II) the amount of the rebate payable to the other person.",
    ),
    rule(
        "ARP-285.1-6", "285.1", "285.1(6)", "saving",
        "advisor acting on behalf of the other person",
        "For the purposes of s. 285.1(2) and (4), an advisor who acts on behalf of the other person is not considered to have acted in circumstances amounting to culpable conduct solely because the advisor relied in good faith on information provided by or on behalf of the other person or, because of such reliance, failed to verify, investigate or correct the information.",
        conditions=[
            "The advisor acts on behalf of the other person and relied in good faith on information provided by or on behalf of the other person",
        ],
        def_links=["ARP-285.1-1-CC", "ARP-285.1-1-FS"],
        quote="For the purposes of subsections (2) and (4), a person (in this subsection and in subsection (7) referred to as the “advisor”) who acts on behalf of the other person is not considered to have acted in circumstances amounting to culpable conduct in respect of the false statement referred to in subsection (2) or (4) solely because the advisor relied, in good faith, on information provided to the advisor by or on behalf of the other person or, because of such reliance, failed to verify, investigate or correct the information.",
    ),
    rule(
        "ARP-285.1-7", "285.1", "285.1(7)", "applicationGate",
        "advisor acting in the course of an excluded activity",
        "Subsection 285.1(6) (good-faith reliance protection) does not apply in respect of a statement that an advisor makes, or participates in, assents to or acquiesces in the making of, in the course of an excluded activity.",
        conditions=[
            "The advisor makes, or participates in, assents to or acquiesces in the making of, the statement in the course of an excluded activity",
        ],
        overrides=[
            ("exception", "285.1(6)", "Subsection (6) does not apply in respect of a statement that an advisor makes, or participates in, assents to or acquiesces in the making of, in the course of an excluded activity"),
        ],
        def_links=["ARP-285.1-1-PT", "ARP-285.1-1-EA"],
        quote="Subsection (6) does not apply in respect of a statement that an advisor makes, or participates in, assents to or acquiesces in the making of, in the course of an excluded activity.",
    ),
    rule(
        "ARP-285.1-8", "285.1", "285.1(8)", "applicationGate",
        "two or more false statements in a particular arrangement or valuation activity",
        "For s. 285.1 (other than s. 285.1(4) and (5)): (a) two or more false statements made or furnished in the course of planning activities for a particular arrangement/entity/plan/property/scheme, or a valuation activity for a particular property/service, are deemed to be one false statement; and (b) for greater certainty, a particular arrangement/entity/plan/property/scheme includes one where a main purpose of participation or acquisition is to obtain a tax benefit.",
        conditions=[
            "A person makes, furnishes, participates in making, or causes another to make or furnish two or more false statements in the course of planning activities for a particular arrangement/entity/plan/property/scheme or a valuation activity for a particular property or service",
        ],
        exceptions=[
            "Subsections 285.1(4) and (5)",
        ],
        overrides=[
            ("exception", "285.1(4)", "other than subsections (4) and (5)"),
            ("exception", "285.1(5)", "other than subsections (4) and (5)"),
            ("deeming", "285.1(2)", "the false statements are deemed to be one false statement"),
            ("deeming", "285.1(3)", "the false statements are deemed to be one false statement"),
            ("forGreaterCertainty", "285.1(8)", "for greater certainty, a particular arrangement, entity, plan, property or scheme includes an arrangement, an entity, a plan, a property or a scheme in respect of which one of the main purposes for a person’s participation in the arrangement, entity, plan or scheme, or a person’s acquisition of the property, is to obtain a tax benefit"),
        ],
        def_links=["ARP-285.1-1-PT", "ARP-285.1-1-FS", "ARP-285.1-1-PA", "ARP-285.1-1-EN", "ARP-285.1-1-PR", "ARP-285.1-1-VA", "ARP-285.1-1-TB"],
        quote="For the purpose of applying this section (other than subsections (4) and (5)), (a) where a person makes or furnishes, participates in the making of or causes another person to make or furnish two or more false statements, the false statements are deemed to be one false statement if the statements are made or furnished in the course of (i) one or more planning activities that are in respect of a particular arrangement, entity, plan, property or scheme, or (ii) a valuation activity that is in respect of a particular property or service; and (b) for greater certainty, a particular arrangement, entity, plan, property or scheme includes an arrangement, an entity, a plan, a property or a scheme in respect of which one of the main purposes for a person’s participation in the arrangement, entity, plan or scheme, or a person’s acquisition of the property, is to obtain a tax benefit.",
    ),
    rule(
        "ARP-285.1-9", "285.1", "285.1(9)", "exemption",
        "person providing solely clerical (other than bookkeeping) or secretarial services",
        "For the purposes of s. 285.1, a person is not considered to have made, furnished, participated in, assented to, or acquiesced in a false statement solely because the person provided clerical services (other than bookkeeping services) or secretarial services with respect to the statement.",
        conditions=[
            "The person's involvement consisted solely of providing clerical services (other than bookkeeping services) or secretarial services with respect to the statement",
        ],
        exceptions=[
            "Bookkeeping services",
        ],
        def_links=["ARP-285.1-1-PT", "ARP-285.1-1-FS"],
        quote="For the purposes of this section, a person is not considered to have made or furnished, or participated in, assented to or acquiesced in the making of, a false statement solely because the person provided clerical services (other than bookkeeping services) or secretarial services with respect to the statement.",
    ),
    rule(
        "ARP-285.1-10", "285.1", "285.1(10)", "applicationGate",
        "person who opined on a stated value or made a valuation statement in an excluded activity",
        "Despite s. 285.1(6), a statement as to the value of a property or service made by the person who opined on the stated value or by a person in the course of an excluded activity is deemed to be a statement that the person would reasonably be expected to know, but for culpable conduct, is a false statement if the stated value is (a) less than the prescribed percentage of fair market value, or (b) greater than the prescribed percentage of fair market value.",
        conditions=[
            "Statement as to value of a property or service is made by the person who opined on the stated value or by a person in the course of an excluded activity",
            "Stated value is either (a) less than prescribed percentage × fair market value, or (b) greater than prescribed percentage × fair market value",
        ],
        overrides=[
            ("notwithstanding", "285.1(6)", "Despite subsection (6)"),
            ("deeming", "285.1(2)", "deemed to be a statement that the person would reasonably be expected to know, but for circumstances amounting to culpable conduct, is a false statement"),
            ("deeming", "285.1(4)", "deemed to be a statement that the person would reasonably be expected to know, but for circumstances amounting to culpable conduct, is a false statement"),
        ],
        def_links=["ARP-285.1-1-PR", "ARP-285.1-1-EA", "ARP-285.1-1-CC", "ARP-285.1-1-FS"],
        quote="Despite subsection (6), a statement as to the value of a property or a service (which value is in this subsection referred to as the “stated value”), made by the person who opined on the stated value or by a person in the course of an excluded activity is deemed to be a statement that the person would reasonably be expected to know, but for circumstances amounting to culpable conduct, is a false statement if the stated value is (a) less than the product obtained when the prescribed percentage for the property or service is multiplied by the fair market value of the property or service; or (b) greater than the product obtained when the prescribed percentage for the property or service is multiplied by the fair market value of the property or service.",
    ),
    rule(
        "ARP-285.1-11", "285.1", "285.1(11)", "exemption",
        "person making a reasonable good-faith valuation statement",
        "Subsection 285.1(10) does not apply if the person establishes that the stated value was reasonable in the circumstances, the statement was made in good faith, and (where applicable) was not based on assumptions that the person knew or would reasonably be expected to know, but for culpable conduct, were unreasonable or misleading.",
        conditions=[
            "The person establishes that the stated value was reasonable in the circumstances, made in good faith, and not based on assumptions known (or expected to be known but for culpable conduct) to be unreasonable or misleading",
        ],
        overrides=[
            ("exception", "285.1(10)", "Subsection (10) does not apply to a person in respect of a statement as to the value of a property or service"),
        ],
        def_links=["ARP-285.1-1-PR", "ARP-285.1-1-CC"],
        quote="Subsection (10) does not apply to a person in respect of a statement as to the value of a property or service if the person establishes that the stated value was reasonable in the circumstances and that the statement was made in good faith and, where applicable, was not based on one or more assumptions that the person knew or would reasonably be expected to know, but for circumstances amounting to culpable conduct, were unreasonable or misleading in the circumstances.",
    ),
    rule(
        "ARP-285.1-12", "285.1", "285.1(12)", "applicationGate",
        "subsequent penalty assessments, gross entitlements, and gross compensation under section 285.1",
        "Special rules for s. 285.1: (a) on a later assessment of a s. 285.1(2) penalty based on gross entitlements, if gross entitlements are greater it is deemed an assessment of a separate penalty, otherwise the earlier notice is deemed not sent; (b) gross entitlements exclude prior non-void s. 285.1(3)(a) penalties assessed for the false statement; and (c) gross compensation excludes prior non-void s. 285.1(5) penalties assessed to the extent the false statement was used by or on behalf of that other person.",
        exceptions=[
            "A penalty the assessment of which is void because of subsection 285.1(13)",
        ],
        overrides=[
            ("deeming", "285.1(2)", "the assessment of the penalty made at that later time is deemed to be an assessment of a separate penalty"),
            ("deeming", "285.1(2)", "the notice of assessment of the penalty sent before that later time is deemed not to have been sent"),
            ("exception", "285.1(13)", "other than a penalty the assessment of which is void because of subsection (13)"),
        ],
        def_links=["ARP-285.1-1-GE", "ARP-285.1-1-PA", "ARP-285.1-1-VA", "ARP-285.1-1-PT", "ARP-285.1-1-FS", "ARP-285.1-1-GC"],
        quote="For the purpose of applying this section, (a) where a person is assessed a penalty that is referred to in subsection (2) the amount of which is based on the person’s gross entitlements at any time in respect of a planning activity or a valuation activity and another assessment of the penalty is made at a later time, (i) if the person’s gross entitlements in respect of the activity are greater at that later time, the assessment of the penalty made at that later time is deemed to be an assessment of a separate penalty, and (ii) in any other case, the notice of assessment of the penalty sent before that later time is deemed not to have been sent; (b) a person’s gross entitlements at any time in respect of a planning activity or a valuation activity, in the course of which the person makes or furnishes, participates in the making of or causes another person to make or furnish a false statement, shall exclude the total of all amounts each of which is the amount of a penalty (other than a penalty the assessment of which is void because of subsection (13)) determined under paragraph (3)(a) in respect of the false statement for which notice of the assessment was sent to the person before that time; and (c) where a person is assessed a penalty that is referred to in subsection (4), the person’s gross compensation at any time in respect of the false statement that could be used by or on behalf of the other person shall exclude the total of all amounts each of which is the amount of a penalty (other than a penalty the assessment of which is void because of subsection (13)) determined under subsection (5) to the extent that the false statement was used by or on behalf of that other person and for which notice of the assessment was sent to the person before that time.",
    ),
    rule(
        "ARP-285.1-13", "285.1", "285.1(13)", "applicationGate",
        "vacated assessment of a penalty under subsection 285.1(2) or (4)",
        "For the purposes of Part IX, if an assessment of a penalty referred to in s. 285.1(2) or (4) is vacated, the assessment is deemed to be void.",
        conditions=[
            "An assessment of a penalty referred to in subsection 285.1(2) or (4) is vacated",
        ],
        overrides=[
            ("deeming", "285.1(2)", "the assessment is deemed to be void"),
            ("deeming", "285.1(4)", "the assessment is deemed to be void"),
        ],
        quote="For the purposes of this Part, if an assessment of a penalty that is referred to in subsection (2) or (4) is vacated, the assessment is deemed to be void.",
    ),
    rule(
        "ARP-285.1-14", "285.1", "285.1(14)", "saving",
        "person liable at any time to a penalty under both subsections 285.1(2) and (4) in respect of the same false statement",
        "Liable to pay a penalty that is not more than the greater of (a) the total penalties under s. 285.1(2) in respect of the statement, and (b) the total penalties under s. 285.1(4) in respect of the statement.",
        conditions=[
            "The person is liable at any time to a penalty under both subsections 285.1(2) and (4) in respect of the same false statement",
        ],
        def_links=["ARP-285.1-1-FS"],
        formula=F_285_1_14,
        quote="A person who is liable at any time to a penalty under both subsections (2) and (4) in respect of the same false statement is liable to pay a penalty that is not more than the greater of (a) the total amount of the penalties to which the person is liable at that time under subsection (2) in respect of the statement, and (b) the total amount of the penalties to which the person is liable at that time under subsection (4) in respect of the statement.",
    ),
    rule(
        "ARP-285.1-15", "285.1", "285.1(15)", "exemption",
        "employee (other than a specified employee under ITA s. 248(1) or an employee engaged in an excluded activity) employed by the other person",
        "(a) Subsections 285.1(2) to (5) do not apply to the employee to the extent that the false statement could be used by or on behalf of the other person for a purpose of Part IX; and (b) the conduct of the employee is deemed to be that of the other person for the purpose of applying s. 285 to the other person.",
        conditions=[
            "The person is an employee employed by the other person referred to in subsections 285.1(2) and (4)",
            "Not a specified employee (ITA s. 248(1)) and not engaged in an excluded activity",
        ],
        exceptions=[
            "A specified employee as defined in subsection 248(1) of the Income Tax Act",
            "An employee engaged in an excluded activity",
        ],
        overrides=[
            ("exception", "285.1(2)", "subsections (2) to (5) do not apply to the employee"),
            ("exception", "285.1(3)", "subsections (2) to (5) do not apply to the employee"),
            ("exception", "285.1(4)", "subsections (2) to (5) do not apply to the employee"),
            ("exception", "285.1(5)", "subsections (2) to (5) do not apply to the employee"),
            ("deeming", "285", "the conduct of the employee is deemed to be that of the other person for the purpose of applying section 285 to the other person"),
        ],
        def_links=["ARP-285.1-1-EA", "ARP-285.1-1-FS"],
        quote="If an employee (other than a specified employee, as defined in subsection 248(1) of the Income Tax Act, or an employee engaged in an excluded activity) is employed by the other person referred to in subsections (2) and (4) (a) subsections (2) to (5) do not apply to the employee to the extent that the false statement could be used by or on behalf of the other person for a purpose of this Part; and (b) the conduct of the employee is deemed to be that of the other person for the purpose of applying section 285 to the other person.",
    ),
    rule(
        "ARP-285.1-16", "285.1", "285.1(16)", "duty",
        "Minister",
        "If, in an appeal under Part IX, a penalty assessed by the Minister under s. 285.1 or s. 285 is in issue, the burden of establishing the facts justifying the assessment of the penalty is on the Minister.",
        conditions=[
            "In an appeal under Part IX, a penalty assessed by the Minister under section 285.1 or section 285 is in issue",
        ],
        quote="If, in an appeal under this Part, a penalty assessed by the Minister under this section or section 285 is in issue, the burden of establishing the facts justifying the assessment of the penalty is on the Minister.",
    ),
]


COMBOS = [
    ("ARP-285.01-6", "285.01(7)", "exception"),
    ("ARP-285.01-7", "285.01(3)", "exception"),
    ("ARP-285.01-7", "285.01(4)", "exception"),
    ("ARP-285.03-3", "285.03(2)", "exception"),
    ("ARP-285.1-7", "285.1(6)", "exception"),
    ("ARP-285.1-8", "285.1(4)", "exception"),
    ("ARP-285.1-8", "285.1(5)", "exception"),
    ("ARP-285.1-10", "285.1(6)", "notwithstanding"),
    ("ARP-285.1-11", "285.1(10)", "exception"),
    ("ARP-285.1-12", "285.1(13)", "exception"),
    ("ARP-285.1-15", "285.1(2)", "exception"),
    ("ARP-285.1-15", "285.1(4)", "exception"),
    ("ARP-285.1-15", "285", "deeming"),
]


def lean_str(s: str) -> str:
    esc = s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")
    return f'"{esc}"'


def lean_name(rid: str) -> str:
    return "rule_" + re.sub(r"[^A-Za-z0-9]", "_", rid).lower()


def render(rules, labels, definition_ids, combos, out_path):
    sorted_labels = sorted(labels)
    lines = [
        "-- Generated by tools/rules_eta-admin-relief-penalties.py from its encoded rule data. Do not edit by hand.",
        f"-- Excise Tax Act ({CHAPTER}): rules block {BLOCK},",
        "-- Part IX, Division VIII, Subdivision B (ss. 281-285.1): relief and penalties.",
        "import CaLaw.Rules",
        "",
        "set_option maxRecDepth 16384",
        "set_option maxHeartbeats 0",
        "",
        f"namespace {NAMESPACE}",
        "",
        "open CaLaw.Rules",
        "",
        f"def sectionLabels : List String := [{', '.join(lean_str(x) for x in sorted_labels)}]",
        "",
        f"def definitionIds : List String := [{', '.join(lean_str(x) for x in definition_ids)}]",
        "",
    ]

    for r in rules:
        nm = lean_name(r["id"])
        conds = ", ".join(lean_str(c) for c in r["conditions"])
        amts = ", ".join(
            f"({lean_str(a[0])}, ⟨{a[1]}, {a[2]}⟩)"
            for a in r["amounts"]
        )
        ovrs = ", ".join(
            "{ kind := ." + o["kind"]
            + ", target := " + lean_str(o["target"])
            + ", targetEncoded := " + ("true" if o["targetEncoded"] else "false")
            + ", words := " + lean_str(o["words"])
            + ", note := \"\" }"
            for o in r["overrides"]
        )
        links = ", ".join(lean_str(x) for x in r["defLinks"])
        f_expr = f"some ({r['formula']})" if r["formula"] is not None else "none"
        lines.extend([
            f"def {nm} : Rule :=",
            f"  {{ id := {lean_str(r['id'])},",
            f"    provision := {lean_str(r['provision'])},",
            f"    sectionLabel := {lean_str(r['section'])},",
            f"    kind := .{r['kind']},",
            f"    actor := {lean_str(r['subject'])},",
            f"    statement := {lean_str(r['statement'])},",
            f"    conditions := [{conds}],",
            f"    overrides := [{ovrs}],",
            f"    quote := {lean_str(r['quote'])},",
            f"    formula := {f_expr},",
            f"    amounts := [{amts}],",
            f"    defLinks := [{links}] }}",
            "",
        ])

    rule_names = ", ".join(lean_name(r["id"]) for r in rules)
    lines.extend([
        f"def rules : List Rule := [{rule_names}]",
        "",
        "theorem ids_unique : idsUnique rules = true := by decide",
        "theorem sections_exist : sectionsExist sectionLabels rules = true := by decide",
        "theorem provisions_match_sections : provisionsMatchSections rules = true := by decide",
        "theorem quotes_present : quotesPresent rules = true := by decide",
        "theorem overrides_resolve : overridesResolve rules = true := by decide",
        "theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide",
        "",
    ])

    for i, (rid, target, kind) in enumerate(combos, 1):
        lines.append(
            f"theorem combo_edge_{i} : edgeExists rules {lean_str(rid)} {lean_str(target)} .{kind} = true := by decide"
        )

    lines.extend([
        "",
        "/-- Whole dollars as an amount, for golden cases. -/",
        "def d (n : Int) : Amount := Amount.ofInt n",
        "",
        "/-- A rule's formula, or zero where the rule does not compute. -/",
        "def ruleFormula (r : Rule) : Expr := r.formula.getD (Expr.lit (d 0))",
        "",
        "/-- s. 283 demand-failure penalty: flat $250. -/",
        "def penalty283 : Amount := evalExpr [] (ruleFormula rule_arp_283)",
        "",
        "/-- s. 284 information-failure penalty: flat $100 per failure. -/",
        "def penalty284 : Amount := evalExpr [] (ruleFormula rule_arp_284)",
        "",
        "/-- s. 284.1(1) reporting institution actual-amount penalty: min($1,000, 1% * |actual - reported|). -/",
        'def penalty284_1_1 (actual reported : Amount) : Amount :=',
        '  evalExpr [("actualAmount", actual), ("reportedAmount", reported)] (ruleFormula rule_arp_284_1_1)',
        "",
        "/-- s. 284.1(2) reporting institution reasonable-estimate penalty: min($1,000, 1% * (divII + itc)). -/",
        'def penalty284_1_2 (divII itc : Amount) : Amount :=',
        '  evalExpr [("divIITaxCollectibleOrCollected", divII), ("divVItcClaimed", itc)] (ruleFormula rule_arp_284_1_2)',
        "",
        "/-- s. 285 false statement or omission penalty: max($250, 25% * total). -/",
        'def penalty285 (actNet repNet actTax repTax repReb actReb : Amount) : Amount :=',
        '  evalExpr [("actualNetTax", actNet), ("reportedNetTax", repNet),',
        '            ("actualTaxPayable", actTax), ("reportedTaxPayable", repTax),',
        '            ("reportedRebate", repReb), ("actualRebate", actReb)] (ruleFormula rule_arp_285)',
        "",
        "/-- s. 285.02 evasion penalty: max($250, 50% * taxEvaded). -/",
        'def penalty285_02 (taxEvaded : Amount) : Amount :=',
        '  evalExpr [("taxEvadedOrAttempted", taxEvaded)] (ruleFormula rule_arp_285_02)',
        "",
        "/-- s. 285.03(2) section 325 avoidance planning penalty: min(50% * avoided, $100,000 + grossEntitlements). -/",
        'def penalty285_03_2 (avoided grossEnt : Amount) : Amount :=',
        '  evalExpr [("avoidedLiabilityAmount", avoided), ("grossEntitlements", grossEnt)] (ruleFormula rule_arp_285_03_2)',
        "",
        "/-- s. 285.1(3) planning/valuation misrepresentation penalty: max($1,000, grossEntitlements). -/",
        'def penalty285_1_3 (grossEnt : Amount) : Amount :=',
        '  evalExpr [("grossEntitlements", grossEnt)] (ruleFormula rule_arp_285_1_3)',
        "",
        "/-- s. 285.1(5) participating misrepresentation penalty: max($1,000, min($100,000 + grossComp, 50% * total)). -/",
        'def penalty285_1_5 (grossComp actNet nfNet actTax nfTax nfReb actReb : Amount) : Amount :=',
        '  evalExpr [("grossCompensation", grossComp), ("actualNetTax", actNet), ("nonFalseNetTax", nfNet),',
        '            ("actualTaxPayable", actTax), ("nonFalseTaxPayable", nfTax),',
        '            ("nonFalseRebate", nfReb), ("actualRebate", actReb)] (ruleFormula rule_arp_285_1_5)',
        "",
        "/-- s. 285.1(14) maximum combined penalty cap: max(sub2, sub4). -/",
        'def maxPenalty285_1_14 (sub2 sub4 : Amount) : Amount :=',
        '  evalExpr [("totalSub2Penalties", sub2), ("totalSub4Penalties", sub4)] (ruleFormula rule_arp_285_1_14)',
        "",
        "theorem golden_283_flat_250 : amountEq penalty283 (d 250) = true := by decide",
        "theorem golden_284_flat_100 : amountEq penalty284 (d 100) = true := by decide",
        "theorem golden_284_1_1_failure_below_cap : amountEq (penalty284_1_1 (d 50000) (d 0)) (d 500) = true := by decide",
        "theorem golden_284_1_1_misstatement_capped : amountEq (penalty284_1_1 (d 200000) (d 50000)) (d 1000) = true := by decide",
        "theorem golden_284_1_1_overstatement_abs : amountEq (penalty284_1_1 (d 20000) (d 60000)) (d 400) = true := by decide",
        "theorem golden_284_1_2_below_cap : amountEq (penalty284_1_2 (d 40000) (d 20000)) (d 600) = true := by decide",
        "theorem golden_284_1_2_capped : amountEq (penalty284_1_2 (d 100000) (d 50000)) (d 1000) = true := by decide",
        "theorem golden_285_floor_250 : amountEq (penalty285 (d 500) (d 100) (d 0) (d 0) (d 0) (d 0)) (d 250) = true := by decide",
        "theorem golden_285_twenty_five_pct : amountEq (penalty285 (d 10000) (d 2000) (d 0) (d 0) (d 0) (d 0)) (d 2000) = true := by decide",
        "theorem golden_285_02_floor_250 : amountEq (penalty285_02 (d 400)) (d 250) = true := by decide",
        "theorem golden_285_02_fifty_pct : amountEq (penalty285_02 (d 1000)) (d 500) = true := by decide",
        "theorem golden_285_03_2_half_avoided : amountEq (penalty285_03_2 (d 100000) (d 20000)) (d 50000) = true := by decide",
        "theorem golden_285_03_2_capped_at_100k_plus_ent : amountEq (penalty285_03_2 (d 500000) (d 25000)) (d 125000) = true := by decide",
        "theorem golden_285_1_3_floor_1000 : amountEq (penalty285_1_3 (d 500)) (d 1000) = true := by decide",
        "theorem golden_285_1_3_gross_entitlements : amountEq (penalty285_1_3 (d 25000)) (d 25000) = true := by decide",
        "theorem golden_285_1_5_floor_1000 : amountEq (penalty285_1_5 (d 5000) (d 1000) (d 0) (d 0) (d 0) (d 0) (d 0)) (d 1000) = true := by decide",
        "theorem golden_285_1_5_half_understatement : amountEq (penalty285_1_5 (d 5000) (d 40000) (d 0) (d 0) (d 0) (d 0) (d 0)) (d 20000) = true := by decide",
        "theorem golden_285_1_5_capped_100k_plus_comp : amountEq (penalty285_1_5 (d 15000) (d 500000) (d 0) (d 0) (d 0) (d 0) (d 0)) (d 115000) = true := by decide",
        "theorem golden_285_1_14_greater : amountEq (maxPenalty285_1_14 (d 12000) (d 25000)) (d 25000) = true := by decide",
        "",
        f"end {NAMESPACE}",
        "",
    ])
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines))


def main():
    labels = load_structural_labels()
    texts = load_section_texts()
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
            o["targetEncoded"] = (o["target"] in provisions)
        for link in r["defLinks"]:
            if link not in definition_ids:
                failures.append(f"{r['id']}: defLink {link} is not an encoded definition rule")
        for a in r["amounts"]:
            if len(a) != 3 or not isinstance(a[1], int) or not isinstance(a[2], int) or a[2] <= 0:
                failures.append(f"{r['id']}: bad amounts entry {a!r}")

    for rid, target, kind in COMBOS:
        if not any(
            r["id"] == rid and any(o["target"] == target and o["kind"] == kind for o in r["overrides"])
            for r in rules
        ):
            failures.append(f"combo {rid} -> {target} ({kind}): no such edge")

    if failures:
        print(f"{len(failures)} CHECK FAILURES:")
        for x in failures:
            print(" -", x)
        sys.exit(1)

    os.makedirs(os.path.dirname(SLICE), exist_ok=True)
    os.makedirs(os.path.dirname(EXPORT), exist_ok=True)
    render(rules, labels, definition_ids, COMBOS, SLICE)
    with open(EXPORT, "w", encoding="utf-8", newline="\n") as f:
        json.dump(rules, f, indent=1, ensure_ascii=False)
        f.write("\n")

    edges = [o for r in rules for o in r["overrides"]]
    resolved = sum(1 for o in edges if o["targetEncoded"])
    total_links = sum(len(r["defLinks"]) for r in rules)
    n_formula = sum(1 for r in rules if r["formula"] is not None)
    n_conds = sum(len(r["conditions"]) for r in rules)
    print(
        f"{CHAPTER} {BLOCK}: {len(rules)} rules ({len(definition_ids)} definitions), "
        f"{len(edges)} override edges ({resolved} resolved inside the block, "
        f"{len(edges) - resolved} marked unencoded), {total_links} defLinks, "
        f"{n_formula} typed formulas, {n_conds} prose conditions, {len(COMBOS)} combination theorems"
    )
    print("all quote, override-words, section, and defLink checks pass")


if __name__ == "__main__":
    main()
