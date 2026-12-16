#!/usr/bin/env python3
# Drafter: Google Gemini (google/gemini-4-neon)
# Reader: Google Gemini (google/gemini-4-neon, blind bilingual second-reading subagent)
"""Rules layer: Criminal Code (C-46), block cc-attendance-evidence-c:
Part XXII, ss. 715 to 715.2 — admissibility of previous trial/preliminary-
inquiry evidence (s. 715), police officer voir dire/preliminary-inquiry
transcripts (s. 715.01), video-recorded statements of victims or witnesses
under 18 (s. 715.1), and video-recorded statements of victims or witnesses
with a mental or physical disability (s. 715.2).

Block id: cc-attendance-evidence-c. Claim issue #1325 (Ref #1221, Ref #975).
Statement hash: stmt-bb984339.
Source: C-46.xml (EN and FR), lims:pit-date 2026-10-29.

Inventory: 4 live sections in ss. 715-715.2 (0 repealed), yielding 15 live
operative rules. No local definition sections and no closed-form arithmetic
formulas appear in ss. 715-715.2.

Run: python3 tools/rules_cc-attendance-evidence-c.py
Then: lake build CaLaw.Rules.CcAttendanceEvidenceC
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
BLOCK = "cc-attendance-evidence-c"
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "CcAttendanceEvidenceC.lean")
NAMESPACE = "CaLaw.Rules.CcAttendanceEvidenceC"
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
    # --- s. 715: Previous trial / preliminary inquiry evidence ---
    rule(
        "AEC-715-1", "715", "715(1)", "permission",
        "court at the trial of an accused",
        "Where a person whose evidence was given at a previous trial on the same charge, or taken in the investigation or preliminary inquiry of the charge, refuses to be sworn or give evidence, or facts proved on oath support a reasonable inference that the person (a) is dead, (b) has since become and is insane, (c) is so ill as to be unable to travel or testify, or (d) is absent from Canada, and it is proved the evidence was taken in the accused's presence, the evidence may be admitted without further proof unless the accused proves they did not have full opportunity to cross-examine the witness.",
        conditions=[
            "Person gave evidence at a previous trial on the same charge, or in the investigation or preliminary inquiry of the charge",
            "Person refuses to be sworn or give evidence, OR facts proved on oath support a reasonable inference of paragraph (a), (b), (c), or (d)",
            "Proved that the evidence was taken in the presence of the accused",
        ],
        exceptions=[
            "The accused proves that the accused did not have full opportunity to cross-examine the witness",
        ],
        quote="Where, at the trial of an accused, a person whose evidence was given at a previous trial on the same charge, or whose evidence was taken in the investigation of the charge against the accused or on the preliminary inquiry into the charge, refuses to be sworn or to give evidence, or if facts are proved on oath from which it can be inferred reasonably that the person (a) is dead, (b) has since become and is insane, (c) is so ill that he is unable to travel or testify, or (d) is absent from Canada, and where it is proved that the evidence was taken in the presence of the accused, it may be admitted as evidence in the proceedings without further proof, unless the accused proves that the accused did not have full opportunity to cross-examine the witness.",
    ),
    rule(
        "AEC-715-2", "715", "715(2)", "permission",
        "court in the prosecution of an accused for any other offence",
        "Evidence taken on the preliminary inquiry or other investigation of a charge against an accused may be admitted as evidence in the prosecution of the accused for any other offence on the same proof and in the same manner in all respects as it might be admitted in the prosecution of the original charge.",
        conditions=[
            "Evidence was taken on the preliminary inquiry or other investigation of a charge against the accused",
            "Same proof and manner as for admission in the prosecution of the offence originally charged",
        ],
        quote="Evidence that has been taken on the preliminary inquiry or other investigation of a charge against an accused may be admitted as evidence in the prosecution of the accused for any other offence on the same proof and in the same manner in all respects, as it might, according to law, be admitted as evidence in the prosecution of the offence with which the accused was charged when the evidence was taken.",
    ),
    rule(
        "AEC-715-2.1", "715", "715(2.1)", "permission",
        "court",
        "Despite ss. 715(1) and (2), evidence taken at a preliminary inquiry in the absence of the accused may be admitted as evidence for the purposes of those subsections if the accused was absent further to the permission of a justice granted under para. 537(1)(j.1).",
        conditions=[
            "Evidence was taken at a preliminary inquiry in the absence of the accused",
            "The accused was absent further to the permission of a justice granted under paragraph 537(1)(j.1)",
        ],
        overrides=[
            ("notwithstanding", "715(1)", "Despite subsections (1) and (2)"),
            ("notwithstanding", "715(2)", "Despite subsections (1) and (2)"),
        ],
        quote="Despite subsections (1) and (2), evidence that has been taken at a preliminary inquiry in the absence of the accused may be admitted as evidence for the purposes referred to in those subsections if the accused was absent further to the permission of a justice granted under paragraph 537(1)(j.1).",
    ),
    rule(
        "AEC-715-3", "715", "715(3)", "applicationGate",
        "absconding accused for the purposes of section 715",
        "For the purposes of s. 715, where evidence was taken at a previous trial, preliminary hearing, or other proceeding in the absence of an accused who was absent by reason of having absconded, the accused is deemed to have been present during the taking of the evidence and to have had full opportunity to cross-examine the witness.",
        conditions=[
            "Evidence was taken at a previous trial, preliminary hearing, or other proceeding in the absence of the accused",
            "The accused was absent by reason of having absconded",
        ],
        overrides=[
            ("deeming", "715(1)", "the accused is deemed to have been present during the taking of the evidence and to have had full opportunity to cross-examine the witness"),
            ("deeming", "715(2)", "the accused is deemed to have been present during the taking of the evidence and to have had full opportunity to cross-examine the witness"),
        ],
        quote="For the purposes of this section, where evidence was taken at a previous trial or preliminary hearing or other proceeding in respect of an accused in the absence of the accused, who was absent by reason of having absconded, the accused is deemed to have been present during the taking of the evidence and to have had full opportunity to cross-examine the witness.",
    ),
    rule(
        "AEC-715-4", "715", "715(4)", "exemption",
        "evidence received under subsection 540(7)",
        "Subsections 715(1) to (3) do not apply in respect of evidence received under s. 540(7).",
        overrides=[
            ("exception", "715(1)", "Subsections (1) to (3) do not apply in respect of evidence received under subsection 540(7)"),
            ("exception", "715(2)", "Subsections (1) to (3) do not apply in respect of evidence received under subsection 540(7)"),
            ("exception", "715(2.1)", "Subsections (1) to (3) do not apply in respect of evidence received under subsection 540(7)"),
            ("exception", "715(3)", "Subsections (1) to (3) do not apply in respect of evidence received under subsection 540(7)"),
        ],
        quote="Subsections (1) to (3) do not apply in respect of evidence received under subsection 540(7).",
    ),

    # --- s. 715.01: Police officer transcript of evidence ---
    rule(
        "AEC-715.01-1", "715.01", "715.01(1)", "permission",
        "court at the accused's trial",
        "Despite s. 715, the transcript of testimony given by a police officer (as defined in s. 183) in the presence of an accused during a voir dire or preliminary inquiry held in relation to the accused's trial may be received in evidence at that trial.",
        conditions=[
            "Testimony was given by a police officer (as defined in section 183) in the presence of the accused during a voir dire or preliminary inquiry held in relation to the accused's trial",
        ],
        overrides=[
            ("notwithstanding", "715(1)", "Despite section 715"),
            ("notwithstanding", "715(2)", "Despite section 715"),
        ],
        quote="Despite section 715, the transcript of testimony given by a police officer, as defined in section 183, in the presence of an accused during a voir dire or preliminary inquiry held in relation to the accused’s trial may be received in evidence at that trial.",
    ),
    rule(
        "AEC-715.01-2", "715.01", "715.01(2)", "prohibition",
        "court",
        "No transcript under s. 715.01 is to be received in evidence unless the party intending to produce it has given to the party against whom it is intended to be produced reasonable notice of that intention together with a copy of the transcript.",
        exceptions=[
            "The party intending to produce the transcript has given reasonable notice of that intention together with a copy of the transcript to the other party",
        ],
        quote="No transcript is to be received in evidence unless the party intending to produce it has given to the party against whom it is intended to be produced reasonable notice of that intention together with a copy of the transcript.",
    ),
    rule(
        "AEC-715.01-3", "715.01", "715.01(3)", "power",
        "court",
        "May require the attendance of the police officer for the purposes of examination or cross-examination, as the case may be.",
        quote="The court may require the attendance of the police officer for the purposes of examination or cross-examination, as the case may be.",
    ),
    rule(
        "AEC-715.01-4", "715.01", "715.01(4)", "permission",
        "court",
        "Despite s. 715.01(1), evidence taken at a preliminary inquiry in the absence of an accused may be received in evidence for the purposes of s. 715.01(1) if the accused's absence was authorized by a justice under para. 537(1)(j.1).",
        conditions=[
            "Evidence was taken at a preliminary inquiry in the absence of the accused",
            "The accused's absence was authorized by a justice under paragraph 537(1)(j.1)",
        ],
        overrides=[
            ("notwithstanding", "715.01(1)", "Despite subsection (1)"),
        ],
        quote="Despite subsection (1), evidence that has been taken at a preliminary inquiry in the absence of an accused may be received in evidence for the purposes referred to in that subsection if the accused’s absence was authorized by a justice under paragraph 537(1)(j.1).",
    ),
    rule(
        "AEC-715.01-5", "715.01", "715.01(5)", "applicationGate",
        "absconding accused for the purposes of section 715.01",
        "For the purposes of s. 715.01, if evidence was taken during a voir dire or preliminary inquiry in the absence of an accused who was absent by reason of having absconded, the accused is deemed to have been present during the taking of the evidence and to have had full opportunity to cross-examine the witness.",
        conditions=[
            "Evidence was taken during a voir dire or preliminary inquiry in the absence of the accused",
            "The accused was absent by reason of having absconded",
        ],
        overrides=[
            ("deeming", "715.01(1)", "the accused is deemed to have been present during the taking of the evidence and to have had full opportunity to cross-examine the witness"),
        ],
        quote="For the purposes of this section, if evidence was taken during a voir dire or preliminary inquiry in the absence of an accused, who was absent by reason of having absconded, the accused is deemed to have been present during the taking of the evidence and to have had full opportunity to cross-examine the witness.",
    ),
    rule(
        "AEC-715.01-6", "715.01", "715.01(6)", "exemption",
        "evidence received under subsection 540(7)",
        "Section 715.01 does not apply to any evidence received under s. 540(7).",
        overrides=[
            ("exception", "715.01(1)", "This section does not apply to any evidence received under subsection 540(7)"),
            ("exception", "715.01(2)", "This section does not apply to any evidence received under subsection 540(7)"),
            ("exception", "715.01(3)", "This section does not apply to any evidence received under subsection 540(7)"),
            ("exception", "715.01(4)", "This section does not apply to any evidence received under subsection 540(7)"),
            ("exception", "715.01(5)", "This section does not apply to any evidence received under subsection 540(7)"),
        ],
        quote="This section does not apply to any evidence received under subsection 540(7).",
    ),

    # --- s. 715.1: Video recording of victim or witness under 18 ---
    rule(
        "AEC-715.1-1", "715.1", "715.1(1)", "permission",
        "court in any proceeding against an accused",
        "Where a victim or other witness was under 18 years old at the time the offence is alleged to have been committed, a video recording made within a reasonable time after the alleged offence describing the acts complained of is admissible in evidence if the victim or witness adopts its contents while testifying, unless the presiding judge or justice is of the opinion that admission would interfere with the proper administration of justice.",
        conditions=[
            "Victim or other witness was under the age of 18 at the time the offence is alleged to have been committed",
            "Video recording was made within a reasonable time after the alleged offence and describes the acts complained of",
            "Victim or witness adopts the contents of the video recording while testifying",
        ],
        exceptions=[
            "Presiding judge or justice is of the opinion that admission of the video recording would interfere with the proper administration of justice",
        ],
        quote="In any proceeding against an accused in which a victim or other witness was under the age of eighteen years at the time the offence is alleged to have been committed, a video recording made within a reasonable time after the alleged offence, in which the victim or witness describes the acts complained of, is admissible in evidence if the victim or witness, while testifying, adopts the contents of the video recording, unless the presiding judge or justice is of the opinion that admission of the video recording in evidence would interfere with the proper administration of justice.",
    ),
    rule(
        "AEC-715.1-2", "715.1", "715.1(2)", "power",
        "presiding judge or justice",
        "May prohibit any other use of a video recording referred to in s. 715.1(1).",
        quote="The presiding judge or justice may prohibit any other use of a video recording referred to in subsection (1).",
    ),

    # --- s. 715.2: Video recording of victim or witness with a disability ---
    rule(
        "AEC-715.2-1", "715.2", "715.2(1)", "permission",
        "court in any proceeding against an accused",
        "Where a victim or other witness is able to communicate evidence but may have difficulty doing so by reason of a mental or physical disability, a video recording made within a reasonable time after the alleged offence describing the acts complained of is admissible in evidence if the victim or witness adopts its contents while testifying, unless the presiding judge or justice is of the opinion that admission would interfere with the proper administration of justice.",
        conditions=[
            "Victim or other witness is able to communicate evidence but may have difficulty doing so by reason of a mental or physical disability",
            "Video recording was made within a reasonable time after the alleged offence and describes the acts complained of",
            "Victim or witness adopts the contents of the video recording while testifying",
        ],
        exceptions=[
            "Presiding judge or justice is of the opinion that admission of the video recording would interfere with the proper administration of justice",
        ],
        quote="In any proceeding against an accused in which a victim or other witness is able to communicate evidence but may have difficulty doing so by reason of a mental or physical disability, a video recording made within a reasonable time after the alleged offence, in which the victim or witness describes the acts complained of, is admissible in evidence if the victim or witness, while testifying, adopts the contents of the video recording, unless the presiding judge or justice is of the opinion that admission of the video recording in evidence would interfere with the proper administration of justice.",
    ),
    rule(
        "AEC-715.2-2", "715.2", "715.2(2)", "power",
        "presiding judge or justice",
        "May prohibit any other use of a video recording referred to in s. 715.2(1).",
        quote="The presiding judge or justice may prohibit any other use of a video recording referred to in subsection (1).",
    ),
]


COMBOS = [
    ("AEC-715-2.1", "715(1)", "notwithstanding"),
    ("AEC-715-2.1", "715(2)", "notwithstanding"),
    ("AEC-715-3", "715(1)", "deeming"),
    ("AEC-715-3", "715(2)", "deeming"),
    ("AEC-715-4", "715(1)", "exception"),
    ("AEC-715-4", "715(2)", "exception"),
    ("AEC-715-4", "715(3)", "exception"),
    ("AEC-715.01-1", "715(1)", "notwithstanding"),
    ("AEC-715.01-4", "715.01(1)", "notwithstanding"),
    ("AEC-715.01-5", "715.01(1)", "deeming"),
    ("AEC-715.01-6", "715.01(1)", "exception"),
]


def lean_str(s: str) -> str:
    esc = s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")
    return f'"{esc}"'


def lean_name(rid: str) -> str:
    return "rule_" + re.sub(r"[^A-Za-z0-9]", "_", rid.replace(".", "p")).lower()


def render(rules, labels, definition_ids, combos, out_path):
    sorted_labels = sorted(labels)
    lines = [
        "-- Generated by tools/rules_cc-attendance-evidence-c.py from its encoded rule data. Do not edit by hand.",
        f"-- Criminal Code ({CHAPTER}): rules block {BLOCK},",
        "-- Part XXII (ss. 715-715.2): previous testimony, police transcripts, and video-recorded statements.",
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
    ])

    for i, (rid, target, kind) in enumerate(combos, 1):
        lines.append(
            f"theorem combo_edge_{i} : edgeExists rules {lean_str(rid)} {lean_str(target)} .{kind} = true := by decide"
        )

    lines.extend([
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
    print(
        f"{CHAPTER} {BLOCK}: {len(rules)} rules ({len(definition_ids)} definitions), "
        f"{len(edges)} override edges ({resolved} resolved inside the block, "
        f"{len(edges) - resolved} marked unencoded), 0 defLinks, 0 typed formulas, "
        f"{sum(len(r['conditions']) for r in rules)} prose conditions, {len(COMBOS)} combination theorems"
    )
    print("all quote, override-words, section, and defLink checks pass")


if __name__ == "__main__":
    main()
