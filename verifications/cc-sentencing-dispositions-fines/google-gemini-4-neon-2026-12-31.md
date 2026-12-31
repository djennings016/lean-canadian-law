# Cross-Family Blind Bilingual Verification — `cc-sentencing-dispositions-fines`

- **Block ID:** `cc-sentencing-dispositions-fines`
- **Act & Scope:** *Criminal Code* (R.S.C., 1985, c. C-46), Part XXIII, ss. 734–734.8 (38 rules: `CC-734-1-a` through `CC-734.8-5`)
- **Date:** `2026-12-31`
- **Layer:** `cross-family-judge` (Layer 4 independent blind bilingual Lawyer Agent)
- **Judge Model Family:** Google Gemini (`Gemini 4 Neon`) — independent of drafter (`FileBay` / Anthropic Claude `claude-opus-5-5`)
- **Statement Hash:** `stmt-7f28dbe9`
- **Verdict:** `FAIL_WITH_FINDINGS` (`clearsJudgementQueue: false`)

## Pinned Packet Digests (LF-Normalized SHA-256)
- EN XML (`src-data/laws-lois-xml/eng/acts/C-46.xml`): `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518`
- FR XML (`src-data/laws-lois-xml/fra/lois/C-46.xml`): `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679`
- Lean Module (`CaLaw/Rules/SentencingFines.lean`): `05257886db1419331b72a5afc332fc685bbb615ad14af61f76302c79265c08a4`
- JSON Rules (`results/cc-sentencing-dispositions-fines-rules.json`): `54855bc7b1a2ce7e2ddefdab8f51d0f3c783fbb5729175e15c078ab726c59b69`

## Blindness & Scope Attestation
The auditing Lawyer Agent read only the pinned EN and FR statutory XML for *Criminal Code* ss. 734–734.8, `CaLaw/Rules/SentencingFines.lean`, and `results/cc-sentencing-dispositions-fines-rules.json`. It had no access to `verifications/`, `docs/rules-blocks.json`, `tools/`, or `git log`. No rules were modified by this run.

## Summary Counts
- **Core fields (304 = 38 × 8: `kind`, `actor`, `statement`, `conditions`, `amounts`, `formula`, `overrides`, `defLinks`):**
  - `ok`: **302** | `wrong`: **0** | `missing`: **1** | `contestable`: **1**
- **Combined fields (456 = 38 × 12, adding `id`, `provision`, `sectionLabel`/`section`, `quote`):**
  - `ok`: **454** | `wrong`: **0** | `missing`: **1** | `contestable`: **1**
- **Lean–JSON parity:** **38 / 38** (exact parity across all fields)
- **Verbatim quote anchors:** **38 / 38** (all `quote` and override `words` match EN XML verbatim after whitespace normalization)
- **Statutory completeness (ss. 734–734.8):** Complete — all live operative subsections and paragraphs in ss. 734–734.8 are encoded, including the `2026-07-15` amendment to s. 734.5 (`2026, c. 11, s. 41`).
- **Bilingual (*R. v. Daoust*) counts (38 rules):**
  - `agree`: **30** | `diverge-shared-meaning`: **8** | `diverge-escalate`: **0**

## Detailed Findings

### 1. `CC-734.3-READ` (`734.3`) — `overrides` — **`missing`**
- **EN XML (`s. 734.3`):**
  > `and any reference in this section and sections 734, 734.1, 734.2 and 734.6 to an order shall be read as including a reference to the order as changed under this section.`
- **FR XML (`art. 734.3`):**
  > `et la mention d’une ordonnance au présent article et aux articles 734, 734.1, 734.2 et 734.6 vaut mention de l’ordonnance modifiée aux termes du présent article.`
- **Current Lean/JSON `overrides`:**
  Enumerates 9 `deeming` edges: `734(1)(a)`, `734(1)(b)`, `734(3)`, `734.1`, `734.2(1)`, `734.2(2)`, `734.3`, `734.6(1)(c)`, `734.6(1)(d)`.
- **Defect:**
  Omits **`734.6(2)`** (`"An order that is entered as a judgment under this section"`, which governs civil-judgment enforcement of a changed fine order) and **`734(6)`** (`"the court making the order"`). Both provisions fall within `"sections 734, 734.1, 734.2 and 734.6"` and contain explicit references to `"an order"` / `"the order"`.

### 2. `CC-734-8-EXC` (`734(8)`) — `conditions` — **`contestable`**
- **EN XML (`s. 734(8)`):**
  > `This section and sections 734.1 to 734.8 and 736 apply to a fine imposed under any Act of Parliament, except that subsections (4) and (5) do not apply if the term of imprisonment in default of payment of the fine provided for in that Act or regulation is (a) calculated by a different method; or (b) specified, either as a minimum or a maximum.`
- **FR XML (`art. 734(8)`):**
  > `Le présent article et les articles 734.1 à 734.8 et 736 s’appliquent à toute amende imposée sous le régime d’une loi fédérale. Toutefois, les paragraphes (4) et (5) ne s’appliquent pas si le texte en cause prévoit relativement à la peine d’emprisonnement en cas de défaut de paiement de l’amende : a) soit d’autres modalités de calcul; b) soit une peine d’emprisonnement minimale ou maximale.`
- **Current Lean/JSON `conditions`:**
  `["the fine is imposed under an Act of Parliament other than the Criminal Code", "the term of imprisonment in default of payment provided for in that Act or regulation is calculated by a different method, or is specified either as a minimum or a maximum"]` *(and `statement` says `"another Act of Parliament"`)*.
- **Defect:**
  The operative text says `"any Act of Parliament"` / `"une loi fédérale"` (which `CC-734-8` faithfully encodes as `"an Act of Parliament"`), without excluding the *Criminal Code*. Narrowing `conditions[0]` to `"other than the Criminal Code"` relies on the marginal note (`"Application to other law"` / `"Application à d’autres lois"`), which is not part of the enactment (*Interpretation Act*, s. 14), creating an avoidable asymmetry with `CC-734-8`. Classified `contestable` rather than `wrong` because it aligns with the marginal note and practical context.

## Section-by-Section Summary
- **s. 734 (`CC-734-1-a` to `CC-734-8-EXC`, 10 rules):** Fining power (subject to s. 734(2) on (a) and (b)), ability-to-pay prohibition with both carve-outs, default definition, deemed default imprisonment term and prose formula/amounts (`8`, `5`, `2` years less a day), arrest-moneys application, provincial regulation power, and s. 734(8) application gate + exception (1 `contestable` narrowing in `CC-734-8-EXC`).
- **s. 734.1 (`CC-734.1`, 1 rule):** Mandatory fine order contents accurately encoded.
- **s. 734.2 (`CC-734.2-1`, `CC-734.2-2`, 2 rules):** Explanation/copy duties and `forGreaterCertainty` validity saving accurately encoded.
- **s. 734.3 (`CC-734.3-CHANGE`, `CC-734.3-READ`, 2 rules):** Variation power (subject to ss. 482/482.1) clean; `CC-734.3-READ` has 1 `missing` finding for omitting `734.6(2)` and `734(6)` from its enumerated `deeming` targets.
- **s. 734.4 (`CC-734.4-1-BELONG` to `CC-734.4-3-b`, 6 rules):** Provincial vs. federal proceeds ownership, payment duties, and redirection powers (`exception` edges) accurately encoded.
- **s. 734.5 (`CC-734.5-a` to `CC-734.5-c`, 3 rules):** All three licence/permit suspension powers accurately encoded, including the `2026-07-15` para. (c) (`His Majesty in right of Canada`) and the statutory omission of `"or suspending"` in para. (b).
- **s. 734.6 (`CC-734.6-1-c`, `CC-734.6-1-d`, `CC-734.6-2`, 3 rules):** Provincial and federal AG civil enforcement powers and civil-judgment deeming rule accurately encoded.
- **s. 734.7 (`CC-734.7-1` to `CC-734.7-4`, 5 rules):** Warrant-of-committal prohibition (exact De Morgan negation in `conditions`), immediate-committal reasons duty, period-specification duty, Parts XVI/XVIII application gate, and imprisonment termination of ss. 734.5–734.6 (all 6 `exception` edges present).
- **s. 734.8 (`CC-734.8-1` to `CC-734.8-5`, 6 rules):** Typed formula `fine + committalCosts` for `penalty`, proportional reduction prose rule, post-committal part-payment bars, payment recipients, and statutory waterfall (costs/charges -> s. 737 victim surcharge -> unpaid fine) accurately encoded with exact `defLinks` scoping.

## Bilingual (*R. v. Daoust*) Shared-Meaning Notes (`8 diverge-shared-meaning`, `0 diverge-escalate`)
1. **`CC-734.8-3-b` (`s. 734.8(3)`):** FR `"après l'exécution du mandat d'incarcération"` unambiguously governs both bars; EN second coordinate clause could be read more broadly pre-execution. Narrower FR text controls under *Daoust* and is correctly adopted.
2. **`CC-734.6-1-c`, `CC-734.6-1-d` (`s. 734.6(1)`):** EN para. (b) requires that a forfeiture `"is not paid as required by the order imposing it"`, whereas FR says only `"lorsqu'une confiscation est imposée par la loi"`. Narrower EN non-payment condition controls under *Daoust* and is correctly encoded.
3. **`CC-734.6-2` (`s. 734.6(2)`):** FR explicitly specifies `"contre le délinquant ... devant ce tribunal"`, implicit in EN.
4. **`CC-734-1-b` (`s. 734(1)(b)`):** EN `"required or authorized to impose"` vs. FR `"qu'il peut infliger"` (harmonized to cover mandatory and discretionary sanctions).
5. **`CC-734.5-a`, `CC-734.5-b`, `CC-734.5-c` (`s. 734.5`):** EN `"licence, permit or other similar instrument"` vs. FR `"document — licence ou permis —"` (harmonized under shared meaning).

## Not Checked
- Case law, sentencing discretion, or judicial interpretations beyond the pinned bilingual statutory text
- External provisions outside ss. 734–734.8 (e.g., ss. 482, 482.1, 736, 737, Parts XVI/XVIII) beyond their cross-references
- Consolidations or amendments after the pinned Justice Canada XML (`855cdfc65207a6906c414e09a77d7f93267c5356`)
