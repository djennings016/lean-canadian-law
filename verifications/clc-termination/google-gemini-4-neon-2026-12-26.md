# Cross-Family Blind Bilingual Audit — `clc-termination`

- **Block:** `clc-termination` (*Canada Labour Code*, R.S.C., 1985, c. L-2, Part III, Division X, s. 230(1), (1.1), (2.2) and (3))
- **Original Drafter / Prior Reader:** `project maintainers (semantic pilot)` / OpenAI Codex (`GPT-6 Luna runner`)
- **Independent Cross-Family Judge:** Google Gemini (`google/gemini-4-neon`, Antigravity, independent blind bilingual Lawyer Agent; operated by `@djennings016`)
- **Date:** 2026-12-26
- **Overall Verdict:** **FAIL_WITH_FINDINGS** (leaves block on judgement queue pending remediation; verdicts and fixes travel in separate PRs)

---

## 1. Verified Packet Integrity (LF-Normalized SHA-256)
Strict packet-only blindness enforced (no prior verification files, registry notes, or git history were read by the judge). All four packet files matched their expected LF-normalized SHA-256 digests:
1. `src-data/laws-lois-xml/eng/acts/L-2.xml`: `91159c8df7dadc1815582a3349893dbc4c01a5c56aaf665c67a331d6379ad73e` (**MATCH**, `pit-date` 2026-10-20 / `current-date` 2026-10-29)
2. `src-data/laws-lois-xml/fra/lois/L-2.xml`: `c46ef8c6be95a93f27050b9efca6ca62a8a55ccc92a18ce4264ec048ac8418e4` (**MATCH**, `pit-date` 2026-10-20 / `current-date` 2026-10-29)
3. `CaLaw/Rules/Labour.lean`: `6919780e36581b55fb0327ab4d7ea7c5dc7676d8ddf2ed18f4c3e518c1c2019a` (**MATCH**)
4. `results/clc-termination-rules.json`: `03149881cff3730ac380f806c6183efd4d1d6a89c1fab6fbdcd0b90666bbc405` (**MATCH**)

- **Lean–JSON 1-to-1 Parity:** **PASS** on all 4 rules (`CLC-230-1`, `CLC-230-1.1`, `CLC-230-2.2`, `CLC-230-3`) across `id`, `provision`, `section`/`sectionLabel`, `kind`, `actor`, `statement`, `conditions`, `overrides`, and `quote`.

---

## 2. Per-Rule & Per-Field Audit Matrix

| Rule | `provision` | `section` | `kind` | `actor` | `statement` | `conditions` | `overrides` | `quote` | `amounts` | `defLinks` | `formula` | Bilingual (*Daoust*) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `CLC-230-1` | `ok` | `ok` | `ok` | `ok` | `contestable` | `contestable` | `ok` | `ok` | `ok` | `missing` | `contestable` | `diverge-shared-meaning` |
| `CLC-230-1.1` | `ok` | `ok` | `ok` | `ok` | `contestable` | `contestable` | `ok` | `ok` | `missing` | `missing` | `contestable` | `agree` |
| `CLC-230-2.2` | `ok` | `ok` | `ok` | `ok` | `contestable` | `wrong` | `ok` | `ok` | `missing` | `missing` | `contestable` | `diverge-shared-meaning` |
| `CLC-230-3` | `ok` | `ok` | `ok` | `ok` | `contestable` | `wrong` | `missing` | `ok` | `ok` | `missing` | `ok` | `agree` |

### Summary Counts
- **Core 8 fields (32 checks):** **23 `ok`**, **2 `wrong`**, **1 `missing`**, **6 `contestable`**.
- **Extended 3 JSON fields (`amounts`, `defLinks`, `formula`) (12 checks):** **3 `ok`**, **0 `wrong`**, **6 `missing`**, **3 `contestable`**.
- **Combined 11 fields (44 checks):** **26 `ok`**, **2 `wrong`**, **7 `missing`**, **9 `contestable`**.
- **Bilingual (*R. v. Daoust*) counts (4 rules):** **2 `agree`**, **2 `diverge-shared-meaning`**, **0 `diverge-escalate`**.

---

## 3. Concrete Findings (Anchored to EN/FR XML)

### A. `missing` Findings
1. **`CLC-230-3.overrides` (`missing`) — Unencoded external regulatory carve-out:**
   - EN `s. 230(3)`: `"Except where otherwise prescribed by regulation, an employer shall, for the purposes of this Division, be deemed to have terminated the employment of an employee when the employer lays off that employee."`
   - FR `s. 230(3)`: `"Sauf disposition contraire d’un règlement, la mise à pied est, pour l’application de la présente section, assimilée au licenciement."`
   - `overrides` is `[]`, omitting the explicit regulatory carve-out (`targetEncoded: false`).
2. **`CLC-230-1.1.amounts` (`missing`) — All 14 statutory numeric thresholds omitted:**
   - EN/FR `s. 230(1.1)(a)–(g)`: 7 continuous-service thresholds (`3 consecutive months`; `3, 4, 5, 6, 7, 8 consecutive years`) and 7 notice periods (`2, 3, 4, 5, 6, 7, 8 weeks`). `amounts` is `[]`.
3. **`CLC-230-2.2.amounts` (`missing`) — Explicit `"two weeks"` deadline threshold omitted:**
   - EN `s. 230(2.2)(a), (c)`: `"not later than two weeks before the date of the termination of their employment"` / FR: `"au plus tard deux semaines avant la date du licenciement"`. `amounts` is `[]`.
4. **`defLinks` (`missing` on all 4 rules):**
   - Part III `s. 166` of `L-2.xml` defines `employer` (all 4 rules), `wages` (`230(1)`, `230(2.2)`), `week` (`230(1)`, `230(1.1)`, `230(2.2)`), and `day` (`230(2.2)`), yet all 4 rules carry `defLinks: []`.

### B. `wrong` Findings
5. **`CLC-230-2.2.conditions` (`wrong`) — Non-statutory precondition invented:**
   - Encoded: `["Covered termination and a supplied valid route"]`.
   - EN `s. 230(2.2)`: `"An employer must give any employee whose employment is terminated a statement in writing..."` / FR: `"L’employeur donne à l’employé licencié un bulletin..."`.
   - `"a supplied valid route"` is an evaluator input precondition, not a statutory condition; breaching `s. 230(1)` does not excuse compliance with `s. 230(2.2)`.
6. **`CLC-230-3.conditions` (`wrong`) — Wrong statutory trigger:**
   - Encoded: `["Independent termination or a layoff with a resolved exception finding"]`.
   - `"Independent termination"` is not a trigger of `s. 230(3)` (actual termination triggers `s. 230(1)` directly, not the layoff-deeming rule), and `"resolved exception finding"` replaces the objective regulatory carve-out with evaluator jargon.

### C. `contestable` Findings
7. **`CLC-230-1.statement` & `conditions`:** Breach-check framing instead of positive duty; `"whole-week minimum"` ambiguity under `(1)(c)`; omits `(1)(a)` `"on a date specified in the notice"` and `(1)(b)` `"for their regular hours of work"`; meta-jargon `"Termination established under the pilot"`.
8. **`CLC-230-1.1.statement` & `conditions`:** Omits intermediate tiers (including the 3-month-to-3-year 2-week plateau), omits `s. 230(2)` applicability, and omits `"of continuous employment with the employer"` in `conditions`.
9. **`CLC-230-2.2.statement`:** Evaluator-imperative framing omits mandatory statement contents (`vacation benefits, wages, severance pay...`), the `"as soon as possible"` / `"dans les meilleurs délais"` diligence prong, and outer deadlines for routes `(a)` and `(b)`.
10. **`CLC-230-3.statement`:** Epistemic phrasing (`"known to be absent"`) instead of objective regulatory carve-out; adds non-statutory `"Independent termination remains sufficient"`.
11. **`formula` (`CLC-230-1`, `CLC-230-1.1`, `CLC-230-2.2`):** Left `null` despite explicit quantitative rules (additive notice + pay-in-lieu inequality, 7-tier step function, route-keyed deadlines).

---

## 4. Bilingual (*R. v. Daoust*) Analysis
- **`CLC-230-1` (`diverge-shared-meaning`):** EN `(1)(a)` explicitly requires `"on a date specified in the notice"` and `(1)(c)` repeats `"notice in writing"`; FR omits those repetitions (confirmed by `s. 231(b)` FR). Common meaning follows the narrower EN text.
- **`CLC-230-1.1` (`agree`):** All 7 tiers and continuous-employment requirements align identically.
- **`CLC-230-2.2` (`diverge-shared-meaning`):** EN explicitly requires `"a statement in writing"` vs. FR `"un bulletin"` (without `"écrit"`). Common meaning requires a written statement.
- **`CLC-230-3` (`agree`):** EN active deeming and FR event assimilation (`assimilée au licenciement`) carry identical legal effect and identical regulatory carve-outs.

---

## 5. Mandatory `notChecked` List
- Lean compilation / `lake build` execution and `CaLaw/Rules.lean` schema definitions.
- Generator script `tools/semantics/labour.py` and operational evaluator / pilot decision-tree code (`CaLaw/Lifts/ClcTermination.lean`, `CaLaw/Semantics/Labour.lean`).
- Adjacent Division X / `s. 230` subsections outside the 4-subsection scope (`s. 229.1`, `s. 230(1.01)`, `s. 230(2)`, `(2.1)`, `ss. 231–234`, `s. 189`).
- *Canada Labour Standards Regulations* (C.R.C., c. 986), including prescribed layoff exceptions (`s. 30`) and continuity/regular-hours rules.
- Part III coverage/exemptions (`s. 167`), Federal Court case law on `s. 230`, and prior reviews, `verifications/`, `docs/rules-blocks.json`, or git history (excluded per strict packet-only blindness).
