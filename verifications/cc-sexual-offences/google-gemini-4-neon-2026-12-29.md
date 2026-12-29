# Cross-Family Blind Bilingual Audit — `cc-sexual-offences`

- **Block:** `cc-sexual-offences` (*Criminal Code*, R.S.C., 1985, c. C-46, Part VIII, ss. 271–275)
- **Original Drafter:** `richardsondx` (OpenAI Codex)
- **Independent Cross-Family Judge:** Google Gemini (`google/gemini-4-neon`, Antigravity, independent blind bilingual Lawyer Agent; operated by `@djennings016`)
- **Date:** 2026-12-29
- **Overall Verdict:** **PASS** (clears judgement queue; 237/240 core fields `ok`, 0 `wrong`, 0 `missing`, 3 non-blocking `contestable`)

---

## 1. Verified Packet Integrity (LF-Normalized SHA-256)
Strict packet-only blindness enforced. All four packet files matched expected LF-normalized SHA-256 digests:
1. `src-data/laws-lois-xml/eng/acts/C-46.xml`: `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518` (**MATCH**, `pit-date` 2026-07-18 / `current-date` 2026-07-21)
2. `src-data/laws-lois-xml/fra/lois/C-46.xml`: `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679` (**MATCH**, `pit-date` 2026-07-18 / `current-date` 2026-07-21)
3. `CaLaw/Rules/CcSexualOffences.lean`: `76aa70c77171ed00f498602baadd7edf961093c73c94d33034eedea69d3013a4` (**MATCH**)
4. `results/cc-sexual-offences-rules.json`: `9ae80ecbf18ab1eb3cd2a960bdbbf59fa464aaad4ca3b5847c11ff5cb70a7ff0` (**MATCH**)

- **Completeness & Parity:** All 8 sections (`271–275`) and every live subsection/paragraph covered across 30 rules; **30/30** exact Lean–JSON parity; **30/30** verbatim quotes; **4/4** verified override edges (`CC-272-3`, `CC-273-3`, `CC-273.1-1` × 2); **30/30** `amounts`, `defLinks`, and `formula: null` verified.

---

## 2. Per-Field Audit Counts (30 Rules × 8 Core Fields = 240 Checks)

| Field | `ok` | `wrong` | `missing` | `contestable` |
|---|---:|---:|---:|---:|
| `provision` | 30 | 0 | 0 | 0 |
| `section` | 30 | 0 | 0 | 0 |
| `kind` | 28 | 0 | 0 | 2 |
| `actor` | 29 | 0 | 0 | 1 |
| `statement` | 30 | 0 | 0 | 0 |
| `conditions` | 30 | 0 | 0 | 0 |
| `overrides` | 30 | 0 | 0 | 0 |
| `quote` | 30 | 0 | 0 | 0 |
| **Core Total (240)** | **237** | **0** | **0** | **3** |

- **Bilingual (*R. v. Daoust*) counts (30 rules):** **25 `agree`**, **3 `diverge-shared-meaning`** (`CC-273.3-1-A`, `CC-273.3-1-B`, `CC-273.3-1-C`), **2 `diverge-escalate`** (`CC-272-3`, `CC-273-3`: EN `>= 10 years` vs. FR `> 10 years` exact boundary — both already transparently flagged and left unresolved in the encoded `statement`s).

---

## 3. Non-Blocking Observations
1. **`CC-273.2` (`kind`, `actor` — `contestable`):** Encoded as `prohibition` / `"the accused"` rather than `applicationGate` / `"the court"`.
2. **`CC-275` (`kind` — `contestable`):** Encoded as `saving` for a provision that abrogates common-law recent-complaint rules (defensible under a schema without an abrogation kind).
3. **Header hygiene (`CaLaw/Rules/CcSexualOffences.lean` lines 2–3):** Stale copy-paste comment from `cc-assaults` (`ss. 265-270.03`); does not affect rule data or theorems.

---

## 4. Mandatory `notChecked` List
- Lean build / kernel proof checking (`lake build`).
- External imported definitions (`CC-2-COMP`, `CC-2-BH`, `CC-2-WPN`, `CC-467.1-CO`) and external override target `s. 265(3)` in other modules.
- `CaLaw/Rules.lean` schema definitions.
- *Charter* / constitutional invalidity of mandatory minimum punishments (s. 12 jurisprudence) and case law outside the statutory XML.
- `verifications/`, `docs/rules-blocks.json`, prior reviews, and git log (excluded per strict blindness).
