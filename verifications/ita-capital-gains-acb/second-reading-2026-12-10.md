# Independent Blind Bilingual (EN/FR) Second Reading — `ita-capital-gains-acb`

- **Block:** `ita-capital-gains-acb` (Income Tax Act, `I-3.3`: change in use and adjusted cost base, ss. 45, 46(2)–(4), 47–53)
- **Claim issue:** `#152`
- **Statement hash:** none exists for this newly split sub-block (site page returns 404; parent block `ita-capital-gains` carried `stmt-a8aae5f6`)
- **Date:** 2026-12-10
- **Reviewer:** Independent blind bilingual (EN/FR) second reader subagent (same model family as drafter); read only `results/ita-capital-gains-acb-rules.json`, full untruncated EN and FR `I-3.3` XML text (`lims:pit-date 2026-06-18`, `current-date 2026-10-29`, Justice Canada XML snapshot `855cdfc`), `docs/rule-shape.md`, and `docs/error-patterns.md`
- **Scope:** 49 / 49 rules, 392 / 392 fields (`kind`, `actor`, `statement`, `conditions`, `amounts`, `formula`, `overrides`, `defLinks`); 12 / 12 typed formulas verified across EN and FR

## Findings & Resolution (All Fixed Before Commit)

### Concrete Errors (4 — all 4 sustained and fixed)
1. **`ITA-47-1` (`statement`, `overrides`, `defLinks`):** Omitted s. 47(1)(d) offsetting add-back of `A/B` (making the net ACB effect look like a pure deduction instead of net-zero s. 53(2)(g.1) tracking), s. 47(1)(a) deeming edge, and `ITA-53-2` defLink. **Fixed.**
2. **`ITA-47.1` (`statement`, `conditions`, `overrides`):** Misstated s. 47.1(26.1) as a pre-1986 temporal limit rather than a definitional incorporation clause; omitted s. 47.1(27) `"Notwithstanding any other provision of this Act"` override edge and s. 47.1(28)(c)–(d) options. **Fixed.**
3. **`ITA-49.1` (`statement`, `conditions`):** Narrowed `"one of the main objectives"` / `"l'un des principaux objets"` to `"main purpose"`, and omitted the statutory carve-out excluding rights under the terms of a trust, partnership agreement, share, or debt obligation. **Fixed.**
4. **`ITA-51-1` (`statement`, `conditions`, `amounts`, `overrides`, `defLinks`):** Omitted operative paragraphs s. 51(1)(d.1)–(d.2) (s. 53(2)(g.1) carry-over), s. 51(1)(e) (corporate attribution transfer deeming for ss. 74.4 and 74.5), and s. 51(1)(f) (60-month taxable Canadian property taint), along with `("tcp_taint_months", 60, 1)` and `ITA-53-2` defLink. **Fixed.**

### Gaps & Minor Findings (14 sustained and fixed)
- `ITA-45-2`: Added s. 45(2)(c) rescission deeming edge and explicit external override edge for `13(7)(d)(i)`.
- `ITA-46-2`: Added external `exception` edge for `118.1(1)`.
- `ITA-48.1-4`: Documented shared-`months` convention across (a) and (b) and FR start-date divergence.
- `ITA-49-2`: Split arm's-length exception (`49(2)(a)`) from flow-through resource exception (`66(15)`/`66.1(6)`/`66.2(5)`/`66.4(5)`).
- `ITA-49-3`: Added `ITA-53-1` to `defLinks`.
- `ITA-49-5`: Added s. 49(5)(b) same-option deeming edge and `ITA-49-3`/`ITA-49-3.1` to `defLinks`.
- `ITA-51-2`: Added explicit `"Notwithstanding subsection 51(1)"` (`notwithstanding` edge to `51(1)`).
- `ITA-52-1`: Added `ITA-52-2` and `ITA-52-3` to `defLinks`.
- `ITA-52-2`: Added second deeming edge for the corporation's deemed disposition at FMV.
- `ITA-52-7` & `ITA-52-8`: Added explicit `deeming` edges alongside `notwithstanding` edges.
- `ITA-53-2.1`: Clarified `acb_without_s` is determined at the time the property was acquired (s. 53(2.1)(a)).
- `ITA-53-5`: Added s. 53(5)(e)(ii) exclusion of s. 40(1)(a)(iii) and s. 100(2) to `conditions`.

## Typed Formula Verification (12 / 12 PASS, EN & FR)
All 12 typed `Expr` formulas (`ITA-48.1-1`, `ITA-48.1-4`, `ITA-49-3`, `ITA-49-3.1`, `ITA-50-2`, `ITA-51-2`, `ITA-52-1`, `ITA-52-7`, `ITA-53-1.1`, `ITA-53-2.1`, `ITA-53-4`, `ITA-53-5`) verified exact against both EN and FR statutory text. `tools/comparators.py` (EN & FR): `12 formula rules, 0 unaccounted items` (`run-clean`).

## Notable Official EN/FR Statutory Divergences Recorded
- **s. 47.1(26.1):** EN `"as the latter subsections read on July 1, 1986"` vs FR `"dans leur version applicable au 1er janvier 1986"` (6-month date discrepancy).
- **s. 48.1(4)(a):** EN `"commencing on the day referred to in subsection 48.1(2)"` (filing-due date) vs FR `"commençant à la date d'exigibilité du solde visée au paragraphe (2)"` (balance-due day, contradicting FR s. 48.1(2)'s `"date d'échéance de production"`).
- **s. 53(1)(e)(iii):** FR lead-in omits division `(D)` even though `(D)` appears below.
- **s. 53(2)(c)(v):** EN `"after 1971 and before that time"` vs FR `"après et avant ce moment"` (omits `"1971"`).
- **Structural lettering:** s. 48.1(1) EN `(c)/(d)` = FR `(a)/(b)`; s. 51(1) EN `(c)–(f)` = FR `(a)–(d)`.

## Explicitly Not Checked
- Judicial interpretation / case law (including *R. v. Daoust* reconciliation of the EN/FR divergences above).
- CRA administrative guidance, folios, or interpretation bulletins.
- Unencoded sibling or external provisions referenced by ss. 45–53 (ss. 7, 12(1)(x), 13(7), 20(1)(a), 38–44.1, 46(1)/(5), 54, 55(2), 66–66.4, 74.4–74.5, 80, 84, 85, 86, 110.1, 112, 118.1, 120.4, 150, 219(1)(l), 248(1), 251(5)(b), 257, ITAR, Income Tax Regulations).
- Legislative amendments or Bills enacted after the pinned XML date (`lims:pit-date 2026-06-18`).
