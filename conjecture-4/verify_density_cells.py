"""Exhaustive fixed finite residue tests, independent of the displayed witness."""
from math import gcd,prod
from fractions import Fraction as Q

def phi(n):
    return sum(gcd(j,n)==1 for j in range(1,n+1))

rg=(5,7,11,13,17,29,31,37,41,43)
n_cells=0
for r in rg:
    for d in (1,2,3,4,8):
        count=0
        for q in range(1,r):
            row=[]
            z=1
            for _ in range(r-1):
                row.append(z)
                z=z*q%r
            if len(set(row))<r-1:
                continue
            for p in range(1,r):
                count+=2*d*row.index(p)<r
        assert count==phi(r-1)*((r+2*d-1)//(2*d))
        n_cells+=1

# Independent CRT count in a toy two-modulus box of reduced residues.
r1,r2=5,7
M=r1*r2
A=[p for p in range(M) if gcd(p,M)==1]
miss=0
for p in A:
    for q in A:
        flags=[]
        for r in (r1,r2):
            orbit=[pow(q,e,r) for e in range(r-1)]
            flags.append(len(set(orbit))==r-1 and p%r in orbit[:(r+3)//4])
        miss+=not any(flags)
assert Q(miss,len(A)**2)==prod(1-Q(phi(r-1)*((r+3)//4),(r-1)**2) for r in (r1,r2))

cases=0
for mu in range(2,7):
    for d in range(max(2,mu-1),8):
        for p,q in ((3,5),(3,13),(5,7),(7,13),(11,13)):
            n=p**(mu-1)*q
            c=p**d+n//p
            for e in (1,2,3,4):
                x=q**e
                assert x**(d+1)+n-c*x>0
                cases+=1
            assert (1+n-c==0)==(p**(mu-2)*q==sum(p**j for j in range(d)))
print("PASS: exact local residue panels =",n_cells)
print("PASS: CRT failure cells =",miss,"of",len(A)**2)
print("PASS: third-gate positive-power comparisons =",cases)
