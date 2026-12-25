"""Integer proof of the 15-source bad-price; original three source paths plus anchors.py."""
from pathlib import Path
from functools import cache
from itertools import combinations,product
from collections import Counter
from math import comb
from hashlib import sha256
from importlib import util
import sys
assert __debug__
p=Path(sys.argv[4])
assert sha256(p.read_bytes()).hexdigest()=='fef512cacc9ea3a4e45eaf1e903485084254424fcb2e8e59a04245af1365c9e0'
spec=util.spec_from_file_location('anchors',p);A=util.module_from_spec(spec);spec.loader.exec_module(A)
def charts(m,u):
 out=set()
 for d,p,c,h in A.fr.cases4(m,u):
  nodes,X=A.four(m,u,d,p,c,h)
  for v,left in X:
   r=list(v)
   for j,n in enumerate(d):r +=[tuple(2*int(z==j)for z in range(6))]*(n+1)
   out.add(tuple(sorted(r)))
 C=list(out)+A.frames5(m,u)+A.run6(m,u)
 print('charts',m,u,len(out),len(C),flush=True)
 return C
def check_vsmall(n,s,lim,p):
 # Entries belonging to the e early disjoint edges (including possible genuine Fanos)
 # cost at least two; zero-graph with orthogonality number <=3 is K4-free.
 for e in range(s+1):
  Wmax=lim+7*(s+e)
  if A.T(n,3)+e>Wmax:continue
  # Kang--Pikhurko nontripartite threshold, using these extra nonzero weights.
  assert comb(n,2)-Wmax+e>comb(n,2)-A.T(n,3)-n//3+1
  for a in range(n+1):
   for b in range(n-a+1):
    parts=a,b,n-a-b;z=sum(comb(c,2)for c in parts)
    if z>Wmax:continue
    assert sum(c-int(c>0 and c%7==6)for c in parts)-2*(Wmax-z)>6
def sweep(m,s,C,limit):
 from collections import Counter
 phases=Counter();final=0
 for v in C:
  G={(i,j):A.w(v[i],v[j])for i,j in combinations(range(m),2)}
  W=sum(G.values());edges=list(G)
  if W>limit+14*s:continue
  row=[sum(G[min(i,j),max(i,j)]for j in range(m)if j!=i)for i in range(m)]
  early=[e for e in edges if G[e]>=3 or(G[e]==2 and v[e[0]]!=v[e[1]])]
  # Enumerate exactly which edges are early. Some of the others may also be
  # residue-eligible but use the longer physical distance; do not delete them.
  for h in range(s+1):
   L=W-7*(s+h)
   if L>limit:continue
   for M in combinations(early,h):
    ends={i for e in M for i in e}
    if len(ends)!=2*h:continue
    for Z in combinations([e for e in edges if not ends.intersection(e)],s-h):
     if len({i for e in Z for i in e})!=2*(s-h):continue
     deg=row[:]
     for E,h2 in ((M,14),(Z,7)):
      for i,j in E:deg[i]-=h2;deg[j]-=h2
     phases[L]+=1
     if m in (12,13,14):assert False,("admissible low-edge family",m,L)
     if s==3:
      assert (W,L,h)==(33,-9,3)
      assert all(deg[i]==4 for i in range(m)if i not in ends)
      continue
     # Six bad on 15 sources: L>0 forces hats 3+3, all admissible cases
     # have L>0 (independently checked below). A real good has l>=L-3
     # and a real bad has l<=4-L. Keep every possible six-bad labeling.
     assert L>0
     must=[i for i in range(m)if deg[i]<L-3];may={i for i in range(m)if deg[i]<=4-L}
     if not set(must)<=may or len(must)>6 or len(may)<6:continue
     for extra in combinations(may-set(must),6-len(must)):
      bad=set(extra)|set(must);ends2=ends|{i for e in Z for i in e}
      final+=1;sing=sorted(bad-ends2)
      assert (W,L,len(sing),deg[sing[0]],deg[sing[1]])==(30,2,2,2,2)
      a,b=sing;assert G[a,b]==2 and v[a]==v[b] and 19+G[a,b]==21
 assert (m,s,phases,final) in ((12,3,{},0),(13,2,{},0),(14,4,{},0),(15,3,{-9:2},0),(15,2,{6:107,5:13,4:3,2:1},1)),(m,s,phases,final)
 print('all signed reductions',m,s,phases,final,flush=True)
def sq(t,i,j,a,b,c,d):
 return (18*t*t+19*t+50*a*a+23*(b*b+c*c)+4*b*c+99*d*d-20*a*(b+c)-44*a*d-22*(b+c)*d+2*(26*t*a+(-t+7*i)*b+(-t+7*j)*c-33*t*d),
 3*t+2*a+b+c-9*d, t+3*a-b-c+d, -t+i-2*a+3*b+d,-t+j-2*a+3*c+d)
def global_support():
 if len(sys.argv)<8:return
 q,r,z=map(Path,sys.argv[5:8]);sys.argv[1:]=list(map(str,(r,z)))
 assert sha256(q.read_bytes()).hexdigest()=='9f2193d93c2988209eab8afddc6c2e8fadeb46d7895ae67a8a2034a18646d906'
 sp=util.spec_from_file_location('ninegood',q);a=util.module_from_spec(sp);sp.loader.exec_module(a);a.A.hat=cache(a.A.hat)
 rs=[(15,b,b-3)for b in range(4,16)]+[(11,9,5),(12,8,4),(13,7,3),(14,8,5)]
 @cache
 def allow(t,k,h,c,b):
  sb=b-2*h-c
  if not 0<=sb<=t-k or(b==9 and t>=7)or(b==8 and (t,k,h) in((10,3,3),(11,4,4))):return False
  for n,bb,lb in rs:
   if n>t+k or b<bb:continue
   for i in range(h+1):
    for j in range(c+1):
     for l in range(k-h-c+1):
      s=i+j+l
      if s<lb and 0<=n-2*s<=t-s and 2*i+j+min(n-2*s,h-i+c-j+sb)>=bb:return False
  return True
 R=[(t,k,b)for t,k,h,c,cap in a.table()for b in range(cap+1)if allow(t,k,h,c,b)]
 for x,d,y,V in ((1,2,3,29),(2,3,4,47),(3,4,5,66),(3,5,7,76)):
  assert x+y==2*d and max(x*(t+k)+y*b-d*k for t,k,b in R)==V
  print(d,'N >=',x,'B +',y,'H -',V*4158)
def main():
 check_vsmall(12,3,-22,None);check_vsmall(15,3,-8,None);check_vsmall(15,2,6,None)
 # 13 with 2 short edges has W<=20<T_3(13); no small-orthogonality stratum.
 assert A.T(13,3)>20
 # 14 with at most four matching edges, eight bads: three must be bad--bad,
 # so if all four are early, at least three corresponding weights exceed 2.
 assert A.T(14,3)==26 and -25+7*(4+3)==24 and 26+2*3+1>31
 A12=charts(12,20);sweep(12,3,A12,-22)
 A13=charts(13,20);sweep(13,2,A13,-8)
 A14=charts(14,31);sweep(14,4,A14,-25)
 A15=charts(15,34);sweep(15,3,A15,-8);sweep(15,2,A15,6)
 assert sq(12,4,4,-6,-2,-2,2)==(-16,2,0,0,0)
 assert sq(15,4,3,-8,-3,-2,3)==(23,-3,-1,-1,1)
 assert sq(15,3,3,-7,-2,-2,3)==(26,0,1,-1,-1)
 # For split 4+2, charge-one N=S-7DP-2d_h-d_j+3 is physically >=21.
 # Its boundary values/far sum actually strengthen that minimum to 25:
 for j in range(3):
  i=6-j;z,q,p,h,k=sq(15,i,j,-7,-2,-1,3);Q=-11*q-2*p-h-k;D,r=divmod(Q,95);lb=max(21,2*p*p+h*h+k*k+95*D*D+(2*D+1)*r);assert (z-lb)//2<=0
 # 14: 6 bad, 1 short impossible; 12: 6 bad, 0 short impossible.
 def L(m,i,j):
  b=i+j;return 14*comb(m,2)+b*(m-1)-comb(i,2)-comb(j,2)-min(sum(A.T(q,d)for q,d in zip((x,16*m+2*b-x,8*m+4*b-x,9*m-5*b+x),(4,20,20,51)))for x in range(4*m+1))
 for n,z in ((14,6),(12,6)):
  assert max(L(n,i,b-i)for b in range(z,n+1)for i in range(b+1))=={14:3,12:9}[n]
 assert all(L(15,i,7-i)<=-10 for i in range(5,8))
 for b in range(12,16):assert (b*(b-1)+14)//15>=b-3
 print('PASS all four rank38 branches, any fifteen at P: N15 >= b-3. Listed partial 12/8 and 13/7 traffic also holds.')
if __name__=='__main__':main();global_support()
