# Known counterexamples and boundary cases

All digit strings with a base subscript are interpreted in that base.

| Example | Fact illustrated |
|---|---|
| 13 (base ten) | Reiner, but its trailing half 3 does not divide 13. The decimal half-divisibility corollary needs at least four digits. |
| 374 (base ten) | 37 divides 74, but 3 does not divide 4. The decimal short-block corollary needs at least four digits. |
| 12500 (base ten) | Reiner; shorter trailing blocks can be zero. |
| 2500000 (base ten) | Not Reiner, because the shortest required trailing block is zero. |
| 142857142 (base ten) | Passes the three longest tests but not the fourth: 57142 = 4·14285 + 2. |
| 14285713 (base ten) | Extreme ratios equal 3, yet 5713 = 4·1428 + 1, so the four-digit test fails. |
| (1248)_9 | (12)_9 divides (48)_9 and (124)_9 divides (248)_9, but the entire number divided by its trailing half is 85/4. |
| (2495A)_13, A=10 | Successive block quotients are 5, 5/2, 4, 2. Exactly the two-digit test fails. |
| (1996)_16 | Reiner with constant quotient 6, but 6 does not divide 16². Thus the trailing half does not divide the entire number. |

## Two infinite counterexample constructions

In base 16 the constant-quotient strings with first digit 1, repeated middle digit 9, and last digit 6 have quotient 6. At every even length $2m\ge4$, $6\nmid16^m$, so the trailing-half divisibility fails.

Theorem 10 constructs examples in base $2^{m+2}-3$ of length $2m+1$ for every $m\ge2$. Their digits are $(2,4,\ldots,2^m,2^{m+1}+1,5,10,\ldots,5\cdot2^{m-1})$. Exactly the block length $m$ has nonintegral quotient $5/2$. This disproves a base-independent threshold for automatic short-block divisibility.

## Period cancellation

Base 60 is not a counterexample to eventual periodicity. Rather, it is a counterexample to the inference that the least common multiple of individual family periods must be the least period of the total count. Ten families contribute at every sufficiently large length; three period-three families contribute one at a time in separate residue classes. The eventual total is eleven, of least period one.
