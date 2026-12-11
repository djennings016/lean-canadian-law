# Independent Cross-Family Blind Bilingual Judgement: `ita-cwb` (Post-Fix 42-Rule Slice)

- **Block:** `ita-cwb` — Income Tax Act (`I-3.3`), Canada Workers Benefit (`ss. 122.7, 122.71, 122.72` + `ss. 118.6, 122.6, 252` definitions)
- **Date:** 2026-12-11
- **Layer:** `cross-family-judge` (Google Gemini `google/gemini-4-neon` judging the maintainers' Anthropic Claude encoding; contributed run by `djennings016`)
- **Source version:** Justice Canada XML snapshot `855cdfc`, `eng/acts/I-3.3.xml` & `fra/lois/I-3.3.xml` (`lims:pit-date="2026-06-18"`, `lims:current-date="2026-10-29"`)
- **Method:** 2 independent blind bilingual (EN/FR) sittings (`rules 1–21` and `22–42`), blind to prior verification runs and drafting notes. Every non-`ok` verdict is mechanically verified as a contiguous verbatim substring of the official EN or FR `<Body>` XML packet (**0 anchor failures**, **0 ellipses**). No Lean files or rule encodings were modified by this run.

## Summary

- **Rules judged:** 42 / 42 (**25** right on all 8 fields; **17** rules with at least one non-`ok` field)
- **Fields judged:** 336 / 336 (`kind`, `actor`, `statement`, `conditions`, `amounts`, `formula`, `overrides`, `defLinks`)
- **Field tally:** **316** `ok`, **7** `wrong`, **2** `missing`, **11** `contestable` (**20** non-`ok` findings total; **0** anchor failures)
- **Bilingual pass (*R. v. Daoust*):** 34 `agree`, 6 `diverge-shared-meaning`, 2 `diverge-escalate` (3 escalations)
- **Layer 0–1 checks:** `tools/rules_cwb.py` clean (42 rules, 36 override edges, 91 definition links); `tools/comparators.py` clean (8 formula rules, 0 unaccounted items EN/FR); `lake env lean CaLaw/Rules/CanadaWorkersBenefit.lean` & `CanadaWorkersBenefitProperties.lean` clean.

### Breakdown by Field

| Field | `ok` | `wrong` | `missing` | `contestable` |
|---|---:|---:|---:|---:|
| `kind` | 34 | 4 | 0 | 4 |
| `actor` | 42 | 0 | 0 | 0 |
| `statement` | 40 | 2 | 0 | 0 |
| `conditions` | 38 | 1 | 0 | 3 |
| `amounts` | 42 | 0 | 0 | 0 |
| `formula` | 42 | 0 | 0 | 0 |
| `overrides` | 36 | 0 | 2 | 4 |
| `defLinks` | 42 | 0 | 0 | 0 |

## Non-`ok` Findings (20)

### `wrong` (7)

- **`CWB-D-ANI`** (`122.7(1)`, Sitting 1) — **`statement`** (`wrong`): Paragraph (b) of the definition of adjusted net income excludes three distinct categories of inclusions (separated by a comma and a second 'in respect of' in EN, and by a comma and repeated 'au titre d’un gain' in FR): (1) amounts under paragraph 56(1)(q.1) or subsection 56(6), (2) amounts in respect of a section 79 disposition gain, and (3) amounts in respect of a subsection 40(3.21) gain. Dropping the comma and the second 'in respect of' fuses them into a single narrowed category ('under paragraph 56(1)(q.1) or subsection 56(6) in respect of a gain...'), distorting the exclusion.
  - *Verbatim anchor (EN):* `"no amount were included under paragraph 56(1)(q.1) or subsection 56(6), in respect of any gain from a disposition of property to which section 79 applies or in respect of a gain described in subsection 40(3.21);"`
- **`CWB-D-ANI`** (`122.7(1)`, Sitting 1) — **`conditions`** (`wrong`): The second condition collapses three separate excluded inclusion categories in paragraph (b) into one narrowed condition ('inclusions under paragraph 56(1)(q.1) or subsection 56(6) in respect of a section 79 disposition gain or a subsection 40(3.21) gain'), whereas paragraph 56(1)(q.1)/subsection 56(6) inclusions, section 79 gains, and subsection 40(3.21) gains are three independent exclusions.
  - *Verbatim anchor (EN):* `"no amount were included under paragraph 56(1)(q.1) or subsection 56(6), in respect of any gain from a disposition of property to which section 79 applies or in respect of a gain described in subsection 40(3.21);"`
- **`CWB-122.7-2-single`** (`122.7(2)`, Sitting 1) — **`kind`** (`wrong`): Subsection 122.7(2) imposes no duty on the eligible individual; it is a deeming and computation provision that deems the individual to have paid an amount on account of tax payable (delivering a refundable benefit). Under rule-shape.md, computation and deeming provisions carry kind 'definition', not 'duty'.
  - *Verbatim anchor (EN):* `"an eligible individual for a taxation year who files a return of income for the taxation year is deemed to have paid, at the end of the taxation year, on account of tax payable under this Part for the taxation year, an amount equal to the amount, if any, determined by the formula"`
- **`CWB-122.7-2-family`** (`122.7(2)`, Sitting 1) — **`kind`** (`wrong`): Subsection 122.7(2) imposes no duty on the eligible individual; it is a deeming and computation provision that deems the individual to have paid an amount on account of tax payable (delivering a refundable benefit). Under rule-shape.md, computation and deeming provisions carry kind 'definition', not 'duty'.
  - *Verbatim anchor (EN):* `"an eligible individual for a taxation year who files a return of income for the taxation year is deemed to have paid, at the end of the taxation year, on account of tax payable under this Part for the taxation year, an amount equal to the amount, if any, determined by the formula"`
- **`CWB-122.7-3a`** (`122.7(3)`, Sitting 1) — **`kind`** (`wrong`): Subsection 122.7(3) imposes no duty on the eligible individual; it is a deeming and computation provision that deems the individual to have paid the disability supplement on account of tax payable. Under rule-shape.md, computation and deeming provisions carry kind 'definition', not 'duty'.
  - *Verbatim anchor (EN):* `"An eligible individual for a taxation year who files a return of income for the taxation year and who may deduct an amount under subsection 118.3(1) in computing tax payable under this Part for the taxation year is deemed to have paid, at the end of the taxation year, on account of tax payable under this Part for the taxation year, an amount equal to the amount, if any, determined by the formula"`
- **`CWB-122.72-3b`** (`122.72(3)(b)`, Sitting 2) — **`kind`** (`wrong`): Encoded as saving, but under docs/rule-shape.md a saving preserves a right, power, or liability from another rule. Subsection 122.72(3)(b)'s operative effect is a deeming/cancellation rule deeming subsequent-month subsection (1) payments not to have been paid to prevent double counting; only its parenthetical 'except for the purpose of this subsection' is a carve-out, already carried as an exception edge. It should be definition.
  - *Verbatim anchor (EN):* `"is deemed, except for the purpose of this subsection, not to have been paid to the extent that it is included in an amount deemed to have been paid by this subsection."`
- **`CWB-122.72-7`** (`122.72(7)`, Sitting 2) — **`statement`** (`wrong`): The concluding sentence 'The advance is therefore recomputed on a single-individual basis.' overstates the statutory text. Section 122.72(7) directs applying s. 122.7 'on the basis that the particular individual had no eligible spouse for the preceding taxation year'; if the individual also had an eligible dependant, they remain on the family/eligible-dependant schedule under ss. 122.7(2) and (3), not a single-individual basis.
  - *Verbatim anchor (EN):* `"as if section 122.7 applied to the particular individual for the preceding taxation year on the basis that the particular individual had no eligible spouse for the preceding taxation year"`

### `missing` (2)

- **`CWB-122.72-2`** (`122.72(2)`, Sitting 2) — **`overrides`** (`missing`): overrides is empty ([]), omitting both the application-gate edge to the gated provision (122.72(3)) and the explicit disregard trigger 'if absent subsection (3)' (compare CWB-122.72-6, which encodes 'in the absence of subsection (5)' as an exception edge).
  - *Verbatim anchor (EN):* `"Subsection (3) applies in respect of an individual in relation to a particular month specified for a taxation year, and each subsequent month specified for the taxation year, if absent subsection (3)"`
- **`CWB-122.72-7`** (`122.72(7)`, Sitting 2) — **`overrides`** (`missing`): overrides carries only a deeming edge (targetEncoded: false) and omits an override/application-gate edge targeting '122.72(1)' (targetEncoded: true), even though the rule is classified as applicationGate and its text expressly modifies how 'Subsection (1) is to be applied'.
  - *Verbatim anchor (EN):* `"Subsection (1) is to be applied to a particular individual in relation to a month specified for a taxation year"`

### `contestable` (11)

- **`CWB-D-IIND`** (`122.7(1)`, Sitting 1) — **`conditions`** (`contestable`): Branch (b) exhibits a bilingual divergence under R. v. Daoust: EN says 'for a total of more than 13 weeks in the taxation year' (cumulative weeks across the year), whereas FR says 'pendant une période de plus de treize semaines comprise dans l’année' (singular 'une période', potentially a single continuous period). The encoded condition adopts the broader EN cumulative reading without flagging the narrower FR wording.
  - *Verbatim anchor (FR):* `"pendant une période de plus de treize semaines comprise dans l’année"`
- **`CWB-122.7-3b`** (`122.7(3)`, Sitting 2) — **`kind`** (`contestable`): Encoded as duty with the eligible individual as actor, but s. 122.7(3) imposes no duty on the individual; it is a deeming/benefit-entitlement provision (ordinarily carried as definition with a deeming edge under docs/rule-shape.md).
  - *Verbatim anchor (EN):* `"is deemed to have paid, at the end of the taxation year, on account of tax payable under this Part for the taxation year, an amount equal to the amount, if any, determined by the formula"`
- **`CWB-122.7-3b`** (`122.7(3)`, Sitting 2) — **`conditions`** (`contestable`): Paragraphs (b) and (c) of the description of D in s. 122.7(3) literally overlap where an individual has both an eligible dependant and an eligible spouse entitled to deduct under s. 118.3(1); neither branch expressly excludes the other, and conditions does not note this overlap.
  - *Verbatim anchor (EN):* `"if the individual had an eligible spouse for the taxation year who was not entitled to deduct an amount under subsection 118.3(1) for the taxation year, or had an eligible dependant for the taxation year, 15%"`
- **`CWB-122.7-3c`** (`122.7(3)`, Sitting 2) — **`kind`** (`contestable`): Same classification tension as CWB-122.7-3b: s. 122.7(3) creates a deemed payment on account of tax (benefit entitlement), not a duty imposed on the eligible individual.
  - *Verbatim anchor (EN):* `"is deemed to have paid, at the end of the taxation year, on account of tax payable under this Part for the taxation year, an amount equal to the amount, if any, determined by the formula"`
- **`CWB-122.7-5a`** (`122.7(5)(a)`, Sitting 2) — **`overrides`** (`contestable`): The exception edge uses a prose target ('122.7(2) eligibility of both spouses', targetEncoded: false) instead of the encoded provision designation '122.7(2)' (targetEncoded: true), whereas docs/rule-shape.md reserves prose targets for provisions outside the slice.
  - *Verbatim anchor (EN):* `"both those individuals would be, but for this subsection, eligible individuals for the purposes of subsection (2) in respect of the taxation year"`
- **`CWB-122.7-5b`** (`122.7(5)(b)`, Sitting 2) — **`overrides`** (`contestable`): Same as CWB-122.7-5a: the exception edge uses a prose target ('122.7(2) eligibility of both spouses', targetEncoded: false) instead of the encoded provision designation '122.7(2)'.
  - *Verbatim anchor (EN):* `"both those individuals would be, but for this subsection, eligible individuals for the purposes of subsection (2) in respect of the taxation year"`
- **`CWB-122.7-10a`** (`122.7(10)(a)`, Sitting 2) — **`overrides`** (`contestable`): The exception edge uses a prose target ('eligible dependant status under subsections (2) and (3)', targetEncoded: false) instead of resolved edges targeting the encoded provisions '122.7(2)' and '122.7(3)'.
  - *Verbatim anchor (EN):* `"For the purpose of applying subsections (2) and (3)"`
- **`CWB-122.7-10b`** (`122.7(10)(b)`, Sitting 2) — **`overrides`** (`contestable`): Same as CWB-122.7-10a: the exception edge uses a prose target ('eligible dependant status under subsections (2) and (3)', targetEncoded: false) instead of resolved edges targeting '122.7(2)' and '122.7(3)'.
  - *Verbatim anchor (EN):* `"For the purpose of applying subsections (2) and (3)"`
- **`CWB-122.72-1`** (`122.72(1)`, Sitting 2) — **`kind`** (`contestable`): Same classification tension as CWB-122.7-3b/3c: s. 122.72(1) creates a deemed advance payment on account of tax rather than imposing a duty on the individual.
  - *Verbatim anchor (EN):* `"is deemed to have paid during the specified month on account of their tax payable under this Part for the taxation year"`
- **`CWB-122.72-3a`** (`122.72(3)(a)`, Sitting 2) — **`kind`** (`contestable`): Same classification tension as CWB-122.72-1: s. 122.72(3)(a) deems consolidated advance payments to have been paid in the particular specified month rather than imposing a duty on the individual.
  - *Verbatim anchor (EN):* `"is deemed to have been paid by the individual on account of their tax payable under this Part for the taxation year during the particular specified month for the taxation year"`
- **`CWB-122.72-5`** (`122.72(5)`, Sitting 2) — **`conditions`** (`contestable`): Bilingual divergence (R. v. Daoust) in paragraph (a): EN requires that the individual dies 'in the taxation year before the first day of July', whereas FR omits 'au cours de l’année d’imposition' and literally also captures an individual who died in the preceding taxation year (e.g., after June 30 of the preceding year, where s. 122.7(12) preserved eligibility). The encoded condition adopts EN without noting this divergence.
  - *Verbatim anchor (FR):* `"décède avant le premier jour du mois de juillet de l’année d’imposition"`

## Escalations (3)

- CWB-D-IIND: Bilingual divergence in s. 122.7(1) definition of 'ineligible individual' paragraph (b) — Reading A (EN: 'for a total of more than 13 weeks in the taxation year') aggregates non-consecutive periods of full-time enrolment in the year; Reading B (FR: 'pendant une période de plus de treize semaines comprise dans l’année') refers to a singular period of more than 13 weeks. Under R. v. Daoust, adjudicate whether the narrower literal FR reading yields to the cumulative EN reading on purposive analysis.
- CWB-122.7-3b / CWB-122.7-3c: Statutory overlap in description of D in s. 122.7(3) where an individual has both an eligible dependant and an eligible spouse entitled to deduct under s. 118.3(1) — both paragraph (b) (15% phase-out) and paragraph (c) (7.5% phase-out) are literally satisfied without an express priority rule.
- CWB-122.72-5: Bilingual divergence in s. 122.72(5)(a) under R. v. Daoust — EN ('dies in the taxation year before the first day of July') applies only to deaths in the current taxation year, whereas FR ('décède avant le premier jour du mois de juillet de l’année d’imposition') also captures deaths in the preceding taxation year (e.g., after June 30 of the preceding year, where s. 122.7(12) preserved eligibility for that year).

## Bilingual Divergence Notes (`diverge-shared-meaning` & `diverge-escalate`)

- **`CWB-D-IIND`** (`diverge-escalate`, Sitting 1): In paragraph (b), EN requires enrolment 'for a total of more than 13 weeks in the taxation year' (cumulative), whereas FR reads 'pendant une période de plus de treize semaines comprise dans l’année' (singular 'une période'). Under R. v. Daoust, tension exists between the narrower literal FR reading (single continuous period) and the parliamentary purpose reflected in EN ('a total of').
- **`CWB-D-DEI-1186`** (`diverge-shared-meaning`, Sitting 1): In paragraph (b), EN 'leading to a degree' is narrower than FR 'qui conduisent à un diplôme'; shared meaning under R. v. Daoust is the narrower EN 'degree' (which the rule encodes). In paragraph (c), FR 'fasse régulièrement la navette' corresponds to EN 'commuted'.
- **`CWB-D-CHILD-252`** (`diverge-shared-meaning`, Sitting 1): In paragraph (e), EN explicitly reads 'a spouse or common-law partner of a child of the taxpayer', whereas FR retains 'le conjoint d’un enfant du contribuable'; shared modern statutory meaning aligns with EN.
- **`CWB-122.7-3c`** (`diverge-shared-meaning`, Sitting 2): FR includes redundant 'et, le cas échéant,' before 'de son conjoint admissible' whereas EN omits 'if applicable'; shared meaning is identical because branch (c) requires an eligible spouse.
- **`CWB-122.7-10a`** (`diverge-shared-meaning`, Sitting 2): FR drafting slip omits 'à charge' in 'l’enfant est réputé n’être une personne admissible que du particulier suivant'; shared meaning is 'eligible dependant' / 'personne à charge admissible' per EN and the opening clause of FR s. 122.7(10).
- **`CWB-122.7-10b`** (`diverge-shared-meaning`, Sitting 2): Same FR drafting slip in the chapeau of s. 122.7(10) omitting 'à charge'; shared meaning is 'eligible dependant'.
- **`CWB-122.72-3b`** (`diverge-shared-meaning`, Sitting 2): EN refers to 'the eligible individual' while FR refers to 'le particulier'; shared meaning is the individual deemed to have paid under s. 122.72(1).
- **`CWB-122.72-5`** (`diverge-escalate`, Sitting 2): In paragraph (a), EN disqualifies an individual who 'dies in the taxation year before the first day of July', whereas FR ('décède avant le premier jour du mois de juillet de l’année d’imposition') omits 'au cours de l’année d’imposition' and literally also disqualifies an individual who died in the preceding taxation year (after June 30, covered by s. 122.7(12)). Escalated under R. v. Daoust.

## Not Checked

- Case law and CRA administrative guidance on Canada Workers Benefit eligibility, disability supplement, and advance payments
- Annual s. 117.1 indexation adjustments to base statutory dollar amounts and provincial reconfiguration agreements under s. 122.7(11)
- Provisions outside the closure: s. 118.3(1) (disability tax credit), s. 118.6(1) (outside the two encoded definitions), s. 117.1, s. 56(1)(q.1), s. 56(6), s. 40(3.21), s. 79
- Versions after the pinned Justice Canada XML date (lims:pit-date 2026-06-18, lims:current-date 2026-10-29)
