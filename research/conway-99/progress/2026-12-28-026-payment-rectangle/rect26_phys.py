from functools import lru_cache
from collections import Counter,defaultdict
from pathlib import Path
import runpy,json,sys
g=runpy.run_path('rect26.py');G=g['g'];f=g['f'];A=g['A'];Z=g['Z'];R=g['R'];mp=g['mp'];ids=g['ids'];cases=json.load(open('rect26_list.json'))
@lru_cache(None)
def outm(ix):
 b,c,Y,T,F,xx,yy,j=cases[ix];p,q,r,s=b.index(0),b.index(1),c.index(0),c.index(1);n2=14-j
 fields=[(F,8,0),(Y,13,4),(T,n2,(n2*n2-19*n2+99)//5)]
 bm=defaultdict(list);cm=defaultdict(list);bs=set(G['model'](b)[2]);cs=set(G['model'](c)[2])
 for m,t in bs:bm[m].append(t)
 for m,t in cs:cm[m].append(t)
 tags=defaultdict(list)
 for m in sorted(bm.keys()&cm.keys()):
  for t in bm[m]:
   v=(Z[t]-int(m>>p&1)+int(m>>q&1))//2
   for w in cm[m]:
    u=(Z[w]-int(m>>r&1)+int(m>>s&1))//2;h=-u-v
    if max(abs(u),abs(v),abs(h))>1:continue
    ok=True
    for (ff,n,e),cv in zip(fields,(h,v,u)):
     xp=n-ff.count(1);xn=n-ff.count(-1);pp=sum(ff[i]==1 for i in ids(m));nn=sum(ff[i]==-1 for i in ids(m))
     if (cv==1 and xp<1)or(cv==-1 and xn<1):ok=False;break
     cand=((k,k+4)if cv==1 else(k+4,k)if cv==-1 else(k,k)for k in range((e if cv else 2*n//5)+1))
     if not any(pp<=a<=pp+xp-(cv==1)and nn<=b1<=nn+xn-(cv==-1)for a,b1 in cand):ok=False;break
    if ok:tags[t,w,v,u,h].append(m)
 return tags
def setup(pair):
 ia,ib,ep,match=pair;b,c,Y,T,F,_,_,j=cases[ia];bb,cc,V,W,H,*_=cases[ib];phi=mp if ep==1 else tuple(range(10)); ma=dict(match);mb={j:i for i,j in match}
 I=sorted(set(range(16))-ma.keys());J=sorted(set(range(16))-mb.keys());RA=[];RB=[]
 for i in I:
  tag=(phi[c[i]],phi[b[i]],ep*Y[i],ep*T[i],ep*f[i]);vv=[m for m in outm(ib)[tag]if all((m>>v&1)==(A[i]>>u&1)for u,v in match)]
  RA.append(sorted(set(sum(int(m>>z&1)<<w for w,z in enumerate(J))for m in vv)))
 for j in J:
  tag=(phi[cc[j]],phi[bb[j]],ep*V[j],ep*W[j],ep*f[j]);vv=[m for m in outm(ia)[tag]if all((m>>u&1)==(A[j]>>v&1)for u,v in match)]
  RB.append(sorted(set(sum(int(m>>z&1)<<w for w,z in enumerate(I))for m in vv)))
 BB={jj:ii for ii,jj in match};BB.update({jj:16+i for i,jj in enumerate(J)})
 adj=list(A)+[0]*len(J)
 for j in range(16):
  for k in ids(A[j]):adj[BB[j]]|=1<<BB[k]
 return I,J,RA,RB,adj,BB
def boards(pair):
 I,J,RA,RB,H,B=setup(pair);n=len(H)
 if any(not a for a in RA+RB):return
 ia,ib,ep,_=pair;b,c,Y,T,F,*_=cases[ia];bb,cc,V,W,Hf,*_=cases[ib];phi=mp if ep==1 else tuple(range(10))
 labels=[[*b,*[phi[cc[j]]for j in J]],[*c,*[phi[bb[j]]for j in J]]]
 if len(set((len(z)for z in labels)))!=1:assert False
 if any(any(l.count(t)>G['pop'][t]for t in range(10))for l in labels):return
 rv=[[sum(1<<i for i,t in enumerate(la)if t==u)for u in range(10)]for la in labels]
 def fit(H):
  for i in range(n):
   if H[i].bit_count()>14:return False
   for k,la in enumerate(labels):
    v=la[i];m=H[i]
    if v!=9 and any((m&a).bit_count()>nn for a,nn in zip(rv[k],R[v])):return False
    if v==9 and any((m&sum(rv[k][u]for u in dq)).bit_count()>2 for dq in ((2,3,4),(2,5,6))):return False
   for j in range(i):
    if (H[i]&H[j]).bit_count()>2-(H[i]>>j&1):return False
  return True
 order=sorted(range(len(I)),key=lambda k:len(RA[k]))
 def rec(k,H,Rb):
  if k==len(order):
   yield tuple(H);return
  a=order[k];i=I[a]
  for v in RA[a]:
   nr=[[m for m in vv if(m>>a&1)==(v>>bb&1)]for bb,vv in enumerate(Rb)]
   if not all(nr):continue
   h=H.copy()
   for bi in ids(v):z=16+bi;h[i]|=1<<z;h[z]|=1<<i
   if fit(h):yield from rec(k+1,h,nr)
 if fit(H):yield from rec(0,H,RB)