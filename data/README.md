# Data dictionary

All counts exclude trivial repdigits. All files are CSV with one header row. No approximate real arithmetic is used.

## periods-b2-100.csv

99 rows, one for each base 2 through 100. Copied from the manuscript's verified computational supplement.

- `base`: numeral base.
- `least_period`: eventual least period P(b) of the nontrivial count.
- `start_length`: least length S(b) at which that period begins.
- `mean_nontrivial_count`: exact rational mean of the eventual count (e.g. `3/2`).
- `family_count`: number of nontrivial eventual families, not the mean or the count at one length.

Theorem 9 and the orbit criterion establish the eventual tail; the enumerator checks all initial lengths below 2b+2. The start is determined by the last disagreement with the eventual pattern.

## families-b2-100.csv

1,383 rows, one for each nontrivial eventual family in bases 2–100. The absence of rows for a base with zero eventual families is intentional.

- `base,a,q,c,D`: base, first digit, longest-block quotient, last digit, and modulus D=b-q.
- `period`: the least orbit period T.
- `residue`: s in 0,...,T-1; allowed lengths satisfy n mod T = s.
- `orbit_h1_to_hT`: space-separated integer states, starting at h_1 (not h_0); zero residues represented by D.
- `guaranteed_from_length`: 2b+2, the uniform sufficient threshold in Theorem 9, **not** the earliest valid length of the family or the starting length of the total count.
- `sample_length`: the first length at or above the guaranteed threshold in the allowed residue class.
- `sample_digits`: space-separated individual base-b digits of the sample, each written as a decimal integer. This notation also works above base 36.

Reconstruct any guaranteed term with N=(a*b**n-q*c)//D, using a divisibility check before integer division. Each exported sample is checked at every block length, including the shorter blocks. Some families also occur at earlier lengths; this table does not claim to decide those earlier occurrences.

## decimal-reiner-numbers.csv

33 nontrivial decimal numbers of length two through five. Columns `length` and `number`. For length six and beyond the exact three families are described in Theorem 5 and the main README.

## Reproduction

From the repository root, run `python3 code/Reiner-RMM-check.py` to regenerate the original summary file in `code/` and `python3 code/export_data.py` to regenerate the family and decimal files and compare family counts, least periods and rational means with the summary. The summary data can be regenerated without the export script; do not treat a finite sample alone as an infinite proof.
