# Cross-Family Blind Bilingual Audit — `cc-trial-indictment-records`

- **Block:** `cc-trial-indictment-records` (*Criminal Code*, R.S.C., 1985, c. C-46, Part XIX, ss. 566, 566.1, 567, 567.1, 568, 569, 570, 571 and 572)
- **Original Drafter:** `richardsondx` (OpenAI Codex GPT-6)
- **Independent Cross-Family Judge:** Google Gemini (`google/gemini-4-neon`, Antigravity, independent blind bilingual Lawyer Agent; operated by `@djennings016`)
- **Date:** 2026-12-28
- **Overall Verdict:** **FAIL_WITH_FINDINGS** (leaves block on judgement queue pending remediation of `CC-566.1-4.overrides`; verdicts and fixes travel in separate PRs)

---

## 1. Verified Packet Integrity (LF-Normalized SHA-256)
Strict packet-only blindness enforced. All four packet files matched expected LF-normalized SHA-256 digests:
1. `src-data/laws-lois-xml/eng/acts/C-46.xml`: `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518` (**MATCH**, `pit-date` 2026-07-18 / `current-date` 2026-07-21)
2. `src-data/laws-lois-xml/fra/lois/C-46.xml`: `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679` (**MATCH**, `pit-date` 2026-07-18 / `current-date` 2026-07-21)
3. `CaLaw/Rules/CcTrialIndictmentRecords.lean`: `d44a80fe9e9cc22bcdb93734e86fbe1419c9da3b2d37b96c9ff121d15459b449` (**MATCH**)
4. `results/cc-trial-indictment-records-rules.json`: `176dc5095503ddee81f390b68ae593429da698a925f042666b27ad7bcb4c12b2` (**MATCH**)

- **Completeness & Parity:** All 9 sections (`566–572`) and every operative norm (including the `2026, c. 19, s. 50` / `s. 108` transitional rule for `571(2)`) covered across 36 rules; **36/36** exact Lean–JSON parity; **36/36** verbatim quotes and **17/17** verbatim override anchors.

---

## 2. Per-Field Audit Counts (36 Rules × 11 Audited Fields = 396 Checks)

| Field | `ok` | `wrong` | `missing` | `contestable` |
|---|---:|---:|---:|---:|
| `provision` | 36 | 0 | 0 | 0 |
| `section` | 36 | 0 | 0 | 0 |
| `kind` | 36 | 0 | 0 | 0 |
| `actor` | 36 | 0 | 0 | 0 |
| `statement` | 36 | 0 | 0 | 0 |
| `conditions` | 36 | 0 | 0 | 0 |
| `overrides` | 35 | **1** | 0 | 0 |
| `quote` | 36 | 0 | 0 | 0 |
| `amounts` (aux) | 34 | 0 | 0 | 2 |
| `formula` (aux) | 36 | 0 | 0 | 0 |
| `defLinks` (aux) | 36 | 0 | 0 | 0 |

- **Core 8 fields (288 checks):** **287 `ok`**, **1 `wrong`**, **0 `missing`**, **0 `contestable`**.
- **Bilingual (*R. v. Daoust*) counts (36 rules):** **29 `agree`**, **7 `diverge-shared-meaning`** (`CC-566.1-1`, `CC-567`, `CC-567.1-1`, `CC-570-3`, `CC-570-4`, `CC-570-5-WARRANT`, `CC-571-2-VICTIM` — all 7 properly captured and reserved), **0 `diverge-escalate`**.

---

## 3. Concrete Findings

### A. Blocking Finding (`wrong` — `CC-566.1-4.overrides`)
- **EN `566.1(4)`:** `"This section, and not section 566, applies in respect of criminal proceedings in Nunavut."`
- **FR `566.1(4)`:** `"Le présent article s’applique, contrairement à l’article 566, aux procédures criminelles au Nunavut."`
- **Defect:** Encodes `{ kind: "exception", target: "566", targetEncoded: false, words: "and not section 566", note: "" }`, even though section `566` **is** encoded in this block (`CC-566-1`, `CC-566-2`, `CC-566-3`), whereas parallel Nunavut displacement rules `CC-567.1-2` and `CC-569-2` set `targetEncoded: true`. Should encode explicit `exception` edges targeting `"566(1)"`, `"566(2)"`, `"566(3)"` with `targetEncoded: true`.

### B. Non-Blocking Observation (`contestable` — `amounts`)
- **`CC-568-JURY` (`568`) & `CC-569-1-JURY` (`569(1)`):** Both carry `amounts: []` while capturing the 5-year threshold (`"five years or less"` / `"cinq ans ou moins"`) in `conditions` and golden tests.

---

## 4. Mandatory `notChecked` List
- Lean build/type-checking (`lake build`) and `CaLaw/Rules.lean` schema definitions.
- Underlying definitions of linked `defLinks` IDs (`CC-2-*`) in imported Lean modules.
- External cross-referenced provisions outside `ss. 566–572` (`ss. 528, 536, 536.1, 553, 561, 561.1, 565(2), 574, 576(1)`, Forms `4, 21, 35, 36, 37`, Parts `XVI, XVIII, XX, XXIII`).
- `verifications/`, `docs/rules-blocks.json`, git history, and prior reviews (excluded per strict blindness).
