#!/usr/bin/env python3
"""Zhang, Yongxian. Check the scalar profiles in the physical angular conservation."""
from collections import Counter
def raw125(a,k):
    # Fix an acutely oriented second 016; p ranges over its 16 nonzero sites.
    signs=[1]*(a+k)+[-1]*k+[0]*(16-a-2*k)
    assert len(signs)==16 and sum(signs)==a
    return Counter(abs(7*z-a)for z in signs)
def main():
    tested=0
    for a in range(9):  # distinct 016 lines: |dot| <=8; also test impossible values
        for k in range(1+(16-a)//2):
            h=raw125(a,k)
            assert h[9]==(k if a==2 else 0)
            assert sum(h.values())==16
            tested+=1
    assert raw125(16,0)=={9:16}             # self
    for s in (-1,0,1):
        for b in range(-6,7):
            assert (abs(7*s+b)==7)==(s!=0 and b==0)
    for t in (-9,-7,7,9):
        target=t-(16 if t>0 else -16)
        assert abs(target)==(9 if abs(t)==7 else 7)
        assert target-(16 if target>0 else -16)==t
    assert 25+23-2*(7*3+2)==2 and 23+23-2*(7*3+2)==0
    assert 25+23+2*(-7*2+2)==24 and 23+23+2*(-7*2+2)==22
    assert 25+2*23+2*2-4*(7*2+2)==11<21
    assert 23+2*23+2*2-4*(7*2+2)==9<21
    assert 25+23-2*(7*2+2)==16 and 23+23-2*(7*2+2)==14
    # Cheap full spectrum after the physical support restrictions.
    cols={(0,0):{0:16},(1,0):{1:15,6:1},(2,0):{2:14,5:2},
          (4,0):{4:12,3:4},(16,0):{9:16}}
    for (a,k),want in cols.items(): assert raw125(a,k)==want
    for a in (0,2):
        for k in range(1+(16-a)//2):
            exp=Counter(cols[(a,0)])
            exp[a]-=2*k;exp[abs(7-a)]+=k;exp[7+a]+=k
            assert raw125(a,k)==+exp
    print('PASS:',tested,'distinct-line (absolute angle, opposing-site) templates; self, 39 Fano cases, norm floors and full no-125 shelf.')
if __name__=='__main__': main()
