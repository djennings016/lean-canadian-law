# Property sentencing gates logic lift

Drafting family and independent blind reader family were Google Gemini (`Gemini 4 Neon`), in separate sessions. The reader checked all 4 mappings against the English and French Criminal Code pinned at `855cdfc65207a6906c414e09a77d7f93267c5356`.

| Accepted rule | Lean condition |
| --- | --- |
| `CC-334.1-1` | `retailResaleAggravator` |
| `CC-334.1-2` | `essentialInfrastructureAggravator` |
| `CC-346.1` | `consecutiveWithArson` |
| `CC-348.1` | `occupiedDwellingAggravator` |

Subsection 334.1(1) gates on sentencing for an offence under s. 322, 343, 348, 351, or 354 committed with intent to sell or barter the stolen property or fraudulently return it to a retail merchant (*l’échanger frauduleusement chez un marchand au détail*). Subsection 334.1(2) gates on sentencing for an offence under s. 322, 343, or 430 that interfered with access to or functioning of essential infrastructure (s. 52.1(2)) or caused it to be unsafe or unfit for use. Both preserve s. 718.2 generality and carry no offence-date restriction under S.C. 2026, c. 11, s. 58(3).

Section 346.1 requires consecutive service for a post-commencement (`2026-07-15`, S.C. 2026, c. 11, s. 58(1)) s. 346 offence when another sentence is imposed on the same person for an offence under ss. 433–436 arising out of the same event or series of events (*basée sur les mêmes faits*). Section 348.1 requires cumulative proof of a listed conviction (s. 98, 98.1, 279(2), 343, 346, or 348) in relation to an occupied dwelling-house, knowledge or recklessness as to occupancy (*savait que la maison d’habitation était occupée, ou ne s’en souciait pas*), and violence or threats of violence to a person or property. Underlying convictions, external definitions (`essential infrastructure`, `dwelling-house`), and s. 718.2 sentencing discretion remain external inputs.

The generated export matches all 4 accepted records and preserves all 11 prose conditions untouched. Kernel `by decide` examples cover positive disjunctive branches, cross-offence boundaries, the `2026-07-15` transitional date boundary, missing arson nexus, missing mens rea, and missing violence/threats.
