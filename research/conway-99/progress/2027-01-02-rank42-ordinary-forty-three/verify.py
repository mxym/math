"""Exact determinant and positivity tests on all four labelled residue populations."""
from itertools import product
from math import comb, isqrt
from collections import Counter
def scan(n):
    cnt=Counter(); left=[]
    p=lambda x:14+2*x
    for a in range(n+1):
      for b in range(n+1-a):
        for c in range(n+1-a-b):
          d=n-a-b-c
          cnt['all']+=1
          L=p(a)*p(b)
          s=16*(a*p(b)+b*p(a)); t=16*(a*p(b)-b*p(a))
          X=p(c)*L-c*s; Y=p(d)*L-d*s
          D=X*Y-c*d*t*t
          assert D%L==0
          q=D//L
          if min(X,Y,D)<0:continue
          cnt['psd']+=1
          if not q:cnt['singular']+=1;continue
          if n==44 and q%9==0 and isqrt(q//9)**2==q//9:
              cnt['nine_square']+=1;left.append((a,b,c,d))
    assert cnt['all']==comb(n+3,3)
    return [cnt[k] for k in ('all','psd','singular','nine_square')],left
for n,expect in [(45,[17296,384,0,0]),(44,[16215,376,0,4])]:
    ans,left=scan(n); print(n,ans,left)
    assert ans==expect
    if n==44:assert sorted(left)==sorted([(0,0,2,42),(0,0,42,2),(2,42,0,0),(42,2,0,0)])
print('PASS: ordinary016 axes <=43 at Seidel rank 42, all palettes')
