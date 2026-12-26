# Cross-Family Blind Bilingual Audit — `cc-theft-devices-misappropriation`

- **Block:** `cc-theft-devices-misappropriation` (*Criminal Code*, R.S.C., 1985, c. C-46, Part IX, ss. 333.11–333.2 and 335–342.2, 12 live sections)
- **Original Drafter:** `FileBay` (Anthropic Claude)
- **Independent Cross-Family Judge:** Google Gemini (`google/gemini-4-neon`, Antigravity, independent blind bilingual Lawyer Agent; operated by `@djennings016`)
- **Date:** 2026-12-26
- **Overall Verdict:** **PASS** (clears judgement queue; 0 `wrong`, 0 `missing`, 1 *R. v. Daoust* `diverge-escalate` bilingual flag noted on `CC-338-4` for interpretive tracking)

---

## 1. Verified Packet Integrity (LF-Normalized SHA-256)
Strict packet-only blindness enforced (no prior verification files, registry notes, or git history were read by the judge). All four packet files matched their expected LF-normalized SHA-256 digests:
1. `src-data/laws-lois-xml/eng/acts/C-46.xml`: `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518` (**MATCH**, `pit-date` 2026-07-18 / `current-date` 2026-07-21)
2. `src-data/laws-lois-xml/fra/lois/C-46.xml`: `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679` (**MATCH**, `pit-date` 2026-07-18 / `current-date` 2026-07-21)
3. `CaLaw/Rules/TheftDevicesMisappropriation.lean`: `93543b4f4aecc88cff60fbd0ef9001cb186db0ade232c8d3072f0b47c2d45d61` (**MATCH**)
4. `results/cc-theft-devices-misappropriation-rules.json`: `077d46ebc185cd39f200636ce2b5820e02a4982c133a662ffff8a3f6416bec6c` (**MATCH**)

- **Completeness:** All 12 live sections and every live subsection, paragraph, and definition are covered across 60 rules (`s. 337` repealed `2018, c. 29, s. 33` and `data` in `s. 342.1(2)` repealed `2014, c. 31, s. 16`, both properly omitted).
- **Lean–JSON 1-to-1 Parity:** **60/60 exact match** across all 12 fields.
- **Quotes, Overrides & Amounts:** **60/60** verbatim EN XML quotes, **7/7** verified body-anchored override edges (`targetEncoded: true`), and **12/12** statutory numeric imprisonment caps verified in EN and FR XML.

---

## 2. Per-Field Classification Counts (60 Rules × 11 Audited Fields = 660 Checks)

| Field | `ok` | `wrong` | `missing` | `contestable` |
|---|---:|---:|---:|---:|
| `provision` | 60 | 0 | 0 | 0 |
| `section` | 60 | 0 | 0 | 0 |
| `kind` | 58 | 0 | 0 | 2 |
| `actor` | 58 | 0 | 0 | 2 |
| `statement` | 60 | 0 | 0 | 0 |
| `conditions` | 60 | 0 | 0 | 0 |
| `overrides` | 60 | 0 | 0 | 0 |
| `quote` | 60 | 0 | 0 | 0 |
| `amounts` | 60 | 0 | 0 | 0 |
| `defLinks` | 60 | 0 | 0 | 0 |
| `formula` | 60 | 0 | 0 | 0 |

- **Core 8 fields (480 checks):** **476 `ok`**, **0 `wrong`**, **0 `missing`**, **4 `contestable`** (`kind` & `actor` on reverse-onus provisions `CC-338-4` and `CC-339-5`).
- **Combined 11 fields (660 checks):** **656 `ok`**, **0 `wrong`**, **0 `missing`**, **4 `contestable`**.
- **Bilingual (*R. v. Daoust*) counts (60 rules):** **52 `agree`**, **7 `diverge-shared-meaning`**, **1 `diverge-escalate`** (`CC-338-4`).

---

## 3. Anchored Bilingual (*R. v. Daoust*) Findings

### A. `diverge-escalate` (1)
- **`CC-338-4` (`s. 338(4)` — Presumption from possession of cattle):**
  - EN: `"unless it appears that possession of the cattle by an employee of the accused or by another person on behalf of the accused was without the knowledge and authority, sanction or approval of the accused."` (conjunctive **`and`** — narrower exception, broader reverse onus).
  - FR: `"sauf s’il paraît que cette possession, par son employé ou par une autre personne, pour son compte, a eu lieu à son insu ou sans son autorisation."` (disjunctive **`ou`** — broader exception, narrower reverse onus).
  - Step 1 shared-meaning selection of narrower EN `and` expands a penal reverse onus and collides at Step 2 with strict construction of penal statutes and *Charter* s. 11(d); flagged for bilingual interpretive escalation while noting the EN rule faithfully encodes the EN statute.

### B. `diverge-shared-meaning` (7)
1. `CC-335-1-TAKE` (`s. 335(1)`): EN `"drive, use, navigate or operate"` vs. FR `"conduire ou ... utiliser"`.
2. `CC-342-1-d` (`s. 342(1)(d)`): EN `"revoked or cancelled"` vs. FR `"annulée"`.
3. `CC-342.01-1-a` & `CC-342.01-1-b` (`s. 342.01(1)(a)–(b)`): EN `"adapted or intended"` vs. FR `"modifié ou destiné"` (narrower FR `modifié`).
4. `CC-342.01-2` (`s. 342.01(2)`): EN `"in relation to which"` vs. FR `"au moyen duquel"` (narrower FR "by means of which").
5. `CC-342.1-1-d` (`s. 342.1(1)(d)`): EN `"permits another person to have access to a computer password"` vs. FR `"permet à une autre personne de l’utiliser"` (narrower FR permitting use).
6. `CC-342.2-2` (`s. 342.2(2)`): EN `"in relation to which"` vs. FR `"au moyen duquel"` (narrower FR "by means of which").

---

## 4. Non-Blocking Contestable Note
- **`CC-338-4` (`338(4)`) & `CC-339-5` (`339(5)`):** Both reverse-onus legal-burden provisions are encoded as `kind: "definition"`, `actor: "the Act"`. Defensible under a schema without a dedicated `burden`/`evidence` kind; `statement` and `conditions` accurately capture the reverse onus on the accused.

---

## 5. Mandatory `notChecked` List
- Lean 4 compilation (`lake build`) and kernel verification of `by decide` theorems in `TheftDevicesMisappropriation.lean`.
- Schema definitions in `CaLaw/Rules.lean` and generator script `tools/rules_cc-theft-devices-misappropriation.py`.
- `verifications/`, `docs/rules-blocks.json`, git history, and prior reviews/notes (excluded per strict packet-only blindness).
- Substantive audit of cross-referenced sections outside this block (`ss. 320.11`, `333.1(3)–(4)`, `348`, `430`), external statutes, and judicial/*Charter* case law.
