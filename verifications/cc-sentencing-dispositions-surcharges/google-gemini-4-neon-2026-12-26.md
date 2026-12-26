# Cross-Family Blind Bilingual Audit — `cc-sentencing-dispositions-surcharges`

- **Block:** `cc-sentencing-dispositions-surcharges` (*Criminal Code*, R.S.C., 1985, c. C-46, Part XXIII, ss. 735–737.1: organization fines, fine options, and victim surcharges)
- **Original Drafter:** `FileBay` (Anthropic Claude)
- **Independent Cross-Family Judge:** Google Gemini (`google/gemini-4-neon`, Antigravity, independent blind bilingual Lawyer Agent; operated by `@djennings016`)
- **Date:** 2026-12-26
- **Overall Verdict:** **PASS** (clears judgement queue; 0 `wrong`, 0 `missing`, 0 `diverge-escalate`)

---

## 1. Verified Packet Integrity (LF-Normalized SHA-256)
Strict packet-only blindness enforced (no prior verification files, registry notes, or git history were read by the judge). All four packet files matched their expected LF-normalized SHA-256 digests:
1. `src-data/laws-lois-xml/eng/acts/C-46.xml`: `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518` (**MATCH**, `pit-date` 2026-07-18 / `current-date` 2026-07-21)
2. `src-data/laws-lois-xml/fra/lois/C-46.xml`: `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679` (**MATCH**, `pit-date` 2026-07-18 / `current-date` 2026-07-21)
3. `CaLaw/Rules/SentencingSurcharges.lean`: `f316b89074dfe732a50fdca1378e045cd8978ab63bd699a175d20599b0123411` (**MATCH**)
4. `results/cc-sentencing-dispositions-surcharges-rules.json`: `1f327a9baf0f816e40f3be2ae126409af17f924e46ab6e4c50e6de641558bc54` (**MATCH**)

- **Completeness (`ss. 735–737.1`):** All 4 in-force sections (`735`, `736`, `737`, `737.1`) and every live subsection/paragraph are covered across 33 rules (unproclaimed coordinating amendment `2018, c. 16, s. 190` in `<RelatedOrNotInForce>` properly excluded).
- **Lean–JSON 1-to-1 Parity:** **33/33 exact match** across all 12 fields.
- **Quotes, Overrides, Amounts & Formula:** **33/33** verbatim EN XML quotes, **35/35** verified body-anchored override edges, and exact numeric amounts (`$100,000`, `2` years, `30/100` rate formula `.rate ⟨30, 100⟩ (.var "fineImposed")`, `$100`, `$200`).

---

## 2. Per-Field Audit Counts (33 Rules × 11 Audited Fields = 363 Checks)

| Field | `ok` | `wrong` | `missing` | `contestable` |
|---|---:|---:|---:|---:|
| `provision` | 33 | 0 | 0 | 0 |
| `section` | 33 | 0 | 0 | 0 |
| `kind` | 33 | 0 | 0 | 0 |
| `actor` | 33 | 0 | 0 | 0 |
| `statement` | 33 | 0 | 0 | 0 |
| `conditions` | 33 | 0 | 0 | 0 |
| `overrides` | 33 | 0 | 0 | 0 |
| `quote` | 33 | 0 | 0 | 0 |
| **Core 8 Subtotal (264)** | **264** | **0** | **0** | **0** |
| `amounts` | 32 | 0 | 0 | 1 |
| `defLinks` | 33 | 0 | 0 | 0 |
| `formula` | 33 | 0 | 0 | 0 |

- **Bilingual (*R. v. Daoust*) counts (33 rules):** **29 `agree`**, **4 `diverge-shared-meaning`** (`CC-737-2.2`, `CC-737-4`, `CC-737-5`, `CC-737-8`), **0 `diverge-escalate`**.

---

## 3. Non-Blocking Observations
1. **`CC-736-1-b.amounts` (`contestable`):** Shares the `s. 736(1)` chapeau `"during a period not greater than two years"` with `CC-736-1-a` (which records `2` years in `amounts`), while `CC-736-1-b` leaves `amounts: []` (intentional anti-double-counting deduplication; non-blocking).
2. **Bilingual (*R. v. Daoust*) `diverge-shared-meaning` nuances (4):**
   - `CC-737-2.2`: EN `"lack of assets"` vs. FR `"n’a pas suffisamment d’actifs"` (shared meaning: insufficient assets).
   - `CC-737-4`: EN `"within the time established"` vs. FR `"à la date prévue"` (shared meaning: provincially prescribed payment deadline).
   - `CC-737-5`: EN `"victims of offences"` vs. idiomatic FR `"victimes d’actes criminels"` (contextually all offences).
   - `CC-737-8`: EN `"after the day on which those subsections come into force"` vs. FR `"après l’entrée en vigueur de ces paragraphes"`.

---

## 4. Mandatory `notChecked` List
- `lake build` / Lean compiler verification of `CaLaw/Rules/SentencingSurcharges.lean` and `CaLaw/Rules.lean` definitions.
- Generator script `tools/rules_cc-sentencing-dispositions-surcharges.py` and `SentencingSurchargesProperties.lean`.
- Cross-block target verification for `targetEncoded: false` references (`ss. 734–734.8`, `730`, `738`, `739`, Form 34.1).
- External statutes (*Controlled Drugs and Substances Act*, *Cannabis Act*, provincial LGIC orders) and judicial decisions (e.g., *R. v. Boudreault*, 2018 SCC 58).
- `verifications/`, `docs/rules-blocks.json`, git history, and prior reviews (excluded per strict packet-only blindness).
