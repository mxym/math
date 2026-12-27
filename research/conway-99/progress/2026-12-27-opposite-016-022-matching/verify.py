#!/usr/bin/env python3
"""Zhang, Yongxian. Opposite nonedge 016 graph: norm shifts and exact flag prices."""
from itertools import product
from math import comb
def main():
 def nn(m,d): # m lines of norm16, equal pair dot d; subtract station difference at roots
    return 16*m+2*comb(m,2)*d+42-28*m
 assert [nn(2,t) for t in (0,-2,2,4)]==[18,14,22,26]
 assert nn(3,2)==18 and 16-2-14==0
 assert 22+23-28==17<21 and 18+23-28<21
 for t in range(10):
    assert comb(t,2)-(t*t//4)==max(k*t-k*(k+1)for k in range(5))
 for a,b,c,d in product(range(3),repeat=4):
    if a+d-b-c!=2:continue
    k=b+c
    if k:assert a*d<=2*k
 assert {x for x in range(-8,9)if x%7==4}=={-3,4}
 assert (2*36-42)//2==15 and 2*4<15
 assert max(32-2*t for t in range(-4,5))==40<42
 print('PASS ordinary 0,-2,2,4 products, no +2 triangle, 10 Mantel tangents, two opposing-angle templates and the 022 inverse')
if __name__=='__main__':main()
