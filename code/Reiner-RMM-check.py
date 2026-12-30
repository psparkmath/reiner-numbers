"""Exact computational supplement to the Reiner-number manuscript.

Requires Python 3.9 or later; uses only the standard library. Run without -O
so that assertions remain enabled. The program checks the displayed tables,
the worked orbit and base-60 examples, and the construction in Theorem 10.

Running this file prints the checks and writes Reiner-RMM-periods.csv next
to the script. The proofs in Theorems 5, 9 and 10 justify the infinite-range
conclusions; the finite comparisons here do not replace those proofs.
"""

import csv
from fractions import Fraction
from math import lcm
from pathlib import Path


def numbers(b, n, tests=None):
    """Enumerate nontrivial examples using Proposition 2 and exact division.

    If tests is given, inspect that many longest blocks only; otherwise use
    every block required by the definition. This optional mode can be used to inspect partial block tests.
    """
    p = [b**j for j in range(n + 1)]
    out = set()
    for q in range(2, b):
        D = b - q
        for a in range(1, (b - 1) // q + 1):
            for c in range((a * p[n - 1]) % D, b, D):
                N, rem = divmod(a * p[n] - q * c, D)
                if rem or N // p[n - 1] != a or N % b != c:
                    continue
                if all((v := N % p[k]) > 0 and v % (N // p[n - k]) == 0
                       for k in range(n - (n // 2 if tests is None else tests), n)):
                    out.add(N)
    return sorted(out)


def digits(N, b):
    """Format a number in bases up to 36 (used here only for small bases)."""
    s = ''
    alphabet = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    while N:
        N, r = divmod(N, b)
        s = alphabet[r] + s
    return s or '0'


def families(b):
    """Return all accepted tuples (a,q,c,T,s) from the orbit criterion.

    A tuple contributes one example at sufficiently large lengths n == s
    modulo T. The theorem guarantees completeness for n >= 2*b + 2.
    """
    out = []
    for q in range(2, b):
        D = b - q
        for a in range(1, D // q + 1):
            h = a * q
            seq, seen = [], set()
            while h not in seen:
                seq.append(h)
                seen.add(h)
                h = (b * h - 1) % D + 1
            if h != seq[0] or any(h % a for h in seq):
                continue
            T = len(seq)
            for s in range(T):
                c = seq[(s - 2) % T]
                if all(h * seq[(s - j - 1) % T] == a * q * c
                       for j, h in enumerate(seq, 1)):
                    out.append((a, q, c, T, s))
    return out


def tail(b, n, F):
    return sorted((a * b**n - q * c) // (b - q)
                  for a, q, c, T, s in F if n % T == s)


def decimal_expected(n):
    return sorted([
        int('1' + '6' * (n - 2) + '4'),
        int('1' + '9' * (n - 2) + '5'),
        int('4' + '9' * (n - 2) + '8'),
    ] + {4: [1248], 5: [12500, 14284]}.get(n, []))


TABLE_4 = {
    2: [0, 0, 0, 0, 0, 0, 0], 3: [1, 0, 0, 0, 0, 0, 0],
    4: [2, 1, 1, 1, 1, 1, 1], 5: [4, 2, 0, 1, 0, 1, 0],
    6: [5, 4, 2, 2, 2, 2, 2], 7: [8, 4, 0, 2, 0, 1, 0],
    8: [9, 5, 2, 4, 2, 4, 2], 9: [12, 8, 3, 4, 2, 3, 3],
    10: [14, 10, 4, 5, 3, 3, 3], 11: [17, 12, 2, 4, 0, 5, 0],
    12: [18, 16, 5, 4, 4, 4, 4], 13: [23, 15, 1, 3, 0, 2, 0],
    14: [24, 17, 3, 7, 2, 6, 2], 15: [27, 18, 5, 8, 4, 8, 4],
    16: [30, 22, 7, 8, 6, 7, 8], 17: [34, 25, 2, 8, 0, 5, 0],
}
TABLE_3 = {
    2: ['', ''], 3: ['', ''], 4: ['1332', '13332'],
    5: ['', '13131'], 6: ['1553,2554', '15553,25554'],
    7: ['', '12536,15151'], 8: ['1774,3776', '12524,17774,25252,37776'],
    9: ['1248,1443,2886', '12512,14443,17171,28886'],
    10: ['1248,1664,1995,4998', '12500,14284,16664,19995,49998'],
}
TABLE_2 = {
    2: [12, 13, 14, 15, 16, 17, 18, 19, 24, 26, 28, 36, 39, 48],
    3: [124, 139, 142, 164, 195, 248, 250, 284, 374, 498],
    4: [1248, 1664, 1995, 4998],
    5: [12500, 14284, 16664, 19995, 49998],
}
# Table 1: eight possible (a,q) pairs, first residue states and possible
# positive final digits at lengths 4 and 5. None denotes no possible digit.
TABLE_1 = {
    (1,2): ([2,4,8,8,8,8],8,None),
    (2,2): ([4,8,8,8,8,8],None,None),
    (3,2): ([6,4,8,8,8,8],None,None),
    (4,2): ([8,8,8,8,8,8],8,8),
    (1,3): ([3,2,6,4,5,1],None,4),
    (2,3): ([6,4,5,1,3,2],None,None),
    (1,4): ([4,4,4,4,4,4],4,4),
    (1,5): ([5,5,5,5,5,5],5,5),
}


def check_residue_table():
    pairs = {(a,q) for q in range(2,10)
             for a in range(1,(10-q)//q+1)}
    assert pairs == set(TABLE_1)
    for (a,q),(expected,c4,c5) in TABLE_1.items():
        D = 10-q
        h = [(a*10**j-1)%D+1 for j in range(1,13)]
        assert h[:6] == expected
        # Verify the repeating parts as well as the displayed initial states.
        if q == 3:
            assert h[:6] == h[6:]
        else:
            assert h[2:] == [h[2]]*10
        def last_digit(n):
            v,rem = divmod(h[1]*h[n-3],a*q)
            return v if h[1]%a == 0 and rem == 0 and 1 <= v <= 9 else None
        assert (last_digit(4),last_digit(5)) == (c4,c5)
    print('Table 1: eight residue sequences and all short-length final digits verified.')


def check_tables_and_examples():
    for b in range(2, 18):
        F = families(b)
        counts = [len(numbers(b, n)) for n in range(2, 9)]
        strings = [','.join(digits(N, b) for N in numbers(b, n)) for n in (4, 5)]
        assert counts == TABLE_4[b], (b, counts)
        if b in TABLE_3:
            assert strings == TABLE_3[b], (b, strings)
        print('small base', b, counts, strings)
        for n in range(2 * b + 2, 3 * b + 1):
            assert numbers(b, n) == tail(b, n, F), (b, n)
    print('Tables 3 and 4: all displayed strings and counts verified.')

    check_residue_table()
    # Optional partial-test example in the appendix.
    assert numbers(10,9,3) == sorted(decimal_expected(9)+[142857142])
    assert numbers(10,9) == decimal_expected(9)
    assert families(10) == [(4, 2, 8, 1, 0), (1, 4, 4, 1, 0), (1, 5, 5, 1, 0)]
    for n in range(4, 31):
        assert numbers(10, n) == decimal_expected(n)
    for n in range(2, 6):
        assert numbers(10, n) == TABLE_2[n]
        print('decimal', n, TABLE_2[n])

    formulas = {
        5: lambda n: n % 2,
        9: lambda n: 2 + n % 2 + (n % 3 == 2),
        10: lambda n: 3,
        16: lambda n: 6 + (n % 3 == 1) + 2 * (n % 3 == 2),
        60: lambda n: 11,
    }
    for b, start in [(5, 4), (9, 5), (10, 6), (16, 4), (60, 10)]:
        F = families(b)
        print('families', b, F)
        for n in range(start, 3 * b + 1):
            actual = numbers(b, n)
            count = sum(n % T == s for a, q, c, T, s in F)
            assert count == formulas[b](n), (b, n, 'formula')
            assert len(actual) == count, (b, n, 'count')
            if n >= 2 * b + 2:
                assert actual == tail(b, n, F), (b, n, 'set')
    print('Table 5: formulas and stated starting lengths verified.')

    # Worked example: h_j = 2,4,1 with indices interpreted modulo 3.
    seq = [2, 4, 1]
    assert [(9 * h - 1) % 7 + 1 for h in seq] == [4, 1, 2]
    assert all(h * seq[(2 - j - 1) % 3] == 4 for j, h in enumerate(seq, 1))
    assert (1, 2, 2, 3, 2) in families(9)
    for n, word in [(2, '12'), (5, '12512'), (8, '12512512')]:
        N, rem = divmod(9**n - 4, 7)
        assert rem == 0 and digits(N, 9) == word
        assert all(N % 9**k > 0 and (N % 9**k) % (N // 9**(n-k)) == 0
                   for k in range(1, n))
    print('Base-9 orbit and its three displayed digit strings verified.')

    # The ten constant families are indexed by the proper divisors of 60.
    divisors = [2, 3, 4, 5, 6, 10, 12, 15, 20, 30]
    F60 = families(60)
    constants = [f for f in F60 if f[3] == 1]
    assert constants == [(60 // q - 1, q, 60 - q, 1, 0) for q in divisors]
    assert sorted(f for f in F60 if f[3] != 1) == [
        (2, 4, 32, 3, 0), (4, 4, 16, 3, 2), (8, 4, 8, 3, 1)]
    print('Base-60 explanation: ten constant families and three period-3 families verified.')
    assert len(numbers(60,9)) == 12
    assert all(len(numbers(60,n)) == 11 for n in range(10,122))
    print('Base-60 transition: 12 at length 9 and 11 at every length 10 through 121.')
    # Exceptional nine-digit example described in the Korean commentary.
    word = [2,4,8,16,33,6,12,24,48]
    N = 0
    for d in word:
        N = 60*N+d
    assert N in numbers(60,9) and N not in tail(60,9,F60)
    assert all(N%60**k == r*(N//60**(9-k))
               for k,r in enumerate([24,12,6,3,16,8,4,2],1))

    # Theorem 8 (formerly Theorem 7): independent digit construction.
    block_checks = 0
    for ell in range(2,21):
        b,D,K = 2**ell+1,2**ell-1,2**(ell-1)
        W = [2**i for i in range(ell-1)]+[K+1]
        for n in range(2,101):
            if n%ell != ell-1:
                continue
            N = 0
            for i in range(n):
                N = b*N+W[i%ell]
            assert D*N == b**n-K and b**(n-1) <= N < b**n
            for k in range(1,n):
                A,B = N//b**(n-k),N%b**k
                v = 2**(k%ell)
                assert D*A == b**k-v and B == (K//v)*A and B > 0
                block_checks += 1
    print('Theorem 8: all',block_checks,'block checks verified.')

    # Theorem 10: independent digit construction and every block quotient.
    for m in range(2, 101):
        b, n = 2**(m+2)-3, 2*m+1
        word = [2**i for i in range(1,m+1)] + [2**(m+1)+1] + [5*2**i for i in range(m)]
        N = 0
        for digit in word:
            assert 0 <= digit < b
            N = b*N + digit
        assert b**(n-1) <= N < b**n
        assert N*(b-2) == 2*b**n-5*2**m
        for k in range(1,n):
            A, B = N//b**(n-k), N%b**k
            assert B > 0
            if k == m:
                assert 2*B == 5*A and B % A != 0
            elif k < m:
                assert B == 5*2**(m-k-1)*A
            else:
                assert B == 2**(n-k)*A
    print('Theorem 10: all block quotients verified for m=2,...,100.')
    print('All manuscript checks passed.')


def write_period_table():
    """Write exact eventual periods, starts, means, and family counts."""
    target = Path(__file__).parent / 'Reiner-RMM-periods.csv'
    with target.open('w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['base', 'least_period', 'start_length',
                         'mean_nontrivial_count', 'family_count'])
        for b in range(2, 101):
            F = families(b)
            L = lcm(*(f[3] for f in F)) if F else 1
            cycle = [sum(n % T == s for a, q, c, T, s in F) for n in range(L)]
            P = next(d for d in range(1, L + 1) if L % d == 0 and
                     all(cycle[j] == cycle[j % d] for j in range(L)))
            S = 2
            for n in range(2, 2 * b + 2):
                if len(numbers(b, n)) != cycle[n % L]:
                    S = n + 1
            writer.writerow([b, P, S, str(Fraction(sum(cycle), L)), len(F)])
    print('Supplementary period table generated:', target.name)


if __name__ == '__main__':
    check_tables_and_examples()
    write_period_table()
