# Open problems on Reiner numbers

These problems are invitations to independent research, not claims of priority over future results. Definitions and notation agree with the companion manuscript. Status labels distinguish proved statements, finite calculations and open questions.

Write $R_b^*(n)$ for the number of nontrivial Reiner numbers of length $n$ in base $b$. Let $P(b)$ be its eventual least period and $S(b)$ the least length from which that period holds. For an eventual family write $(a,q,c,T,s)$ for the first digit, longest-block quotient, last digit, orbit period and allowed length class. See [the research guide](docs/Research-Guide.md).

## P01. Bases with eventually constant counts

**Open:** Characterize $b$ with $P(b)=1$. Are there infinitely many such bases?

**Known:** $P(b)$ is even for odd $b\ge5$. The count may be constant even if individual families have nonconstant occurrence patterns: base 60 has $P(60)=1$ and individual periods 1 and 3.

**First step:** Use the family data to compare bases with and without nontrivial periodic families; find structural sufficient conditions for constant counts.

## P02. Unboundedness of the least period

**Open:** Is $\sup_{b\ge2}P(b)=\infty$?

**Known:** Bases $b=2^\ell+1$ admit a family with repeating block of least period $\ell$. This alone does not settle the question because of cancellation in the total count.

**First step:** Find sufficient conditions ensuring that a family period contributes a nonzero Fourier component to the total count. See [research notes](RESEARCH-NOTES.md).

## P03. Realization of periods

**Open:** Does every positive integer occur as $P(b)$? If not, characterize the attainable periods.

**First step:** Search for a prescribed period using the orbit criterion, then try to explain or extend the examples theoretically. The table covers only bases 2 through 100.

## P04. The beginning of periodicity

**Open:** Is $S(b)=O(\log b)$? Determine the optimal order of growth or exact values for natural classes of bases.

**Known:** Theorem 9 gives $S(b)\le2b+2$. The data report exact starting lengths for the listed bases, not a proof of a logarithmic bound.

**First step:** Investigate the last exceptional length by comparing actual enumeration with the eventual count. Bounds on the number of possible quotient states may be useful.

## P05. Automatic short-block divisibility

Define $H(b)$ as the least integer $h\ge2$ such that every Reiner number of length $n\ge h$ satisfies $B_k>0$ and $A_k\mid B_k$ for all $1\le k<n$.

**Open:** Find $H(b)$ exactly, determine its growth, and relate it to $S(b)$.

**Known:** Theorem 9 gives $H(b)\le2b+2$. Theorem 10 gives $H(2^{m+2}-3)\ge2m+2$ for $m\ge2$. This lower bound is not automatically a lower bound on $S(b)$, which counts numbers rather than tests each one.

## P06. Cancellation of periods

Let $Q(b)$ be the least common multiple of the periods of the eventual families, with $Q(b)=1$ if there are no such families.

**Open:** When is $P(b)<Q(b)$? Is $Q(b)/P(b)$ unbounded? Are there infinitely many bases with $P(b)=1<Q(b)$?

**Known:** $P(b)\mid Q(b)$ and base 60 has $P(60)=1$, $Q(60)=3$.

**First step:** Recover $Q(b)$ from the family dataset; group contributions by residue class, or use the exact cyclotomic test in the research notes.

## P07. Divisibility by the trailing half

**Open:** Characterize bases for which every even-length Reiner number of length at least four satisfies $B_m\mid N$ when $n=2m$. Also study the corresponding eventual property.

**Known:** If $B_m=rA_m$, then $B_m\mid N$ iff $r\mid b^m$. Base ten satisfies the property; base nine has the counterexample $(1248)_9$. Base sixteen admits infinitely many counterexamples of even lengths, from the constant-quotient family with quotient six.

## P08. Zero-ending numbers

**Open:** Classify Reiner numbers ending in zero in arbitrary bases, including the possible lengths and exact counts.

**Known:** If $n\ge4$ and the last digit is zero, Lemma 4 gives $n=2t-1\le2\lfloor\log_2(b-1)\rfloor-1$, where $t$ is the least exponent with $M\mid b^t$ and $a/(b-q)=A/M$ in lowest terms. Small lengths must be checked separately. The decimal examples include 250 and 12500.

## P09. Single-middle-digit families

**Open:** Study the exact arithmetic and asymptotic behavior of the count of nontrivial constant-quotient families across bases.

**Known:** For a string $(ad^{n-2}c)_b$ to have the same quotient $q$ at every block length for all $n\ge3$, one needs $c=qa$ and $(b-q)d=(b-1)qa$. Nontrivial such families exist precisely for composite bases. An exact elementary counting formula is given in the research notes; asymptotic and distribution questions remain.

## P10. Relation with digit-cancellation sequences

**Open:** Extend the intersection result for decimal Reiner numbers and OEIS A245364 to arbitrary bases, where the analogous condition is $A_1B_{n-1}=B_1A_{n-1}$ with a nonzero last digit and $n\ge3$.

**Known:** For a Reiner number the additional equality reduces to $c=aq$. In base ten the intersection comprises repdigits and the three standard families of length at least three. Neither condition implies the other in general.

---

Further variants are welcome. For numerical claims please give the base and length ranges, exact definition, code version, and whether the range is exhaustive. For new theorems please distinguish proved infinite conclusions from finite experiments.
