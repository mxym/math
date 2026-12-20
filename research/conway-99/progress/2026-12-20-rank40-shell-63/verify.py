"""Exact three-value multiplicity scan; Python standard library."""
from fractions import Fraction as F

def bounds():
    right=F(15000,36152)
    charge=[F(100*m,9800+1853*m) for m in (1,2,3)]
    maxima=[]
    for c in range(4):
        cap=3-c
        best=c
        for k in range(76):
            for two in range(min(k,44)+1):
                for three in range(min(k-two,22)+1):
                    sizes=(k-two-three,two,three)
                    if any(sizes[cap:]):
                        continue
                    S=two+2*three
                    if S>44-2*c:
                        continue
                    if 12*sizes[0]+6*two+4*three>54*(44-2*c-S):
                        continue
                    if sum(n*w for n,w in zip(sizes,charge))<=right:
                        best=max(best,c+k+S)
        maxima.append(best)
    assert maxima==[63,57,50,3]
    print(maxima)

if __name__=='__main__':
    bounds()
