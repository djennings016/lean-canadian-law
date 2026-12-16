#!/usr/bin/env python3
# Drafter: Google Gemini (google/gemini-4-neon)
# Reader: Google Gemini (google/gemini-4-neon, blind bilingual second-reading subagent)
"""Rules layer: Criminal Code (C-46), block cc-remote-attendance-a:
Part XXII.01, ss. 715.21 to 715.233 — default in-person attendance
(s. 715.21), purpose of audioconference/videoconference provisions
(s. 715.22), mandatory reasons for denial (s. 715.221), cessation of
technological means (s. 715.222), mandatory considerations for accused/
offender remote appearance (s. 715.23), and videoconference appearances
at preliminary inquiry (s. 715.231), summary conviction trial (s. 715.232),
and indictable offence trial (s. 715.233).

Block id: cc-remote-attendance-a. Claim issue #1331 (Ref #1221, Ref #975).
Statement hash: stmt-bb984339.
Source: C-46.xml (EN and FR), lims:pit-date 2026-10-29.

Inventory: 8 live sections in ss. 715.21-715.233 (0 repealed), yielding 8
live operative rules. No local definition sections and no closed-form
arithmetic formulas appear in ss. 715.21-715.233.

Run: python3 tools/rules_cc-remote-attendance-a.py
Then: lake build CaLaw.Rules.CcRemoteAttendanceA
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
BLOCK = "cc-remote-attendance-a"
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "CcRemoteAttendanceA.lean")
NAMESPACE = "CaLaw.Rules.CcRemoteAttendanceA"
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
    rule(
        "RAA-715.21", "715.21", "715.21", "duty",
        "person who appears at, participates in, or presides at a proceeding",
        "Except as otherwise provided in the Criminal Code, shall appear at, participate in, or preside at the proceeding in person.",
        exceptions=[
            "As otherwise provided in the Criminal Code",
        ],
        overrides=[
            ("exception", "Criminal Code", "Except as otherwise provided in this Act"),
        ],
        quote="Except as otherwise provided in this Act, a person who appears at, participates in or presides at a proceeding shall do so in person.",
    ),
    rule(
        "RAA-715.22", "715.22", "715.22", "applicationGate",
        "provisions of the Criminal Code allowing appearance, participation, or presiding by audioconference or videoconference",
        "The purpose of the provisions of the Criminal Code that allow a person to appear at, participate in, or preside at a proceeding by audioconference or videoconference (in accordance with the rules of court) is to serve the proper administration of justice, including by ensuring fair and efficient proceedings and enhancing access to justice.",
        quote="The purpose of the provisions of this Act that allow a person to appear at, participate in or preside at a proceeding by audioconference or videoconference, in accordance with the rules of court, is to serve the proper administration of justice, including by ensuring fair and efficient proceedings and enhancing access to justice.",
    ),
    rule(
        "RAA-715.221", "715.221", "715.221", "duty",
        "court",
        "If the court denies a request respecting a person's appearance or participation by audioconference or videoconference under Part XXII.01, shall include in the record a statement of the reasons for the denial.",
        conditions=[
            "Court denies a request respecting a person's appearance or participation by audioconference or videoconference under Part XXII.01",
        ],
        quote="If the court denies a request respecting a person’s appearance or participation by audioconference or videoconference under this Part, it shall include in the record a statement of the reasons for the denial.",
    ),
    rule(
        "RAA-715.222", "715.222", "715.222", "power",
        "court",
        "If the court allows or requires a person's appearance or participation by audioconference or videoconference under Part XXII.01, may at any time cease the use of those technological means and take any measure it considers appropriate in the circumstances to have the person appear at or participate in the proceedings.",
        conditions=[
            "Court has allowed or required a person's appearance or participation by audioconference or videoconference under Part XXII.01",
        ],
        quote="If the court allows or requires a person’s appearance or participation by audioconference or videoconference under this Part, it may, at any time, cease the use of those technological means and take any measure that it considers appropriate in the circumstances to have the person appear at or participate in the proceedings.",
    ),
    rule(
        "RAA-715.23", "715.23", "715.23", "duty",
        "court",
        "Before making a determination to allow or require an accused or offender to appear by audioconference or videoconference under any of ss. 715.231 to 715.241, must be of the opinion that remote appearance would be appropriate having regard to all the circumstances, including (a) location and personal circumstances of the accused/offender, (b) costs of appearing in person, (c) suitability of the remote location, (d) the accused's or offender's right to a fair and public hearing, and (e) nature and seriousness of the offence.",
        conditions=[
            "Before making a determination to allow or require an accused or offender to appear by audioconference or videoconference under any of sections 715.231 to 715.241",
        ],
        quote="Before making a determination to allow or require an accused or offender to appear by audioconference or videoconference under any of sections 715.231 to 715.241, the court must be of the opinion that the appearance by those means would be appropriate having regard to all the circumstances, including (a) the location and personal circumstances of the accused or offender; (b) the costs that would be incurred if the accused or offender were to appear in person; (c) the suitability of the location from where the accused or offender will appear; (d) the accused’s or offender’s right to a fair and public hearing; and (e) the nature and seriousness of the offence.",
    ),
    rule(
        "RAA-715.231", "715.231", "715.231", "power",
        "court",
        "May, with the consent of the prosecutor and the accused, allow an accused to appear by videoconference at the preliminary inquiry.",
        conditions=[
            "Consent of the prosecutor and the accused",
        ],
        quote="The court may, with the consent of the prosecutor and the accused, allow an accused to appear by videoconference at the preliminary inquiry.",
    ),
    rule(
        "RAA-715.232", "715.232", "715.232", "power",
        "court",
        "May allow an accused to appear by videoconference at a trial for a summary conviction offence (a) if the accused is not in custody, with the consent of the accused and the prosecutor; and (b) if the accused is in custody, with the consent of the accused.",
        conditions=[
            "(a) If not in custody: consent of the accused and the prosecutor; OR (b) if in custody: consent of the accused",
        ],
        quote="The court may allow an accused to appear by videoconference at a trial for a summary conviction offence (a) if the accused is not in custody, with the consent of the accused and the prosecutor; and (b) if the accused is in custody, with the consent of the accused.",
    ),
    rule(
        "RAA-715.233", "715.233", "715.233", "power",
        "court",
        "May, with the consent of the prosecutor and the accused, allow an accused to appear by videoconference at a trial for an indictable offence; however, an accused must not appear by videoconference during a jury trial when evidence is being presented to the jury.",
        conditions=[
            "Consent of the prosecutor and the accused",
        ],
        exceptions=[
            "During a jury trial when evidence is being presented to the jury (videoconference appearance is prohibited)",
        ],
        quote="The court may, with the consent of the prosecutor and the accused, allow an accused to appear by videoconference at a trial for an indictable offence. However, an accused must not appear by videoconference during a jury trial when evidence is being presented to the jury.",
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
        "-- Generated by tools/rules_cc-remote-attendance-a.py from its encoded rule data. Do not edit by hand.",
        f"-- Criminal Code ({CHAPTER}): rules block {BLOCK},",
        "-- Part XXII.01 (ss. 715.21-715.233): remote attendance principles and videoconference trials.",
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
    print(
        f"{CHAPTER} {BLOCK}: {len(rules)} rules ({len(definition_ids)} definitions), "
        f"{len(edges)} override edges ({resolved} resolved inside the block, "
        f"{len(edges) - resolved} marked unencoded), 0 defLinks, 0 typed formulas, "
        f"{sum(len(r['conditions']) for r in rules)} prose conditions"
    )
    print("all quote, override-words, section, and defLink checks pass")


if __name__ == "__main__":
    main()
