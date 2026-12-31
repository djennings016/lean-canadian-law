# Cross-Family Blind Bilingual Verification — `cc-special-theft-rules`

- **Block ID:** `cc-special-theft-rules`
- **Act & Scope:** *Criminal Code* (R.S.C., 1985, c. C-46), Part IX, ss. 323–333 (10 live sections; s. 326(2) and s. 329 repealed; 21 rules: `CC-323-1` through `CC-333`)
- **Date:** `2026-12-31`
- **Layer:** `cross-family-judge` (Layer 4 independent blind bilingual Lawyer Agent)
- **Judge Model Family:** Google Gemini (`Gemini 4 Neon`) — independent of drafter (`richardsondx` / OpenAI Codex GPT-6)
- **Statement Hash:** `stmt-6f9f8b01`
- **Verdict:** `PASS` (`clearsJudgementQueue: true`)

## Pinned Packet Digests (LF-Normalized SHA-256)
- EN XML (`src-data/laws-lois-xml/eng/acts/C-46.xml`): `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518`
- FR XML (`src-data/laws-lois-xml/fra/lois/C-46.xml`): `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679`
- Lean Module (`CaLaw/Rules/CcSpecialTheftRules.lean`): `5b9698e0f7c0c6ce77f9d1b0e98070a7a341308f6f3fccf71464b73158e1527d`
- JSON Rules (`results/cc-special-theft-rules-rules.json`): `e445e594b835a5879cd4ce87c6c92df21fe32a6afaceff241f3d69ccc130a9ba`

## Blindness & Scope Attestation
The auditing Lawyer Agent read only the pinned EN and FR statutory XML for *Criminal Code* ss. 323–333, `CaLaw/Rules/CcSpecialTheftRules.lean`, and `results/cc-special-theft-rules-rules.json`. It had no access to `verifications/`, `docs/rules-blocks.json`, `tools/`, or `git log`. No rules were modified by this run.

## Summary Counts
- **Core fields (168 = 21 × 8: `kind`, `actor`, `statement`, `conditions`, `amounts`, `formula`, `overrides`, `defLinks`):**
  - `ok`: **168** | `wrong`: **0** | `missing`: **0** | `contestable`: **0**
- **Combined fields (252 = 21 × 12, adding `id`, `provision`, `sectionLabel`/`section`, `quote`):**
  - `ok`: **252** | `wrong`: **0** | `missing`: **0** | `contestable`: **0**
- **Lean–JSON parity:** **21 / 21** exact match across all fields (including `specialTheftCond`)
- **Verbatim quote anchors:** **21 / 21** verified verbatim in EN XML, plus **6 / 6** override `words` anchors verified verbatim
- **Statutory completeness (ss. 323–333):** Complete — all 10 live operative sections are encoded; repealed s. 326(2) (`2014, c. 31, s. 14`) and repealed s. 329 (`2000, c. 12, s. 94`) are properly omitted.
- **Bilingual (*R. v. Daoust*) counts (21 rules):**
  - `agree`: **18** | `diverge-shared-meaning`: **3** (`CC-324`, `CC-327-2-FORFEIT`, `CC-328`) | `diverge-escalate`: **0**

## Detailed Findings
None (`0 wrong`, `0 missing`, `0 contestable`, `0 diverge-escalate`, `0 parity/anchor failures`).

## Section-by-Section Summary
- **s. 323 (`CC-323-1`, `CC-323-2`):** Properly splits the deeming rule for special property/interest in oysters and oyster brood (`definition` with `deeming` override edge) from the indictment-sufficiency rule (`applicationGate`).
- **s. 324 (`CC-324`, `CC-324-EX`):** Properly separates the bailee-under-seizure theft offence (`prohibition`) from the non-wilful failure carve-out (`exemption` with `exception` edge to `"324"`).
- **s. 325 (`CC-325`):** Accurately encodes the factor/agent pledge-or-lien exemption (`exemption`) and the sum cap (amount due from principal at pledge/lien + accepted bills of exchange).
- **s. 326 (`CC-326-1-A`, `CC-326-1-B`):** Accurately splits electricity/gas theft (para. (a)) and telecommunication facility/service theft (para. (b)), preserving the shared mental-element triad (*fraudulently, maliciously, or without colour of right*). s. 326(2) is repealed and omitted.
- **s. 327 (`CC-327-1` to `CC-327-4`):** Clean decomposition of the hybrid offence, indictable penalty (`amounts: [("years", 2/1)]`), summary penalty, court forfeiture power, Attorney General disposition power, innocent public-provider forfeiture bar (`prohibition` with `exception` edge to `"327(2)"`), and section-scoped `device` definition (`CC-327-4`, linked via `defLinks` from `CC-327-1`, `CC-327-2-FORFEIT`, and `CC-327-2-DISPOSE`, and properly omitted from `CC-327-3`). Preserves the scope distinction between s. 327(2) (s. 327(1) or s. 326(1)(b)) and s. 327(3) (s. 327(1) only).
- **s. 328 (`CC-328`):** Accurately encoded as `applicationGate` covering all five relationship classes (a)–(e), with `overrides: []` since *notwithstanding that* / *même si* introduces factual circumstances rather than overriding a statutory provision.
- **s. 329:** Repealed and properly omitted.
- **s. 330 (`CC-330-1`, `CC-330-2`):** Accurately encodes theft by person required to account (`prohibition`) and the debtor-creditor proper-entry rule (`definition` with both `exception` edge to `"330(1)"` and `deeming` edge).
- **s. 331 (`CC-331`):** Accurately encodes theft by person holding a power of attorney (`prohibition`), including sole/joint entrustment and fraudulent disposition/conversion.
- **s. 332 (`CC-332-1`, `CC-332-2`):** Accurately encodes misappropriation under direction (`prohibition`) and the debtor-creditor non-application gate unless the direction is in writing (`applicationGate` with `exception` edge to `"332(1)"`).
- **s. 333 (`CC-333`):** Accurately encodes the scientific/exploration ore-or-mineral specimen exemption (`exemption`) with all unenclosed/unworked land conditions.

## Bilingual (*R. v. Daoust*) Shared-Meaning Notes (`3 diverge-shared-meaning`, `0 diverge-escalate`)
1. **`CC-324` (`s. 324`):** EN `"if he does not produce and deliver it"` vs. FR `"s’il ne la produit ni ne la livre"`, harmonized by the FR exception clause in the same sentence (`"son défaut de la produire et de la livrer"`).
2. **`CC-327-2-FORFEIT` (`s. 327(2)`):** EN `"any device in relation to which the offence was committed"` vs. narrower FR `"tout dispositif au moyen duquel l’infraction a été commise"`, explicitly flagged and documented in `CC-327-2-FORFEIT.statement`.
3. **`CC-328` (`s. 328(e)`):** EN plural `"the representatives of an organization"` vs. FR singular `"un agent, à l’encontre de l’organisation"` (s. 2 bilingual pair *representative*/*agent*), explicitly noted in `CC-328.statement`.

## Not Checked
- Case law or judicial interpretations beyond the pinned bilingual statutory text
- External provisions outside ss. 323–333 (e.g., s. 2 definitions, general theft in s. 322) beyond their cross-references
- Consolidations or amendments after the pinned Justice Canada XML (`855cdfc65207a6906c414e09a77d7f93267c5356`)
