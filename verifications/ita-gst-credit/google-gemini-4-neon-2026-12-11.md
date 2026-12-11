# Independent Cross-Family Blind Bilingual Judgement: `ita-gst-credit`

- **Block:** `ita-gst-credit` — Income Tax Act (`I-3.3`), s. 122.5 (GST/HST credit) + s. 122.6 & s. 252 definitions
- **Date:** 2026-12-11
- **Layer:** `cross-family-judge` (Google Gemini `google/gemini-4-neon` judging `jfparent`'s Anthropic Claude encoding; contributed run by `djennings016`)
- **Source version:** Justice Canada XML snapshot `855cdfc`, `eng/acts/I-3.3.xml` & `fra/lois/I-3.3.xml` (`lims:pit-date="2026-06-18"`, `lims:current-date="2026-10-29"`)
- **Method:** 2 independent blind bilingual (EN/FR) sittings (rules 1–25 and 26–51), blind to prior verification runs and drafting notes. Every non-`ok` verdict is mechanically verified as a contiguous verbatim substring of the official EN or FR `<Body>` XML packet (**0 anchor failures**, **0 ellipses**). No Lean files or rule encodings were modified by this run.

## Summary

- **Rules judged:** 51 / 51 (**27** right on all 8 fields; **24** rules with at least one non-`ok` field)
- **Fields judged:** 408 / 408 (`kind`, `actor`, `statement`, `conditions`, `amounts`, `formula`, `overrides`, `defLinks`)
- **Field tally:** **360** `ok`, **20** `wrong`, **13** `missing`, **15** `contestable` (**48** non-`ok` findings total; **0** anchor failures)
- **Bilingual pass (*R. v. Daoust*):** 44 `agree`, 7 `diverge-shared-meaning`, 0 `diverge-escalate` (3 text-vs-purpose escalations)
- **Layer 0–1 checks:** `tools/rules_ita-gst-credit.py` clean (51 rules, 40 override edges, 188 definition links); `tools/comparators.py` 25 formula rules (0 EN flags, 30 FR C1 formatting flags); `lake env lean CaLaw/Rules/GstHstCredit.lean` clean.

### Breakdown by Field

| Field | `ok` | `wrong` | `missing` | `contestable` |
|---|---:|---:|---:|---:|
| `kind` | 31 | 20 | 0 | 0 |
| `actor` | 51 | 0 | 0 | 0 |
| `statement` | 48 | 0 | 0 | 3 |
| `conditions` | 51 | 0 | 0 | 0 |
| `amounts` | 51 | 0 | 0 | 0 |
| `formula` | 39 | 0 | 0 | 12 |
| `overrides` | 51 | 0 | 0 | 0 |
| `defLinks` | 38 | 0 | 13 | 0 |

## Non-`ok` Findings (48)

### `wrong` (20)

- **`ITA-122.5-3-single`** (`122.5(3)`, Sitting 1) — **`kind`** (`wrong`): Encoded as `duty` on the eligible individual, but subsection 122.5(3) imposes no obligation on anyone; it is a deeming and computation provision deeming an eligible individual who files a return to have paid an amount on account of Part I tax. Under docs/rule-shape.md, computation provisions and deeming rules are carried as `definition`.
  - *Verbatim anchor (EN):* `"is deemed to have paid during the specified month on account of their tax payable under this Part for the taxation year"`
- **`ITA-122.5-3-couple`** (`122.5(3)`, Sitting 1) — **`kind`** (`wrong`): Encoded as `duty` on the eligible individual, but subsection 122.5(3) imposes no obligation on anyone; it is a deeming and computation provision deeming an eligible individual who files a return to have paid an amount on account of Part I tax. Under docs/rule-shape.md, computation provisions and deeming rules are carried as `definition`.
  - *Verbatim anchor (EN):* `"is deemed to have paid during the specified month on account of their tax payable under this Part for the taxation year"`
- **`ITA-122.5-3-parent`** (`122.5(3)`, Sitting 1) — **`kind`** (`wrong`): Encoded as `duty` on the eligible individual, but subsection 122.5(3) imposes no obligation on anyone; it is a deeming and computation provision deeming an eligible individual who files a return to have paid an amount on account of Part I tax. Under docs/rule-shape.md, computation provisions and deeming rules are carried as `definition`.
  - *Verbatim anchor (EN):* `"is deemed to have paid during the specified month on account of their tax payable under this Part for the taxation year"`
- **`ITA-122.5-3.001-single`** (`122.5(3.001)`, Sitting 1) — **`kind`** (`wrong`): Encoded as `duty` on the eligible individual, but subsection 122.5(3.001) imposes no obligation on anyone; it is a deeming and computation provision. Under docs/rule-shape.md, computation provisions and deeming rules are carried as `definition`.
  - *Verbatim anchor (EN):* `"is deemed to have paid during the specified month on account of their tax payable under this Part for the taxation year"`
- **`ITA-122.5-3.001-couple`** (`122.5(3.001)`, Sitting 1) — **`kind`** (`wrong`): Encoded as `duty` on the eligible individual, but subsection 122.5(3.001) imposes no obligation on anyone; it is a deeming and computation provision. Under docs/rule-shape.md, computation provisions and deeming rules are carried as `definition`.
  - *Verbatim anchor (EN):* `"is deemed to have paid during the specified month on account of their tax payable under this Part for the taxation year"`
- **`ITA-122.5-3.001-parent`** (`122.5(3.001)`, Sitting 1) — **`kind`** (`wrong`): Encoded as `duty` on the eligible individual, but subsection 122.5(3.001) imposes no obligation on anyone; it is a deeming and computation provision. Under docs/rule-shape.md, computation provisions and deeming rules are carried as `definition`.
  - *Verbatim anchor (EN):* `"is deemed to have paid during the specified month on account of their tax payable under this Part for the taxation year"`
- **`ITA-122.5-3.002-single`** (`122.5(3.002)`, Sitting 1) — **`kind`** (`wrong`): Encoded as `duty` on the eligible individual, but subsection 122.5(3.002) imposes no obligation on anyone; it is a deeming and computation provision. Under docs/rule-shape.md, computation provisions and deeming rules are carried as `definition`.
  - *Verbatim anchor (EN):* `"is deemed to have paid during the specified month on account of their tax payable under this Part for the taxation year"`
- **`ITA-122.5-3.002-couple`** (`122.5(3.002)`, Sitting 1) — **`kind`** (`wrong`): Encoded as `duty` on the eligible individual, but subsection 122.5(3.002) imposes no obligation on anyone; it is a deeming and computation provision. Under docs/rule-shape.md, computation provisions and deeming rules are carried as `definition`.
  - *Verbatim anchor (EN):* `"is deemed to have paid during the specified month on account of their tax payable under this Part for the taxation year"`
- **`ITA-122.5-3.002-parent`** (`122.5(3.002)`, Sitting 1) — **`kind`** (`wrong`): Encoded as `duty` on the eligible individual, but subsection 122.5(3.002) imposes no obligation on anyone; it is a deeming and computation provision. Under docs/rule-shape.md, computation provisions and deeming rules are carried as `definition`.
  - *Verbatim anchor (EN):* `"is deemed to have paid during the specified month on account of their tax payable under this Part for the taxation year"`
- **`ITA-122.5-3.003-single`** (`122.5(3.003)`, Sitting 1) — **`kind`** (`wrong`): Encoded as `duty` on the eligible individual, but subsection 122.5(3.003) imposes no obligation on anyone; it is a deeming and computation provision. Under docs/rule-shape.md, computation provisions and deeming rules are carried as `definition`.
  - *Verbatim anchor (EN):* `"is deemed to have paid during the specified month on account of their tax payable under this Part for the taxation year"`
- **`ITA-122.5-3.003-couple`** (`122.5(3.003)`, Sitting 1) — **`kind`** (`wrong`): Encoded as `duty` on the eligible individual, but subsection 122.5(3.003) imposes no obligation on anyone; it is a deeming and computation provision. Under docs/rule-shape.md, computation provisions and deeming rules are carried as `definition`.
  - *Verbatim anchor (EN):* `"is deemed to have paid during the specified month on account of their tax payable under this Part for the taxation year"`
- **`ITA-122.5-3.003-parent`** (`122.5(3.003)`, Sitting 1) — **`kind`** (`wrong`): Encoded as `duty` on the eligible individual, but subsection 122.5(3.003) imposes no obligation on anyone; it is a deeming and computation provision. Under docs/rule-shape.md, computation provisions and deeming rules are carried as `definition`.
  - *Verbatim anchor (EN):* `"is deemed to have paid during the specified month on account of their tax payable under this Part for the taxation year"`
- **`ITA-122.5-3.004-single`** (`122.5(3.004)`, Sitting 1) — **`kind`** (`wrong`): Encoded as `duty` on the eligible individual, but subsection 122.5(3.004) imposes no obligation on anyone; it is a deeming and computation provision. Under docs/rule-shape.md, computation provisions and deeming rules are carried as `definition`.
  - *Verbatim anchor (EN):* `"is deemed to have paid during the specified month on account of their tax payable under this Part for the taxation year"`
- **`ITA-122.5-3.004-couple`** (`122.5(3.004)`, Sitting 1) — **`kind`** (`wrong`): Encoded as `duty` on the eligible individual, but subsection 122.5(3.004) imposes no obligation on anyone; it is a deeming and computation provision. Under docs/rule-shape.md, computation provisions and deeming rules are carried as `definition`.
  - *Verbatim anchor (EN):* `"is deemed to have paid during the specified month on account of their tax payable under this Part for the taxation year"`
- **`ITA-122.5-3.004-parent`** (`122.5(3.004)`, Sitting 1) — **`kind`** (`wrong`): Encoded as `duty` on the eligible individual, but subsection 122.5(3.004) imposes no obligation on anyone; it is a deeming and computation provision. Under docs/rule-shape.md, computation provisions and deeming rules are carried as `definition`.
  - *Verbatim anchor (EN):* `"is deemed to have paid during the specified month on account of their tax payable under this Part for the taxation year"`
- **`ITA-122.5-3.005-single`** (`122.5(3.005)`, Sitting 2) — **`kind`** (`wrong`): Subsection 122.5(3.005) imposes no duty on the eligible individual; it is a deeming and computation rule that deems a payment on account of tax. Under docs/rule-shape.md, computation and deeming provisions are carried as kind 'definition' (not 'duty').
  - *Verbatim anchor (EN):* `"is deemed to have paid during the specified month on account of their tax payable under this Part for the taxation year"`
- **`ITA-122.5-3.005-couple`** (`122.5(3.005)`, Sitting 2) — **`kind`** (`wrong`): Subsection 122.5(3.005) imposes no duty on the eligible individual; it is a deeming and computation rule that deems a payment on account of tax. Under docs/rule-shape.md, computation and deeming provisions are carried as kind 'definition' (not 'duty').
  - *Verbatim anchor (EN):* `"is deemed to have paid during the specified month on account of their tax payable under this Part for the taxation year"`
- **`ITA-122.5-3.005-parent`** (`122.5(3.005)`, Sitting 2) — **`kind`** (`wrong`): Subsection 122.5(3.005) imposes no duty on the eligible individual; it is a deeming and computation rule that deems a payment on account of tax. Under docs/rule-shape.md, computation and deeming provisions are carried as kind 'definition' (not 'duty').
  - *Verbatim anchor (EN):* `"is deemed to have paid during the specified month on account of their tax payable under this Part for the taxation year"`
- **`ITA-122.5-3.2A`** (`122.5(3.2)`, Sitting 2) — **`kind`** (`wrong`): Subsection 122.5(3.2) imposes no duty on the eligible individual; it deems the consolidated total of monthly payments to have been paid in the particular specified month. Under docs/rule-shape.md, deeming rules are carried as kind 'definition' (not 'duty').
  - *Verbatim anchor (EN):* `"is deemed to have been paid by the eligible individual on account of their tax payable under this Part for the taxation year during the particular specified month for the taxation year"`
- **`ITA-122.5-5`** (`122.5(5)`, Sitting 2) — **`kind`** (`wrong`): Subsection 122.5(5) is not an application gate fixing when another rule applies; it narrows the definition of 'eligible individual' in s. 122.5(1) to one spouse/partner per couple and authorizes Ministerial designation. It should be kind 'definition' (matching s. 122.5(6)(c)) rather than 'applicationGate'.
  - *Verbatim anchor (EN):* `"only the individual that the Minister designates is the eligible individual in relation to the specified month"`

### `missing` (13)

- **`ITA-122.5-1-AI`** (`122.5(1)`, Sitting 1) — **`defLinks`** (`missing`): The typed formula takes inputs `inc` and `incQR` (the individual's and qualified relation's incomes for the taxation year), but `defLinks` omits `ITA-122.5-6.2` (which deems a non-resident or part-year resident's income for the purpose of section 122.5) and `ITA-122.5-7` (which includes pre-bankruptcy income in an individual's income for the purpose of section 122.5).
  - *Verbatim anchor (EN):* `"means the total of the individual’s income for the taxation year and the income for the taxation year of the individual’s qualified relation, if any, in relation to the specified month"`
- **`ITA-122.5-3.001-single`** (`122.5(3.001)`, Sitting 1) — **`defLinks`** (`missing`): The formula input `prior3` (variable C) is the amount deemed to have been paid under subsection 122.5(3), yet `defLinks` omits any link to the encoded subsection 122.5(3) rule (`ITA-122.5-3-single`).
  - *Verbatim anchor (EN):* `"the total amount that the eligible individual is deemed to have paid under subsection (3) on account of their tax payable for the specified months of July 2019, October 2019, January 2020 and April 2020."`
- **`ITA-122.5-3.001-couple`** (`122.5(3.001)`, Sitting 1) — **`defLinks`** (`missing`): The formula input `prior3` (variable C) is the amount deemed to have been paid under subsection 122.5(3), yet `defLinks` omits any link to the encoded subsection 122.5(3) rule (`ITA-122.5-3-couple`).
  - *Verbatim anchor (EN):* `"the total amount that the eligible individual is deemed to have paid under subsection (3) on account of their tax payable for the specified months of July 2019, October 2019, January 2020 and April 2020."`
- **`ITA-122.5-3.001-parent`** (`122.5(3.001)`, Sitting 1) — **`defLinks`** (`missing`): The formula input `prior3` (variable C) is the amount deemed to have been paid under subsection 122.5(3), yet `defLinks` omits any link to the encoded subsection 122.5(3) rule (`ITA-122.5-3-parent`).
  - *Verbatim anchor (EN):* `"the total amount that the eligible individual is deemed to have paid under subsection (3) on account of their tax payable for the specified months of July 2019, October 2019, January 2020 and April 2020."`
- **`ITA-122.5-3.002-single`** (`122.5(3.002)`, Sitting 1) — **`defLinks`** (`missing`): The formula input `prior3` (variable C) is the amount deemed to have been paid under subsection 122.5(3), yet `defLinks` omits any link to the encoded subsection 122.5(3) rule (`ITA-122.5-3-single`).
  - *Verbatim anchor (EN):* `"the amount that the eligible individual is deemed to have paid under subsection (3) during the specified month on account of their tax payable for the taxation year."`
- **`ITA-122.5-3.002-couple`** (`122.5(3.002)`, Sitting 1) — **`defLinks`** (`missing`): The formula input `prior3` (variable C) is the amount deemed to have been paid under subsection 122.5(3), yet `defLinks` omits any link to the encoded subsection 122.5(3) rule (`ITA-122.5-3-couple`).
  - *Verbatim anchor (EN):* `"the amount that the eligible individual is deemed to have paid under subsection (3) during the specified month on account of their tax payable for the taxation year."`
- **`ITA-122.5-3.002-parent`** (`122.5(3.002)`, Sitting 1) — **`defLinks`** (`missing`): The formula input `prior3` (variable C) is the amount deemed to have been paid under subsection 122.5(3), yet `defLinks` omits any link to the encoded subsection 122.5(3) rule (`ITA-122.5-3-parent`).
  - *Verbatim anchor (EN):* `"the amount that the eligible individual is deemed to have paid under subsection (3) during the specified month on account of their tax payable for the taxation year."`
- **`ITA-122.5-3.003-single`** (`122.5(3.003)`, Sitting 1) — **`defLinks`** (`missing`): The formula input `prior3` (variable C) is the amount deemed to have been paid under subsection 122.5(3), yet `defLinks` omits any link to the encoded subsection 122.5(3) rule (`ITA-122.5-3-single`).
  - *Verbatim anchor (EN):* `"the amount that the eligible individual is deemed to have paid under subsection (3) during the specified month on account of their tax payable for the taxation year."`
- **`ITA-122.5-3.003-couple`** (`122.5(3.003)`, Sitting 1) — **`defLinks`** (`missing`): The formula input `prior3` (variable C) is the amount deemed to have been paid under subsection 122.5(3), yet `defLinks` omits any link to the encoded subsection 122.5(3) rule (`ITA-122.5-3-couple`).
  - *Verbatim anchor (EN):* `"the amount that the eligible individual is deemed to have paid under subsection (3) during the specified month on account of their tax payable for the taxation year."`
- **`ITA-122.5-3.003-parent`** (`122.5(3.003)`, Sitting 1) — **`defLinks`** (`missing`): The formula input `prior3` (variable C) is the amount deemed to have been paid under subsection 122.5(3), yet `defLinks` omits any link to the encoded subsection 122.5(3) rule (`ITA-122.5-3-parent`).
  - *Verbatim anchor (EN):* `"the amount that the eligible individual is deemed to have paid under subsection (3) during the specified month on account of their tax payable for the taxation year."`
- **`ITA-122.5-3.004-single`** (`122.5(3.004)`, Sitting 1) — **`defLinks`** (`missing`): The formula input `prior3` (variable C) is the amount deemed to have been paid under subsection 122.5(3), yet `defLinks` omits any link to the encoded subsection 122.5(3) rule (`ITA-122.5-3-single`).
  - *Verbatim anchor (EN):* `"the amount that the eligible individual is deemed to have paid under subsection (3) during the specified month on account of their tax payable for the taxation year."`
- **`ITA-122.5-3.004-couple`** (`122.5(3.004)`, Sitting 1) — **`defLinks`** (`missing`): The formula input `prior3` (variable C) is the amount deemed to have been paid under subsection 122.5(3), yet `defLinks` omits any link to the encoded subsection 122.5(3) rule (`ITA-122.5-3-couple`).
  - *Verbatim anchor (EN):* `"the amount that the eligible individual is deemed to have paid under subsection (3) during the specified month on account of their tax payable for the taxation year."`
- **`ITA-122.5-3.004-parent`** (`122.5(3.004)`, Sitting 1) — **`defLinks`** (`missing`): The formula input `prior3` (variable C) is the amount deemed to have been paid under subsection 122.5(3), yet `defLinks` omits any link to the encoded subsection 122.5(3) rule (`ITA-122.5-3-parent`).
  - *Verbatim anchor (EN):* `"the amount that the eligible individual is deemed to have paid under subsection (3) during the specified month on account of their tax payable for the taxation year."`

### `contestable` (15)

- **`ITA-122.5-3.001-single`** (`122.5(3.001)`, Sitting 1) — **`formula`** (`contestable`): Subsection 122.5(3.001) omits the words 'if any' that appear in subsections (3) and (3.005), and the formula uses unfloored `sub` operations, yielding negative deemed payments when prior3 exceeds the base. Whether the deemed payment is implicitly floored at zero is a genuine text-versus-context question.
  - *Verbatim anchor (EN):* `"an amount determined by the formulaA − B − C"`
- **`ITA-122.5-3.001-couple`** (`122.5(3.001)`, Sitting 1) — **`formula`** (`contestable`): Subsection 122.5(3.001) omits the words 'if any' that appear in subsections (3) and (3.005), and the formula uses unfloored `sub` operations, yielding negative deemed payments when prior3 exceeds the base. Whether the deemed payment is implicitly floored at zero is a genuine text-versus-context question.
  - *Verbatim anchor (EN):* `"an amount determined by the formulaA − B − C"`
- **`ITA-122.5-3.001-parent`** (`122.5(3.001)`, Sitting 1) — **`formula`** (`contestable`): Subsection 122.5(3.001) omits the words 'if any' that appear in subsections (3) and (3.005), and the formula uses unfloored `sub` operations, yielding negative deemed payments when prior3 exceeds the base. Whether the deemed payment is implicitly floored at zero is a genuine text-versus-context question.
  - *Verbatim anchor (EN):* `"an amount determined by the formulaA − B − C"`
- **`ITA-122.5-3.002-single`** (`122.5(3.002)`, Sitting 1) — **`formula`** (`contestable`): Subsection 122.5(3.002) omits the words 'if any' that appear in subsections (3) and (3.005), and the formula uses unfloored `sub` operations, yielding negative deemed payments when prior3 exceeds the base. Whether the deemed payment is implicitly floored at zero is a genuine text-versus-context question.
  - *Verbatim anchor (EN):* `"an amount determined by the formula0.25 × (A – B) – C"`
- **`ITA-122.5-3.002-couple`** (`122.5(3.002)`, Sitting 1) — **`formula`** (`contestable`): Subsection 122.5(3.002) omits the words 'if any' that appear in subsections (3) and (3.005), and the formula uses unfloored `sub` operations, yielding negative deemed payments when prior3 exceeds the base. Whether the deemed payment is implicitly floored at zero is a genuine text-versus-context question.
  - *Verbatim anchor (EN):* `"an amount determined by the formula0.25 × (A – B) – C"`
- **`ITA-122.5-3.002-parent`** (`122.5(3.002)`, Sitting 1) — **`formula`** (`contestable`): Subsection 122.5(3.002) omits the words 'if any' that appear in subsections (3) and (3.005), and the formula uses unfloored `sub` operations, yielding negative deemed payments when prior3 exceeds the base. Whether the deemed payment is implicitly floored at zero is a genuine text-versus-context question.
  - *Verbatim anchor (EN):* `"an amount determined by the formula0.25 × (A – B) – C"`
- **`ITA-122.5-3.003-single`** (`122.5(3.003)`, Sitting 1) — **`formula`** (`contestable`): Subsection 122.5(3.003) omits the words 'if any' that appear in subsections (3) and (3.005), and the formula uses unfloored `sub` operations, yielding negative deemed payments when prior3 exceeds the base. Whether the deemed payment is implicitly floored at zero is a genuine text-versus-context question.
  - *Verbatim anchor (EN):* `"an amount determined by the formula0.25 × (A − B) − C"`
- **`ITA-122.5-3.003-couple`** (`122.5(3.003)`, Sitting 1) — **`formula`** (`contestable`): Subsection 122.5(3.003) omits the words 'if any' that appear in subsections (3) and (3.005), and the formula uses unfloored `sub` operations, yielding negative deemed payments when prior3 exceeds the base. Whether the deemed payment is implicitly floored at zero is a genuine text-versus-context question.
  - *Verbatim anchor (EN):* `"an amount determined by the formula0.25 × (A − B) − C"`
- **`ITA-122.5-3.003-parent`** (`122.5(3.003)`, Sitting 1) — **`formula`** (`contestable`): Subsection 122.5(3.003) omits the words 'if any' that appear in subsections (3) and (3.005), and the formula uses unfloored `sub` operations, yielding negative deemed payments when prior3 exceeds the base. Whether the deemed payment is implicitly floored at zero is a genuine text-versus-context question.
  - *Verbatim anchor (EN):* `"an amount determined by the formula0.25 × (A − B) − C"`
- **`ITA-122.5-3.004-single`** (`122.5(3.004)`, Sitting 1) — **`formula`** (`contestable`): Subsection 122.5(3.004) omits the words 'if any' that appear in subsections (3) and (3.005), and the formula uses unfloored `sub` operations, yielding negative deemed payments when prior3 exceeds the base. Whether the deemed payment is implicitly floored at zero is a genuine text-versus-context question.
  - *Verbatim anchor (EN):* `"an amount determined by the formula0.25 × (A − B) − C"`
- **`ITA-122.5-3.004-couple`** (`122.5(3.004)`, Sitting 1) — **`formula`** (`contestable`): Subsection 122.5(3.004) omits the words 'if any' that appear in subsections (3) and (3.005), and the formula uses unfloored `sub` operations, yielding negative deemed payments when prior3 exceeds the base. Whether the deemed payment is implicitly floored at zero is a genuine text-versus-context question.
  - *Verbatim anchor (EN):* `"an amount determined by the formula0.25 × (A − B) − C"`
- **`ITA-122.5-3.004-parent`** (`122.5(3.004)`, Sitting 1) — **`formula`** (`contestable`): Subsection 122.5(3.004) omits the words 'if any' that appear in subsections (3) and (3.005), and the formula uses unfloored `sub` operations, yielding negative deemed payments when prior3 exceeds the base. Whether the deemed payment is implicitly floored at zero is a genuine text-versus-context question.
  - *Verbatim anchor (EN):* `"an amount determined by the formula0.25 × (A − B) − C"`
- **`ITA-122.5-3.01`** (`122.5(3.01)`, Sitting 2) — **`statement`** (`contestable`): The statement repeats the literal statutory text defining A and B as 'the amount determined by the formula in subsection 122.5(3)' without flagging the text-versus-purpose conflict: the formula in s. 122.5(3) is literally 'A - B' (the annual amount), while the 1/4 multiplier sits outside the formula; reading A and B literally would yield four times the quarterly credit, whereas the purposive reading treats A and B as the quarterly deemed payment (1/4 of A - B).
  - *Verbatim anchor (EN):* `"the amount determined by the formula in subsection (3), calculated without reference to this subsection"`
- **`ITA-122.5-3.06`** (`122.5(3.06)`, Sitting 2) — **`statement`** (`contestable`): The statement repeats the literal statutory text defining A and B as 'the amount determined by the formula in subsection 122.5(3.005)' without flagging the text-versus-purpose conflict: the formula in s. 122.5(3.005) is literally 'A − B' (the annual amount), while the 1/4 multiplier sits outside the formula; reading A and B literally would yield four times the quarterly credit, whereas the purposive reading treats A and B as the quarterly deemed payment (1/4 of A − B).
  - *Verbatim anchor (EN):* `"the amount determined by the formula in subsection (3.005), calculated without reference to this subsection"`
- **`ITA-122.5-3.1`** (`122.5(3.1)`, Sitting 2) — **`statement`** (`contestable`): As the statement transparently notes, both the English ('that subsection') and French ('ce paragraphe') texts literally refer back to subsection (3.2), creating a circular test against the consolidated amount rather than the underlying monthly amounts under subsections (3) and (3.005). This is a genuine text-versus-purpose conflict requiring Layer 6 adjudication.
  - *Verbatim anchor (EN):* `"the amount deemed by that subsection to have been paid by the eligible individual during the particular month specified for the taxation year is less than $50"`

## Escalations (3)

- ITA-122.5-3.001 / 3.002 / 3.003 / 3.004 (single/couple/parent, formula): Literal unfloored `sub` (omitting 'if any' in EN and 'éventuel' in FR) vs contextual zero-floored `excess` (a taxpayer cannot be deemed to have paid a negative amount under an 'additional deemed payment' provision).
- ITA-122.5-3.01 & ITA-122.5-3.06 (statement): Text-versus-purpose conflict in shared-custody formulas — literal reference to 'the formula in subsection (3) [or (3.005)]' points to annual 'A - B' rather than quarterly 1/4 × (A - B), a 4x difference.
- ITA-122.5-3.1 (statement): Circular literal back-reference ('that subsection' / 'ce paragraphe') to subsection (3.2) vs purposive reference to underlying monthly payments under ss. 122.5(3) and (3.005).

## Bilingual Divergence Notes (`diverge-shared-meaning`)

- **`ITA-252-1-CHILD`** (`diverge-shared-meaning`, Sitting 1): EN para (e) reads 'a spouse or common-law partner of a child of the taxpayer', while FR para e) reads 'le conjoint d’un enfant du contribuable' (contrast FR para c) 'époux ou conjoint de fait'). Under R. v. Daoust, the shared meaning in context covers both spouse and common-law partner of the taxpayer's child.
- **`ITA-122.5-3-single`** (`diverge-shared-meaning`, Sitting 1): EN says 'an amount equal to ¼ of the amount, if any, determined by the formula A - B' (explicit zero floor), whereas FR says 'un montant égal au quart du montant obtenu par la formule suivante : A - B' (omitting 'éventuel'). Under R. v. Daoust, the shared meaning is the narrower EN floored reading (encoded via `excess`).
- **`ITA-122.5-3-couple`** (`diverge-shared-meaning`, Sitting 1): Same EN/FR divergence on 'if any' in s. 122.5(3); shared meaning is the EN zero-floored reading.
- **`ITA-122.5-3-parent`** (`diverge-shared-meaning`, Sitting 1): Same EN/FR divergence on 'if any' in s. 122.5(3); shared meaning is the EN zero-floored reading.
- **`ITA-122.5-3.005-single`** (`diverge-shared-meaning`, Sitting 2): EN explicitly floors the outer formula at zero ('the amount, if any, determined by the formula A − B'), whereas FR omits 'éventuel' on the outer formula ('au quart du montant obtenu par la formule suivante : A − B'). Shared meaning is the non-negative floored amount encoded via outer excess.
- **`ITA-122.5-3.005-couple`** (`diverge-shared-meaning`, Sitting 2): Same EN/FR outer-floor divergence as ITA-122.5-3.005-single.
- **`ITA-122.5-3.005-parent`** (`diverge-shared-meaning`, Sitting 2): Same EN/FR outer-floor divergence as ITA-122.5-3.005-single.

## Not Checked

- Case law and CRA administrative guidance on GST/HST credit eligibility, shared custody, and advance-payment consolidation
- Annual s. 117.1 indexation adjustments to base statutory dollar amounts
- Provisions outside the closure: s. 122.6 (outside the two encoded definitions), s. 252(2)(a), s. 117.1, s. 150, s. 164
- Versions after the pinned Justice Canada XML date (lims:pit-date 2026-06-18, lims:current-date 2026-10-29)
