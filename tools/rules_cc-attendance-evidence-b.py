#!/usr/bin/env python3
# Drafter: Google Gemini (google/gemini-4-neon)
# Reader: Google Gemini (google/gemini-4-neon, blind bilingual second-reading subagent)
"""Rules layer: Criminal Code (C-46), block cc-attendance-evidence-b:
Part XXII, ss. 714 to 714.8 — commission evidence civil practice and
procedure (s. 714), audioconference and videoconference testimony for
witnesses in Canada (s. 714.1) and outside Canada (ss. 714.2-714.3),
mandatory reasons for refusal (s. 714.4), cessation of technological
means (s. 714.41), oath/affirmation (s. 714.5), deeming as Canadian
testimony under oath for evidence/procedure/perjury/contempt (s. 714.6),
costs of technology (s. 714.7), and consent saving rule (s. 714.8).

Block id: cc-attendance-evidence-b. Claim issue #1321 (Ref #1221, Ref #975).
Statement hash: stmt-bb984339.
Source: C-46.xml (EN and FR), lims:pit-date 2026-10-29.

Inventory: 10 live sections in ss. 714-714.8 (0 repealed), yielding 11 live
operative rules. No local definition sections and no closed-form arithmetic
formulas appear in ss. 714-714.8.

Run: python3 tools/rules_cc-attendance-evidence-b.py
Then: lake build CaLaw.Rules.CcAttendanceEvidenceB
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
BLOCK = "cc-attendance-evidence-b"
SLICE = os.path.join(ROOT, "CaLaw", "Rules", "CcAttendanceEvidenceB.lean")
NAMESPACE = "CaLaw.Rules.CcAttendanceEvidenceB"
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
        "AEB-714", "714", "714", "applicationGate",
        "practice and procedure for appointing commissioners, taking, certifying, returning, and using commission evidence under Part XXII",
        "Except where otherwise provided by Part XXII or by rules of court, the practice and procedure in connection with the appointment of commissioners under Part XXII, the taking of evidence by commissioners, its certifying and return, and its use in the proceedings shall, as far as possible, be the same as those governing like matters in civil proceedings in the superior court of the province in which the proceedings are taken.",
        exceptions=[
            "Where otherwise provided by Part XXII",
            "Where otherwise provided by rules of court",
        ],
        overrides=[
            ("exception", "Part XXII", "Except where otherwise provided by this Part or by rules of court"),
            ("exception", "rules of court", "Except where otherwise provided by this Part or by rules of court"),
        ],
        quote="Except where otherwise provided by this Part or by rules of court, the practice and procedure in connection with the appointment of commissioners under this Part, the taking of evidence by commissioners, the certifying and return thereof and the use of the evidence in the proceedings shall, as far as possible, be the same as those that govern like matters in civil proceedings in the superior court of the province in which the proceedings are taken.",
    ),
    rule(
        "AEB-714.1", "714.1", "714.1", "power",
        "court",
        "May order that a witness in Canada give evidence by audioconference or videoconference if of the opinion that it would be appropriate having regard to all the circumstances, including (a) the location and personal circumstances of the witness, (b) costs of appearing in person, (c) nature of anticipated evidence, (d) suitability of the witness's location, (e) the accused's right to a fair and public hearing, (f) nature and seriousness of the offence, and (g) any potential prejudice to the parties from not seeing the witness if ordered by audioconference.",
        conditions=[
            "Witness is in Canada",
            "Court is of the opinion that it would be appropriate having regard to all the circumstances, including paragraphs (a) to (g)",
        ],
        quote="A court may order that a witness in Canada give evidence by audioconference or videoconference, if the court is of the opinion that it would be appropriate having regard to all the circumstances, including (a) the location and personal circumstances of the witness; (b) the costs that would be incurred if the witness were to appear in person; (c) the nature of the witness’ anticipated evidence; (d) the suitability of the location from where the witness will give evidence; (e) the accused’s right to a fair and public hearing; (f) the nature and seriousness of the offence; and (g) any potential prejudice to the parties caused by the fact that the witness would not be seen by them, if the court were to order the evidence to be given by audioconference.",
    ),
    rule(
        "AEB-714.2-1", "714.2", "714.2(1)", "duty",
        "court",
        "Shall receive evidence given by a witness outside Canada by videoconference, unless one of the parties satisfies the court that receiving such testimony would be contrary to the principles of fundamental justice.",
        conditions=[
            "Witness is outside Canada and gives evidence by videoconference",
        ],
        exceptions=[
            "One of the parties satisfies the court that receiving the testimony would be contrary to the principles of fundamental justice",
        ],
        quote="A court shall receive evidence given by a witness outside Canada by videoconference, unless one of the parties satisfies the court that the reception of such testimony would be contrary to the principles of fundamental justice.",
    ),
    rule(
        "AEB-714.2-2", "714.2", "714.2(2)", "duty",
        "party wishing to call a witness to give evidence under subsection 714.2(1)",
        "Shall give notice to the court before which the evidence is to be given and to the other parties of their intention to do so not less than 10 days before the witness is scheduled to testify.",
        conditions=[
            "Party wishes to call a witness to give evidence under subsection 714.2(1)",
        ],
        quote="A party who wishes to call a witness to give evidence under subsection (1) shall give notice to the court before which the evidence is to be given and the other parties of their intention to do so not less than 10 days before the witness is scheduled to testify.",
    ),
    rule(
        "AEB-714.3", "714.3", "714.3", "power",
        "court",
        "May receive evidence given by a witness outside Canada by audioconference if of the opinion that it would be appropriate having regard to all the circumstances, including those set out in paras. 714.1(a) to (g).",
        conditions=[
            "Witness is outside Canada",
            "Court is of the opinion that it would be appropriate having regard to all the circumstances, including paragraphs 714.1(a) to (g)",
        ],
        quote="The court may receive evidence given by a witness outside Canada by audioconference, if the court is of the opinion that it would be appropriate having regard to all the circumstances, including those set out in paragraphs 714.1(a) to (g).",
    ),
    rule(
        "AEB-714.4", "714.4", "714.4", "duty",
        "court",
        "If the court does not make an order under s. 714.1 or does not receive evidence under s. 714.2 or 714.3, shall include in the record a statement of the reasons for not doing so.",
        conditions=[
            "Court does not make an order under section 714.1 or does not receive evidence under section 714.2 or 714.3",
        ],
        quote="If the court does not make an order under section 714.1 or does not receive evidence under section 714.2 or 714.3, it shall include in the record a statement of the reasons for not doing so.",
    ),
    rule(
        "AEB-714.41", "714.41", "714.41", "power",
        "court",
        "May, at any time, cease the use of the technological means referred to in s. 714.1, 714.2, or 714.3 and take any measure that the court considers appropriate in the circumstances to have the witness give evidence.",
        quote="The court may, at any time, cease the use of the technological means referred to in section 714.1, 714.2 or 714.3 and take any measure that the court considers appropriate in the circumstances to have the witness give evidence.",
    ),
    rule(
        "AEB-714.5", "714.5", "714.5", "duty",
        "witness outside Canada giving evidence under section 714.2 or 714.3",
        "Evidence given by a witness outside Canada under s. 714.2 or 714.3 shall be given (a) under oath or affirmation in accordance with Canadian law, (b) under oath or affirmation in accordance with the law in the place where the witness is physically present, or (c) in any other manner demonstrating that the witness understands they must tell the truth.",
        conditions=[
            "Witness is outside Canada and gives evidence under section 714.2 or 714.3",
        ],
        quote="The evidence referred to in section 714.2 or 714.3, that is given by a witness who is outside of Canada, shall be given (a) under oath or affirmation in accordance with Canadian law; (b) under oath or affirmation in accordance with the law in the place where the witness is physically present; or (c) in any other manner that demonstrates that the witness understands that they must tell the truth.",
    ),
    rule(
        "AEB-714.6", "714.6", "714.6", "applicationGate",
        "evidence given by a witness outside Canada under section 714.2 or 714.3",
        "When a witness outside Canada gives evidence under s. 714.2 or 714.3, the evidence is deemed to be given in Canada and under oath or affirmation in accordance with Canadian law for the purposes of the laws relating to evidence, procedure, perjury, and contempt of court.",
        conditions=[
            "Witness outside Canada gives evidence under section 714.2 or 714.3",
        ],
        overrides=[
            ("deeming", "714.2(1)", "the evidence is deemed to be given in Canada, and given under oath or affirmation in accordance with Canadian law, for the purposes of the laws relating to evidence, procedure, perjury and contempt of court"),
            ("deeming", "714.3", "the evidence is deemed to be given in Canada, and given under oath or affirmation in accordance with Canadian law, for the purposes of the laws relating to evidence, procedure, perjury and contempt of court"),
        ],
        quote="When a witness who is outside Canada gives evidence under section 714.2 or 714.3, the evidence is deemed to be given in Canada, and given under oath or affirmation in accordance with Canadian law, for the purposes of the laws relating to evidence, procedure, perjury and contempt of court.",
    ),
    rule(
        "AEB-714.7", "714.7", "714.7", "duty",
        "party calling a witness to give evidence by technology under section 714.1, 714.2, or 714.3",
        "Unless the court orders otherwise, shall pay any costs associated with the use of the technology referred to in s. 714.1, 714.2, or 714.3.",
        conditions=[
            "Party calls a witness to give evidence by means of the technology referred to in section 714.1, 714.2, or 714.3",
        ],
        exceptions=[
            "The court orders otherwise",
        ],
        quote="Unless the court orders otherwise, a party who calls a witness to give evidence by means of the technology referred to in section 714.1, 714.2 or 714.3 shall pay any costs associated with the use of the technology.",
    ),
    rule(
        "AEB-714.8", "714.8", "714.8", "saving",
        "court",
        "Nothing in ss. 714.1 to 714.7 is to be construed as preventing a court from receiving evidence by audioconference or videoconference if the parties so consent.",
        conditions=[
            "The parties consent to the court receiving evidence by audioconference or videoconference",
        ],
        overrides=[
            ("forGreaterCertainty", "714.1 to 714.7", "Nothing in sections 714.1 to 714.7 is to be construed as preventing a court from receiving evidence by audioconference or videoconference, if the parties so consent"),
        ],
        quote="Nothing in sections 714.1 to 714.7 is to be construed as preventing a court from receiving evidence by audioconference or videoconference, if the parties so consent.",
    ),
]


COMBOS = [
    ("AEB-714.6", "714.2(1)", "deeming"),
    ("AEB-714.6", "714.3", "deeming"),
]


def lean_str(s: str) -> str:
    esc = s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")
    return f'"{esc}"'


def lean_name(rid: str) -> str:
    return "rule_" + re.sub(r"[^A-Za-z0-9]", "_", rid.replace(".", "p")).lower()


def render(rules, labels, definition_ids, combos, out_path):
    sorted_labels = sorted(labels)
    lines = [
        "-- Generated by tools/rules_cc-attendance-evidence-b.py from its encoded rule data. Do not edit by hand.",
        f"-- Criminal Code ({CHAPTER}): rules block {BLOCK},",
        "-- Part XXII (ss. 714-714.8): civil commission practice and audio/video testimony.",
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
