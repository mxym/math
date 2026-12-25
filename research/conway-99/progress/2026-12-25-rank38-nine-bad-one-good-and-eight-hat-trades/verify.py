"""Replay exact source ledgers using the six named published predecessor paths."""
from pathlib import Path
from functools import cache
from itertools import product,combinations
from hashlib import sha256
from importlib import util
from math import comb
import sys
assert __debug__
def imp(name,p,sha=None):
 if sha:assert sha256(p.read_bytes()).hexdigest()==sha
 s=util.spec_from_file_location(name,p);m=util.module_from_spec(s);s.loader.exec_module(m);return m
def main():
 assert len(sys.argv)==8
 circle,physical,comp,anchors,old,partners,charged=map(Path,sys.argv[1:])
 sys.argv[1:]=list(map(str,(circle,physical,comp)))
 ac=imp('axes',anchors,'fef512cacc9ea3a4e45eaf1e903485084254424fcb2e8e59a04245af1365c9e0')
 m=13;u=21;assert ac.T(m,3)>u
 n4=0
 for d,p,c,h in ac.fr.cases4(m,u):
  nodes,s=ac.four(m,u,d,p,c,h);n4+=nodes;assert not s
 assert n4==17 and not list(ac.fb.cases(m,u))
 c13=ac.run6(m,u);assert len(c13)==9
 c15=ac.charts(15,33);assert len(c15)==122
 def chart(C,n,s,cap):
  out=[]
  for v in C:
   G=[[ac.w(x,y)for x in v]for y in v];W=sum(sum(row[:i])for i,row in enumerate(G))
   E=[sum(1<<i for i,q in enumerate(row)if i!=j and q>=3)for j,row in enumerate(G)]
   @cache
   def match(mask):
    if not mask:return 0
    a=mask&-mask;i=a.bit_length()-1;rest=a^mask;j=rest&E[i]
    t=match(rest)
    while j:
     b=j&-j;j^=b;t=max(t,1+match(rest^b))
    return t
   p=min(s,match(2**n-1));out.append(W-7*(s+p))
  return min(out),min(min(out),cap+1-14*s)
 assert chart(c13,13,3,21)==(-9,-20)
 assert chart(c15,15,4,33)==(-16,-22)
 sys.argv[1:]=list(map(str,(partners,charged)))
 pre=imp('ninegood',old,'9f2193d93c2988209eab8afddc6c2e8fadeb46d7895ae67a8a2034a18646d906')
 A=pre.A;A.hat=cache(A.hat)
 assert (A.L(13,8),A.L(15,8))==(-21,-23)
 R=pre.table()
 # Even if a retained state entry stored the former largest b, smaller b at
 # the same key must still be kept. No monotonicity of 'fail' is assumed.
 R=[(t,k,h,c,b)for t,k,h,c,cap in R for b in range(cap+1) if not(b==9 and t>=7) and not(b==8 and (t,k,h)in((10,3,3),(11,4,4)))]
 for a,d,c,K in ((1,2,3,30),(1,3,5,43),(1,4,7,57),(2,3,4,49),(3,4,5,68)):
  assert a+c==2*d and max(a*(t+k)+c*b-d*k for t,k,h,cc,b in R)==K
  print(d,'N >=',a,'m +',c,'b -',K,'; global intercept',K*4158)
 # Explicit 11-field Gram and charge. Rows: S11,D_P,d_h,d_j,1; offdiag S11 actual sign-field.
 t=11;i,j=5,4
 G=((18*t*t+19*t,26*t,7*i-t,7*j-t,-33*t),(26*t,50,-10,-10,-22),(7*i-t,-10,23,2,-11),(7*j-t,-10,2,23,-11),(-33*t,-22,-11,-11,99))
 v=(1,-6,-3,-2,2);assert sum(v[a]*v[b]*G[a][b]for a,b in product(range(5),repeat=2))==-42
 assert 3*t-12-3-2-18==-2 and (-42-28)//2==-35
 print('PASS all-rank38 nine/four and eight-source finite matching end layers; 9/4 source implies N>=m+b-15 at the original root.')
if __name__=='__main__':main()
