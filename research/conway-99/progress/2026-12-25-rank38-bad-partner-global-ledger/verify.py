"""Give the cloud-independent eight-for-eleven charged checker as the one argument."""
from itertools import product,combinations_with_replacement as CM
from functools import cache
from hashlib import sha256
from importlib.util import spec_from_file_location,module_from_spec
from pathlib import Path
from math import comb
import sys
p=Path(sys.argv[1]);assert sha256(p.read_bytes()).hexdigest()=='406e990f4017fabdd049c0b5959947186cff51d2b34cb67be874c4aba809b1f4'
s=spec_from_file_location('base',p);A=module_from_spec(s);s.loader.exec_module(A)
# Previous full-rank lower bounds on the total modular weight on m physical sources.
# For m=10..17 min(T_3,anchor_4,anchor_5,anchor_6) is computed by the
# published short-circle checker. At 25 use its elementary 75 floor, not 77.
W=[0]*10+[8,10,12,16,20,24,28,32,36,42,48,54,60,65,70,75,82,88,95]
Z=[0,1,2,3,4,5,6,6,6,6,6,6,5,5,4,4,2,2,1]
@cache
def roots(t,k):
 c=set()
 if t not in (14,15,16,17):return [(0,k,0)]
 for rs in CM(range(7,13),k):
  c.add((rs.count(7),sum(x<=11 for x in rs),A.face(t,rs)+sum(rs)))
 d={}
 for x,y,v in c:d[x,y]=min(d.get((x,y),10000),v)
 return [(x,y,v)for(x,y),v in d.items()]
def frames18():
 dots=[x for x in product(range(7),repeat=6)if sum(t*t for t in x)%7==4 and sum(t>0 for t in x)>=2 and sum(x)<=14]
 ans=set()
 for o in (0,1):
  for n in CM(range(1,14),6):
   if sum(n)!=18-o:continue
   a=sum(x*(x-1)for x in n)
   if a>44:continue
   assert 44-a<=14
   for v in product(*(range(x//2+1)for x in n)):
    w=a+3*sum(j*(x-j)for x,j in zip(n,v))
    if w>44:continue
    for y in dots if o else [()]:
     u=w+sum((x-j)*z+j*(-z%7)for x,j,z in zip(n,v,y))
     if u<=44:ans.add((u,sum(v)+o))
 assert {q for q,c in ans}=={36,38,40,41,42,43,44}
 assert max(c for _,c in ans)<=1 and not any(c for w,c in ans if w<=37)
def main():
 caps={t:A.hat(t)for t in (14,15,16,17)}
 lc=cache(A.L)
 # Source count m=t+h is an authentic family, not an expectation.
 six=[]
 for t in range(19):
  b=20-t
  for h in range(1,b//2+1):
   z=b-h;m=t+h
   if z>min(t,Z[t])or h>z:continue
   if lc(m,b)+14*h<W[m]:continue
   six.append((t,h,b,m,lc(m,b),W[m]))
 assert six==[(12,4,8,16,-26,28),(13,3,7,16,-13,28),(14,2,6,16,0,28),(14,3,6,17,-9,32),(15,2,5,17,4,32),(16,2,4,18,16,36),(17,1,3,18,27,36)]
 for t,h,b,m,l,w in six[:5]:
  assert l+14*h<={16:30,17:33}[m]and l+7*h<w
 frames18()
 assert 16+7*3==37 and 16+7*2<36
 assert 27+7<36
 # Every actual matching must pass every test here. The final cap table is an
 # outer approximation only. Adding a large degree vertex is handled by the slopes.
 D={};bc7={}
 for t in range(19):
  K=min(t,{15:12,16:8,17:4,18:1}.get(t,t))
  for k in range(K+1):
   best=0
   for se,lo,v in roots(t,k):
    for h in range(k+1):
     for mixed in range(k-h+1):
      if h+mixed>k-se:continue # both ends of a width-seven edge are good
      for singles in range(min(t-k,Z[t]-h-mixed)+1):
       z=h+mixed+singles;b=z+h
       if b<=best or t+b>19 or (t==17 and b>2)or(t==18 and k and b):continue
       if t in caps and v>caps[t][b+singles]:continue
       # Choose the all-bad possible transversal and then any requested j bad-bad
       # partners and s-j other partners. Among those use the SLOWEST (r>=12) first.
       for early in range(max(0,lo-k+h),min(h,lo-se)+1):
        if all(W[t+s]<=lc(t+s,z+j)+7*(s+max(0,j-h+early)+max(0,s-j-k+h+lo-early))for s in range(k+1)for j in range(max(0,s-k+h),min(h,s)+1)):break
       else:continue
       best=b
   D[t,k]=best
 assert max(t+b for(t,k),b in D.items())==19
 def row(a,d,c):
  assert 2*d>=a+c # peeling a degree >=2, possibly bad vertex; no loss
  v=max(a*(t+k)-d*k+c*b for(t,k),b in D.items())
  return v,[(t,k,b)for(t,k),b in D.items()if a*(t+k)-d*k+c*b==v]
 for a,d,c,M in [(1,1,1,19),(2,2,1,37),(5,4,1,91),(8,6,1,146),(5,5,2,92),(3,3,2,56),(11,8,1,201)]:
  val,eq=row(a,d,c);assert val==M
  print(f'{d}N >= {a}m + {c}b - {M}; necessary equality residuals:',eq)
 assert row(2,2,1)[1]==[(18,0,1)]
 for t in range(19):
  print('bcap',t,*(b for(s,k),b in D.items()if s==t))
 print('PASS all rank38. No bad-bad edge correction: N>=B+H26-79002, 2N>=2B+H26-153846. The 2N equality root must be a long one-bad eighteen.')
if __name__=='__main__':main()
