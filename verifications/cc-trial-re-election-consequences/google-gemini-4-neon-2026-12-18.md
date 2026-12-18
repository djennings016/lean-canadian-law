# Blind Bilingual Second Reading — `cc-trial-re-election-consequences`

- **Block:** `cc-trial-re-election-consequences` (*Criminal Code*, R.S.C., 1985, c. C-46, Part XIX, ss. 563, 563.1, 564 (repealed) and 565)
- **Claim issue:** `#1653` (Steward-approved child split recorded on `#1342`, Ref `#975`)
- **Statement hash:** `stmt-4fa0e5e3`
- **Drafting model:** `google/gemini-4-neon` (Antigravity)
- **Second-reading model:** `google/gemini-4-neon` (independent blind bilingual subagent)
- **Date:** 2026-12-18
- **Verdict:** **PASS** (11/11 rules, 88/88 core fields + `quote`, `defLinks`, `amounts`, `formula`; 0 Lean–JSON mismatches; 0 defects)

## Pinned Source Record
- **Primary Statute:** *Criminal Code*, R.S.C., 1985, c. C-46, Part XIX, ss. 563, 563.1, 564 (repealed) and 565.
  - Pinned Justice Laws XML (`pit-date` / `lastAmendedDate`: **2026-07-18**, `current-date`: **2026-07-21**, `inforce-start-date`: **2018-12-18**):
    - EN: `src-data/laws-lois-xml/eng/acts/C-46.xml` (SHA-256 prefix `1f62a0d9889c4a7b`)
    - FR: `src-data/laws-lois-xml/fra/lois/C-46.xml` (SHA-256 prefix `c5eae3bd0d3dded1`)

## Verified Artifact Digests (Pinned Reread)
- `CaLaw/Rules/CcTrialReElectionConsequences.lean`: `98aed4e2b5935ae66de685da8290c3433f8afaa1ad8fbb571698516d8779cb4f` (MATCH)
- `results/cc-trial-re-election-consequences-rules.json`: `63499dbaacf22a3afab6d77523baeb3f33b8b0922a5cb0d7a5fc5e955bdaeb61` (MATCH)

## Audit Findings
1. **Completeness & Repeals:** 100% coverage of all live subsections, paragraphs, and sentences across `ss. 563`, `563.1`, and `565` (11 rules). Repealed `s. 564` (`R.S., 1985, c. 27 (1st Supp.), s. 110`) and repealed `s. 565(1.1)` (`2019, c. 25, s. 260`) are excluded as standalone rules and noted in `CC-563.1-2` and `CC-565-1`.
2. **Export Schema & Parity:** Top-level JSON array of 11 objects with exact standard keys (`id`, `provision`, `section`, `kind`, `actor`, `statement`, `conditions`, `overrides`, `quote`, `defLinks`, `amounts`, `formula: null`), matching the 11 Lean `Rule` definitions 1-to-1.
3. **Override Edges (6/6 verified, 0 missed):**
   - `CC-563-a` (`subjectTo`, `targetEncoded: false`, amendments allowed by trial provincial court judge)
   - `CC-563.1-1-a` (`subjectTo`, `targetEncoded: false`, amendments allowed by trial judge in Nunavut)
   - `CC-563.1-2` → `563(a)` & `563(b)` (`exception`, `targetEncoded: true`, Nunavut displacement)
   - `CC-565-1` (`deeming`, `targetEncoded: false`, deemed judge-and-jury election)
   - `CC-565-2-deem` (`deeming`, `targetEncoded: false`, deemed judge-and-jury election and no preliminary inquiry request on direct indictment)
4. **Bilingual (*R. v. Daoust*) Alignment:** PASS. Shared meaning holds across all 11 rules; EN/FR drafting variations noted on `CC-565-3-transmit` (*given by or issued to the accused* / *visant le prévenu*) and `CC-565-4` (*under subsection (3)* / *au nouveau choix*). All 11 `quote` strings and 6 `overrides[].words` strings verified verbatim against EN XML body text.
