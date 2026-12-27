# Cross-Family Blind Bilingual Audit — `cc-custody-sentence-calculation`

- **Block:** `cc-custody-sentence-calculation` (*Criminal Code*, R.S.C., 1985, c. C-46, Part XXIII, ss. 743–744, including `s. 743.4` repeal marker)
- **Original Drafter:** `richardsondx` (OpenAI Codex)
- **Independent Cross-Family Judge:** Google Gemini (`google/gemini-4-neon`, Antigravity, independent blind bilingual Lawyer Agent; operated by `@djennings016`)
- **Date:** 2026-12-27
- **Overall Verdict:** **PASS** (clears judgement queue; 202/208 core fields `ok`, 0 `wrong`, 0 `missing`, 6 non-blocking `contestable`)

---

## 1. Verified Packet Integrity (LF-Normalized SHA-256)
Strict packet-only blindness enforced. All four packet files matched expected LF-normalized SHA-256 digests:
1. `src-data/laws-lois-xml/eng/acts/C-46.xml`: `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518` (**MATCH**)
2. `src-data/laws-lois-xml/fra/lois/C-46.xml`: `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679` (**MATCH**)
3. `CaLaw/Rules/CustodySentenceCalculation.lean`: `6e55722393fadfe9c1e8c355f1f06ee8c1cb1d5f02e5f31e75dc6379fcb8bbcc` (**MATCH**)
4. `results/cc-custody-sentence-calculation-rules.json`: `bc2cd57b68fb41837b9bd2473db9360a588705518f5b93ea7926edd95df10ffe` (**MATCH**)

---

## 2. Per-Field Audit Counts (26 Rules × 8 Core Fields = 208 Checks)
- **Core 8 fields:** **202 `ok`**, **0 `wrong`**, **0 `missing`**, **6 `contestable`**.
- **Completeness, Parity & Arithmetic:** All 20 active provisions covered across 26 rules (`s. 743.4` repealed `2002, c. 1, s. 184` properly omitted); **26/26** exact Lean–JSON parity; **26/26** verbatim quotes and 100% verbatim override words; all 12 numeric amounts and all 3 `min(1/2 * sentenceYears, 10)` formulas verified.
- **Bilingual (*R. v. Daoust*) counts:** **18 `agree`**, **4 `diverge-shared-meaning`** (`CC-743.1-1`, `CC-743.5-1`, `CC-743.5-2`, `CC-743.6-1.1`), **4 `diverge-escalate`** (`CC-743.21-1`, `CC-743.6-1`, `CC-743.6-1.2`, `CC-743.6-2` — all 4 properly flagged and reserved in the encoded rules).

---

## 3. Non-Blocking `contestable` Observations
1. `CC-743.1-6-PENITENTIARY.statement`: Imports external facility name from CCRA s. 15(2) (extra-textual gloss).
2. `CC-743.1-3` (`kind`, `actor`): Uses `applicationGate` / passive subject where parallel `743.1(1)` uses `duty` / `"the sentencing court"`.
3. `CC-743.1-5-REDUCED` (`kind`, `overrides`): `applicationGate` and `targetEncoded: false` prose edge to `743.1(5)`.
4. `CC-743.6-2.kind`: Uses `definition` for statutory hierarchy of guiding principles.

---

## 4. Mandatory `notChecked` List
- Lean compilation / `lake build` of `CustodySentenceCalculation.lean` and `CaLaw/Rules.lean` / imported modules.
- External statutes (CCRA ss. 15(2), 120, 139, Schedules I–II; YOA; YCJA; GIC orders) and case law on `ss. 743–744`.
- Generator script `tools/rules_cc-custody-sentence-calculation.py`, `docs/rules-blocks.json`, `verifications/`, and git history (excluded per strict blindness).
