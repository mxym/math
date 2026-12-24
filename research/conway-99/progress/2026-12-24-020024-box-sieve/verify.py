from itertools import product,permutations,combinations
I=range(4);E=list(combinations(I,2));SIG=range(1,15)
def bit(t,i):return(t>>i)&1
def perm(t,p):return sum(1<<p[i]for i in I if bit(t,i))
# distinguished diagonal03 is cost20, diagonal12 is cost24
G0=[[perm(t,p)^b for t in SIG]for p in permutations(I)if {p[0],p[3]}=={0,3}for b in (0,15)]
def palettes(c):
 n=[c,c+2,c+2,c];a,b=10-c,6-c;out=set()
 for s,u,v in product(range(a+1),range(a+1),range(b+1)):
  N=[0]*15;N[3],N[12]=s,a-s;N[5],N[10]=u,a-u;N[9],N[6]=v,b-v
  for x0 in range(c+1):
   D=2*x0-n[0]+sum(N[1|(1<<j)]for j in [1,2,3])
   vls=[D+n[i]-sum(N[(1<<i)|(1<<j)]for j in I if i!=j)for i in I]
   if any(x%2 or not(0<=x//2<=n[i])for i,x in enumerate(vls)):continue
   for i,x in enumerate(vls):N[1<<i]=x//2;N[15^(1<<i)]=n[i]-x//2
   assert all(sum(N[k]for k in SIG if bit(k,i)!=bit(k,j))==((20 if i==0 else 24)if sorted([i,j])in ([0,3],[1,2])else 18)for i,j in E)
   out.add(min(tuple(N[t]for t in p)for p in G0))
 return sorted(out)
ps=[palettes(c)for c in range(7)]

import sys,time
from functools import lru_cache
from collections import defaultdict
@lru_cache(None)
def permsN(N):
 n=[0,*N]
 return [ [0,*z] for z in G0 if tuple(n[t] for t in z)==N ]
def analyze(c,N):
 n=[69-c,*N];used=[x for x in range(15)if n[x]];sig=used[1:]
 # Orbits under simultaneous endpoint permutations and global sign
 G=permsN(N)
 ku=sorted(set(min(p[x]for p in G)for x in used))
 pairs=[(i,j)for i in I for j in I if i!=j];isd=lambda Y,i,j:int(bit(Y,i) and not bit(Y,j))
 Yp={Y:[t for t,(i,j) in enumerate(pairs) if isd(Y,i,j)] for Y in range(15)}
 idp={(i,j):k for k,(i,j) in enumerate(pairs)}
 DX=list(combinations(I,2))
 opts=[];forms=[];rowidx={};names=[]
 def rc(nm):
  if nm not in rowidx:rowidx[nm]=len(rowidx);names.append(nm)
  return rowidx[nm]
 # Generate group-averaged equalities on a canonical vertex signature type and every aggregated physical adjacency/second moment row.
 for i in used:rc(('n',min(p[i] for p in G)))
 for i,j in combinations(used,2):
  q=min((p[i],p[j])for p in G);r=min((p[j],p[i])for p in G)
  if q!=r:rc(('e',min(q,r)))
 for i in sig:
  for j in sig:
   if i>j:continue
   rc(('w',min(tuple(sorted((p[i],p[j])))for p in G)))
 D18=[(i,j)for i,j in E if (i,j)not in ((0,3),(1,2))]
 ni=len(rowidx)
 for i,j in D18:
  rc(('h',min(tuple(sorted((p[1<<i],p[1<<j])))for p in G)))
 for i,j in [(0,3),(1,2)]:rc(('sh',i,j))
 def var(X,V,L,H):
  ss=defaultdict(int);ss[('n',min(p[X]for p in G))]+=1
  for jj in used:
   if X==jj or not V[jj]:continue
   q=ordr[X,jj];r=ordr[jj,X]
   if q!=r:ss[('e',min(q,r))]+=(1 if q<r else -1)*V[jj]
  for (i,j),key in second.items():
   ss[key]+=2*V[i]*(V[j]-(i==j))+(int(X==i)*V[j]+int(X==j)*V[i])
  for i,j in D18:
   lab=('h',min(tuple(sorted((p[1<<i],p[1<<j])))for p in G))
   ss[lab]+=int(L[idp[i,j]]==3 and bit(X,i)==bit(X,j))
  for i,j in [(0,3),(1,2)]:
   if bit(X,i)!=bit(X,j):ss[('sh',i,j)]=L[idp[i,j]if bit(X,i)else idp[j,i]]
  opts.append([ss[k]for k in names]);forms.append((X,tuple(V)))
 ordr={(i,j):min((p[i],p[j])for p in G)for i in used for j in used}
 second={(i,j):('w',min(tuple(sorted((p[i],p[j])))for p in G))for i in sig for j in sig if i<=j}
 rhs=defaultdict(int)
 for i in used:rhs[('n',min(p[i]for p in G))]+=n[i]
 for (i,j),key in second.items():rhs[key]+=4*n[i]*(n[j]-int(i==j))
 for i,j in D18:rhs['h',min(tuple(sorted((p[1<<i],p[1<<j])))for p in G)]+=1
 # total twice internal positive + twice internal negative: for 020 <=3 each, 024 <=6 each.
 rhs['sh',0,3]=12;rhs['sh',1,2]=24
 for X in ku:
  UB=[(0 if isd(X,i,j) else 4 if isd(X,j,i) else 3)if tuple(sorted((i,j))) in D18 else ((3 if {i,j}=={0,3} else 6)if isd(X,i,j)else (7 if {i,j}=={0,3}else 10)if isd(X,j,i)else 7)for i,j in pairs]
  L=[0]*12;V=[0]*15
  inds=sorted([t for t in sig if all(UB[k]>0 for k in Yp[t])],key=lambda t:(-len(Yp[t]),n[t]))
  def rec(h,total):
   if h==len(inds):
    if any(L[idp[i,j]]-L[idp[j,i]]!=-4*(int(bit(X,i))-int(bit(X,j))) for i,j in DX):return

    V[0]=14-total;var(X,V,L,None);return
   Y=inds[h];m=min(n[Y]-int(X==Y),14-total,*[UB[k]-L[k]for k in Yp[Y]]); 
   for z in range(m+1):
    V[Y]=z
    rec(h+1,total+z)
    for k in Yp[Y]:L[k]+=1
   for k in Yp[Y]:L[k]-=m+1
   V[Y]=0
  rec(0,0)
 return names,opts,[rhs[k] for k in names],ni

def main():
 import json,sys
 from pathlib import Path
 root=Path(sys.argv[1])
 P=[z for i in range(6) for z in json.loads((root/('prices-%d.json'%i)).read_text())]
 assert [len(x)for x in ps]==[3,7,26,41,60,45,27]
 seen=set();t=0
 for c,i,count,pairs in P:
  assert (c,i)not in seen;seen.add((c,i))
  ns,rows,b,nu=analyze(c,ps[c][i]);assert len(rows)==count
  pp=dict(pairs);assert len(pp)==len(pairs)and all(0<=j<len(b)and isinstance(w,int)and(w>=0 or j<nu)for j,w in pairs)
  assert sum(b[j]*w for j,w in pairs)<0 and all(sum(row[j]*w for j,w in pairs)>=0 for row in rows)
  t+=count
 live=[(c,i)for c in range(7)for i in range(len(ps[c]))if(c,i)not in seen]
 assert live==[(4,44),(4,59),(5,33),(5,40),(5,43),(5,44),(6,20),(6,21),(6,23),(6,25),(6,26)]
 assert(len(seen),t)==(198,206179)
 print('PASS 209 cut palettes, 198 exact integer exclusions on',t,'complete physical columns; 11 palettes not ruled out by this check:',live)
if __name__=='__main__':main()
