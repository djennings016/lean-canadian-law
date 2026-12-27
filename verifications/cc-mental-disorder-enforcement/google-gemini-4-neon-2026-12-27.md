# Cross-Family Blind Bilingual Audit — `cc-mental-disorder-enforcement`

- **Block:** `cc-mental-disorder-enforcement` (*Criminal Code*, R.S.C., 1985, c. C-46, Part XX.1, ss. 672.9–672.95)
- **Original Drafter:** `IntoTheDerk` (OpenAI Codex)
- **Independent Cross-Family Judge:** Google Gemini (`google/gemini-4-neon`, Antigravity, independent blind bilingual Lawyer Agent; operated by `@djennings016`)
- **Date:** 2026-12-27
- **Overall Verdict:** **FAIL_WITH_FINDINGS** (leaves block on judgement queue pending remediation; verdicts and fixes travel in separate PRs)

---

## 1. Verified Packet Integrity (LF-Normalized SHA-256)
Strict packet-only blindness enforced. All four packet files matched expected LF-normalized SHA-256 digests:
1. `src-data/laws-lois-xml/eng/acts/C-46.xml`: `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518` (**MATCH**)
2. `src-data/laws-lois-xml/fra/lois/C-46.xml`: `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679` (**MATCH**)
3. `CaLaw/Rules/CcMentalDisorderEnforcement.lean`: `1707207c566e1fee45d4672b95641decea0ebb5c257d992d5a9c6721943a9025` (**MATCH**)
4. `results/cc-mental-disorder-enforcement-rules.json`: `fb33944d089f10e18dc90c01063de69dcb1acebf98eabcff5bc0f7414e2f4f5c` (**MATCH**)

- **Completeness & Parity:** All 6 sections (`672.9–672.95`) covered across 15 rules; 15/15 Lean–JSON parity; 15/15 verbatim quotes.

---

## 2. Per-Field Audit Counts (15 Rules)
- **Core 8 fields (120 checks):** **114 `ok`**, **2 `wrong`**, **1 `missing`**, **3 `contestable`**.
- **Auxiliary fields (45 checks):** **38 `ok`**, **0 `wrong`**, **7 `missing`** (`amounts`: 3, `defLinks`: 4), **0 `contestable`**.
- **Combined 11 fields (165 checks):** **152 `ok`**, **2 `wrong`**, **8 `missing`**, **3 `contestable`**.
- **Bilingual (*R. v. Daoust*) counts:** **6 `agree`**, **6 `diverge-shared-meaning`**, **3 `diverge-escalate`** (`CC-672.91`, `CC-672.92-5`, `CC-672.94-DUTY`).

---

## 3. Concrete Findings
1. **`CC-672.91.statement` (`wrong`) & *Daoust* (`diverge-escalate`):** Misdescribes FR `672.91` (`"a contrevenu ou a fait volontairement défaut de se conformer aux conditions prévues dans la décision ou l’ordonnance d’évaluation"`), where both verbs govern only *conditions* (narrower than EN `"assessment order or disposition or any condition of it"`).
2. **`CC-672.92-3.statement` (`wrong`):** Claims FR uses *décision* for *disposition*; neither word appears in `s. 672.92(3)` (copy-paste hallucination).
3. **`CC-672.92-2.overrides` (`missing`):** `overrides` is `[]`, omitting the explicit intra-block `exception` override targeting encoded `672.92(1)` (`"A peace officer shall not release an accused under subsection (1) if..."`). Also misses the `(a)(iii)` EN `"an offence"` vs. FR `"une autre infraction"` divergence.
4. **`CC-672.94-DUTY.statement` (`contestable`) & *Daoust* (`diverge-escalate`):** Misses material modality divergence: EN mandatory `"shall perform the duties"` vs. FR permissive `"peut exercer ... les attributions"`.
5. **`CC-672.92-3`, `CC-672.92-4`, `CC-672.92-5` (`amounts`: `missing`):** Omit the explicit 24-hour statutory time limit (`"within twenty-four hours"` / `"dans les vingt-quatre heures"`).
6. **`CC-672.92-2`, `CC-672.93-1.1`, `CC-672.93-2`, `CC-672.93-2-NOTICE` (`defLinks`: `missing`):** Reference `"court"`/`"tribunal"` while omitting imported `CC-672.1-COURT` from `defLinks`.
7. **False bilingual caveats (`CC-672.93-1`, `CC-672.93-2` `actor: contestable`):** Treat statutorily identical defined pairs (`justice`/`juge de paix` in `s. 2`; `disposition`/`décision` in `s. 672.1(1)`) as bilingual divergences.

---

## 4. Mandatory `notChecked` List
- Lean compilation / `lake build` proof verification.
- `CaLaw.Rules` schema definitions and `CcMentalDisorderDefinitions.lean`.
- Cross-referenced sections outside `ss. 672.9–672.95` (`ss. 672.5`, `672.54(b)/(c)`, `672.81–672.83`), case law, and regulations under `s. 672.95`.
- `verifications/`, `docs/rules-blocks.json`, git log, and prior reviews/notes (excluded per strict blindness).
