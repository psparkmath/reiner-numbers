# Research guide

## 1. Start with the definition

The [README](../README.md) defines Reiner numbers. Try computing the leading and trailing blocks of 1995, 1248 and 12500. The first example has constant quotient 5; the second has varying quotients; the third ends in zero but meets the positive-trailing-block requirement at the required lengths. All counts in the datasets exclude repdigits.

## 2. Reproduce the candidate formula

Let $a,c$ be the first and last digits of a candidate, and $q=B_{n-1}/A_{n-1}$. From

$$N=bA_{n-1}+c=ab^{n-1}+qA_{n-1}$$

one obtains $N=(ab^n-qc)/(b-q)$. For nontrivial numbers $2\le q\le b-1$ and $aq\le b-1$. Enumerating the candidate parameters and checking the required blocks yields an exact finite algorithm at every length. See `code/Reiner-RMM-check.py`, function `numbers`.

## 3. Understand the eventual families

For $D=b-q$, define $h_j$ as the least positive residue of $ab^j$ modulo $D$. For sufficiently long Reiner numbers, the residues must be purely periodic, all divisible by $a$, and satisfy the multiplicative symmetry $h_jh_{s-j}=aqc$ on a cycle of least period $T$ with $c=h_{s-1}$. The admissible lengths satisfy $n\equiv s\pmod T$. Conversely these conditions generate all families at $n\ge2b+2$ (Theorem 9). Thus the procedure is not an extrapolation from large sample integers.

For example, base 9 with $(a,q,c,D,T,s)=(1,2,2,7,3,2)$ has orbit $(2,4,1)$ and gives $(12)_9,(12512)_9,(12512512)_9,\ldots$. Its formula is $(9^n-4)/7$ for $n\equiv2\pmod3$. This particular family also works at the displayed short lengths by Theorem 8.

## 4. Separate three questions

- The period of a digit block or an individual family's allowed lengths.
- The least period $P(b)$ of the total count, with eventual starting length $S(b)$.
- The length threshold $H(b)$ for automatic positive integer quotients at every shorter block.

These should not be conflated. Base 60 exhibits cancellation of individual periods in the total count; the counterexamples of Theorem 10 constrain $H(b)$, not automatically $S(b)$.

## 5. Reproduce and extend the data

Read [the data dictionary](../data/README.md), run the two Python scripts following [the code guide](../code/README.md), and start with [the open problems](../OPEN-PROBLEMS.md). The code uses exact integer arithmetic. Very large bases can make the naive common-period enumeration costly; an exact Fourier/cyclotomic method is described in [the research notes](../RESEARCH-NOTES.md) as an alternative direction. When sharing a new result, record the definition, code commit, base range and whether the conclusion is a proof or a finite calculation.
