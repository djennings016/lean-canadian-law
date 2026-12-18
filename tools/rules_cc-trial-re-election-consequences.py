#!/usr/bin/env python3
"""Generate CaLaw/Rules/CcTrialReElectionConsequences.lean and results/cc-trial-re-election-consequences-rules.json.

Criminal Code (R.S.C., 1985, c. C-46), Part XIX, ss. 563, 563.1, 564 (repealed) and 565.
Pinned Justice Canada Criminal Code XML: point-in-time 2026-07-18, current to 2026-07-21.
Claim #1653 (Steward-approved child split recorded on #1342, Ref #975).
Statement hash: stmt-4fa0e5e3.
"""

from __future__ import annotations

from hashlib import sha256
import json
from pathlib import Path
import re
from xml.etree import ElementTree as ET

from accounting import find_labelled, norm

ROOT = Path(__file__).resolve().parent.parent
LEAN_OUT = ROOT / "CaLaw" / "Rules" / "CcTrialReElectionConsequences.lean"
JSON_OUT = ROOT / "results" / "cc-trial-re-election-consequences-rules.json"

SECTION_LABELS = ["563", "563.1", "565"]

PIN = "855cdfc65207a6906c414e09a77d7f93267c5356"
LIMS = "{http://justice.gc.ca/lims}"
SOURCE_DIGESTS = (
    ("eng/acts/C-46.xml", "acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518"),
    ("fra/lois/C-46.xml", "b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679"),
)
PROVIDERS = {
    "CcAppealsSupremeCourt": ("cc-appeals-supreme-court", ("CC-2-PROVINCIAL-COURT-JUDGE",)),
    "CcJuryPriorConvictionsJurisdiction": ("cc-jury-prior-convictions-jurisdiction", ("CC-2-JUSTICE",)),
    "CcJuryQualificationsEmpanelling": ("cc-jury-qualifications-empanelling", ("CC-2-CLERK", "CC-2-IND")),
}

RULES = [
    {
        "id": "CC-563-a",
        "provision": "563(a)",
        "section": "563",
        "kind": "duty",
        "actor": "the provincial court judge",
        "statement": (
            "Where an accused re-elects under section 561 to be tried by a provincial court judge, "
            "the accused must be tried on the information that was before the justice at the "
            "preliminary inquiry, if applicable, subject to any amendments to the information that "
            "may be allowed by the provincial court judge by whom the accused is tried."
        ),
        "conditions": [
            "The accused re-elects under section 561 to be tried by a provincial court judge.",
            "A preliminary inquiry applicable to the re-elected charge was held and the information was before the justice at that inquiry.",
        ],
        "amounts": [],
        "overrides": [
            {
                "kind": "subjectTo",
                "target": "amendments to the information allowed by the trial provincial court judge",
                "targetEncoded": False,
                "words": "subject to any amendments to the information that may be allowed by the provincial court judge by whom the accused is tried",
                "note": "Trial on the preliminary-inquiry information is subject to any amendments permitted by the presiding provincial court judge."
            }
        ],
        "quote": "the accused shall be tried on the information that was before the justice at the preliminary inquiry, if applicable, subject to any amendments to the information that may be allowed by the provincial court judge by whom the accused is tried",
        "defLinks": ["CC-2-PROVINCIAL-COURT-JUDGE", "CC-2-JUSTICE"],
        "formula": None,
    },
    {
        "id": "CC-563-b",
        "provision": "563(b)",
        "section": "563",
        "kind": "duty",
        "actor": "the provincial court judge before whom the re-election is made",
        "statement": (
            "Where an accused re-elects under section 561 to be tried by a provincial court judge, "
            "the provincial court judge before whom the re-election is made must endorse on the "
            "information a record of the re-election."
        ),
        "conditions": [
            "The accused re-elects under section 561 to be tried by a provincial court judge."
        ],
        "amounts": [],
        "overrides": [],
        "quote": "the provincial court judge before whom the re-election is made shall endorse on the information a record of the re-election.",
        "defLinks": ["CC-2-PROVINCIAL-COURT-JUDGE"],
        "formula": None,
    },
    {
        "id": "CC-563.1-1-a",
        "provision": "563.1(1)(a)",
        "section": "563.1",
        "kind": "duty",
        "actor": "the judge",
        "statement": (
            "In Nunavut, if an accused re-elects under section 561.1 to be tried by a judge "
            "without a jury and does not request a preliminary inquiry under subsection 536.1(3) "
            "or is not entitled to make such a request under that subsection, the accused must be "
            "tried on the information that was before the justice of the peace or judge at the "
            "preliminary inquiry, if applicable, subject to any amendments that may be allowed by "
            "the judge by whom the accused is tried."
        ),
        "conditions": [
            "The criminal proceedings are in Nunavut.",
            "The accused re-elects under section 561.1 to be tried by a judge without a jury.",
            "The accused does not request a preliminary inquiry under subsection 536.1(3) or is not entitled to make such a request under that subsection.",
            "A preliminary inquiry applicable to the re-elected charge was held and the information was before the justice of the peace or judge at that inquiry.",
        ],
        "amounts": [],
        "overrides": [
            {
                "kind": "subjectTo",
                "target": "amendments to the information allowed by the trial judge",
                "targetEncoded": False,
                "words": "subject to any amendments that may be allowed by the judge by whom the accused is tried",
                "note": "Trial on the preliminary-inquiry information in Nunavut is subject to any amendments permitted by the presiding judge."
            }
        ],
        "quote": "the accused shall be tried on the information that was before the justice of the peace or judge at the preliminary inquiry, if applicable, subject to any amendments that may be allowed by the judge by whom the accused is tried",
        "defLinks": ["CC-2-JUSTICE"],
        "formula": None,
    },
    {
        "id": "CC-563.1-1-b",
        "provision": "563.1(1)(b)",
        "section": "563.1",
        "kind": "duty",
        "actor": "the judge before whom the re-election is made",
        "statement": (
            "In Nunavut, if an accused re-elects under section 561.1 to be tried by a judge "
            "without a jury and does not request a preliminary inquiry under subsection 536.1(3) "
            "or is not entitled to make such a request under that subsection, the judge before "
            "whom the re-election is made must endorse on the information a record of the re-election."
        ),
        "conditions": [
            "The criminal proceedings are in Nunavut.",
            "The accused re-elects under section 561.1 to be tried by a judge without a jury.",
            "The accused does not request a preliminary inquiry under subsection 536.1(3) or is not entitled to make such a request under that subsection."
        ],
        "amounts": [],
        "overrides": [],
        "quote": "the judge before whom the re-election is made shall endorse on the information a record of the re-election.",
        "defLinks": [],
        "formula": None,
    },
    {
        "id": "CC-563.1-2",
        "provision": "563.1(2)",
        "section": "563.1",
        "kind": "applicationGate",
        "actor": "the Act",
        "statement": (
            "Section 563.1 applies in place of section 563 in criminal proceedings in Nunavut."
        ),
        "conditions": [
            "The criminal proceedings are in Nunavut."
        ],
        "amounts": [],
        "overrides": [
            {
                "kind": "exception",
                "target": "563(a)",
                "targetEncoded": True,
                "words": "This section, and not section 563, applies in respect of criminal proceedings in Nunavut.",
                "note": "Displaces s. 563(a) in favour of s. 563.1 for criminal proceedings in Nunavut."
            },
            {
                "kind": "exception",
                "target": "563(b)",
                "targetEncoded": True,
                "words": "This section, and not section 563, applies in respect of criminal proceedings in Nunavut.",
                "note": "Displaces s. 563(b) in favour of s. 563.1 for criminal proceedings in Nunavut."
            }
        ],
        "quote": "This section, and not section 563, applies in respect of criminal proceedings in Nunavut.",
        "defLinks": [],
        "formula": None,
    },
    {
        "id": "CC-565-1",
        "provision": "565(1)",
        "section": "565",
        "kind": "definition",
        "actor": "the Act",
        "statement": (
            "If an accused is ordered to stand trial for an offence that, under Part XIX, may be "
            "tried by a judge without a jury, the accused is, for the purposes of the provisions "
            "of Part XIX relating to election and re-election, deemed to have elected to be tried "
            "by a court composed of a judge and jury if: (a) the justice of the peace, provincial "
            "court judge, or judge declined to record the election or re-election of the accused "
            "under section 567 or subsection 567.1(1); or (b) the accused does not elect when put "
            "to an election under section 536 or 536.1."
        ),
        "conditions": [
            "The accused is ordered to stand trial for an offence that, under Part XIX, may be tried by a judge without a jury.",
            "Either the justice of the peace, provincial court judge, or judge declined to record the election or re-election under section 567 or subsection 567.1(1), or the accused does not elect when put to an election under section 536 or 536.1."
        ],
        "amounts": [],
        "overrides": [
            {
                "kind": "deeming",
                "target": "election to be tried by a court composed of a judge and jury",
                "targetEncoded": False,
                "words": "be deemed to have elected to be tried by a court composed of a judge and jury",
                "note": "Deems a judge-and-jury election for Part XIX election and re-election provisions when election was declined under s. 567/567.1(1) or omitted under s. 536/536.1."
            }
        ],
        "quote": "If an accused is ordered to stand trial for an offence that, under this Part, may be tried by a judge without a jury, the accused shall, for the purposes of the provisions of this Part relating to election and re-election, be deemed to have elected to be tried by a court composed of a judge and jury",
        "defLinks": ["CC-2-JUSTICE", "CC-2-PROVINCIAL-COURT-JUDGE"],
        "formula": None,
    },
    {
        "id": "CC-565-2-deem",
        "provision": "565(2)",
        "section": "565",
        "kind": "definition",
        "actor": "the Act",
        "statement": (
            "If an accused is to be tried after an indictment has been preferred against the "
            "accused on the basis of a consent or order given under section 577, the accused is, "
            "for the purposes of the provisions of Part XIX relating to election and re-election, "
            "deemed to have elected to be tried by a court composed of a judge and jury."
        ),
        "conditions": [
            "The accused is to be tried after an indictment has been preferred on the basis of a consent or order given under section 577."
        ],
        "amounts": [],
        "overrides": [
            {
                "kind": "deeming",
                "target": "election for trial by judge and jury",
                "targetEncoded": False,
                "words": "deemed to have elected to be tried by a court composed of a judge and jury",
                "note": "The judge-and-jury election deeming applies on a qualifying direct indictment irrespective of preliminary inquiry entitlement."
            }
        ],
        "quote": "deemed to have elected to be tried by a court composed of a judge and jury",
        "defLinks": ["CC-2-IND"],
        "formula": None,
    },
    {
        "id": "CC-565-2-deem-inquiry",
        "provision": "565(2)",
        "section": "565",
        "kind": "definition",
        "actor": "the Act",
        "statement": (
            "For the Part XIX election and re-election provisions, an accused to be tried after "
            "an indictment preferred on the basis of a section 577 consent or order is deemed "
            "not to have requested a preliminary inquiry under subsection 536(4) or 536.1(3) "
            "if the accused was entitled to make that request."
        ),
        "conditions": [
            "The accused is to be tried after an indictment has been preferred on the basis of a consent or order given under section 577.",
            "The accused was entitled to request a preliminary inquiry under subsection 536(4) or 536.1(3).",
        ],
        "amounts": [],
        "overrides": [
            {
                "kind": "deeming",
                "target": "non-request of a preliminary inquiry",
                "targetEncoded": False,
                "words": "not to have requested a preliminary inquiry under subsection 536(4) or 536.1(3), if they were entitled to make such a request",
                "note": "Preliminary inquiry entitlement gates this effect alone."
            }
        ],
        "quote": "not to have requested a preliminary inquiry under subsection 536(4) or 536.1(3), if they were entitled to make such a request",
        "defLinks": ["CC-2-IND"],
        "formula": None,
    },
    {
        "id": "CC-565-2-reelect",
        "provision": "565(2)",
        "section": "565",
        "kind": "permission",
        "actor": "the accused",
        "statement": (
            "An accused who is to be tried after an indictment has been preferred on the basis of "
            "a consent or order given under section 577 may re-elect to be tried by a judge "
            "without a jury without a preliminary inquiry."
        ),
        "conditions": [
            "The accused is to be tried after an indictment has been preferred on the basis of a consent or order given under section 577."
        ],
        "amounts": [],
        "overrides": [],
        "quote": "and may re-elect to be tried by a judge without a jury without a preliminary inquiry.",
        "defLinks": ["CC-2-IND"],
        "formula": None,
    },
    {
        "id": "CC-565-3-notice",
        "provision": "565(3)",
        "section": "565",
        "kind": "duty",
        "actor": "the accused",
        "statement": (
            "If an accused intends to re-elect under subsection 565(2), the accused must give "
            "notice in writing to a judge or clerk of the court where the indictment has been "
            "filed or preferred."
        ),
        "conditions": [
            "The accused intends to re-elect under subsection 565(2)."
        ],
        "amounts": [],
        "overrides": [],
        "quote": "If an accused intends to re-elect under subsection (2), the accused shall give notice in writing to a judge or clerk of the court where the indictment has been filed or preferred.",
        "defLinks": ["CC-2-CLERK", "CC-2-IND"],
        "formula": None,
    },
    {
        "id": "CC-565-3-transmit",
        "provision": "565(3)",
        "section": "565",
        "kind": "duty",
        "actor": "the judge or clerk of the court where the indictment has been filed or preferred",
        "statement": (
            "On receipt of the accused's written notice under subsection 565(3), the judge or "
            "clerk must notify a judge having jurisdiction or clerk of the court by which the "
            "accused wishes to be tried of the accused's intention to re-elect, and send to that "
            "judge or clerk any indictment, appearance notice, undertaking, or release order "
            "given by or issued to the accused (French: visant le prévenu), any summons or "
            "warrant issued under section 578, and any evidence taken before a coroner that is in "
            "the possession of the first-mentioned judge or clerk."
        ),
        "conditions": [
            "The judge or clerk of the court where the indictment has been filed or preferred receives the accused's written notice of intention to re-elect under subsection 565(3)."
        ],
        "amounts": [],
        "overrides": [],
        "quote": "The judge or clerk shall, on receipt of the notice, notify a judge having jurisdiction or clerk of the court by which the accused wishes to be tried of the accused’s intention to re-elect and send to that judge or clerk any indictment, appearance notice, undertaking or release order given by or issued to the accused, any summons or warrant issued under section 578 and any evidence taken before a coroner that is in the possession of the first-mentioned judge or clerk.",
        "defLinks": ["CC-2-CLERK", "CC-2-IND"],
        "formula": None,
    },
    {
        "id": "CC-565-4",
        "provision": "565(4)",
        "section": "565",
        "kind": "applicationGate",
        "actor": "the Act",
        "statement": (
            "Subsections 561(6) and (7), or subsections 561.1(8) and (9), as the case may be, "
            "apply to a re-election made under subsection 565(3) (French: s'appliquent au nouveau "
            "choix, without repeating the subsection (3) reference)."
        ),
        "conditions": [
            "A re-election is made under subsection 565(3)."
        ],
        "amounts": [],
        "overrides": [],
        "quote": "Subsections 561(6) and (7), or subsections 561.1(8) and (9), as the case may be, apply to a re-election made under subsection (3).",
        "defLinks": [],
        "formula": None,
    },
]


def lean_name(rule_id: str) -> str:
    return "rule_" + rule_id.replace("-", "_").replace(".", "p")


def lean_str(s: str) -> str:
    return json.dumps(s, ensure_ascii=False)


def lean_str_list(items: list[str]) -> str:
    if not items:
        return "[]"
    return "[" + ", ".join(lean_str(x) for x in items) + "]"


def lean_amounts(items: list[list]) -> str:
    if not items:
        return "[]"
    parts = []
    for name, num, den in items:
        if den == 1:
            parts.append(f"({lean_str(name)}, Amount.ofInt {num})")
        else:
            parts.append(f"({lean_str(name)}, ⟨{num}, {den}⟩)")
    return "[" + ", ".join(parts) + "]"


def lean_overrides(items: list[dict]) -> str:
    if not items:
        return "[]"
    parts = []
    for ov in items:
        parts.append(
            "{ "
            f"kind := .{ov['kind']}, "
            f"target := {lean_str(ov['target'])}, "
            f"targetEncoded := {'true' if ov['targetEncoded'] else 'false'}, "
            f"words := {lean_str(ov['words'])}, "
            f"note := {lean_str(ov['note'])} "
            "}"
        )
    return "[" + ", ".join(parts) + "]"


def build_lean() -> str:
    lines = [
        "-- Generated by tools/rules_cc-trial-re-election-consequences.py. Do not edit by hand.",
        "-- Criminal Code Part XIX, ss. 563, 563.1, 564 (repealed) and 565 (pinned XML 2026-07-18 / current-date 2026-07-21).",
        "-- Claim #1653 (Ref #1342, Ref #975), statement hash stmt-4fa0e5e3.",
        "import CaLaw.Rules",
        *(f"import CaLaw.Rules.{module}" for module in PROVIDERS),
        "",
        "set_option maxRecDepth 16384",
        "",
        "namespace CaLaw.Rules.CcTrialReElectionConsequences",
        "open CaLaw.Rules",
        "",
    ]

    rule_names = []
    for r in RULES:
        name = lean_name(r["id"])
        rule_names.append(name)
        lines.append(f"def {name} : Rule :=")
        lines.append(f"  {{ id := {lean_str(r['id'])},")
        lines.append(f"    provision := {lean_str(r['provision'])},")
        lines.append(f"    sectionLabel := {lean_str(r['section'])},")
        lines.append(f"    kind := .{r['kind']},")
        lines.append(f"    actor := {lean_str(r['actor'])},")
        lines.append(f"    statement := {lean_str(r['statement'])},")
        lines.append(f"    conditions := {lean_str_list(r['conditions'])},")
        lines.append(f"    amounts := {lean_amounts(r['amounts'])},")
        lines.append(f"    overrides := {lean_overrides(r['overrides'])},")
        lines.append(f"    quote := {lean_str(r['quote'])},")
        lines.append(f"    defLinks := {lean_str_list(r['defLinks'])} }}")
        lines.append("")

    lines.append(f"def sectionLabels : List String := {lean_str_list(SECTION_LABELS)}")
    definition_ids = ", ".join(
        f"{module}.{lean_name(rule_id)}.id"
        for module, (_, rule_ids) in PROVIDERS.items()
        for rule_id in rule_ids
    )
    lines.append(f"def definitionIds : List String := [{definition_ids}]")
    lines.append(f"def rules : List Rule := [{', '.join(rule_names)}]")
    lines.append("")
    lines.append("theorem ids_unique : idsUnique rules = true := by decide")
    lines.append("theorem sections_exist : sectionsExist sectionLabels rules = true := by decide")
    lines.append("theorem provisions_match_sections : provisionsMatchSections rules = true := by decide")
    lines.append("theorem quotes_present : quotesPresent rules = true := by decide")
    lines.append("theorem overrides_resolve : overridesResolve rules = true := by decide")
    lines.append("theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide")
    lines.append("")
    lines.append("theorem nunavut_displaces_s563 :")
    lines.append('  edgeExists rules "CC-563.1-2" "563(a)" .exception = true ∧')
    lines.append('  edgeExists rules "CC-563.1-2" "563(b)" .exception = true := by decide')
    lines.append("")
    lines.append("theorem deemed_jury_elections_encoded :")
    lines.append('  edgeExists rules "CC-565-1" "election to be tried by a court composed of a judge and jury" .deeming = true ∧')
    lines.append('  edgeExists rules "CC-565-2-deem" "election for trial by judge and jury" .deeming = true := by decide')
    lines.append("")
    lines.append("theorem preliminary_inquiry_nonrequest_has_its_own_gate :")
    lines.append('  edgeExists rules "CC-565-2-deem-inquiry" "non-request of a preliminary inquiry" .deeming = true ∧')
    lines.append('  rule_CC_565_2_deem_inquiry.conditions = rule_CC_565_2_deem.conditions ++')
    lines.append('    ["The accused was entitled to request a preliminary inquiry under subsection 536(4) or 536.1(3)."] ∧')
    lines.append("  rule_CC_565_2_reelect.conditions = rule_CC_565_2_deem.conditions := by decide")
    lines.append("")
    lines.append("end CaLaw.Rules.CcTrialReElectionConsequences")
    lines.append("")
    return "\n".join(lines)


def provision_node(sections: dict, citation: str) -> ET.Element:
    node = sections[citation.split("(", 1)[0]]
    for label in re.findall(r"\(([^()]+)\)", citation):
        node = find_labelled(node, label)
        if node is None:
            raise ValueError(f"Missing source provision {citation}")
    return node


def check_sources() -> None:
    if (ROOT / "docs/source-commit.txt").read_text().strip() != PIN:
        raise ValueError("Unexpected source manifest pin")
    source_texts = []
    amendments = {
        "563(a)": "2019-09-19",
        "563.1(1)(a)": "2019-09-19",
        "565(1)": "2019-09-19",
        "565(1.1)": "2019-09-19",
        "565(2)": "2019-09-19",
        "565(3)": "2019-12-18",
    }
    for relative, expected_digest in SOURCE_DIGESTS:
        raw = (ROOT / "src-data" / "laws-lois-xml" / relative).read_bytes()
        if sha256(raw).hexdigest() != expected_digest:
            raise ValueError(f"Unexpected digest for {relative}")
        root = ET.fromstring(raw)
        if (root.get(LIMS + "pit-date"), root.get(LIMS + "current-date")) != ("2026-07-18", "2026-07-21"):
            raise ValueError(f"Unexpected source dates for {relative}")
        sections = {
            node.findtext("Label"): node
            for node in root.findall("Body/Section")
            if node.findtext("Label") in {*SECTION_LABELS, "564"}
        }
        for citation, expected in amendments.items():
            if provision_node(sections, citation).get(LIMS + "inforce-start-date") != expected:
                raise ValueError(f"Unexpected source date for {citation} in {relative}")
        repeal = "abrogé" if relative.startswith("fra/") else "repealed"
        for citation in ("564", "565(1.1)"):
            if repeal not in norm("".join(provision_node(sections, citation).itertext())):
                raise ValueError(f"Missing repeal marker at {citation} in {relative}")
        source_texts.append({
            citation: norm("".join(provision_node(sections, citation).itertext()))
            for citation in {rule["provision"] for rule in RULES}
        })

    english, french = source_texts
    inquiry_anchor = "s’il avait droit de faire une telle demande, ne pas avoir demandé"
    if norm(inquiry_anchor) not in french["565(2)"]:
        raise ValueError("Missing French preliminary inquiry entitlement anchor")

    definitions = set()
    for block, expected_ids in PROVIDERS.values():
        records = json.loads((ROOT / "results" / f"{block}-rules.json").read_bytes())
        available = {record["id"] for record in records if record["kind"] == "definition"}
        if missing := set(expected_ids) - available:
            raise ValueError(f"Missing provider definitions in {block}: {missing}")
        definitions.update(expected_ids)

    for rule in RULES:
        citation = rule["provision"]
        if not french[citation] or norm(rule["quote"]) not in english[citation]:
            raise ValueError(f"Source anchor missing for {rule['id']}")
        if any(norm(edge["words"]) not in english[citation] for edge in rule["overrides"]):
            raise ValueError(f"Override anchor missing for {rule['id']}")
        if set(rule["defLinks"]) - definitions:
            raise ValueError(f"Unresolved definition link for {rule['id']}")


def main() -> None:
    check_sources()
    LEAN_OUT.write_text(build_lean(), encoding="utf-8", newline="\n")
    JSON_OUT.parent.mkdir(parents=True, exist_ok=True)
    export_keys = [
        "id",
        "provision",
        "section",
        "kind",
        "actor",
        "statement",
        "conditions",
        "overrides",
        "quote",
        "defLinks",
        "amounts",
        "formula",
    ]
    export_rules = [{k: r[k] for k in export_keys} for r in RULES]
    JSON_OUT.write_text(
        json.dumps(export_rules, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    edge_count = sum(len(rule["overrides"]) for rule in RULES)
    print(f"{len(RULES)} rules; {edge_count} override edges; paired source, quote and definition checks pass")


if __name__ == "__main__":
    main()
