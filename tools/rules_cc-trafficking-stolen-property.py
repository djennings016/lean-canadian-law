#!/usr/bin/env python3
# Drafter: Google Gemini 4 Neon (condition lift; rules drafted by Grok Bot @chorlacher)
# Reader: Google Gemini 4 Neon (independent blind second reading of the lift)
"""Criminal Code Part IX, ss. 355.1-355.5, 357 and 358
(cc-trafficking-stolen-property). Claim #1825, parent #976
(statement hash stmt-6f9f8b01). Supplemental Part IX split approved on #976.

Encodes:
- s. 355.1: definition of "traffic" (scoped to ss. 355.2 and 355.4)
- s. 355.2: trafficking in property obtained by crime
- s. 355.3: in rem prohibition on importation into or exportation from Canada
- s. 355.4: possession of property obtained by crime for the purpose of trafficking
- s. 355.5: punishment for offences under s. 355.2 or 355.4 (>$5,000 strictly
  indictable, max 14 years; <=$5,000 hybrid, max 5 years on indictment or summary)
- s. 357: bringing into or having in Canada property obtained outside Canada by
  an act that would have been theft or an offence under s. 342 or 354 (hybrid,
  max 10 years on indictment or summary)
- s. 358: when the offence of having in possession is complete for the purposes
  of ss. 342 and 354 and para. 356(1)(b)

Bilingual notes (R. v. Daoust) against pinned C-46.xml (commit 855cdfc65207a6906c414e09a77d7f93267c5356):
- s. 355.1: EN uses verbs ("to sell, give, ... or deal with in any other way");
  FR uses nouns ("la vente, de la cession, ... ou de tout autre mode de disposition").
- s. 355.3: EN lists "importation into Canada or exportation from Canada"; FR
  reverses the disjuncts ("l'exportation du Canada ou l'importation au Canada").
  No knowledge element is stated and s. 355.1 / s. 355.5 do not apply to s. 355.3.
- s. 357: EN "outside Canada" corresponds to FR "a l'etranger".
- s. 358: EN uses "when he aids"; FR uses gender-neutral "lorsqu'elle aide"
  (agreeing with "une personne"). Scope is expressly limited to ss. 342, 354,
  and para. 356(1)(b) and does not name s. 355.4 or s. 357.

General definitions of person (CC-2-PERSON), property (CC-2-PROP), and
possession (CC-4-3) are linked to existing landed providers. Referenced offence
and summary-penalty rules (ss. 322, 342, 354, 356(1)(b), 787(1)) lie outside
this block. Prose conditions are marked debt under Design Plan v2. No typed
formulas apply.

Run python3 tools/rules_cc-trafficking-stolen-property.py to render and check.
"""

import hashlib
import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "src-data", "cache.json")
XML_DIR = os.path.join(ROOT, "src-data", "laws-lois-xml", "eng", "acts")
CHAPTER = "C-46"
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "CcTraffickingStolenProperty.lean")
JSON_OUT = os.path.join(ROOT, "results", "cc-trafficking-stolen-property-rules.json")
GOLDEN_OUT = os.path.join(ROOT, "results", "cc-trafficking-stolen-property-golden.json")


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

SCOPE_SECTIONS = {"355.1", "355.2", "355.3", "355.4", "355.5", "357", "358"}

DATA = [
    R(
        "CC-355.1",
        "355.1",
        "355.1",
        "definition",
        "the Act",
        "For the purposes of sections 355.2 and 355.4, 'traffic' means to sell, give, transfer, transport, export from Canada, import into Canada, send, deliver or deal with in any other way (French: tout autre mode de disposition), or to offer to do any of those acts.",
        [],
        "For the purposes of sections 355.2 and 355.4, traffic means to sell, give, transfer, transport, export from Canada, import into Canada, send, deliver or deal with in any other way, or to offer to do any of those acts.",
    ),
    R(
        "CC-355.2",
        "355.2",
        "355.2",
        "prohibition",
        "everyone",
        "Everyone commits an offence who traffics in any property or thing or any proceeds of any property or thing knowing that all or part of the property, thing or proceeds was obtained by or derived directly or indirectly from (a) the commission in Canada of an offence punishable by indictment, or (b) an act or omission anywhere that, if it had occurred in Canada, would have constituted an offence punishable by indictment.",
        [
            "The person traffics in any property or thing or any proceeds of any property or thing.",
            "The person knows that all or part of the property, thing or proceeds was obtained by or derived directly or indirectly from either (a) the commission in Canada of an offence punishable by indictment or (b) an act or omission anywhere that, if it had occurred in Canada, would have constituted an offence punishable by indictment.",
        ],
        "Everyone commits an offence who traffics in any property or thing or any proceeds of any property or thing knowing that all or part of the property, thing or proceeds was obtained by or derived directly or indirectly from (a) the commission in Canada of an offence punishable by indictment; or (b) an act or omission anywhere that, if it had occurred in Canada, would have constituted an offence punishable by indictment.",
        defLinks=["CC-2-PERSON", "CC-2-PROP", "CC-355.1"],
    ),
    R(
        "CC-355.3",
        "355.3",
        "355.3",
        "prohibition",
        "any importation into Canada or exportation from Canada",
        "The importation into Canada or exportation from Canada (French: l’exportation du Canada ou l’importation au Canada) of any property or thing or any proceeds of any property or thing is prohibited in rem if all or part of the property, thing or proceeds was obtained by or derived directly or indirectly from (a) the commission in Canada of an offence punishable by indictment, or (b) an act or omission anywhere that, if it had occurred in Canada, would have constituted an offence punishable by indictment.",
        [
            "Property, a thing or proceeds of any property or thing is imported into Canada or exported from Canada.",
            "All or part of the property, thing or proceeds was obtained by or derived directly or indirectly from either (a) the commission in Canada of an offence punishable by indictment or (b) an act or omission anywhere that, if it had occurred in Canada, would have constituted an offence punishable by indictment.",
        ],
        "The importation into Canada or exportation from Canada of any property or thing or any proceeds of any property or thing is prohibited if all or part of the property, thing or proceeds was obtained by or derived directly or indirectly from (a) the commission in Canada of an offence punishable by indictment; or (b) an act or omission anywhere that, if it had occurred in Canada, would have constituted an offence punishable by indictment.",
        defLinks=["CC-2-PROP"],
    ),
    R(
        "CC-355.4",
        "355.4",
        "355.4",
        "prohibition",
        "everyone",
        "Everyone commits an offence who has in their possession, for the purpose of trafficking, any property or thing or any proceeds of any property or thing knowing that all or part of the property, thing or proceeds was obtained by or derived directly or indirectly from (a) the commission in Canada of an offence punishable by indictment, or (b) an act or omission anywhere that, if it had occurred in Canada, would have constituted an offence punishable by indictment.",
        [
            "The person has in their possession any property or thing or any proceeds of any property or thing.",
            "The possession is for the purpose of trafficking.",
            "The person knows that all or part of the property, thing or proceeds was obtained by or derived directly or indirectly from either (a) the commission in Canada of an offence punishable by indictment or (b) an act or omission anywhere that, if it had occurred in Canada, would have constituted an offence punishable by indictment.",
        ],
        "Everyone commits an offence who has in their possession, for the purpose of trafficking, any property or thing or any proceeds of any property or thing knowing that all or part of the property, thing or proceeds was obtained by or derived directly or indirectly from (a) the commission in Canada of an offence punishable by indictment; or (b) an act or omission anywhere that, if it had occurred in Canada, would have constituted an offence punishable by indictment.",
        defLinks=["CC-2-PERSON", "CC-2-PROP", "CC-4-3", "CC-355.1"],
    ),
    R(
        "CC-355.5-A",
        "355.5(a)",
        "355.5",
        "penalty",
        "everyone who commits an offence under section 355.2 or 355.4",
        "Everyone who commits an offence under section 355.2 or 355.4 is, if the value of the subject matter of the offence is more than $5,000, guilty of an indictable offence and liable to imprisonment for a term of not more than 14 years.",
        [
            "The person commits an offence under section 355.2 or 355.4.",
            "The value of the subject matter of the offence is more than $5,000.",
        ],
        "Everyone who commits an offence under section 355.2 or 355.4 (a) is, if the value of the subject matter of the offence is more than $5,000, guilty of an indictable offence and liable to imprisonment for a term of not more than 14 years;",
        amounts=[("maximum term of imprisonment on indictment, years", 14, 1)],
        defLinks=["CC-2-PERSON"],
    ),
    R(
        "CC-355.5-B",
        "355.5(b)",
        "355.5",
        "penalty",
        "everyone who commits an offence under section 355.2 or 355.4",
        "Everyone who commits an offence under section 355.2 or 355.4 is, if the value of the subject matter of the offence is not more than $5,000, guilty of (i) an indictable offence and liable to imprisonment for a term of not more than five years, or (ii) an offence punishable on summary conviction.",
        [
            "The person commits an offence under section 355.2 or 355.4.",
            "The value of the subject matter of the offence is not more than $5,000.",
        ],
        "(b) is, if the value of the subject matter of the offence is not more than $5,000, (i) guilty of an indictable offence and liable to imprisonment for a term of not more than five years, or (ii) guilty of an offence punishable on summary conviction.",
        amounts=[("maximum term of imprisonment on indictment, years", 5, 1)],
        defLinks=["CC-2-PERSON"],
    ),
    R(
        "CC-357-OFF",
        "357",
        "357",
        "prohibition",
        "every person",
        "Every person commits an offence who brings into or has in Canada anything that they have obtained outside Canada (French: à l’étranger) by an act that, if it had been committed in Canada, would have been the offence of theft or an offence under section 342 or 354.",
        [
            "The person brings into Canada or has in Canada a thing.",
            "The person obtained that thing outside Canada (French: à l’étranger) by an act that, if it had been committed in Canada, would have been the offence of theft or an offence under section 342 or 354.",
        ],
        "Every person who brings into or has in Canada anything that they have obtained outside Canada by an act that, if it had been committed in Canada, would have been the offence of theft or an offence under section 342 or 354 is guilty of (a) an indictable offence and liable to imprisonment for a term of not more than 10 years; or (b) an offence punishable on summary conviction.",
        defLinks=["CC-2-PERSON"],
    ),
    R(
        "CC-357-PEN",
        "357",
        "357",
        "penalty",
        "every person who commits an offence under section 357",
        "Every person who commits an offence under section 357 is guilty of (a) an indictable offence and liable to imprisonment for a term of not more than 10 years, or (b) an offence punishable on summary conviction.",
        [
            "The person commits an offence under section 357 by bringing into or having in Canada anything obtained outside Canada by an act that, if committed in Canada, would have been theft or an offence under section 342 or 354.",
        ],
        "Every person who brings into or has in Canada anything that they have obtained outside Canada by an act that, if it had been committed in Canada, would have been the offence of theft or an offence under section 342 or 354 is guilty of (a) an indictable offence and liable to imprisonment for a term of not more than 10 years; or (b) an offence punishable on summary conviction.",
        amounts=[("maximum term of imprisonment on indictment, years", 10, 1)],
        defLinks=["CC-2-PERSON"],
    ),
    R(
        "CC-358",
        "358",
        "358",
        "definition",
        "the Act",
        "For the purposes of sections 342 and 354 and paragraph 356(1)(b), the offence of having in possession is complete when a person has, alone or jointly with another person, possession of or control over anything mentioned in those sections or when the person aids in concealing or disposing of it, as the case may be.",
        [
            "For the purposes of sections 342 and 354 and paragraph 356(1)(b).",
            "The person either has, alone or jointly with another person, possession of or control over anything mentioned in those sections, or aids in concealing or disposing of it, as the case may be.",
        ],
        "For the purposes of sections 342 and 354 and paragraph 356(1)(b), the offence of having in possession is complete when a person has, alone or jointly with another person, possession of or control over anything mentioned in those sections or when he aids in concealing or disposing of it, as the case may be.",
        defLinks=["CC-2-PERSON", "CC-4-3"],
    ),
]

COMBOS = []
LIFTED = {
    "CC-355.2": "traffickingOffence",
    "CC-355.3": "inRemBorderProhibition",
    "CC-355.4": "possessionForTraffickingOffence",
    "CC-355.5-A": "punishmentOver5000",
    "CC-355.5-B": "punishmentNotOver5000",
    "CC-357-OFF": "bringingIntoCanadaOffence",
    "CC-357-PEN": "bringingIntoCanadaOffence",
    "CC-358": "possessionComplete",
}

GOLDEN = [
    ("traffic_definition_is_definition", "rule_CC_355_1.kind = .definition"),
    ("trafficking_offence_is_prohibition", "rule_CC_355_2.kind = .prohibition"),
    ("trafficking_links_traffic_def", 'rule_CC_355_2.defLinks.contains "CC-355.1" = true'),
    ("in_rem_prohibition_is_prohibition", "rule_CC_355_3.kind = .prohibition"),
    ("in_rem_prohibition_excludes_traffic_def", 'rule_CC_355_3.defLinks.contains "CC-355.1" = false'),
    ("possession_for_trafficking_links_possession", 'rule_CC_355_4.defLinks.contains "CC-4-3" = true'),
    ("punishment_over_5000_is_penalty", "rule_CC_355_5_A.kind = .penalty"),
    ("punishment_up_to_5000_is_penalty", "rule_CC_355_5_B.kind = .penalty"),
    ("bringing_into_canada_offence_is_prohibition", "rule_CC_357_OFF.kind = .prohibition"),
    ("bringing_into_canada_penalty_is_penalty", "rule_CC_357_PEN.kind = .penalty"),
    ("possession_complete_is_definition", "rule_CC_358.kind = .definition"),
    ("possession_complete_links_possession", 'rule_CC_358.defLinks.contains "CC-4-3" = true'),
]

NUMBER_WORDS = {2: "two", 5: "five", 6: "six", 7: "seven", 10: "ten", 14: "fourteen"}


def strip_tags(s):
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def section_texts(path):
    """First Section element per label, in document order (the
    body section; schedules and related provisions come later)."""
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
        "-- Generated by tools/rules_cc-trafficking-stolen-property.py from its "
        "encoded rule data. Do not edit by hand."
    )
    lines.append(
        "-- Criminal Code (C-46): rules block cc-trafficking-stolen-property "
        "(Part IX, ss. 355.1-355.5, 357, 358)."
    )
    lines.append("import CaLaw.Rules")
    lines.append("")
    lines.append("set_option maxRecDepth 8192")
    lines.append("set_option maxHeartbeats 0")
    lines.append("")
    lines.append("namespace CaLaw.Rules.CcTraffickingStolenProperty")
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
        if r.get("traffickingStolenPropertyCond"):
            lines.append(f"    defLinks := [{links}],")
            lines.append(
                f"    traffickingStolenPropertyCond := some .{r['traffickingStolenPropertyCond']} }}"
            )
        else:
            lines.append(f"    defLinks := [{links}] }}")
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
    lines.extend("""private def traffickingOver5000Case : TraffickingStolenPropertyCase :=
  { trafficsInPropertyOrProceeds := true, knowsProceedsOfIndictableOrigin := true,
    subjectMatterValueDollars := 8000 }

example : TraffickingStolenPropertyCond.eval traffickingOver5000Case .traffickingOffence = true := by decide
example : TraffickingStolenPropertyCond.eval traffickingOver5000Case .punishmentOver5000 = true := by decide
example : TraffickingStolenPropertyCond.eval traffickingOver5000Case .punishmentNotOver5000 = false := by decide
example : TraffickingStolenPropertyCond.eval
    { traffickingOver5000Case with knowsProceedsOfIndictableOrigin := false }
    .traffickingOffence = false := by decide

private def possessionExactly5000Case : TraffickingStolenPropertyCase :=
  { hasPossessionOfPropertyOrProceeds := true, forPurposeOfTrafficking := true,
    knowsProceedsOfIndictableOrigin := true, subjectMatterValueDollars := 5000 }

example : TraffickingStolenPropertyCond.eval possessionExactly5000Case .possessionForTraffickingOffence = true := by decide
example : TraffickingStolenPropertyCond.eval possessionExactly5000Case .punishmentOver5000 = false := by decide
example : TraffickingStolenPropertyCond.eval possessionExactly5000Case .punishmentNotOver5000 = true := by decide
example : TraffickingStolenPropertyCond.eval
    { possessionExactly5000Case with forPurposeOfTrafficking := false }
    .possessionForTraffickingOffence = false := by decide

private def inRemExportNoKnowledge : TraffickingStolenPropertyCase :=
  { importedIntoOrExportedFromCanada := true, proceedsOfIndictableOrigin := true,
    knowsProceedsOfIndictableOrigin := false, subjectMatterValueDollars := 10000 }

example : TraffickingStolenPropertyCond.eval inRemExportNoKnowledge .inRemBorderProhibition = true := by decide
example : TraffickingStolenPropertyCond.eval inRemExportNoKnowledge .traffickingOffence = false := by decide
example : TraffickingStolenPropertyCond.eval inRemExportNoKnowledge .punishmentOver5000 = false := by decide

private def stolenAbroadCase : TraffickingStolenPropertyCase :=
  { bringsIntoOrHasInCanada := true, obtainedOutsideCanadaByTheftOr342Or354 := true }

example : TraffickingStolenPropertyCond.eval stolenAbroadCase .bringingIntoCanadaOffence = true := by decide
example : TraffickingStolenPropertyCond.eval
    { stolenAbroadCase with bringsIntoOrHasInCanada := false }
    .bringingIntoCanadaOffence = false := by decide

example : TraffickingStolenPropertyCond.eval
    { scope358 := .s354, aidsInConcealingOrDisposing := true }
    .possessionComplete = true := by decide
example : TraffickingStolenPropertyCond.eval
    { scope358 := .s356_1_b, hasPossessionOrControlAloneOrJointly := true }
    .possessionComplete = true := by decide
example : TraffickingStolenPropertyCond.eval
    { scope358 := .other, aidsInConcealingOrDisposing := true }
    .possessionComplete = false := by decide
example : rule_CC_355_1.traffickingStolenPropertyCond = none := by decide
example : rule_CC_355_5_A.traffickingStolenPropertyCond.any
    (TraffickingStolenPropertyCond.eval traffickingOver5000Case) = true := by decide
example : rule_CC_355_5_B.traffickingStolenPropertyCond.any
    (TraffickingStolenPropertyCond.eval possessionExactly5000Case) = true := by decide
example : rule_CC_357_PEN.traffickingStolenPropertyCond.any
    (TraffickingStolenPropertyCond.eval stolenAbroadCase) = true := by decide
""".splitlines())
    lines.append("")
    lines.append("end CaLaw.Rules.CcTraffickingStolenProperty")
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
        actual = hashlib.sha256(
            open(os.path.join(ROOT, "src-data", "laws-lois-xml", rel), "rb").read().replace(b"\r\n", b"\n")
        ).hexdigest()
        if actual != expected:
            raise ValueError(f"source digest mismatch for {rel}: {actual}")
    cache = json.load(open(CACHE))
    acts = {inst["chapter"]: inst for inst in cache["en-acts"]}
    inst = acts[CHAPTER]
    labels = [
        s["label"]
        for s in inst["sections"]
        if s["ctx"] == "body" and s["label"] in SCOPE_SECTIONS
    ]
    texts = section_texts(os.path.join(XML_DIR, inst["file"]))
    texts = {k: re.sub(r" +([,;:.])", r"\1", v) for k, v in texts.items()}
    rules = [
        (
            dict(rule, traffickingStolenPropertyCond=LIFTED[rule["id"]])
            if rule["id"] in LIFTED
            else dict(rule)
        )
        for rule in DATA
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
    definition_ids = ["CC-2-PERSON", "CC-2-PROP", "CC-4-3", "CC-355.1", "CC-358"]
    provisions = {r["provision"] for r in rules}
    if {r["section"] for r in rules} != SCOPE_SECTIONS:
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
        f.write("\n")
    golden_cases = [
        {
            "id": "trafficking_over_5000_strictly_indictable",
            "facts": "A person sells stolen electronics worth $8,000 knowing they were obtained by an indictable offence in Canada.",
            "expected": "Sections 355.1 and 355.2 establish the trafficking offence. Paragraph 355.5(a) governs punishment because value exceeds $5,000: strictly indictable, maximum 14 years imprisonment.",
            "rules": ["CC-355.1", "CC-355.2", "CC-355.5-A"],
        },
        {
            "id": "possession_for_trafficking_exactly_5000_boundary",
            "facts": "A person possesses stolen tools worth exactly $5,000 for the purpose of offering them for sale, knowing they were derived from an indictable offence.",
            "expected": "Sections 355.1 and 355.4 establish possession for the purpose of trafficking. Because value is not more than $5,000, paragraph 355.5(b) applies (hybrid: up to five years on indictment or summary conviction), not paragraph 355.5(a).",
            "rules": ["CC-355.1", "CC-355.4", "CC-355.5-A", "CC-355.5-B"],
        },
        {
            "id": "in_rem_border_prohibition_without_knowledge",
            "facts": "Stolen vehicle parts derived from an indictable offence abroad are exported from Canada without proof that the carrier knew of their criminal origin.",
            "expected": "Section 355.3 prohibits exportation in rem without requiring knowledge. Sections 355.2 and 355.5 do not apply absent knowledge.",
            "rules": ["CC-355.2", "CC-355.3", "CC-355.5-A"],
        },
        {
            "id": "bringing_into_canada_stolen_abroad",
            "facts": "A person brings into Canada a watch obtained outside Canada by an act that, if committed in Canada, would have been theft.",
            "expected": "Section 357 creates a hybrid offence liable to up to 10 years imprisonment on indictment or summary conviction, regardless of whether value exceeds $5,000.",
            "rules": ["CC-357-OFF", "CC-357-PEN"],
        },
        {
            "id": "possession_complete_scope_s358",
            "facts": "A person aids in concealing stolen goods covered by section 354 without personally holding them.",
            "expected": "Under section 358, the offence of having in possession under section 354 (and s. 342 and para. 356(1)(b)) is complete upon aiding in concealing or disposing. Section 358 does not list section 355.4 or section 357.",
            "rules": ["CC-358"],
        },
    ]
    with open(GOLDEN_OUT, "w", encoding="utf-8") as f:
        json.dump(golden_cases, f, indent=2, ensure_ascii=False)
        f.write("\n")
    total_edges = sum(len(r["overrides"]) for r in rules)
    encoded_edges = sum(
        1 for r in rules for o in r["overrides"] if o["targetEncoded"]
    )
    unencoded_edges = total_edges - encoded_edges
    print(
        f"{CHAPTER} cc-trafficking-stolen-property: {len(rules)} rules, "
        f"{total_edges} override edges ({encoded_edges} encoded, "
        f"{unencoded_edges} unencoded), "
        f"{sum(len(r['defLinks']) for r in rules)} definition links, "
        f"rendered CcTraffickingStolenProperty.lean"
    )
    if failures:
        print(f"\n{len(failures)} CHECK FAILURES:")
        for x in failures:
            print(" -", x)
        sys.exit(1)
    print("all quote, override-words, section, and defLink checks pass")


if __name__ == "__main__":
    main()
