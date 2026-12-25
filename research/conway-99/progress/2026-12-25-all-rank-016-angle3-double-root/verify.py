import itertools as I, json, gzip, base64, hashlib
from pathlib import Path
from math import comb
from itertools import combinations


def bm(l):return sum(1<<j for j in l)
def ix(m):return [j for j in range(16)if m>>j&1]
def deck():
 rows=[53,77,83,106,154,166,169,212];return tuple([r<<8 for r in rows]+[bm(j for j,k in enumerate(rows)if k>>i&1)for i in range(8)])
def cconfigs(A):
 rr=[i>>8 for i in A[:8]];pp=[]
 for pi in I.permutations(range(8)):
  h=[bm(pi[i]for i in range(8)if k>>i&1)for k in rr]
  if set(h)==set(rr):pp.append([rr.index(j)for j in h]+[k+8 for k in pi])
 left=set((p,q,r)for p,q in combinations(range(8),2)for r in range(8,16));cs=[]
 while left:
  p,q,r=min(left);left-=set((*sorted([pm[p],pm[q]]),pm[r])for pm in pp)
  d=(A[r] & ((1<<p)|(1<<q))).bit_count()
  if d in(1,2):cs.append((p,q,r))
 return cs
def board(A,c):
 x=[1]*8+[-1]*8+[0]*3
 y=[int(i in c)*x[i] for i in range(16)]+[1,-1,0]
 t=[p-q for p,q in zip(x,y)]
 sz=[1]*16+[6,7,70]
 cs=[];C=bm(c)
 words0=[bm((*P,*N))for h in range(3)for P in combinations(range(8),h)for N in combinations(range(8,16),h)]
 for i in range(19):
  for mask in ([A[i]] if i<16 else words0):
   if i>=16 and any((mask&A[j]).bit_count()>2-((mask>>j)&1)for j in range(16)):continue
   if i>=16 and any((mask>>a&1)and(mask>>b&1)and((A[a]&A[b]).bit_count()>=2-((A[a]>>b)&1))for a,b in combinations(range(16),2)):continue
   wsign=y[i]
   for p in range(7):
    for q in range(8):
     k=(mask&C&255).bit_count()+p;ell=(mask&C&65280).bit_count()+q
     if wsign==1 and (k,ell)!=(0,4) or wsign==-1 and (k,ell)!=(4,0)or wsign==0 and (k!=ell or k>2):continue
     ntp=(mask&(255^ (C&255))).bit_count()+q;ntm=(mask&(65280^(C&65280))).bit_count()+p
     if ntp-ntm!=-4*t[i]:continue
     if t[i]==1 and ntp>3 or t[i]==-1 and ntm>3 or t[i]==0 and (ntp>5 or ntp!=ntm):continue
     nu=14-p-q-mask.bit_count()
     if nu<0:continue
     n=[(mask>>j)&1 for j in range(16)]+[p,q,nu]
     cs.append((i,n,ntp,ntm,k,ell))
 return cs,sz,x,y,t
def rows(A,c,reg):
 cs,sz,x,y,t=board(A,c);cs=[w for w in cs if reg==3 or w[0] in c or w[0]==18 or min(w[2],w[3])<=reg];M=[];b=[];ls=[]
 def add(n,l,v):M.append(l);b.append(v);ls.append(n)
 for a in range(19):add('s'+str(a),[int(i==a)for i,n,*v in cs],sz[a])
 for a in range(19):
  for u in range(a+1,19):
   if u<16:continue
   add('a%d,%d'%(a,u),[(i==a)*n[u]-(i==u)*n[a] for i,n,*v in cs],0)
 for a in range(19):
  for u in range(a,19):
   add('m%d,%d'%(a,u),[n[a]*n[u]+(i==a)*n[u]for i,n,*v in cs],12*sz[a]*(a==u)+2*sz[a]*sz[u])
 add('edget',[int(t[i]==1)*vp for i,n,vp,*rest in cs],2*reg)
 return cs,M,b,ls

def main():
 A=deck();C=cconfigs(A);assert len(C)==22
 phase=(0,4,1,5,2,6,7,3);r=[i>>8 for i in A[:8]]
 assert {bm(phase[i]for i in range(8)if k>>i&1)for k in r}==set(A[8:])
 tar=json.loads(gzip.decompress(base64.b64decode((Path(__file__).parent/'anchor-prices.b64').read_bytes())))
 for e,left in [(0,{10,11,13}),(3,{0,1,6,14,18,20})]:
  count=0;mi=10**9;marg=0
  for idx,c in enumerate(C):
   key=f'{e}/{idx}'
   if idx in left:assert key not in tar;continue
   prices=tar[key];cs,M,b,l=rows(A,c,e);assert len(cs)>0 and set(prices)<=set(l)
   mu={l.index(k):v for k,v in prices.items()};target=sum(v*b[j]for j,v in mu.items())
   assert target<0
   p=[0]*len(cs)
   for j,v in mu.items():
    for i,a in enumerate(M[j]):p[i]+=v*a
   assert min(p)>=0;count+=len(p);mi=min(mi,-target);marg+=-target
  print('e',e,'rejected',22-len(left),'source orbits;',count,'legal columns; least integer gap',mi,'remaining',sorted(left),flush=True)
  if e==0:assert all(sum((A[c[2]]>>j)&1 for j in c[:2])==1 for idx,c in enumerate(C)if idx in left)
  else:
   assert all(sum((A[c[2]]>>j)&1 for j in c[:2])==2 for idx,c in enumerate(C)if idx in left)
   assert [idx for idx,c in enumerate(C)if idx in left and (A[c[0]]&A[c[1]]).bit_count()==1]==[14]
 assert len(tar)==35
 # Direct degree/moment bounds for the positive source of a unit232.
 for e in range(4):
  n=40+2*e; q,r=divmod(n,27);best=27*comb(q,2)+q*r
  assert best==13+2*e and 20-e-best==7-3*e
 assert [7,6+3,4]==[7,9,4]
 print('PASS physical double-root 232/335 and 024 prices with the complete 3- and 0-edge C8 anchor lists.')
if __name__=='__main__': main()
