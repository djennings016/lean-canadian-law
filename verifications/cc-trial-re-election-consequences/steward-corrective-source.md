# Corrective bilingual source record

Claim #1653, statement `stmt-4fa0e5e3`, Criminal Code Part XIX, ss. 563, 563.1, 564 (repealed) and 565. Retain the [approved split #1342](https://github.com/richardsondx/lean-canadian-law/issues/1342#issuecomment-7818781835) and umbrella #975.

The paired generator validates Justice Canada XML at revision `855cdfc65207a6906c414e09a77d7f93267c5356`, point-in-time July 18, 2026, current to July 21. EN `eng/acts/C-46.xml` SHA-256 `acfbc183b0281f0e2817193a002a4a1893bb15abf8ebef5e761d3657b794e518`. FR `fra/lois/C-46.xml` SHA-256 `b55a7f16c667b5fbe3c6ba37d79570391e8e50f2bdde1f5c5dcf66c91831a679`. The [earlier Gemini receipt](google-gemini-4-neon-2026-12-18.md) is retained with the source digests originally reported. Those digest prefixes do not identify the paired files.

## Dates and dependencies

Section 564 is a repeal marker under R.S., 1985, c. 27 (1st Supp.), s. 110. The pinned XML's baseline date on that marker does not establish commencement. Subsection 565(1.1) was repealed September 19, 2019. Sections 258 and 259 and subsection 260(1) of S.C. 2019, c. 25 took effect September 19 under s. 406. Section 259 changed the chapeau of §563.1(1) as well as paragraph (a), even though the chapeau's XML date is older. Subsection 260(2) changed §565(3) on December 18, 2019 under s. 407. The older text and named savings need to be consulted for a proceeding at those boundaries. The s. 359 re-election transition is limited to its named routes. Sections 354–358 govern the applicable legacy release and attendance documents when the s. 1(3) changes came into force. [2019 amending Act](https://www.parl.ca/DocumentViewer/en/42-1/bill/C-75/royal-assent) · [Coming into force](https://laws-lois.justice.gc.ca/eng/AnnualStatutes/2019_25/page-43.html)

The generators resolve four definition IDs in landed providers for provincial court judge, justice, clerk and indictment. The Part XIX judge in §552, the meaning of appearance notice, undertaking and release order in §2, summons, and the scope of applicable information remain named statutory dependencies. The text also relies on the actual preliminary-inquiry entitlement under §§536 or 536.1 and the re-election and direct-indictment procedures identified in the dependency registry. [Criminal Code Part XIX](https://www.laws-lois.justice.gc.ca/eng/acts/c-46/page-103.html)

## Boundary cases

| Facts | Encoded result |
| --- | --- |
| The accused is to be tried after a qualifying direct indictment under §577 and was eligible to request a preliminary inquiry. | The Part XIX judge-and-jury deeming and the eligible nonrequest deeming both apply. The accused can separately re-elect for judge-alone trial without an inquiry. |
| The same direct indictment concerns an accused who had no right to request an inquiry. | The judge-and-jury deeming and the re-election permission apply. The eligible nonrequest deeming does not apply. |
| A qualified Nunavut judge-alone re-election has no applicable prior-inquiry information. | The endorsement applies under §563.1(1)(b). The specific trial-on-prior-information condition under paragraph (a) is absent. |
| A qualified §561 provincial judge re-election uses information that was before a justice at the applicable inquiry. | The trial-on-information rule applies subject to amendments the trial judge allows. The endorsement must also be made. |

`accounting.py` flags the independent permission `CC-565-2-reelect` because it scans the whole shared subsection for the English deeming trigger. The permission does not carry a deeming edge. The two sibling records carry distinct edges for the deeming effects, and the French provision places the permission in its own sentence. [English s. 565](https://laws-lois.justice.gc.ca/eng/acts/C-46/section-565.html?txthl=composed+of+a+judge+and+jury) · [French s. 565](https://laws-lois.justice.gc.ca/fra/lois/C-46/section-565.html)
