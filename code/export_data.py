"""Export exact family and decimal data using the manuscript's enumerator.

Python 3.9+; standard library only. Run from any working directory.
Theorem 9 guarantees the family criterion for n >= 2*b+2.
"""
import csv
import importlib.util
from pathlib import Path
from math import lcm
from fractions import Fraction

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / 'data'
spec = importlib.util.spec_from_file_location('reiner', HERE / 'Reiner-RMM-check.py')
reiner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(reiner)


def digit_list(N, b):
    out = []
    while N:
        N, digit = divmod(N, b)
        out.append(digit)
    return out[::-1]


def main():
    DATA.mkdir(exist_ok=True)
    total = 0
    with (DATA / 'families-b2-100.csv').open('w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['base','a','q','c','D','period','residue','orbit_h1_to_hT',
                    'guaranteed_from_length','sample_length','sample_digits'])
        for b in range(2, 101):
            for a,q,c,T,s in reiner.families(b):
                D = b-q
                h = [(a*pow(b,j,D)-1)%D+1 for j in range(1,T+1)]
                assert h[0] == a*q and len(set(h)) == T
                assert (b*h[-1]-1)%D+1 == h[0]
                assert all(hj%a==0 and hj*h[(s-j-1)%T]==a*q*c
                           for j,hj in enumerate(h,1))
                lower = 2*b+2
                n = lower + (s-lower)%T
                N, rem = divmod(a*b**n-q*c,D)
                assert rem == 0
                digits = digit_list(N,b)
                assert len(digits)==n and digits[0]==a and digits[-1]==c
                assert all(N%b**k>0 and (N%b**k)%(N//b**(n-k))==0
                           for k in range(1,n))
                w.writerow([b,a,q,c,D,T,s,' '.join(map(str,h)),lower,n,
                            ' '.join(map(str,digits))])
                total += 1
    with (DATA / 'decimal-reiner-numbers.csv').open('w', newline='') as f:
        w=csv.writer(f); w.writerow(['length','number'])
        for n in range(2,6):
            for N in reiner.numbers(10,n): w.writerow([n,N])
    # Cross-check the published summary against the exported families.
    with (DATA/'periods-b2-100.csv').open(newline='') as f:
        rows=list(csv.DictReader(f))
    assert [int(r['base']) for r in rows]==list(range(2,101))
    for row in rows:
        b=int(row['base']); F=reiner.families(b)
        L=lcm(*(f[3] for f in F)) if F else 1
        cycle=[sum(n%T==s for a,q,c,T,s in F) for n in range(L)]
        P=next(d for d in range(1,L+1) if L%d==0 and
               all(cycle[j]==cycle[j%d] for j in range(L)))
        assert int(row['family_count'])==len(F)
        assert int(row['least_period'])==P
        assert Fraction(row['mean_nontrivial_count'])==Fraction(sum(cycle),L)
    print(f'Exported and checked {total} eventual families and 33 decimal examples.')

if __name__=='__main__':
    main()
