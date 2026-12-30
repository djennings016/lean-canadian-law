# Cross-Family Blind Bilingual Audit — `cc-assaults`

- **Block:** `cc-assaults` (*Criminal Code*, R.S.C., 1985, c. C-46, Part VIII, ss. 264.1–270.1 + 4 supporting s. 2 definitions)
- **Original Drafter:** `richardsondx`
- **Independent Cross-Family Judge:** Google Gemini (`google/gemini-4-neon`, Antigravity, independent blind bilingual Lawyer Agent; operated by `@djennings016`)
- **Date:** 2026-12-30
- **Overall Verdict:** **PASS** (clears judgement queue; 319/320 core fields `ok`, 0 `wrong`, 0 core `missing`, 1 non-blocking `contestable` + 1 auxiliary `defLinks` note)

---

## 1. Verified Packet Integrity (LF-Normalized SHA-256)
Strict packet-only blindness enforced. All four packet files matched expected LF-normalized SHA-256 digests:
1. `src-data/laws-lois-xml/eng/acts/C-46.xml`: `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518` (**MATCH**, `pit-date` 2026-07-18 / `current-date` 2026-07-21)
2. `src-data/laws-lois-xml/fra/lois/C-46.xml`: `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679` (**MATCH**, `pit-date` 2026-07-18 / `current-date` 2026-07-21)
3. `CaLaw/Rules/CcAssaults.lean`: `4e5163a4a74d7c120ac4128994fe187e792b8a13668d2e5fc322bb719dbfb8c0` (**MATCH**)
4. `results/cc-assaults-rules.json`: `f253377f4414a70bfd1ce0c43a906c37965c46ae9d5d5292c96dcf766918be54` (**MATCH**)

- **Completeness & Parity:** All 14 sections (`264.1–270.1`) + 4 `s. 2` definitions covered across 40 rules; **40/40** exact Lean–JSON parity across all 13 fields; **40/40** verbatim quotes; **6/6** override edges verified; **12/12** numeric `amounts` verified; **3/3** typed `assaultCond` predicates (`CC-265-1`, `CC-265-3`, `CC-265-4`) verified.

---

## 2. Per-Field Audit Counts (40 Rules)
- **Core 8 fields (320 checks):** **319 `ok`**, **0 `wrong`**, **0 `missing`**, **1 `contestable`** (`CC-267.kind`).
- **Auxiliary fields (`amounts`, `formula`, `assaultCond`, `defLinks` — 160 checks):** **159 `ok`**, **0 `wrong`**, **1 `missing`** (`CC-2-COMP.defLinks` omits imported `CC-2-VICTIM`), **0 `contestable`**.
- **Bilingual (*R. v. Daoust*) counts (40 rules):** **33 `agree`**, **7 `diverge-shared-meaning`** (`CC-2-BH`, `CC-2-PO`, `CC-265-1`, `CC-268-1`, `CC-269.1-4`, `CC-270.02`, `CC-270.03` — all resolved to shared meaning), **0 `diverge-escalate`**.

---

## 3. Non-Blocking Observations
1. **`CC-267.kind` (`contestable`):** Encoded solely as `penalty` without a paired `prohibition` rule (unlike `CC-269`/`CC-269-P`, etc.), though all substantive elements are accurately captured in `statement`/`conditions`/`defLinks`.
2. **`CC-2-COMP.defLinks` (auxiliary):** Leaves `defLinks = []` despite importing `CC-2-VICTIM` in `definitionIds`.
3. **Header comment (`CcAssaults.lean` line 3):** Says `ss. 265-270.03` instead of `ss. 264.1-270.1` (non-blocking).

---

## 4. Mandatory `notChecked` List
- Lean type-checking / `lake build` execution and proof-kernel verification.
- Definitions in imported external modules (`CaLaw.Rules`, `FoundationsGeneral`, `PartiesDefences`, `SentencingPrinciples`, including `AssaultCond.eval`).
- Cross-referenced statutory provisions outside `ss. 264.1–270.1` (`s. 445.01(4)`, `s. 787`, `ss. 271–273`, external Acts in `s. 2` `peace officer`) and common-law jurisprudence.
- `verifications/`, `docs/rules-blocks.json`, git log, and prior reviews (excluded per strict blindness).
