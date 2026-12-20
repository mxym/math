"""Ten negative exterior sites of an H-only primitive charge-1 N23 field."""
from collections import Counter,defaultdict
from itertools import combinations
from anchor_verify import read
import sys
L,R=read("pair-11.txt");PIV=(3,9,15,21);K=[i for i in range(39)if i not in PIV]
def main(mode):
 dv={}
 for ln in open("twelve-fields.txt"):
  a=ln.split()
  if len(a)!=40 or a[:4]!=['w',str(mode),'1','23']:continue
  c,*v=map(int,a[4:]);s=[0]*39
  for k,q in zip(K,v):s[k]=q
  def isedge(i,j):return int(i!=j and (i<3 and j<3 or i<3<=j and i==((j-3)%18)//6 or j<3<=i and j==((i-3)%18)//6 or min(i,j)>=3 and (i-3)//18==(j-3)//18 and (L if i<21 else R)[4][(i-3)%18][(j-3)%18]))
  assert sum(s)-9*c==2
  Q=sum(s[i]*s[j]*(27*(i==j)-9*isedge(i,j)+1)for i in range(39)for j in range(39))
  assert 7*Q+44==36*23
  numer=[3*s[i]-sum(s[j]*isedge(i,j)for j in range(39))+c for i in range(39)]
  assert all(x in(-2,0,2)for x in numer)
  old=[(3*s[i]-sum(s[j]*isedge(i,j)for j in range(39))+c)//2 for i in range(39)]
  assert all(len(set(s[21+6*h:27+6*h]))==1 for h in range(3)); vv=[(c-sum(s[3+x]for x in t)-sum(s[21+6*h]*(2-sum(x//6==h for x in t))for h in range(3))) for t in L[3]]
  th=[1,2036,6618,27176,43914,139660,38757990400];bm=0
  for j,w in enumerate(th):
   if mode>>j&1:bm^=w
  assert not bm>>19
  assert all((z%2)==((bm&(1+sum(2<<j for j in t))).bit_count()%2)for z,t in zip(vv,L[3]))
  assert all(z in (-2,0,2)for z in vv if z%2==0) and old.count(1)not in dv
  dv[old.count(1)]=(old,vv)
 assert set(dv)=={4,6};(f,vs),(f2,vs2)=dv[6],dv[4]
 assert all(u!=2 or v==-2 for u,v in zip(vs2,vs))
 for i,v in enumerate(vs):
  if v==-2:assert not any(f[3+x]<0 for x in L[3][i])
 pool=[i for i,v in enumerate(vs) if v==-2];pold=set(i for i in range(18) if f[3+i]==1);npair=Counter()
 for a,b in combinations(sorted(pold),2):npair[a,b]=L[2][a][b]
 pos3=[i for i in pool if len(pold.intersection(L[3][i]))==3];pos2=[i for i in pool if len(pold.intersection(L[3][i]))==2]
 assert len(pos3)==16 and len(pos2)==24
 assert len(pold)==6 and all(v==-2 for v,t in zip(vs,L[3])if not(v%2)and len(pold.intersection(t))>=2)
 ex_marg=[4*f[i]+2+sum(isedge(i,j)*f[j] for j in range(39))for i in range(3,21)]
 # for each root/site i, eigen-equation requires the given count of exterior negatives through i
 assert sum(ex_marg[p]for p in pold)==24 and sum(ex_marg)==30
 ls=[]
 for hh in combinations(pos3,4):
  dd=npair.copy()
  for i in hh:dd.subtract(combinations(sorted(L[3][i]),2))
  if min(dd.values())<0 or sum(dd.values())!=6:continue
  pp=[p for p,n in dd.items() for _ in range(n)]
  choices={p:[i for i in pos2 if set(p)<=set(L[3][i])]for p in pp}
  def go(k,a):
   if k==len(pp):
    if len(set(a))<k:return
    ts=tuple(sorted(a+list(hh)));cnt=Counter(z for i in ts for z in L[3][i])
    if any(cnt[z]!=ex_marg[z] for z in range(18)):return
    if sum(vs2[i]==2 for i in ts)!=2:return
    assert all(vs2[i]in (-2,0,2) for i in ts);ls.append(ts);return
   for i in choices[pp[k]]:
    if k and pp[k]==pp[k-1] and i<=a[-1]:continue
    go(k+1,a+[i])
  go(0,[])
 so=[];tmask=[sum(1<<x for x in t)for t in L[3]]
 for ts in sorted(set(ls)):
  h=[i for i in ts if i in pos3];h0,*hs=h
  for h1 in hs:
   u,v=[i for i in hs if i!=h1];sol=[(h0,h1),(u,v)]
   if any((tmask[x]&tmask[y]).bit_count()>1 for x,y in sol):continue
   so.append((ts,tuple(sol)))
 assert len(set(ls))==160 and len(so)==400
 print(mode,len(set(ls)),len(so),'old',ex_marg)
 Bm=[4*f[i]+2+sum(isedge(i,j)*f[j]for j in range(39))for i in range(21,39)]
 with open('pure-ten-%d.txt'%mode,'w')as o:
  print(*Bm,file=o)
  for ts,ed in so:print(*ts,*(q for e in ed for q in e),file=o)
 return so,vs2
if __name__=='__main__':
 for m in [10,12,17,29,35,41]:main(m)
