"""Exact multiplicity scan with the 4-c extension cap."""
from fractions import Fraction as F

def check():
    rhs=F(15000,36152)
    charge=[F(100*m,9800+1853*m) for m in range(1,5)]
    maxima=[]
    for c in range(5):
        cap=4-c
        best=c
        for k in range(76):
            for b in range(min(44,k)+1):
                for d in range(min(22,k-b)+1):
                    for e in range(min(14,k-b-d)+1):
                        sizes=(k-b-d-e,b,d,e)
                        if any(sizes[cap:]):
                            continue
                        S=b+2*d+3*e
                        if S>44-2*c:
                            continue
                        if 12*sizes[0]+6*b+4*d+3*e>54*(44-2*c-S):
                            continue
                        if sum(n*w for n,w in zip(sizes,charge))<=rhs:
                            best=max(best,c+k+S)
        maxima.append(best)
    assert maxima==[65,63,58,51,4]
    print(maxima)

if __name__=='__main__':
    check()
