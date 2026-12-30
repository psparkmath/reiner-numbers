# Research notes beyond the manuscript

A typeset [PDF version](docs/Research-Notes.pdf) is also available.

These notes are intended to facilitate new work. They are not an additional refereed paper. Claims marked *elementary deduction* follow from the manuscript by the displayed reasoning; observations are limited to the stated data; preliminary directions are not asserted as established theorems.

## 1. Elementary deductions from the orbit criterion

An eventual family has $D=b-q$, least positive residues $h_j\equiv ab^j\pmod D$ (zero represented by $D$), and $h_jh_{s-j}=aqc$ on its pure cycle. Also $h_j/a$ is a positive integer and $c=h_{s-1}$. Its value is $N=(ab^n-qc)/(b-q)$ at lengths $n\equiv s\pmod T$. The general criterion guarantees all such families and no others at lengths $n\ge2b+2$.

### Counting and Fourier components (elementary deduction)

If $\mathcal F_b$ denotes the set of nontrivial eventual families, then for sufficiently large $n$, using the Iverson bracket $[E]$ (1 if $E$ is true, 0 otherwise),

```math
R_b^*(n)=\sum_{f\in\mathcal F_b}[n\equiv s_f\pmod{T_f}],\qquad
\mu_b=\sum_{f\in\mathcal F_b}1/T_f.
```

Let $Q$ be the least common multiple of their periods (1 for an empty set). Expanding the Iverson brackets in the $Q$-point discrete Fourier transform shows that for each divisor $d>1$ of $Q$ the Fourier coefficient of the character $n\mapsto e^{2\pi i n/d}$ is

```math
C_d=\sum_{f:d\mid T_f}\frac{e^{-2\pi i s_f/d}}{T_f}.
```

The least period is the least common multiple of the orders $d$ with $C_d\ne0$ (1 if none). Indeed a shift by $p$ fixes the sequence exactly when every nonzero Fourier component has order dividing $p$. Rational coefficients ensure that vanishing at one primitive $d$-th root is equivalent to vanishing at all its conjugates.

An exact test uses $G_d(x)=\sum_{f:d\mid T_f}x^{(-s_f\bmod d)}/T_f$. Then $C_d=0$ iff the cyclotomic polynomial $\Phi_d$ divides $G_d$ over the rationals. This avoids floating-point cancellation tests.

### Bound on an individual family period (elementary deduction)

Let $r_j=h_j/a$. The identity $r_jr_{s-j}=qc/a=M$ makes $M$ a positive integer and each $r_j$ a divisor of $M$. States in a minimal pure cycle are distinct, so $T\le\tau(M)$, where $\tau$ is the positive divisor-counting function. Since $c\le D$, $M\le q(b-q)/a\le b^2/4$. Thus $T\le\max_{1\le u\le b^2/4}\tau(u)$. This bounds individual periods, not necessarily their least common multiple or the period of the total count.

### Constant-quotient family count (elementary deduction)

For $q=1,\dots,b-1$, the digit conditions for a constant quotient are $c=qa$ and $(b-q)d=(b-1)qa$. Thus $a\le (b-q)/q$ and $(b-q)\mid (b-1)qa$. Put $g=\gcd(b-q,(b-1)q)$. The possible positive $a$ are multiples of $(b-q)/g$, so their count is $\lfloor g/q\rfloor$. The number of nontrivial constant-quotient families is consequently

```math
\sum_{q=2}^{b-1}\left\lfloor\frac{\gcd(b-q,(b-1)q)}q\right\rfloor.
```

The $q=1$ term would add the $b-1$ repdigit families. This count concerns the constant-quotient construction, not every eventual family.

### Language and generating function (elementary deduction)

Eventual periodicity implies that the ordinary generating function for $R_b^*(n)$ is rational: sum a finite initial polynomial and finitely many geometric series. For each fixed base, the set of Reiner digit strings is a regular language: outside the finite initial range, a finite union of family conditions requires a length congruence and the fixed linear relation $DN+qc=ab^n$. Reading digits from the right, fixed multiplication and addition use finitely many carry states. Checking the length congruence, the end digits, and reversing the reading direction preserve regularity. This is a structural interpretation, not a claim that a minimal automaton has been constructed.

## 2. Computational observations (bases 2–100)

The datasets in `data/` determine the eventual families and counting periods for each listed base, using the manuscript's exact criterion. In particular, comparison of the least common multiple of the family periods with the least period of the count reveals period cancellation. Consult `periods-b2-100.csv` and `families-b2-100.csv` rather than interpreting finite samples of digit lengths as a proof of eventual behavior. Base 60 is a proved and reproducible example explained in the manuscript.

## 3. Preliminary direction: improving length thresholds

For positive last digit, the integrality identity in Lemma 3 says $r_j\mid qc$ for the tested long blocks, and $h_j=ar_j$. This may reduce the number of possible states below the bound $D=b-q$. A repetition among these states forces the later orbit to cycle. One possible approach to improving the linear threshold in Theorem 9 is to replace the uniform bound on the number of states by a divisor-count bound, then verify all boundary cases, the first-state argument, zero-ending numbers, and the converse construction. The stronger uniform threshold is not part of the submission manuscript and is left here as a direction requiring further checking. The logarithmic question remains open in these materials.

## 4. Pitfalls

- A family with large period is not enough to prove that the total counting period is large.
- An exceptional individual number need not change the total count at its length.
- A finite test of successive lengths is not in itself an eventual classification.
- An equality of extreme ratios need not imply Reiner divisibility at intermediate lengths.
- Positivity in the definition cannot be silently extended to short blocks in every finite example.

See [known counterexamples](docs/Known-Counterexamples.md) for explicit witnesses.
