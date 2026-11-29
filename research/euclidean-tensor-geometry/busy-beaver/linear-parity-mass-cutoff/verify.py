#!/usr/bin/env python3
"""Literal whole-tape replay for the parity cutoff. Standard library only."""
from itertools import product

SOURCE = '1LC0RA_0LE0RD_1LB1RB_0RH0RB_0LH1RG_1LH1LG_1RA1RB_1LF1RZ'
T = {}
for i, row in enumerate(SOURCE.split('_')):
    for b in (0, 1):
        a, d, q = row[3*b:3*b+3]
        T[chr(65+i), b] = int(a), (1 if d == 'R' else -1), q


def verify(ok):
    if not ok:
        raise AssertionError('clock, state, or whole-tape mismatch')


def replay(marks, steps, q='A', h=0):
    s = set(marks)
    at = 0
    while at < steps and q != 'Z':
        w, d, q = T[q, int(h in s)]
        if w:
            s.add(h)
        else:
            s.discard(h)
        h += d
        at += 1
    return at, q, h, s


def bank(m, p, h=0):
    return set(range(h-p-m, h-p))


def suffix(word, h):
    return {i+h for i,b in enumerate(word) if b == '1'}


counts = [0, 0, 0, 0, 0]
tails = ['', '1', '00110', '111001', '01010111', '1000001']
for p,m,t in product(range(2,37,2), range(1,17), tails):
    s = suffix(t, 1)
    if p == 2:
        n, h = 7, 1
        out = bank(m+1,p,h) | s
    else:
        n, h = (2*p-1)*m+2, -m-2
        out = {-m-p-1, -1, 0} | s
    verify(replay(bank(m,p)|s,n) == (n,'A',h,out))
    counts[0] += 1

for p,m,t in product(range(3,38,2), range(1,17), tails):
    s = suffix(t, 1)
    initial = bank(m,p) | s
    end = initial | set(range(-p,-3)) | {-1,0}
    verify(len(end) == m+p-1+len(s))
    verify(replay(initial,p+3) == (p+2,'Z',-p,end))
    counts[1] += 1

for p,m,t in product(range(2,37,2), range(1,17), tails):
    s = suffix(t, 2)
    end = bank(m,p) | set(range(-p,-2)) | {0,1} | s
    verify(len(end) == m+p+len(s))
    verify(replay(bank(m,p)|{0}|s,p+5) == (p+4,'Z',-p,end))
    verify(replay(bank(m,p)|{0,1}|s,2) == (2,'A',2,bank(m,p)|s))
    counts[2] += 1


def call(rank,m):
    if rank == 0:
        return 7,m+1
    p = 2*rank+2
    n,out = (2*p-1)*m+4,1  # expansion and final two-step return
    for _ in range(m+1):
        d,out = call(rank-1,out)
        n += d
    return n,out


for p in [2,4,6,8]:
    for m in range(1,5):
        for t in tails:
            n,out = call(p//2-1,m)
            s = suffix(t,1)
            verify(replay(bank(m,p)|s,n) == (n,'A',1,bank(out,p,1)|s))
            counts[3] += 1

for n in [4,5,6,19,100,4096]:
    verify(replay([],n) == (n, 'F' if n%2 else 'H', -n,
                            {-1,0}|set(range(1-n,-3))))
    counts[4] += 1

print('PASS: even expansion / odd halt / 10 wrapper + 11 return / full calls / blank:',
      *counts)
