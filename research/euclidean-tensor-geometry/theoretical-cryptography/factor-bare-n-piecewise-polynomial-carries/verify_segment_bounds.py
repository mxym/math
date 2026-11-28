"""Finite backwards-Newton checks for raw nonnegative polynomial strings."""
from itertools import product
from math import comb

def newton_samples(values):
    row=list(values)
    out=[]
    while row:
        out.append(row[0])
        row=[b-a for a,b in zip(row,row[1:])]
    return out

def value(v,b):
    t=0
    for w in reversed(v):
        t=t*b+w
    return t

def standard_digits(n,b):
    o=[]
    while n:
        n,m=divmod(n,b)
        o.append(m)
    return o

nraw=nseg=nfits=0
for b in (2,3,5):
    for input_len in range(1,6):
        for W in product(range(b+1),repeat=input_len):
            n=value(W,b)
            if not n or not W[-1]:
                continue
            ds=standard_digits(n,b)
            L=len(ds)
            raw=list(W)+[0]*(L-input_len)
            assert len(raw)==L
            # Recover canonical carries independently from the prefix difference.
            k=[]
            for j in range(L):
                diff=value(raw[:j+1],b)-value(ds[:j+1],b)
                assert diff>=0 and diff%b**(j+1)==0
                k.append(diff//b**(j+1))
            assert k[-1]==0
            nraw+=1
            for lo in range(L):
                for hi in range(lo,L):
                    rev=k[lo:hi+1][::-1]
                    after=k[hi+1] if hi+1<L else 0
                    nseg+=1
                    for D in range(3):
                        coeff=newton_samples(rev[:D+1])
                        reconstructed=[sum(c*comb(i,j) for j,c in enumerate(coeff))
                                       for i in range(len(rev))]
                        if reconstructed!=rev:
                            continue
                        U=1+b**(D+1)*sum(2**a for a in range(D+1))
                        assert 1+max(rev)<=U*L**D*(after+1)
                        nfits+=1
print("PASS: exact prefix carries for",nraw,"raw strings;",nseg,"intervals")
print("PASS: backward Newton height lemma fits =",nfits)
