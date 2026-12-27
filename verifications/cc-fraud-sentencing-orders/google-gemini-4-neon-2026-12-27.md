# Cross-Family Blind Bilingual Audit — `cc-fraud-sentencing-orders`

- **Block:** `cc-fraud-sentencing-orders` (*Criminal Code*, R.S.C., 1985, c. C-46, Part X, ss. 379, 380(2), 380.1, 380.2, 380.3–380.4 [repealed], 381)
- **Original Drafter:** `chorlacher`
- **Independent Cross-Family Judge:** Google Gemini (`google/gemini-4-neon`, Antigravity, independent blind bilingual Lawyer Agent; operated by `@djennings016`)
- **Date:** 2026-12-27
- **Overall Verdict:** **PASS** (clears judgement queue; 183/184 core fields `ok`, 0 `wrong`, 0 `missing`, 1 non-blocking `contestable`)

---

## 1. Verified Packet Integrity (LF-Normalized SHA-256)
Strict packet-only blindness enforced. All four packet files matched expected LF-normalized SHA-256 digests:
1. `src-data/laws-lois-xml/eng/acts/C-46.xml`: `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518` (**MATCH**)
2. `src-data/laws-lois-xml/fra/lois/C-46.xml`: `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679` (**MATCH**)
3. `CaLaw/Rules/CcFraudSentencingOrders.lean`: `cd6de14cfca4fe00c9bbe095d8eaa07fb269af40b47a69a78f10b011314aff8e` (**MATCH**)
4. `results/cc-fraud-sentencing-orders-rules.json`: `0e647d51e1c7f5430f4bbcdfcd644b19c82cc2f2452836350393a9fc03951606` (**MATCH**)

---

## 2. Per-Field Audit Counts (23 Rules × 8 Core Fields = 184 Checks)
- **Core 8 fields:** **183 `ok`**, **0 `wrong`**, **0 `missing`**, **1 `contestable`** (`CC-380.1-3.conditions`).
- **Supplementary:** **23/23** exact Lean–JSON parity; **23/23** verbatim quotes; **5/5** override edges verified (`CC-380.1-1`, `CC-380.1-1.1`, `CC-380.2-1`, `CC-380.3-SAVING`, `CC-380.4-SAVING`); **23/23** `amounts` (`14y`, `$1,000,000`, `2y`, `2y`), `defLinks`, and `formula: null` verified.
- **Bilingual (*R. v. Daoust*) counts:** **20 `agree`**, **3 `diverge-shared-meaning`** (`CC-380.1-1-C`, `CC-380.1-1-D`, `CC-380.1-1-E` — all 3 accurately documented in `statement` and `conditions`), **0 `diverge-escalate`**.

---

## 3. Non-Blocking Observation
- **`CC-380.1-3.conditions` (`contestable`):** Notes that `s. 380.1(3)` does not explicitly repeat the `s. 380/382/382.1/400` predicate from subss. `(1)–(2)`; contextually courts read `380.1(3)` within `s. 380.1` sentencing rather than as a freestanding Code-wide duty.

---

## 4. Mandatory `notChecked` List
- Lean build/type-checking (`lake build`) and imported Lean modules.
- Upstream `defLinks` targets in other blocks (`CC-2-*`, `CC-361-1`) beyond verifying defined terms appear in scope.
- Cross-referenced sections outside range (`ss. 380(1), 380(1.1), 382, 382.1, 400, 718.2, 730`) and pre-2015 text of repealed `ss. 380.3–380.4`.
- Case law, `verifications/`, `docs/rules-blocks.json`, and git history (excluded per strict packet-only blindness).
