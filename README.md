# Reiner Numbers: Code, Data, and Open Problems

[English](README.md) | [한국어](README-KO.md)

**Poo-Sung Park, Kyungnam University, Republic of Korea**

In 1995, Reiner Euler shared a curious observation about 1995 on Usenet, according to the author's recollection. He had discovered it at Christmas 1994:

**19 divides 95, 95 divides 1995, and 199 divides 995.**

The manuscript *From 1995 to Reiner Numbers: Divisibility and Periodic Digit Patterns* develops this observation into a study of integers in arbitrary numeral systems. This repository provides the companion computations and a starting point for independent research.

## Definition and examples

For a base $b\ge2$ and an $n$-digit positive integer $N$, let $A_k$ and $B_k$ be the integers represented by its first and last $k$ digits. A **Reiner number** has $n\ge2$ and satisfies $B_k>0$ and $A_k\mid B_k$ for every integer $k$ with $\lceil n/2\rceil\le k<n$. Leading zeros in the trailing block do not change its value. A number is **trivial** if all digits are equal. The positivity requirement is imposed only at the lengths in the definition; 12500 is an example, whereas 2500000 is not.

The four nontrivial decimal examples of length four are 1248, 1664, 1995 and 4998. For every length at least six there are exactly three: `166...64`, `199...95`, and `499...98`.

## Main results

- Theorem 5: the three decimal families and the exceptions 1248, 12500 and 14284 exhaust the nontrivial examples with at least four digits. The proof is self-contained and does not require a computer search.
- Theorem 8: arbitrarily long repeating digit blocks occur as the base varies.
- Theorem 9: for each fixed base, the nontrivial count is periodic from length $2b+2$ onward, and every such Reiner number satisfies all block conditions.
- Theorem 10: as the base varies, Reiner numbers failing exactly one short-block test can have arbitrarily many digits.
- In base 60, three families with period three take turns contributing one additional number, so the total nontrivial count eventually equals eleven.

The numbering follows the submission manuscript with the elementary decimal classification (December 2026).

## Start here

| Material | Purpose |
|---|---|
| [OPEN-PROBLEMS.md](OPEN-PROBLEMS.md) | Questions, established facts, and suggested first steps |
| [RESEARCH-NOTES.md](RESEARCH-NOTES.md) ([PDF](docs/Research-Notes.pdf)) | Additional observations, methods, and preliminary ideas |
| [Research guide](docs/Research-Guide.md) | How to enter the subject and reproduce the family criterion |
| [Counterexamples](docs/Known-Counterexamples.md) | Checks against misleading generalizations |
| [Code](code/README.md) | Exact enumeration, verification, and data export |
| [Data dictionary](data/README.md) | Definitions of columns and scope of all datasets |
| [Paper information](paper/README.md) | Companion manuscript and later publication information |

The `data/` directory contains 99 base summaries, 1,383 eventual-family records, and the first 33 nontrivial decimal examples. The family file contains complete orbit parameters, not just sample integers. All computations use exact integers and rational numbers.

## Quick start

Requires Python 3.9 or later, standard library only. From the repository root:

```sh
python3 code/Reiner-RMM-check.py
python3 code/export_data.py
```

The first command runs the manuscript checks and regenerates `code/Reiner-RMM-periods.csv`. It can be compared with `data/periods-b2-100.csv`. The second command regenerates the family and decimal datasets and checks the summary against the family criterion. Do not use Python's `-O` option, because it disables assertions. See [code/README.md](code/README.md) for more details.

## Invitation to independent research

I do not plan to pursue the remaining questions systematically. Independent investigations, new results, counterexamples, alternative proofs, and extensions to other bases are welcome. Please cite the original paper and the specific version of the data or code that you use. There is no expectation of joint authorship for independent follow-up work. This repository is intended as a stable research resource rather than a promise of ongoing maintenance.

## Citation and reuse

See [CITATION.cff](CITATION.cff) for repository citation information. Until a release or archived DOI is assigned, identify the commit used. The companion manuscript and repository are distinct citation targets. See [LICENSE](LICENSE) for the proposed reuse terms; the manuscript itself is not included in this public-data package.

Generative AI was used in exploring conjectures, developing arguments and code, and drafting and editing the manuscript and companion materials. Finite checks supplement, but do not replace, the proofs. Unproved suggestions are explicitly marked in the research notes.
