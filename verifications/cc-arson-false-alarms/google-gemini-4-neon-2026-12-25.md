# Cross-Family Blind Bilingual Audit — `cc-arson-false-alarms`

- **Block:** `cc-arson-false-alarms` (*Criminal Code*, R.S.C., 1985, c. C-46, Part XI, ss. 433, 434, 434.1, 435, 436, 436.1 and 437)
- **Original Drafter:** `richardsondx` (OpenAI Codex GPT-6 family)
- **Independent Cross-Family Judge:** Google Gemini (`google/gemini-4-neon`, Antigravity, independent blind bilingual Lawyer Agent; operated by `@djennings016`)
- **Date:** 2026-12-25
- **Overall Verdict:** **FAIL_WITH_FINDINGS** (leaves block on judgement queue pending remediation of 6 missing `amounts` fields; verdicts and fixes travel in separate PRs)

---

## 1. Verified Packet Integrity (LF-Normalized SHA-256)
Strict packet-only blindness enforced (no prior verification files, registry notes, or git history were read by the judge). All four packet files matched their expected LF-normalized SHA-256 digests:
1. `src-data/laws-lois-xml/eng/acts/C-46.xml`: `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518` (**MATCH**, `pit-date` 2026-07-18 / `current-date` 2026-07-21)
2. `src-data/laws-lois-xml/fra/lois/C-46.xml`: `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679` (**MATCH**, `pit-date` 2026-07-18 / `current-date` 2026-07-21)
3. `CaLaw/Rules/CcArsonFalseAlarms.lean`: `11dc22c406be03421133bf517097e49e550551230d8f02086029abd36b5be1b6` (**MATCH**)
4. `results/cc-arson-false-alarms-rules.json`: `861b5a337f340526e850cb57580ce19c9bd6820313dcceb981207c41bf42eac7` (**MATCH**)

---

## 2. Completeness & Structural Parity
- **Completeness (`ss. 433–437`):** Complete. Both EN and FR XML contain exactly `['433', '434', '434.1', '435', '436', '436.1', '437']` in range; all live sections, subsections, and paragraphs are covered across 21 rules.
- **Lean–JSON 1-to-1 Parity:** 21/21 exact match across `id`, `provision`, `section`/`sectionLabel`, `kind`, `actor`, `statement`, `conditions`, `overrides`, `quote`, and `defLinks`.
- **Overrides:** 0 override edges in Lean/JSON; verified 0 inter-provision override clauses in the body text of `ss. 433–437`.

---

## 3. Per-Field & Per-Rule Audit Counts
- **Core 8 fields** (`provision`, `section`, `kind`, `actor`, `statement`, `conditions`, `overrides`, `quote` — 168 checks): **168 `ok`**, **0 `wrong`**, **0 `missing`**, **0 `contestable`**.
- **Extended fields** (`amounts`, `defLinks`, `formula` — 63 checks): **56 `ok`**, **0 `wrong`**, **6 `missing`** (`amounts` on 6 indictable penalty rules), **1 `contestable`** (`defLinks` on `CC-436.1`).
- **All 11 audited fields total (231 checks):** **224 `ok`**, **0 `wrong`**, **6 `missing`**, **1 `contestable`**.
- **Bilingual (*R. v. Daoust*) counts (21 rules):** **17 `agree`**, **4 `diverge-shared-meaning`** (`CC-434.1-OFFENCE`, `CC-436-1`, `CC-436-2`, `CC-436.1` — all 4 properly reconciled and reserved), **0 `diverge-escalate`**.

---

## 4. Concrete Findings

### Finding 1 — `missing` `amounts` on all 6 numeric indictable imprisonment caps
All 6 indictable penalty rules with explicit statutory maximum prison terms carry `"amounts": []` in `results/cc-arson-false-alarms-rules.json`:
1. **`CC-434-PENALTY` (`434`)** — **14 years**
   - EN: `"liable to imprisonment for a term not exceeding fourteen years"`
   - FR: `"passible d’un emprisonnement maximal de quatorze ans"`
2. **`CC-434.1-PENALTY` (`434.1`)** — **14 years**
   - EN: `"liable to imprisonment for a term not exceeding fourteen years"`
   - FR: `"passible d’un emprisonnement maximal de quatorze ans"`
3. **`CC-435-1-a` (`435(1)(a)`)** — **10 years**
   - EN: `"liable to imprisonment for a term of not more than 10 years"`
   - FR: `"passible d’un emprisonnement maximal de dix ans"`
4. **`CC-436-1-a` (`436(1)(a)`)** — **5 years**
   - EN: `"liable to imprisonment for a term of not more than five years"`
   - FR: `"passible d’un emprisonnement maximal de cinq ans"`
5. **`CC-436.1-a` (`436.1(a)`)** — **5 years**
   - EN: `"liable to imprisonment for a term of not more than five years"`
   - FR: `"passible d’un emprisonnement maximal de cinq ans"`
6. **`CC-437-a` (`437(a)`)** — **2 years**
   - EN: `"is liable to imprisonment for a term not exceeding two years"`
   - FR: `"passible d’un emprisonnement maximal de deux ans"`

*(Non-numeric life imprisonment in `CC-433` and summary-conviction penalties in `CC-435-1-b`, `CC-436-1-b`, `CC-436.1-b`, and `CC-437-b` properly have `"amounts": []`.)*

### Finding 2 — `contestable` `defLinks` on `CC-436.1` (non-blocking)
- **`CC-436.1` (`436.1`):** `statement` explicitly cites the `s. 2` definition of `explosive substance` / `substance explosive`, while `defLinks` contains only `["CC-2-PERSON"]`. Classified `contestable` because whether a landed `CC-2-*` definition ID for `explosive substance` exists in the global registry is outside the strict packet.

---

## 5. Bilingual (*R. v. Daoust*) Notes
- All 4 substantive EN/FR divergences (`CC-434.1-OFFENCE`, `CC-436-1`, `CC-436-2`, `CC-436.1`) are properly surfaced, reconciled to shared meaning, and reserved on edge cases.
- Additional minor lexical note on `CC-436-1` (`s. 436(1)`): EN `"to prevent or control the spread of fires"` vs. FR `"pour prévoir ou limiter la propagation des incendies"` (FR uses *prévoir* [foresee] rather than *prévenir* [prevent], though *prévenir* appears immediately after for explosions); the rule tracks the shared duty.

---

## 6. Mandatory `notChecked` List
- `CaLaw.Rules` schema/type definitions and live `lake build` Lean 4 compilation / kernel verification of `CcArsonFalseAlarms.lean`.
- Global definitions registry (`CC-2-BH`, `CC-2-PERSON`, `CC-428`, `CC-429-1`, and whether an `explosive substance` definition ID exists in the registry).
- Generator script `tools/rules_cc-arson-false-alarms.py`, `docs/rules-blocks.json`, `verifications/`, git history, and cross-block references (`s. 429(2)` colour of right, `s. 787(1)` general summary penalty, `Interpretation Act` `s. 34(1)(a)`).
- Judicial interpretation and case law beyond the statutory text of `C-46.xml`.
