from itertools import combinations,product,permutations
from pathlib import Path
from collections import Counter
from json import loads
def params(h,idx):
 strong=((0,1),) if h==1 else ((0,1),(2,3))
 pairs=tuple(combinations(range(4),2))
 red=tuple(z for z in pairs if z not in strong)
 first=set();acts={};br={}
 for i,j in red:
  for a,b in [(i,j),(j,i)]:
   if a not in first:
    first.add(a);c=1
   else:
    c=1-2*(idx&1);idx//=2
   acts[a,b]=c
 for i,j in strong:br[i,j]=1-2*(idx&1);idx//=2
 assert idx==0
 return strong,red,acts,br
def transform(pack,p):
 st,red,A,H=pack;A={(p[i],p[j]):x for (i,j),x in A.items()};ri=sorted({tuple(sorted(v))for v in A})
 first={}
 for i,j in ri:
  for a,b in [(i,j),(j,i)]:
   if a not in first:first[a]=A[a,b]
 bits=[]
 seen=set()
 for i,j in ri:
  for a,b in [(i,j),(j,i)]:
   if a in seen:bits.append(A[a,b]!=first[a])
   seen.add(a)
 hh={tuple(sorted((p[i],p[j]))):x*first[p[i]]*first[p[j]] for (i,j),x in H.items()}
 bits.extend(hh[k]<0 for k in sorted(hh))
 return sum((1<<i)for i,b in enumerate(bits) if b)
def reps(h):
 rng=range(2**(8-h))
 group=[p for p in permutations(range(4))if {tuple(sorted((p[a],p[b])))for a,b in params(h,0)[0]}==set(params(h,0)[0])]
 ops={i:min(transform(params(h,i),p)for p in group)for i in rng}
 assert all(ops[v]==v for v in ops.values())
 return sorted(set(ops.values()))
def table(h,idx,d=0,use_q=True):
 strong,red,A,H=params(h,idx)
 def col(q,s,v):
  # s: -1/0/+1 sign on supports, v: 0/1 blind flags
  p=tuple(map(abs,s))
  r=[1]
  for i in range(4):r +=[p[i],s[i],v[i]]
  for i,j in combinations(range(4),2):
   r +=[p[i]*p[j],v[i]*v[j],v[i]*p[j],v[j]*p[i]]
   if (i,j) in strong:r +=[v[i]*s[j],v[j]*s[i],s[i]*p[j]]
  if use_q:
   r.extend([q]);r +=[q*x for i in range(4)for x in [p[i],s[i],v[i]]];r.append(q*(q-1)//2)
  return tuple(r)
 rhs=[60]+[14,0,12]*4
 for ij in combinations(range(4),2):
  g=ij in strong;rhs +=[1+3*g,2*g,3-g,3-g]+([0,0,0]if g else [])
 if use_q:rhs +=[48+2*d]+[12,0,6]*4+[12-d]
 ret=[]
 for z in product((-1,0,1,2),repeat=4):
  s=tuple(a if abs(a)==1 else 0 for a in z);v=tuple(int(a==2) for a in z)
  if any(v[i]*v[j] or s[i] and (s[j] or v[j])and s[i]!=A[i,j] or s[j] and (s[i] or v[i])and s[j]!=A[j,i] for i,j in red):continue
  if any(s[i] and s[j] and s[i]*s[j]!=H[i,j]for i,j in strong):continue
  for q in range(4 if use_q else 1):ret.append(col(q,s,v))
 return rhs,ret
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def main():
 ledger=loads((Path(__file__).resolve().parent/'prices.json').read_text());rr=reps(1);t=k=0;gap=10**100
 assert set(ledger)==set(map(str,rr))
 for i in rr:
  use_q,terms=ledger[str(i)];rhs,cols=table(1,i,use_q=use_q)
  y=[0]*len(rhs)
  for j,g in terms:
   assert y[j]==0 and isinstance(g,int) and g
   y[j]=g
  assert not use_q or y[-1]>=0
  assert all(dot(y,c)>=0 for c in cols)
  z=-dot(y,rhs);assert z>0;gap=min(z,gap);t+=len(terms);k+=len(cols)
 print('PASS',128,len(rr),k,t,gap)
if __name__=='__main__':main()
