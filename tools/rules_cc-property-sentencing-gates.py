#!/usr/bin/env python3
# Drafter: Google Gemini 4 Neon (condition lift; rules drafted by OpenAI Codex GPT-6)
# Reader: Google Gemini 4 Neon (independent blind second reading of the lift)
"""Criminal Code ss. 334.1, 346.1 and 348.1. Claim #1817, parent #976
(statement hash stmt-6f9f8b01). Supplemental partition approved on #976.

The specific aggravators coexist with s. 718.2. Section 346.1 prescribes
consecutive sentences. Section 348.1 requires all listed aggravating facts.
General definitions of person and property are linked to cc-foundations-general.
S.C. 2026, c. 11, s. 58(3) applies s. 10 to matters or proceedings ongoing
at commencement on July 15, 2026. It does not limit s. 334.1 to those matters.
The definitions of essential infrastructure in s. 52.1(2) and dwelling-house
in s. 2 are outside this block, as are the referenced offence and sentencing
rules. Theft and its intent elements are addressed by s. 322, and the meaning
of fraudulently is not formalized. Prose conditions
are marked debt under Design Plan v2. No typed formulas apply.

Run python3 tools/rules_cc-property-sentencing-gates.py to render and check.
"""

import html
import hashlib
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "src-data", "cache.json")
XML_DIR = os.path.join(ROOT, "src-data", "laws-lois-xml", "eng", "acts")
CHAPTER = "C-46"
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "PropertySentencingGates.lean")
JSON_OUT = os.path.join(ROOT, "results", "cc-property-sentencing-gates-rules.json")


def E(kind, target, words, note=""):
    """An override edge; targetEncoded is computed by main()."""
    return {
        "kind": kind,
        "target": target,
        "targetEncoded": False,
        "words": words,
        "note": note,
    }


def R(id, provision, section, kind, actor, statement, conditions, quote,
      overrides=(), amounts=(), defLinks=()):
    return {
        "id": id,
        "provision": provision,
        "section": section,
        "kind": kind,
        "actor": actor,
        "statement": statement,
        "conditions": list(conditions),
        "overrides": list(overrides),
        "quote": quote,
        "formula": None,
        "amounts": [list(a) for a in amounts],
        "defLinks": list(defLinks),
    }


KINDS = {
    "duty",
    "prohibition",
    "permission",
    "power",
    "definition",
    "penalty",
    "exemption",
    "applicationGate",
    "saving",
}
OKINDS = {
    "subjectTo",
    "notwithstanding",
    "forGreaterCertainty",
    "exception",
    "deeming",
}

DEBT = " Prose conditions marked debt (Design Plan v2)."
BREAK = ["CC-321-BREAK"]
PLACE = ["CC-348-3"]


DATA = [
    R("CC-334.1-1", "334.1(1)", "334.1", "duty", "the sentencing court",
      "When sentencing for an offence under section 322, 343, 348, 351 or 354, the court must consider as aggravating that the offence was committed with intent to sell or barter the stolen property or fraudulently return it to a retail merchant (French: l’échanger frauduleusement chez un marchand au détail). Section 718.2 remains general. S.C. 2026, c. 11, s. 58(3) also applies section 10 to matters or proceedings ongoing at commencement on July 15, 2026.",
      ["The court imposes a sentence for an offence under section 322, 343, 348, 351 or 354.",
       "The offence was committed with intent to sell or barter the stolen property or fraudulently return it to a retail merchant."],
      "Without limiting the generality of section 718.2, when a court imposes a sentence for an offence referred to in section 322, 343, 348, 351 or 354, it shall consider as an aggravating circumstance the fact that the offence was committed with intent to sell or barter the stolen property or to fraudulently return it to a retail merchant.",
      overrides=[E("forGreaterCertainty", "718.2", "Without limiting the generality of section 718.2", "The specific aggravator preserves the generality of section 718.2.")],
      defLinks=["CC-2-PROP"]),
    R("CC-334.1-2", "334.1(2)", "334.1", "duty", "the sentencing court",
      "When sentencing for an offence under section 322, 343 or 430, the court must consider interference with access to or functioning of essential infrastructure, or making it unsafe or unfit for use, as aggravating. Section 718.2 remains general. S.C. 2026, c. 11, s. 58(3) also applies section 10 to matters or proceedings ongoing at commencement on July 15, 2026.",
      ["The court imposes a sentence for an offence under section 322, 343 or 430.",
       "The offence interfered with access to or functioning of essential infrastructure as defined in subsection 52.1(2), or caused it to be unsafe or unfit for use."],
      "Without limiting the generality of section 718.2, when a court imposes a sentence for an offence referred to in section 322, 343 or 430, it shall consider as an aggravating circumstance the fact that the offence interfered with the access to or functioning of an essential infrastructure, as defined in subsection 52.1(2), or caused it to be unsafe or unfit for use.",
      overrides=[E("forGreaterCertainty", "718.2", "Without limiting the generality of section 718.2", "The specific aggravator preserves the generality of section 718.2.")]),
    R("CC-346.1", "346.1", "346.1", "duty", "the person serving the sentence for the section 346 offence",
      "A sentence for an offence under section 346 must be served consecutively to any other sentence imposed on the same person for an offence under sections 433 to 436 arising out of the same event or series of events.",
      ["The section 346 offence was committed on or after July 15, 2026, under S.C. 2026, c. 11, s. 58(1).",
       "A sentence is imposed on a person for an offence under section 346.",
       "Another sentence is imposed on the same person for an offence under any of sections 433 to 436 arising out of the same event or series of events (French: basée sur les mêmes faits)."],
      "A sentence imposed on a person for an offence under section 346 shall be served consecutively to any other sentence imposed on the person for an offence under any of sections 433 to 436 arising out of the same event or series of events.",
      defLinks=["CC-2-PERSON"]),
    R("CC-348.1", "348.1", "348.1", "duty", "the sentencing court",
      "The court must consider occupancy of the dwelling-house at the time of the offence and the offender's knowledge or recklessness as to occupancy and use of violence or threats of violence against a person or property as aggravating when sentencing for a listed offence in relation to a dwelling-house.",
      ["The person is convicted of an offence under section 98 or 98.1, subsection 279(2), or section 343, 346 or 348 in relation to a dwelling-house.",
       "The dwelling-house was occupied at the time of the offence.",
       "In committing the offence, the person knew it was occupied or was reckless as to occupancy (French: savait que la maison d’habitation était occupée, ou ne s’en souciait pas).",
       "In committing the offence, the person used violence or threats of violence to a person or property."],
      "If a person is convicted of an offence under section 98 or 98.1, subsection 279(2) or section 343, 346 or 348 in relation to a dwelling-house, the court imposing the sentence on the person shall consider as an aggravating circumstance the fact that the dwelling-house was occupied at the time of the commission of the offence and that the person, in committing the offence, (a) knew that or was reckless as to whether the dwelling-house was occupied; and (b) used violence or threats of violence to a person or property.",
      defLinks=["CC-2-PERSON", "CC-2-PROP"]),
]
COMBOS = [
    ("CC-334.1-1", "718.2", "forGreaterCertainty"),
    ("CC-334.1-2", "718.2", "forGreaterCertainty"),
]
LIFTED = {
    "CC-334.1-1": "retailResaleAggravator",
    "CC-334.1-2": "essentialInfrastructureAggravator",
    "CC-346.1": "consecutiveWithArson",
    "CC-348.1": "occupiedDwellingAggravator",
}
GOLDEN = [
    ("stolen_property_selling_aggravator", "rule_CC_334_1_1.kind = .duty"),
    ("infrastructure_aggravator", "rule_CC_334_1_2.kind = .duty"),
    ("consecutive_sentences", "rule_CC_346_1.kind = .duty"),
    ("occupied_dwelling_aggravator", "rule_CC_348_1.kind = .duty"),
]

NUMBER_WORDS = {2: "two", 5: "five", 6: "six", 7: "seven", 10: "ten"}


def strip_tags(s):
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def section_texts(path):
    """First Section element per label, in document order (the
    body section; schedules come later in the file)."""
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


def render(rules, labels, definition_ids, path):
    lines = []
    lines.append(
        "-- Generated by tools/rules_cc-property-sentencing-gates.py from its "
        "encoded rule data. Do not edit by hand."
    )
    lines.append(
        "-- Criminal Code (C-46): rules block cc-property-sentencing-gates "
        "(ss. 334.1, 346.1, 348.1)."
    )
    lines.append("import CaLaw.Rules")
    lines.append("")
    lines.append("set_option maxRecDepth 8192")
    lines.append("set_option maxHeartbeats 0")
    lines.append("")
    lines.append("namespace CaLaw.Rules.PropertySentencingGates")
    lines.append("")
    lines.append("open CaLaw.Rules")
    lines.append("")
    lines.append(
        f"def sectionLabels : List String := "
        f"[{', '.join(lean_str(x) for x in labels)}]"
    )
    lines.append("")
    lines.append(
        f"def definitionIds : List String := "
        f"[{', '.join(lean_str(x) for x in definition_ids)}]"
    )
    lines.append("")
    names = []
    for r in rules:
        name = "rule_" + r["id"].replace("-", "_").replace(".", "_")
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
                    f"targetEncoded := "
                    f"{'true' if o['targetEncoded'] else 'false'}, "
                    f"words := {lean_str(o['words'])}, "
                    f"note := {lean_str(o['note'])} }},"
                )
            lines.append("    ],")
        else:
            lines.append("    overrides := [],")
        lines.append(f"    quote := {lean_str(r['quote'])},")
        lines.append("    formula := none,")
        amts = ", ".join(
            f"({lean_str(a[0])}, ⟨{a[1]}, {a[2]}⟩)" for a in r["amounts"]
        )
        lines.append(f"    amounts := [{amts}],")
        links = ", ".join(lean_str(x) for x in r["defLinks"])
        lines.append(f"    defLinks := [{links}],")
        lines.append(
            f"    propertySentencingGatesCond := some .{r['propertySentencingGatesCond']} }}"
        )
        lines.append("")
    lines.append(f"def rules : List Rule := [{', '.join(names)}]")
    lines.append("")
    lines.append("theorem ids_unique : idsUnique rules = true := by decide")
    lines.append(
        "theorem sections_exist : sectionsExist sectionLabels rules = true "
        ":= by decide"
    )
    lines.append(
        "theorem provisions_match_sections : provisionsMatchSections rules "
        "= true := by decide"
    )
    lines.append(
        "theorem quotes_present : quotesPresent rules = true := by decide"
    )
    lines.append(
        "theorem overrides_resolve : overridesResolve rules = true "
        ":= by decide"
    )
    lines.append(
        "theorem def_links_resolve : defLinksResolve definitionIds rules "
        "= true := by decide"
    )
    for i, (rid, target, kind) in enumerate(COMBOS):
        lines.append(
            f"theorem combo_edge_{i + 1} : edgeExists rules "
            f"{lean_str(rid)} {lean_str(target)} .{kind} = true := by decide"
        )
    lines.append("")
    for name, stmt in GOLDEN:
        lines.append(f"theorem {name} : {stmt} := by decide")
    lines.append("")
    lines.extend("""private def theftResaleCase : PropertySentencingGatesCase :=
  { offence := .s322, imposingSentence := true, intentToSellOrBarterStolenProperty := true }

example : PropertySentencingGatesCond.eval theftResaleCase .retailResaleAggravator = true := by decide
example : PropertySentencingGatesCond.eval theftResaleCase .essentialInfrastructureAggravator = false := by decide
example : PropertySentencingGatesCond.eval
    { offence := .s430, imposingSentence := true, intentToSellOrBarterStolenProperty := true }
    .retailResaleAggravator = false := by decide
example : PropertySentencingGatesCond.eval
    { offence := .s354, imposingSentence := true, intentToFraudulentlyReturnToRetailMerchant := true }
    .retailResaleAggravator = true := by decide
example : PropertySentencingGatesCond.eval
    { offence := .s430, imposingSentence := true,
      interferedWithEssentialInfrastructureAccessOrFunctioning := true }
    .essentialInfrastructureAggravator = true := by decide
example : PropertySentencingGatesCond.eval
    { offence := .s343, imposingSentence := true,
      causedEssentialInfrastructureUnsafeOrUnfit := true }
    .essentialInfrastructureAggravator = true := by decide
example : PropertySentencingGatesCond.eval
    { offence := .s348, imposingSentence := true,
      causedEssentialInfrastructureUnsafeOrUnfit := true }
    .essentialInfrastructureAggravator = false := by decide

private def consecutiveArsonCase : PropertySentencingGatesCase :=
  { offence := .s346, imposingSentence := true,
    section346CommittedOnOrAfter2026_07_15 := true,
    otherSentenceUnder433To436SameEvent := true }

example : PropertySentencingGatesCond.eval consecutiveArsonCase .consecutiveWithArson = true := by decide
example : PropertySentencingGatesCond.eval
    { consecutiveArsonCase with section346CommittedOnOrAfter2026_07_15 := false }
    .consecutiveWithArson = false := by decide
example : PropertySentencingGatesCond.eval
    { consecutiveArsonCase with otherSentenceUnder433To436SameEvent := false }
    .consecutiveWithArson = false := by decide

private def occupiedDwellingCase : PropertySentencingGatesCase :=
  { offence := .s348, imposingSentence := true,
    inRelationToDwellingHouse := true, dwellingHouseOccupiedAtOffence := true,
    knewOccupied := true, usedViolenceOrThreatsToPersonOrProperty := true }

example : PropertySentencingGatesCond.eval occupiedDwellingCase .occupiedDwellingAggravator = true := by decide
example : PropertySentencingGatesCond.eval
    { occupiedDwellingCase with knewOccupied := false, recklessAsToOccupancy := true }
    .occupiedDwellingAggravator = true := by decide
example : PropertySentencingGatesCond.eval
    { occupiedDwellingCase with knewOccupied := false, recklessAsToOccupancy := false }
    .occupiedDwellingAggravator = false := by decide
example : PropertySentencingGatesCond.eval
    { occupiedDwellingCase with usedViolenceOrThreatsToPersonOrProperty := false }
    .occupiedDwellingAggravator = false := by decide
example : rule_CC_334_1_1.propertySentencingGatesCond.any
    (PropertySentencingGatesCond.eval theftResaleCase) = true := by decide
example : rule_CC_346_1.propertySentencingGatesCond.any
    (PropertySentencingGatesCond.eval consecutiveArsonCase) = true := by decide
example : rule_CC_348_1.propertySentencingGatesCond.any
    (PropertySentencingGatesCond.eval occupiedDwellingCase) = true := by decide
""".splitlines())
    lines.append("")
    lines.append("end CaLaw.Rules.PropertySentencingGates")
    lines.append("")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return len(lines)


def main():
    source_hashes = {
        "eng/acts/C-46.xml": "acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518",
        "fra/lois/C-46.xml": "b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679",
    }
    for rel, expected in source_hashes.items():
        actual = hashlib.sha256(open(os.path.join(ROOT, "src-data", "laws-lois-xml", rel), "rb").read().replace(b"\r\n", b"\n")).hexdigest()
        if actual != expected:
            raise ValueError(f"source digest mismatch for {rel}: {actual}")
    cache = json.load(open(CACHE))
    acts = {inst["chapter"]: inst for inst in cache["en-acts"]}
    inst = acts[CHAPTER]
    labels = [s["label"] for s in inst["sections"] if s["ctx"] == "body" and s["label"] in {"334.1", "346.1", "348.1"}]
    texts = section_texts(os.path.join(XML_DIR, inst["file"]))
    texts = {k: re.sub(r" +([,;:.])", r"\1", v) for k, v in texts.items()}
    rules = [
        dict(rule, propertySentencingGatesCond=LIFTED[rule["id"]]) for rule in DATA
    ]
    failures = []
    ids = [r["id"] for r in rules]
    if len(ids) != len(set(ids)):
        failures.append("duplicate rule ids")
    lean_names = [
        "rule_" + r["id"].replace("-", "_").replace(".", "_") for r in rules
    ]
    if len(lean_names) != len(set(lean_names)):
        failures.append("duplicate generated Lean rule names")
    definition_ids = ["CC-2-PERSON", "CC-2-PROP"]
    provisions = {r["provision"] for r in rules}
    if {r["section"] for r in rules} != {"334.1", "346.1", "348.1"}:
        failures.append("incorrect scope")
    for r in rules:
        if r["kind"] not in KINDS:
            failures.append(f"{r['id']}: bad kind {r['kind']}")
        if r["section"] not in labels:
            failures.append(
                f"{r['id']}: section {r['section']} not in the "
                f"structural layer for {CHAPTER}"
            )
        text = texts.get(r["section"])
        if text is None:
            failures.append(f"{r['id']}: no XML text for section {r['section']}")
            continue
        if r["quote"] not in text:
            failures.append(
                f"{r['id']}: quote is not a verbatim substring of "
                f"s. {r['section']} text"
            )
        for o in r["overrides"]:
            if o["kind"] not in OKINDS:
                failures.append(f"{r['id']}: bad override kind {o['kind']}")
            if o["words"] not in text:
                failures.append(
                    f"{r['id']}: override words for target {o['target']} "
                    f"not a verbatim substring of s. {r['section']} text"
                )
            o["targetEncoded"] = (
                o["kind"] != "deeming" and o["target"] in provisions
            )
        for link in r["defLinks"]:
            if link not in definition_ids:
                failures.append(
                    f"{r['id']}: defLink {link} is not an encoded "
                    f"definition rule"
                )
        for a in r["amounts"]:
            # Every recorded amount is a whole number. Its label ends with the
            # unit as the statute prints it, after the last comma (for
            # example "..., years"), and the number followed by that unit
            # must appear verbatim in the rule's quote, in figures or, where
            # the statute spells it out ("five years"), in words.
            unit = a[0].rsplit(", ", 1)[-1]
            printed = f"{a[1]:,} " + unit
            forms = [printed]
            if a[1] in NUMBER_WORDS:
                forms.append(NUMBER_WORDS[a[1]] + " " + unit)
            if a[2] != 1 or not any(f in r["quote"] for f in forms):
                failures.append(
                    f"{r['id']}: amount {a[0]!r} ({a[1]}/{a[2]}) is not "
                    f"printed in the quote as {printed!r}"
                )
    os.makedirs(os.path.dirname(SLICE), exist_ok=True)
    render(rules, labels, definition_ids, SLICE)
    with open(JSON_OUT, "w", encoding="utf-8") as f:
        json.dump(rules, f, indent=1, ensure_ascii=False)
    golden_cases = [
        {"id": "theft_resale", "facts": "A court sentences for theft under section 322 committed with intent to sell stolen property, without infrastructure interference.", "expected": "Subsection 334.1(1) requires consideration of the aggravator. Subsection (2) is not triggered.", "rules": ["CC-334.1-1", "CC-334.1-2"]},
        {"id": "infrastructure_mischief", "facts": "A court sentences for an offence under section 430 that impaired essential infrastructure access.", "expected": "Subsection 334.1(2) applies; subsection (1) does not list section 430.", "rules": ["CC-334.1-1", "CC-334.1-2"]},
        {"id": "consecutive_same_event", "facts": "A person receives sentences for post-commencement offences under sections 346 and 434 arising from the same event.", "expected": "Section 346.1 requires consecutive service. A pre-commencement section 346 offence does not meet the transitional condition.", "rules": ["CC-346.1"]},
        {"id": "occupied_dwelling", "facts": "A person convicted under section 348 in relation to an occupied dwelling knew it was occupied and used violence against a person.", "expected": "Section 348.1 requires consideration of these facts as aggravating. Occupancy alone does not satisfy the conjunctive conditions.", "rules": ["CC-348.1"]},
    ]
    with open(os.path.join(ROOT, "results", "cc-property-sentencing-gates-golden.json"), "w", encoding="utf-8") as f:
        json.dump(golden_cases, f, indent=2, ensure_ascii=False)
        f.write("\n")
    total_edges = sum(len(r["overrides"]) for r in rules)
    encoded_edges = sum(
        1 for r in rules for o in r["overrides"] if o["targetEncoded"]
    )
    unencoded_edges = total_edges - encoded_edges
    print(
        f"{CHAPTER} cc-property-sentencing-gates: {len(rules)} rules, "
        f"{total_edges} override edges ({encoded_edges} encoded, "
        f"{unencoded_edges} unencoded), "
        f"{sum(len(r['defLinks']) for r in rules)} definition links, "
        f"rendered PropertySentencingGates.lean"
    )
    if failures:
        print(f"\n{len(failures)} CHECK FAILURES:")
        for x in failures:
            print(" -", x)
        sys.exit(1)
    print(
        "all quote, override-words, section, and defLink checks pass"
    )


if __name__ == "__main__":
    main()
