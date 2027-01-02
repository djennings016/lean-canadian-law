# Trafficking in property obtained by crime logic lift

Drafting family and independent blind reader family were Google Gemini (`Gemini 4 Neon`), in separate sessions. The reader checked all 9 records (8 conditional, 1 unconditional definition) against the English and French Criminal Code pinned at `855cdfc65207a6906c414e09a77d7f93267c5356`.

| Accepted rule | Lean condition |
| --- | --- |
| `CC-355.1` | `none` (unconditional definition) |
| `CC-355.2` | `traffickingOffence` |
| `CC-355.3` | `inRemBorderProhibition` |
| `CC-355.4` | `possessionForTraffickingOffence` |
| `CC-355.5-A` | `punishmentOver5000` |
| `CC-355.5-B` | `punishmentNotOver5000` |
| `CC-357-OFF` | `bringingIntoCanadaOffence` |
| `CC-357-PEN` | `bringingIntoCanadaOffence` |
| `CC-358` | `possessionComplete` |

Section 355.1 (`CC-355.1`) remains an unconditional definition of `traffic` scoped to ss. 355.2 and 355.4 (`traffickingStolenPropertyCond := none`). Sections 355.2 and 355.4 require knowledge of indictable origin (*knowing that* / *sachant que*), whereas s. 355.3 prohibits importation into or exportation from Canada *in rem* without a knowledge element and does not feed s. 355.5 punishments.

Paragraphs 355.5(a) and (b) share the `s355_2Or355_4Offence` premise and split cleanly at the exact $5,000 boundary (`subjectMatterValueDollars > 5000` vs. `≤ 5000`). Section 357 (`CC-357-OFF` and `CC-357-PEN`) shares `bringingIntoCanadaOffence` (bringing into or having in Canada property obtained outside Canada / *à l’étranger* by an act that would have been theft or an offence under s. 342 or 354). Section 358 (`CC-358`) restricts `scope358` to `.s342`, `.s354`, and `.s356_1_b` (excluding ss. 355.4 and 357) paired with sole/joint possession or control or aiding in concealing or disposing. Predicate offences, s. 355.1 trafficking acts, and summary/indictable prosecution election remain external inputs.

The generated export matches all 9 accepted records and preserves all 16 prose conditions untouched. Kernel `by decide` examples cover the exact $5,000 boundary, missing knowledge, *in rem* border export without knowledge, s. 357 positive/negative cases, and s. 358 scope inclusion/exclusion.
