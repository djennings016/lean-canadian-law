# Cross-Family Blind Bilingual Audit — `eta-admin-assessments`

- **Block:** `eta-admin-assessments` (*Excise Tax Act*, R.S.C., 1985, c. E-15, Part IX, Division VIII, Subdivision D, ss. 296–300.1)
- **Original Drafter:** `richardsondx` (OpenAI Codex)
- **Independent Cross-Family Judge:** Google Gemini (`google/gemini-4-neon`, Antigravity, independent blind bilingual Lawyer Agent; operated by `@djennings016`)
- **Date:** 2026-12-26
- **Overall Verdict:** **FAIL_WITH_FINDINGS** (leaves block on judgement queue pending remediation of 2 missing override edges; verdicts and fixes travel in separate PRs)

---

## 1. Verified Packet Integrity (LF-Normalized SHA-256)
Strict packet-only blindness enforced (no prior verification files, registry notes, or git history were read by the judge). All four packet files matched their expected LF-normalized SHA-256 digests:
1. `src-data/laws-lois-xml/eng/acts/E-15.xml`: `a7177f17c66f30b37dc47c9bc38f672540840dd3fb86714b90cecaf49c9fbbac` (**MATCH**, `pit-date` 2026-10-29 / `current-date` 2026-10-29)
2. `src-data/laws-lois-xml/fra/lois/E-15.xml`: `442c23e426c2eba8989870e11078136c0960f623043de1c950cb065cbe192c61` (**MATCH**, `pit-date` 2026-10-29 / `current-date` 2026-10-29)
3. `CaLaw/Rules/EtaAdminAssessments.lean`: `944377df7281236de3c7ca30f9c2ee7f9fb8361f0051e4148da456c482c295fe` (**MATCH**)
4. `results/eta-admin-assessments-rules.json`: `692b535f319ae7765080220b19c3e80d932efb4f679f2669647b1bfaeaedefd9` (**MATCH**)

- **Completeness (`ss. 296–300.1`):** All active provisions in `296`, `297`, `297.1`, `298`, `299`, `300`, `300.1` are covered by 49 rules (`s. 297(5)` repealed `2006, c. 4, s. 152` properly omitted).
- **Lean–JSON 1-to-1 Parity:** **49/49 exact match** across all 12 fields including the `Expr` AST on `ETA-296-8`.
- **Verbatim Anchors & Numeric Amounts:** **49/49** `quote` strings, **100%** of encoded `overrides[].words`, and all **20** numeric rules (30-day interest offsets, $2 de minimis thresholds, 4-year / 7-year / 90-day limits, 6-month waiver revocation notice) match EN and FR XML.

---

## 2. Per-Field Audit Counts (49 Rules × 11 Audited Fields = 539 Checks)

| Field | `ok` | `wrong` | `missing` | `contestable` |
| --- | ---: | ---: | ---: | ---: |
| `provision` | 49 | 0 | 0 | 0 |
| `section` | 49 | 0 | 0 | 0 |
| `kind` | 48 | 0 | 0 | 1 |
| `actor` | 49 | 0 | 0 | 0 |
| `statement` | 49 | 0 | 0 | 0 |
| `conditions` | 49 | 0 | 0 | 0 |
| `overrides` | 31 | 0 | **2** | 16 |
| `quote` | 49 | 0 | 0 | 0 |
| `amounts` | 49 | 0 | 0 | 0 |
| `defLinks` | 49 | 0 | 0 | 0 |
| `formula` | 49 | 0 | 0 | 0 |

- **Core 8 fields (392 checks):** **373 `ok`**, **0 `wrong`**, **2 `missing`**, **17 `contestable`**.
- **Combined 11 fields (539 checks):** **520 `ok`**, **0 `wrong`**, **2 `missing`**, **17 `contestable`**.
- **Bilingual (*R. v. Daoust*) counts (49 rules):** **46 `agree`**, **3 `diverge-shared-meaning`** (`ETA-298-1-G`, `ETA-298-5`, `ETA-298-6`), **0 `diverge-escalate`**.

---

## 3. Concrete Findings

### A. Blocking Findings (`missing` override edges)
1. **`ETA-298-1-G` (`298(1)(g)`) — `overrides`: `missing`**
   - `overrides` is `[]`, omitting the chapeau `"Subject to subsections (3) to (6.1)"` override that governs all of `s. 298(1)` and is encoded on all 10 sibling rules (`ETA-298-1-A` through `ETA-298-1-F`), even though `ETA-298-1-G.statement` begins `"Subject to ss. 298(3) to (6.1)..."`.
   - EN `298(1)`: `"Subject to subsections (3) to (6.1), an assessment of a person shall not be made under section 296 ... (g) in the case of an assessment for an amount for which a trustee in bankruptcy became liable..."`
   - FR `298(1)`: `"Sous réserve des paragraphes (3) à (6.1), une cotisation ne peut être établie à l’égard d’une personne en application de l’article 296 ... g) s’agissant d’une cotisation visant un montant dont un syndic de faillite devient redevable..."`
2. **`ETA-298-3` (`298(3)`) — `overrides`: `missing`**
   - `overrides` encodes only `{ kind: "exception", target: "298(2)", targetEncoded: true, words: "Subsections (1) and (2) do not apply" }` and completely omits `298(1)`.
   - EN `298(3)`: `"Subsections (1) and (2) do not apply in respect of a reassessment of a person made..."`
   - FR `298(3)`: `"Les paragraphes (1) et (2) ne s’appliquent pas aux nouvelles cotisations établies..."`

### B. Non-Blocking Hygiene Defect
3. **`CaLaw/Rules/EtaAdminAssessments.lean` lines 2–3:** Stale copy-paste header comment from `cc-offences-person` (`first sub-block of cc-offences-person, assault and its tiers, torture, and assaults on peace officers and others (ss. 265-270.03)`).

### C. Contestable Items (Non-Blocking)
- **`ETA-298-1-A`..`F` and `ETA-298-2` (11 rules):** Encode `"Subject to subsections (3) to (6.1)"` as an unresolved range target (`targetEncoded: false`) even though `298(3)`, `(4)`, `(5)`, `(6)`, `(6.1)` are all encoded in this block.
- **`ETA-296-3` and `ETA-296-3.1` (2 rules):** Omit `deeming` edges for `"as if the person had..."` clauses, whereas `ETA-296-2` and `ETA-296-2.1` encode them.
- **`ETA-299-3`, `ETA-299-3.1`, `ETA-299-4` (3 rules):** Omit `subjectTo` edges on objection/appeal/reassessment clauses (and `299(3.1)(c)`).
- **`ETA-298-2` (`kind`, 1 rule):** Classified as `applicationGate` for a compound initial-assessment power + 4-year reassessment prohibition.

### D. Bilingual (*R. v. Daoust*) `diverge-shared-meaning` Notes (3 Rules)
1. **`ETA-298-1-G` (`298(1)(g)(i)`):** EN `"other evidence of the facts on which the assessment is based"` (broader) vs. FR `"un autre document ayant servi à établir la cotisation"` (documentary only).
2. **`ETA-298-5` (`298(5)`):** EN `"at any time ... in respect of that matter"` vs. FR omitting `"à tout moment"` and `"à l’égard de cette question"`.
3. **`ETA-298-6` (`298(6)`):** EN `"a reassessment on an objection to, or a decision on an appeal from, an assessment ... for a reporting period, or in an application for a rebate"` vs. FR dropping `"ou"` before `"dans une demande de remboursement"`.

---

## 4. Mandatory `notChecked` List
- External cross-block definitions referenced in `ETA-296-8.defLinks` (`RF-123-REPORTING-PERIOD`, `RF-225-1`) and imported Lean modules (`CaLaw.Rules.Properties`, `CaLaw.Rules.EtaRegistrationFiling`).
- Live Lean compiler execution (`lake build` / `lean`) of `EtaAdminAssessments.lean`.
- Cross-referenced ETA provisions outside `ss. 296–300.1` and external statutes (`Income Tax Act`, `Federal-Provincial Fiscal Arrangements Act` s. 8.3).
- Historical/unconsolidated amending Acts (`2014, c. 20, s. 51`; `2006, c. 4, s. 152`).
- `verifications/`, `docs/rules-blocks.json`, `tools/rules_eta-admin-assessments.py`, git log, and prior reviews/notes (excluded per strict packet-only blindness).
