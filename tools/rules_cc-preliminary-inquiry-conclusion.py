#!/usr/bin/env python3
"""Generate CaLaw/Rules/CcPreliminaryInquiryConclusion.lean and results/cc-preliminary-inquiry-conclusion-rules.json.

Criminal Code (R.S.C., 1985, c. C-46), Part XVIII, ss. 548, 549, 550 and 551.
Pinned Criminal Code XML: pit-date / lastAmendedDate 2026-07-18, current-date 2026-07-21
  (EN eng/acts/C-46.xml sha256:1f62a0d9889c4a7b; FR fra/lois/C-46.xml sha256:c5eae3bd0d3dded1).
Claim #1646 (Steward-approved child split recorded on #1342, Ref #975).
Statement hash: stmt-678232d9.
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEAN_OUT = ROOT / "CaLaw" / "Rules" / "CcPreliminaryInquiryConclusion.lean"
JSON_OUT = ROOT / "results" / "cc-preliminary-inquiry-conclusion-rules.json"

SECTION_LABELS = ["548", "549", "550", "551"]

DEFINITION_IDS = [
    "CC-2-JUSTICE",
    "CC-2-PROSECUTOR",
    "CC-2-CLERK",
]

RULES = [
    {
        "id": "CC-548-1-a",
        "provision": "548(1)(a)",
        "section": "548",
        "kind": "duty",
        "actor": "the justice",
        "statement": (
            "When all the evidence has been taken at a preliminary inquiry, if in the justice's "
            "opinion there is sufficient evidence to put the accused on trial for the offence "
            "charged or any other indictable offence in respect of the same transaction, the "
            "justice must order the accused to stand trial."
        ),
        "conditions": [
            "All the evidence has been taken by the justice.",
            "In the justice's opinion, there is sufficient evidence to put the accused on trial for the offence charged or any other indictable offence in respect of the same transaction."
        ],
        "amounts": [],
        "overrides": [],
        "quote": "if in his opinion there is sufficient evidence to put the accused on trial for the offence charged or any other indictable offence in respect of the same transaction, order the accused to stand trial",
        "defLinks": ["CC-2-JUSTICE"],
        "formula": None,
    },
    {
        "id": "CC-548-1-b",
        "provision": "548(1)(b)",
        "section": "548",
        "kind": "duty",
        "actor": "the justice",
        "statement": (
            "When all the evidence has been taken at a preliminary inquiry, if in the justice's "
            "opinion on the whole of the evidence no sufficient case is made out to put the accused "
            "on trial for the offence charged or any other indictable offence in respect of the "
            "same transaction, the justice must discharge the accused."
        ),
        "conditions": [
            "All the evidence has been taken by the justice.",
            "In the justice's opinion on the whole of the evidence, no sufficient case is made out to put the accused on trial for the offence charged or any other indictable offence in respect of the same transaction."
        ],
        "amounts": [],
        "overrides": [],
        "quote": "discharge the accused, if in his opinion on the whole of the evidence no sufficient case is made out to put the accused on trial for the offence charged or any other indictable offence in respect of the same transaction",
        "defLinks": ["CC-2-JUSTICE"],
        "formula": None,
    },
    {
        "id": "CC-548-2",
        "provision": "548(2)",
        "section": "548",
        "kind": "duty",
        "actor": "the justice",
        "statement": (
            "Where the justice orders the accused to stand trial for an indictable offence other "
            "than or in addition to the one with which the accused was charged, the justice must "
            "endorse on the information the charges on which the justice orders the accused to "
            "stand trial."
        ),
        "conditions": [
            "The justice orders the accused to stand trial for an indictable offence other than or in addition to the offence charged."
        ],
        "amounts": [],
        "overrides": [],
        "quote": "the justice shall endorse on the information the charges on which he orders the accused to stand trial",
        "defLinks": ["CC-2-JUSTICE"],
        "formula": None,
    },
    {
        "id": "CC-548-2.1",
        "provision": "548(2.1)",
        "section": "548",
        "kind": "power",
        "actor": "the justice",
        "statement": (
            "A justice who orders that an accused is to stand trial has the power to fix either "
            "the date for the trial or the date on which the accused must appear in the trial "
            "court to have that date fixed (French: la date à laquelle l'accusé devra comparaître "
            "pour connaître celle de son procès, without specifying appearance in the trial court)."
        ),
        "conditions": [
            "The justice orders that the accused is to stand trial."
        ],
        "amounts": [],
        "overrides": [],
        "quote": "A justice who orders that an accused is to stand trial has the power to fix the date for the trial or the date on which the accused must appear in the trial court to have that date fixed.",
        "defLinks": ["CC-2-JUSTICE"],
        "formula": None,
    },
    {
        "id": "CC-548-3",
        "provision": "548(3)",
        "section": "548",
        "kind": "saving",
        "actor": "the court before which an objection to the information or charge is taken",
        "statement": (
            "The validity of an order to stand trial is not affected by any defect apparent on the "
            "face of the information in respect of which the preliminary inquiry is held or in "
            "respect of any charge on which the accused is ordered to stand trial, unless in the "
            "opinion of the court before which an objection to the information or charge is taken "
            "the accused has been misled or prejudiced in their defence by reason of that defect."
        ),
        "conditions": [
            "An order to stand trial has been made and a defect is apparent on the face of the information or of any charge on which the accused is ordered to stand trial."
        ],
        "amounts": [],
        "overrides": [
            {
                "kind": "exception",
                "target": "548(3) validity-saving rule for orders to stand trial",
                "targetEncoded": False,
                "words": "unless, in the opinion of the court before which an objection to the information or charge is taken, the accused has been misled or prejudiced in his defence by reason of that defect",
                "note": "Scoped prejudice exception: facial defects do not invalidate the order to stand trial unless the court hearing the objection finds the accused was misled or prejudiced in their defence."
            }
        ],
        "quote": "The validity of an order to stand trial is not affected by any defect apparent on the face of the information in respect of which the preliminary inquiry is held or in respect of any charge on which the accused is ordered to stand trial",
        "defLinks": [],
        "formula": None,
    },
    {
        "id": "CC-549-1",
        "provision": "549(1)",
        "section": "549",
        "kind": "power",
        "actor": "the justice",
        "statement": (
            "Notwithstanding any other provision of the Criminal Code, the justice may, at any "
            "stage of a preliminary inquiry, with the consent of the accused and the prosecutor, "
            "order the accused to stand trial in the court having criminal jurisdiction, without "
            "taking or recording any evidence or further evidence."
        ),
        "conditions": [
            "A preliminary inquiry is at any stage.",
            "Both the accused and the prosecutor consent."
        ],
        "amounts": [],
        "overrides": [
            {
                "kind": "notwithstanding",
                "target": "any other provision of this Act",
                "targetEncoded": False,
                "words": "Notwithstanding any other provision of this Act",
                "note": "Overrides the general requirement in s. 548(1) and other provisions of the Criminal Code to take all evidence before ordering the accused to stand trial."
            }
        ],
        "quote": "Notwithstanding any other provision of this Act, the justice may, at any stage of a preliminary inquiry, with the consent of the accused and the prosecutor, order the accused to stand trial in the court having criminal jurisdiction, without taking or recording any evidence or further evidence.",
        "defLinks": ["CC-2-JUSTICE", "CC-2-PROSECUTOR"],
        "formula": None,
    },
    {
        "id": "CC-549-1.1",
        "provision": "549(1.1)",
        "section": "549",
        "kind": "power",
        "actor": "the justice",
        "statement": (
            "If the prosecutor and the accused agree under section 536.5 to limit the scope of a "
            "preliminary inquiry to specific issues, the justice may, without taking or recording "
            "evidence (French: aucune preuve supplémentaire, any further evidence) on any other "
            "issues, order the accused to stand trial in the court having criminal jurisdiction."
        ),
        "conditions": [
            "The prosecutor and the accused agree under section 536.5 to limit the scope of the preliminary inquiry to specific issues."
        ],
        "amounts": [],
        "overrides": [],
        "quote": "If the prosecutor and the accused agree under section 536.5 to limit the scope of a preliminary inquiry to specific issues, the justice, without taking or recording evidence on any other issues, may order the accused to stand trial in the court having criminal jurisdiction.",
        "defLinks": ["CC-2-JUSTICE", "CC-2-PROSECUTOR"],
        "formula": None,
    },
    {
        "id": "CC-549-2-endorse",
        "provision": "549(2)",
        "section": "549",
        "kind": "duty",
        "actor": "the justice",
        "statement": (
            "If an accused is ordered to stand trial under section 549, the justice must endorse "
            "on the information a statement of the consent of the accused and the prosecutor."
        ),
        "conditions": [
            "An accused is ordered to stand trial under section 549."
        ],
        "amounts": [],
        "overrides": [],
        "quote": "If an accused is ordered to stand trial under this section, the justice shall endorse on the information a statement of the consent of the accused and the prosecutor",
        "defLinks": ["CC-2-JUSTICE", "CC-2-PROSECUTOR"],
        "formula": None,
    },
    {
        "id": "CC-549-2-deem",
        "provision": "549(2)",
        "section": "549",
        "kind": "definition",
        "actor": "the Act",
        "statement": (
            "After an accused is ordered to stand trial under section 549, the accused must be "
            "dealt with in all respects as if ordered to stand trial under section 548."
        ),
        "conditions": [
            "An accused is ordered to stand trial under section 549."
        ],
        "amounts": [],
        "overrides": [
            {
                "kind": "deeming",
                "target": "accused ordered to stand trial under section 548",
                "targetEncoded": False,
                "words": "the accused shall after that be dealt with in all respects as if ordered to stand trial under section 548",
                "note": "Deems an accused committed by consent or limited inquiry under s. 549 to have the same post-committal procedural status as an accused ordered to stand trial under s. 548."
            }
        ],
        "quote": "the accused shall after that be dealt with in all respects as if ordered to stand trial under section 548",
        "defLinks": [],
        "formula": None,
    },
    {
        "id": "CC-550-1",
        "provision": "550(1)",
        "section": "550",
        "kind": "power",
        "actor": "the justice who held the preliminary inquiry",
        "statement": (
            "Where an accused is ordered to stand trial, the justice who held the preliminary "
            "inquiry may require any witness whose evidence is, in the justice's opinion, material "
            "(French: essentielle) to enter into a recognizance to give evidence at the trial of "
            "the accused and to comply with such reasonable conditions prescribed in the "
            "recognizance as the justice considers desirable for securing the attendance of the "
            "witness to give evidence at the trial."
        ),
        "conditions": [
            "The accused is ordered to stand trial.",
            "In the opinion of the justice who held the preliminary inquiry, the witness's evidence is material."
        ],
        "amounts": [],
        "overrides": [],
        "quote": "Where an accused is ordered to stand trial, the justice who held the preliminary inquiry may require any witness whose evidence is, in his opinion, material to enter into a recognizance to give evidence at the trial of the accused",
        "defLinks": ["CC-2-JUSTICE"],
        "formula": None,
    },
    {
        "id": "CC-550-2",
        "provision": "550(2)",
        "section": "550",
        "kind": "permission",
        "actor": "the justice",
        "statement": (
            "A recognizance entered into under section 550 may be set out at the end of a "
            "deposition or be separate from it."
        ),
        "conditions": [
            "A recognizance is entered into under section 550."
        ],
        "amounts": [],
        "overrides": [],
        "quote": "A recognizance entered into under this section may be set out at the end of a deposition or be separate from it.",
        "defLinks": [],
        "formula": None,
    },
    {
        "id": "CC-550-3",
        "provision": "550(3)",
        "section": "550",
        "kind": "power",
        "actor": "the justice",
        "statement": (
            "A justice may, for any reason satisfactory to the justice, require any witness "
            "entering into a recognizance under section 550 either: (a) to produce one or more "
            "sureties in such amount as the justice may direct; or (b) to deposit with the justice "
            "a sum of money sufficient in the justice's opinion to ensure that the witness will "
            "appear and give evidence."
        ),
        "conditions": [
            "A witness is entering into a recognizance pursuant to section 550.",
            "The justice has a reason satisfactory to the justice."
        ],
        "amounts": [],
        "overrides": [],
        "quote": "A justice may, for any reason satisfactory to him, require any witness entering into a recognizance pursuant to this section",
        "defLinks": ["CC-2-JUSTICE"],
        "formula": None,
    },
    {
        "id": "CC-550-4",
        "provision": "550(4)",
        "section": "550",
        "kind": "power",
        "actor": "the justice",
        "statement": (
            "Where a witness does not comply with subsection 550(1) or (3) when required to do so "
            "by a justice, the justice may commit the witness, by warrant in Form 24, to a prison "
            "in the territorial division where the trial is to be held, there to be kept until the "
            "witness does what is required or until the trial is concluded."
        ),
        "conditions": [
            "A justice has required the witness to comply with subsection 550(1) or (3).",
            "The witness does not comply."
        ],
        "amounts": [],
        "overrides": [],
        "quote": "Where a witness does not comply with subsection (1) or (3) when required to do so by a justice, he may be committed by the justice, by warrant in Form 24, to a prison in the territorial division where the trial is to be held",
        "defLinks": ["CC-2-JUSTICE"],
        "formula": None,
    },
    {
        "id": "CC-550-5",
        "provision": "550(5)",
        "section": "550",
        "kind": "power",
        "actor": "the court before which the witness appears or a justice having jurisdiction in the territorial division where the prison is situated",
        "statement": (
            "Where a witness has been committed to prison under subsection 550(4), the court "
            "before which the witness appears or a justice having jurisdiction in the territorial "
            "division where the prison is situated may, by order in Form 39, discharge the witness "
            "from custody when the trial is concluded."
        ),
        "conditions": [
            "The witness has been committed to prison pursuant to subsection 550(4).",
            "The trial is concluded."
        ],
        "amounts": [],
        "overrides": [],
        "quote": "Where a witness has been committed to prison pursuant to subsection (4), the court before which the witness appears or a justice having jurisdiction in the territorial division where the prison is situated may, by order in Form 39, discharge the witness from custody when the trial is concluded.",
        "defLinks": ["CC-2-JUSTICE"],
        "formula": None,
    },
    {
        "id": "CC-551",
        "provision": "551",
        "section": "551",
        "kind": "duty",
        "actor": "the justice",
        "statement": (
            "If a justice orders an accused to stand trial, the justice must immediately send to "
            "the clerk or other proper officer of the court by which the accused is to be tried "
            "any information, evidence, exhibits, or statement of the accused taken down in writing "
            "in accordance with section 541, any appearance notice, undertaking, or release order "
            "given by or issued to the accused (French: visant le prévenu), and any evidence taken "
            "before a coroner that is in the possession of the justice."
        ),
        "conditions": [
            "The justice orders an accused to stand trial."
        ],
        "amounts": [],
        "overrides": [],
        "quote": "If a justice orders an accused to stand trial, the justice shall immediately send to the clerk or other proper officer of the court by which the accused is to be tried",
        "defLinks": ["CC-2-JUSTICE", "CC-2-CLERK"],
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
        "-- Generated by tools/rules_cc-preliminary-inquiry-conclusion.py. Do not edit by hand.",
        "-- Criminal Code Part XVIII, ss. 548, 549, 550 and 551 (pinned XML 2026-07-18 / current-date 2026-07-21).",
        "-- Claim #1646 (Ref #1342, Ref #975), statement hash stmt-678232d9.",
        "import CaLaw.Rules",
        "",
        "set_option maxRecDepth 16384",
        "",
        "namespace CaLaw.Rules.CcPreliminaryInquiryConclusion",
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
    lines.append(f"def definitionIds : List String := {lean_str_list(DEFINITION_IDS)}")
    lines.append(f"def rules : List Rule := [{', '.join(rule_names)}]")
    lines.append("")
    lines.append("theorem ids_unique : idsUnique rules = true := by decide")
    lines.append("theorem sections_exist : sectionsExist sectionLabels rules = true := by decide")
    lines.append("theorem provisions_match_sections : provisionsMatchSections rules = true := by decide")
    lines.append("theorem quotes_present : quotesPresent rules = true := by decide")
    lines.append("theorem overrides_resolve : overridesResolve rules = true := by decide")
    lines.append("theorem def_links_resolve : defLinksResolve definitionIds rules = true := by decide")
    lines.append("")
    lines.append("theorem consent_committal_overrides_and_deems_s548 :")
    lines.append('  edgeExists rules "CC-549-1" "any other provision of this Act" .notwithstanding = true ∧')
    lines.append('  edgeExists rules "CC-549-2-deem" "accused ordered to stand trial under section 548" .deeming = true := by decide')
    lines.append("")
    lines.append("theorem facial_defect_saving_carries_prejudice_exception :")
    lines.append('  edgeExists rules "CC-548-3" "548(3) validity-saving rule for orders to stand trial" .exception = true := by decide')
    lines.append("")
    lines.append("end CaLaw.Rules.CcPreliminaryInquiryConclusion")
    lines.append("")
    return "\n".join(lines)


def main() -> None:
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
    print(f"Wrote {LEAN_OUT} ({len(RULES)} rules) and {JSON_OUT} (top-level array of {len(export_rules)} rules)")


if __name__ == "__main__":
    main()
