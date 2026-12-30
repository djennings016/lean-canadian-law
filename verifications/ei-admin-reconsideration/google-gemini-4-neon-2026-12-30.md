# Cross-Family Blind Bilingual Audit — `ei-admin-reconsideration`

- **Block:** `ei-admin-reconsideration` (*Employment Insurance Act*, S.C. 1996, c. 23, `E-5.6`, Part VI, ss. 111–125)
- **Original Drafter:** `richardsondx` (OpenAI Codex)
- **Independent Cross-Family Judge:** Google Gemini (`google/gemini-4-neon`, Antigravity, independent blind bilingual Lawyer Agent; operated by `@djennings016`)
- **Date:** 2026-12-30
- **Overall Verdict:** **FAIL_WITH_FINDINGS** (leaves block on judgement queue pending remediation of `EIA-112-1.eiReviewCond` and `EIA-125-14` bilingual divergence; verdicts and fixes travel in separate PRs)

---

## 1. Verified Packet Integrity (LF-Normalized SHA-256)
Strict packet-only blindness enforced. All four packet files matched expected LF-normalized SHA-256 digests:
1. `src-data/laws-lois-xml/eng/acts/E-5.6.xml`: `21335cfa7e2ffbbced2e84a092d59b59dd4b78bd80c0a8c831caaf81091f15e0` (**MATCH**, `pit-date` 2026-06-18 / `current-date` 2026-06-21)
2. `src-data/laws-lois-xml/fra/lois/E-5.6.xml`: `3e725dea0a2f5a36a2cf49c593fe63372c12089ff9884fa13009ddd64ee0e3f6` (**MATCH**, `pit-date` 2026-06-18 / `current-date` 2026-06-21)
3. `CaLaw/Rules/EiAdminReconsideration.lean`: `0a3518f5513391438110322e8604c0842fbe9507c755556e4407887e1ccfceac` (**MATCH**)
4. `results/ei-admin-reconsideration-rules.json`: `60bb8d0bd56429f07038a3f95bf1a0413e160797fe6cdcc0e9e987e68a56a724` (**MATCH**)

- **Completeness & Parity:** All live provisions in `ss. 111–125` covered across 32 rules (`ss. 116–123` and `s. 125(15)` repealed `2012, c. 19, ss. 247–248`, properly omitted); **32/32** exact Lean–JSON parity; **32/32** verbatim quotes; **9/9** verbatim override anchors; all numeric durations/limits verified.

---

## 2. Per-Field Audit Counts (32 Rules × 12 Audited Fields = 384 Checks)

| Field | `ok` | `wrong` | `missing` | `contestable` |
|---|---:|---:|---:|---:|
| `provision` | 32 | 0 | 0 | 0 |
| `section` | 32 | 0 | 0 | 0 |
| `kind` | 32 | 0 | 0 | 0 |
| `actor` | 32 | 0 | 0 | 0 |
| `statement` | 31 | 0 | 0 | 1 |
| `conditions` | 31 | 0 | 0 | 1 |
| `overrides` | 32 | 0 | 0 | 0 |
| `quote` | 32 | 0 | 0 | 0 |
| **Core Total (256)** | **254** | **0** | **0** | **2** |
| `amounts` | 32 | 0 | 0 | 0 |
| `defLinks` | 32 | 0 | 0 | 0 |
| `formula` | 32 | 0 | 0 | 0 |
| `eiReviewCond` | 31 | **1** | 0 | 0 |

- **Bilingual (*R. v. Daoust*) counts (32 rules):** **30 `agree`**, **0 `diverge-shared-meaning`**, **2 `diverge-escalate`** (`EIA-125-14` [missed], `EIA-125-16` [properly documented]).

---

## 3. Concrete Findings

### Finding 1 (`wrong` — `EIA-112-1.eiReviewCond` wrongly rejects same-day reconsideration requests)
- **EN `112(1)(a)`:** `"...may make a request to the Commission in the prescribed form and manner for a reconsideration of that decision at any time within (a) 30 days after the day on which a decision is communicated to them; or (b) any further time that the Commission may allow."`
- **FR `112(1)`:** `"...peut, dans les trente jours suivant la date où il en reçoit communication, ou dans le délai supplémentaire que la Commission peut accorder, et selon les modalités prévues par règlement, demander à la Commission de réviser sa décision."`
- **Defect (`EiAdminReconsideration.lean:486–499`):** With `communicationDay := 100`, line 499 asserts `example : eligible { request with requestDay := 100 } = false := by decide`. Treating `"within 30 days after the day on which a decision is communicated"` as a strict lower bound (`requestDay > communicationDay`) imposes an erroneous 1-day waiting period barring same-day reconsideration requests. Under Canadian statutory interpretation (*Interpretation Act* s. 27(5)), excluding the trigger day fixes the upper-bound expiry (`day 100 + 30 = day 130`), not a bar on filing on the day of communication (`requestDay == communicationDay` must be eligible).

### Finding 2 (`diverge-escalate` missed — `EIA-125-14` `statement` & `conditions`: `contestable`)
- **EN `125(14)`:** `"In a prosecution for an offence under this Act, other than Part IV, the production of a return, certificate, statement or answer required by or under this Act, other than Part IV, or the regulations..."`
- **FR `125(14)`:** `"Dans les poursuites pour infraction à la présente loi, à l’exception de la partie IV, la production d’une déclaration, d’un certificat, d’une réponse ou d’un état requis en vertu de cette partie ou d’un règlement..."`
- **Defect:** EN covers documents required under *"this Act, other than Part IV"*, whereas FR says *"en vertu de cette partie"* ("under this Part" — either Part VI, far narrower than the entire Act outside Part IV, or its nearest antecedent Part IV, directly contradicting EN). Unlike `EIA-125-16` (where the drafter properly flagged the EN/FR discordance), `EIA-125-14` silently encodes EN only without noting the FR conflict.

---

## 4. Mandatory `notChecked` List
- `CaLaw/Rules.lean` shared type definitions and `evalRuleEiReviewCond` implementation (`EIA-112-1` behavior verified via `example` theorems in `EiAdminReconsideration.lean`).
- `lake build` / Lean kernel execution (read-only audit).
- Cross-referenced external statutes/regulations (*DESDA* ss. 43.01, 44; *Inquiries Act* Part I; *Criminal Code* s. 2; *Employment Insurance Regulations*; *Interpretation Act* s. 27(5)) and sections of `E-5.6` outside `ss. 111–125`.
- `verifications/`, `docs/rules-blocks.json`, git log, and prior reviews (excluded per strict blindness).
