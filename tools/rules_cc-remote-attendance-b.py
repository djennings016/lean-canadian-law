#!/usr/bin/env python3
# Drafter: Google Gemini (google/gemini-4-neon)
# Reader: Google Gemini (google/gemini-4-neon, blind bilingual second-reading subagent)
"""Rules layer: Criminal Code (C-46), block cc-remote-attendance-b:
Part XXII.01, ss. 715.234 to 715.27 — remote plea (s. 715.234), remote
sentencing (s. 715.235), residual proceedings (s. 715.24), accused in
custody where no evidence taken (s. 715.241), conditions where no access
to legal advice (s. 715.242), private communication with counsel (s. 715.243),
participant remote participation and costs (s. 715.25; ss. 715.25(3)-(4)
repealed), judge/justice remote presiding (s. 715.26), and prospective
juror videoconference participation in jury selection (s. 715.27).

Block id: cc-remote-attendance-b. Claim issue #1332 (Ref #1221, Ref #975).
Statement hash: stmt-bb984339.
Source: C-46.xml (EN and FR), lims:pit-date 2026-10-29.

Inventory: 9 live sections in ss. 715.234-715.27 (20 subsections/sections
total, 2 repealed: ss. 715.25(3) and (4)), yielding 18 live operative rules
(2 local definitions + 16 operative rules). No closed-form arithmetic
formulas appear in ss. 715.234-715.27.

Run: python3 tools/rules_cc-remote-attendance-b.py
Then: lake build CaLaw.Rules.CcRemoteAttendanceB
"""

import html
import json
import os
import re
import sys
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "src-data", "cache.json")
XML_PATH = os.path.join(ROOT, "src-data", "laws-lois-xml", "eng", "acts", "C-46.xml")
CHAPTER = "C-46"
BLOCK = "cc-remote-attendance-b"
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "CcRemoteAttendanceB.lean")
NAMESPACE = "CaLaw.Rules.CcRemoteAttendanceB"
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
    quote="", def_links=(),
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
    }


DATA = [
    # --- s. 715.234: Plea ---
    rule(
        "RAB-715.234-1", "715.234", "715.234(1)", "power",
        "court",
        "May, with the consent of the prosecutor and the accused, allow an accused to appear by audioconference or videoconference for the purpose of making a plea.",
        conditions=[
            "Consent of the prosecutor and the accused",
        ],
        quote="The court may, with the consent of the prosecutor and the accused, allow an accused to appear by audioconference or videoconference for the purpose of making a plea.",
    ),
    rule(
        "RAB-715.234-2", "715.234", "715.234(2)", "power",
        "court",
        "May allow the accused to appear by audioconference for a plea only if satisfied that (a) videoconferencing is not readily available, and (b) audioconference appearance would permit the court to inquire into the s. 606(1.1) guilty-plea conditions despite not being able to see the accused.",
        conditions=[
            "(a) Videoconferencing is not readily available",
            "(b) Audioconference appearance permits the court to inquire into the conditions for accepting a guilty plea under subsection 606(1.1) despite not being able to see the accused",
        ],
        quote="The court may allow the accused to appear by audioconference only if it is satisfied that (a) videoconferencing is not readily available; and (b) the appearance by audioconference would permit the court to inquire into the conditions for accepting a plea of guilty under subsection 606(1.1) despite the fact that the court would not be able to see the accused.",
    ),

    # --- s. 715.235: Sentencing ---
    rule(
        "RAB-715.235-1", "715.235", "715.235(1)", "power",
        "court",
        "May, with the consent of the prosecutor and the offender, allow an offender to appear by audioconference or videoconference for sentencing purposes.",
        conditions=[
            "Consent of the prosecutor and the offender",
        ],
        quote="The court may, with the consent of the prosecutor and the offender, allow an offender to appear by audioconference or videoconference for sentencing purposes.",
    ),
    rule(
        "RAB-715.235-2", "715.235", "715.235(2)", "power",
        "court",
        "May allow the offender to appear by audioconference for sentencing only if videoconferencing is not readily available.",
        conditions=[
            "Videoconferencing is not readily available",
        ],
        quote="The court may allow the offender to appear by audioconference only if videoconferencing is not readily available.",
    ),

    # --- ss. 715.24 to 715.243 ---
    rule(
        "RAB-715.24", "715.24", "715.24", "power",
        "court",
        "In any proceedings in respect of which the Criminal Code does not expressly authorize, limit, or prohibit remote appearance of an accused or offender by audioconference or videoconference, may allow the accused or offender to appear by either of those means.",
        conditions=[
            "The Criminal Code does not expressly authorize, limit, or prohibit appearance of the accused or offender by audioconference or videoconference in the proceedings",
        ],
        quote="In any proceedings in respect of which this Act does not expressly authorize the court to allow an accused or offender to appear by audioconference or videoconference or limit or prohibit their appearance by those means, the court may allow the accused or offender to appear by either of those means.",
    ),
    rule(
        "RAB-715.241", "715.241", "715.241", "power",
        "court",
        "Despite ss. 715.231 to 715.233, may allow or require an accused who is in custody and has access to legal advice to appear by videoconference in any proceeding referred to in those sections, other than a part in which the evidence of a witness is taken.",
        conditions=[
            "Accused is in custody and has access to legal advice",
            "Proceeding is one referred to in sections 715.231 to 715.233",
        ],
        exceptions=[
            "A part of the proceeding in which the evidence of a witness is taken",
        ],
        overrides=[
            ("notwithstanding", "715.231 to 715.233", "Despite sections 715.231 to 715.233"),
        ],
        quote="Despite sections 715.231 to 715.233, the court may allow or require an accused who is in custody and who has access to legal advice to appear by videoconference in any proceeding referred to in those sections, other than a part in which the evidence of a witness is taken.",
    ),
    rule(
        "RAB-715.242", "715.242", "715.242", "duty",
        "court",
        "Despite anything in the Criminal Code, before allowing an accused or offender who does not have access to legal advice during the proceedings to appear by audioconference or videoconference, must be satisfied that they will be able to understand the proceedings and that any decisions made by them during the proceedings will be voluntary.",
        conditions=[
            "Accused or offender does not have access to legal advice during the proceedings",
        ],
        overrides=[
            ("notwithstanding", "Criminal Code", "Despite anything in this Act"),
        ],
        quote="Despite anything in this Act, before allowing an accused or offender who does not have access to legal advice during the proceedings to appear by audioconference or videoconference, the court must be satisfied that they will be able to understand the proceedings and that any decisions made by them during the proceedings will be voluntary.",
    ),
    rule(
        "RAB-715.243", "715.243", "715.243", "duty",
        "court / proceeding authority",
        "An accused or offender who appears by audioconference or videoconference must be given the opportunity to communicate privately with counsel if they are represented by counsel.",
        conditions=[
            "Accused or offender appears by audioconference or videoconference",
            "Accused or offender is represented by counsel",
        ],
        quote="An accused or offender who appears by audioconference or videoconference must be given the opportunity to communicate privately with counsel if they are represented by counsel.",
    ),

    # --- s. 715.25: Participant ---
    rule(
        "RAB-715.25-1", "715.25", "715.25(1)", "definition",
        "the Act",
        'Defines "participant" for s. 715.25 as any person, other than an accused, an offender, a witness, a juror, a judge, or a justice, who may participate in a proceeding.',
        exceptions=[
            "An accused, an offender, a witness, a juror, a judge, or a justice",
        ],
        quote="In this section, participant means any person, other than an accused, an offender, a witness, a juror, a judge or a justice, who may participate in a proceeding.",
    ),
    rule(
        "RAB-715.25-2", "715.25", "715.25(2)", "power",
        "court",
        "Except as otherwise provided in the Criminal Code, may allow a participant to participate in a proceeding by audioconference or videoconference if of the opinion that it would be appropriate having regard to all the circumstances, including (a) location and personal circumstances, (b) costs of in-person participation, (c) nature of participation, (d) suitability of remote location, (e) accused's right to a fair and public hearing, and (f) nature and seriousness of the offence.",
        conditions=[
            "Court is of the opinion that it would be appropriate having regard to all the circumstances, including paragraphs (a) to (f)",
        ],
        exceptions=[
            "As otherwise provided in the Criminal Code",
        ],
        overrides=[
            ("exception", "Criminal Code", "Except as otherwise provided in this Act"),
        ],
        def_links=["RAB-715.25-1"],
        quote="Except as otherwise provided in this Act, the court may allow a participant to participate in a proceeding by audioconference or videoconference, if the court is of the opinion that it would be appropriate having regard to all the circumstances, including (a) the location and personal circumstances of the participant; (b) the costs that would be incurred if the participant were to participate in person; (c) the nature of the participation; (d) the suitability of the location from where the participant will participate; (e) the accused’s right to a fair and public hearing; and (f) the nature and seriousness of the offence.",
    ),
    rule(
        "RAB-715.25-5", "715.25", "715.25(5)", "duty",
        "party who has a participant participate by audioconference or videoconference",
        "Unless the court orders otherwise, shall pay any costs associated with the use of that technology. (Subsections 715.25(3) and (4) are repealed.)",
        conditions=[
            "Party has a participant participate by audioconference or videoconference",
        ],
        exceptions=[
            "The court orders otherwise",
        ],
        def_links=["RAB-715.25-1"],
        quote="Unless the court orders otherwise, a party who has a participant participate by audioconference or videoconference shall pay any costs associated with the use of that technology.",
    ),

    # --- s. 715.26: Presiding remotely ---
    rule(
        "RAB-715.26-1", "715.26", "715.26(1)", "power",
        "judge or justice",
        "Except as otherwise provided in the Criminal Code, may preside at the proceeding by audioconference or videoconference if the judge or justice considers it necessary having regard to all the circumstances, including (a) accused's right to a fair and public hearing, (b) nature of witness's anticipated evidence, (c) nature and seriousness of the offence, and (d) suitability of the presiding location.",
        conditions=[
            "Judge or justice considers it necessary having regard to all the circumstances, including paragraphs (a) to (d)",
        ],
        exceptions=[
            "As otherwise provided in the Criminal Code",
        ],
        overrides=[
            ("exception", "Criminal Code", "Except as otherwise provided in this Act"),
        ],
        quote="Except as otherwise provided in this Act, the judge or justice may preside at the proceeding by audioconference or videoconference, if the judge or justice considers it necessary having regard to all the circumstances, including (a) the accused’s right to a fair and public hearing; (b) the nature of the witness’ anticipated evidence; (c) the nature and seriousness of the offence; and (d) the suitability of the location from where the judge or justice will preside.",
    ),
    rule(
        "RAB-715.26-2", "715.26", "715.26(2)", "duty",
        "judge or justice",
        "Shall include in the record a statement of the judge or justice's reasons for the decision to preside at the proceeding by audioconference or videoconference.",
        conditions=[
            "Judge or justice decides to preside by audioconference or videoconference",
        ],
        quote="The judge or justice shall include in the record a statement of the judge or justice’s reasons for the decision to preside at the proceeding by audioconference or videoconference.",
    ),
    rule(
        "RAB-715.26-3", "715.26", "715.26(3)", "power",
        "judge or justice",
        "May, at any time, cease the use of the technological means referred to in s. 715.26(1) and take any measure considered appropriate in the circumstances to preside at the proceeding.",
        quote="The judge or justice may, at any time, cease the use of the technological means referred to in subsection (1) and take any measure that the judge or justice considers appropriate in the circumstances to preside at the proceeding.",
    ),

    # --- s. 715.27: Prospective juror ---
    rule(
        "RAB-715.27-1", "715.27", "715.27(1)", "definition",
        "the Act",
        'Defines "prospective juror" for s. 715.27 as a person who has been summoned as a juror and who has not yet been sworn in accordance with Part XX.',
        quote="In this section, prospective juror means a person who has been summoned as a juror and who has not yet been sworn in accordance with Part XX.",
    ),
    rule(
        "RAB-715.27-2", "715.27", "715.27(2)", "power",
        "court",
        "May, with the consent of the prosecutor and the accused, allow or require any or all prospective jurors to participate in the jury selection process by videoconference if of the opinion that it would be appropriate having regard to all the circumstances, including (a) challenges related to in-person participation, (b) nature of participation, (c) suitability of remote location, (d) privacy and security of prospective jurors, (e) accused's right to a fair and public hearing, and (f) nature and seriousness of the offence.",
        conditions=[
            "Consent of the prosecutor and the accused",
            "Court is of the opinion that it would be appropriate having regard to all the circumstances, including paragraphs (a) to (f)",
        ],
        def_links=["RAB-715.27-1"],
        quote="The court may, with the consent of the prosecutor and the accused, allow or require any or all prospective jurors to participate in the jury selection process by videoconference if the court is of the opinion that it would be appropriate having regard to all the circumstances, including (a) the challenges related to the in-person participation of prospective jurors; (b) the nature of the participation; (c) the suitability of the location from where the prospective jurors will participate; (d) the privacy and security of the prospective jurors; (e) the accused’s right to a fair and public hearing; and (f) the nature and seriousness of the offence.",
    ),
    rule(
        "RAB-715.27-3", "715.27", "715.27(3)", "power",
        "court",
        "May require prospective jurors to participate by videoconference only if the court has approved a location that will be provided for their participation where videoconferencing technology is available.",
        conditions=[
            "Court has approved a location that will be provided for prospective jurors' participation where videoconferencing technology is available",
        ],
        def_links=["RAB-715.27-1"],
        quote="The court may require prospective jurors to participate by videoconference only if the court has approved a location that will be provided for their participation where the technology for videoconferencing is available.",
    ),
    rule(
        "RAB-715.27-4", "715.27", "715.27(4)", "duty",
        "court",
        "Shall give prospective jurors the option to participate in person if it allows for their participation by videoconference but no court-approved location is provided for their participation by those means.",
        conditions=[
            "Court allows prospective jurors to participate by videoconference",
            "No court-approved location is provided for their participation by videoconference",
        ],
        def_links=["RAB-715.27-1"],
        quote="The court shall give prospective jurors the option to participate in person if it allows for their participation by videoconference but no location approved by the court is provided for their participation by those means.",
    ),
]


COMBOS = []


def lean_str(s: str) -> str:
    esc = s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")
    return f'"{esc}"'


def lean_name(rid: str) -> str:
    return "rule_" + re.sub(r"[^A-Za-z0-9]", "_", rid.replace(".", "p")).lower()


def render(rules, labels, definition_ids, combos, out_path):
    sorted_labels = sorted(labels)
    lines = [
        "-- Generated by tools/rules_cc-remote-attendance-b.py from its encoded rule data. Do not edit by hand.",
        f"-- Criminal Code ({CHAPTER}): rules block {BLOCK},",
        "-- Part XXII.01 (ss. 715.234-715.27): remote plea, sentencing, participants, presiding, and jury selection.",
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
            f"    formula := none,",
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
    print(
        f"{CHAPTER} {BLOCK}: {len(rules)} rules ({len(definition_ids)} definitions), "
        f"{len(edges)} override edges ({resolved} resolved inside the block, "
        f"{len(edges) - resolved} marked unencoded), {total_links} defLinks, 0 typed formulas, "
        f"{sum(len(r['conditions']) for r in rules)} prose conditions"
    )
    print("all quote, override-words, section, and defLink checks pass")


if __name__ == "__main__":
    main()
