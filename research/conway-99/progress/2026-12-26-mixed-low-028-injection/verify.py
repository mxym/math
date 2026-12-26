"""All sign cases; no numerical packages."""
import json
from pathlib import Path
from collections import defaultdict, Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from deck import R,rooted,sheets,inds
def words(H):
 table=defaultdict(list)
 for x,a,b,e in rooted(R):
  q,=[p for p,t in H if t==e]
  if not q&((1<<x)|a|b):table[a,b].append((x,e,q))
 return {(*k,tuple(z)) for k,z in table.items()if len(z)>1}
def verify(case,hs,price):
 hp,hm,z=case
 X=[[0]*4 for _ in range(16)]
 for k,(x,e,p)in enumerate(z):
  for j in (0,1):
   X[x][2*k+j]=1
   for i in inds([hp,hm][j]):X[i][2*k+j]=1
   for s in inds(R[x]):X[8+s][2*k+j]=-1
 qms=[p|(e<<8)for x,e,p in z]
 D=[[int((i<8<=j and R[i]>>(j-8)&1) or (j<8<=i and R[j]>>(i-8)&1))for j in range(16)]for i in range(16)]
 usedP={v&255 for v in qms};usedT={v>>8 for v in qms}
 maskset={0,*qms}|{p|(t<<8)for p,t in hs if p not in usedP and t not in usedT}|{1<<i|1<<(8+j)for i in range(8)for j in range(8)}
 P=sorted({s&255 for s in maskset if s.bit_count()==4});T=sorted({s>>8 for s in maskset if s.bit_count()==4})
 rhs=[10-sum(r[j]==u for r in X)for j in range(4)for u in [1,-1]]
 rhs +=[-4*X[i][j]-sum(d*r[j]for d,r in zip(D[i],X)) for i in range(16)for j in range(4)]
 rhs += [11]+[1]*(len(P)+len(T))+[2-D[i][8+j] for i in range(8)for j in range(8)]
 def val(xx):return sum(xx[i]*y for i,y in price)
 assert val(rhs)==-1
 n=0
 for m in sorted(maskset):
  C=[m>>i&1 for i in range(16)];V=[X[i]for i,v in enumerate(C)if v]
  for h in (0,1,-1):
   if h and (m in qms or any(C[x] for x,e,p in z)):continue
   U=[]
   for k,(x,e,p)in enumerate(z):
    if m==qms[k]:U.extend([1,1])
    elif not h:U.extend([0,0])
    elif (m>>8)&R[x]:U.extend([int(h>0),int(h<0)])
    else:U.extend([-int(h<0),-int(h>0)])
   # Each original 020 has independent shores, and maximum four neighbors of each sign at an exterior zero.
   if any(sum(r[j]==w for r in V)>(0 if U[j]==w else 4)for j in range(4)for w in (1,-1)):continue
   row=[int(U[j]==u)for j in range(4)for u in (1,-1)]+[v*w for v in C for w in U]+[int(m==0)]
   row+=[int(m.bit_count()==4 and (m&255)==p)for p in P]+[int(m.bit_count()==4 and (m>>8)==s)for s in T]
   row += [C[i]*C[8+j]for i in range(8)for j in range(8)]
   assert len(row)==len(rhs) and val(row)>=0 ;n+=1
 return n
def main():
 charts=set();hh=set();raw=0
 for H in sheets():
  r=words(H);raw+=len(r);charts.update(r);hh.update(H)
 assert(raw,len(charts))==(1344,24)
 pr=json.loads(Path(__file__).with_name('prices.json').read_text());cs={};numbers=[]
 for k,z,p in pr:
  key=(*k,tuple(tuple(t)for t in z));assert key not in cs;cs[key]=p
 assert set(cs)==charts
 for key,v in cs.items():numbers.append(verify(key,hh,v))
 print('PASS: 1,344 allowed labelled double roots give 24 geometric projections; exact separation on every exterior word,',sum(numbers),'columns, sparse prices',sorted(Counter(map(len,cs.values())).items()))
if __name__=='__main__':main()
