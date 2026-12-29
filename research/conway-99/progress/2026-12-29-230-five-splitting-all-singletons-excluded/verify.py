import runpy,sys
from ast import literal_eval
from pathlib import Path
from functools import lru_cache
from itertools import permutations,combinations,combinations_with_replacement
from math import comb
from collections import Counter
here=Path(__file__).resolve().parent
A=runpy.run_path(str(here/'domain.py'));globals().update({k:A[k]for k in ('Domain','PROFILES','I','P','T','B','Z','W')})
def proof(idx):
 d=Domain('01121220211111122111111211121220');n,x,z,O,D=d.n,d.x,d.z,d.O,d.D
 price=literal_eval((here/'price.txt').read_text());assert all(type(i)==int for i in price.values())
 def perm(s,p):return 36+p[s-36]if s in P else s if s>=32 else sum(1<<p[j]for j in I if s>>j&1)
 maps=[tuple(perm(s,p)for s in range(41))for p in permutations(I)if all(n[s]==n[perm(s,p)]for s in range(32))]
 ordered={'OO','OOu','PP','PPe','PPc','PPf','F','apos','aFmax','aFmin'}
 @lru_cache(None)
 def val(typ,*ix):
  if typ.startswith('auxG')or typ.startswith('auxF'):
   key=min((q[ix[0]],)+tuple(sorted(q[j]for j in ix[1:]))for q in maps)
   return price.get((typ,key),0)
  key=min(tuple(sorted(q[j]for j in ix))if typ in ordered else tuple(q[j]for j in ix)for q in maps)
  return price.get((typ,key),0)
 upper={'OOu','PP','PPc','F','G','pcap','aFmax','aFmin','apos'}
 assert all(v>=0 for (s,xs),v in price.items() if s in upper or s.startswith('amin'))
 specs={j:((1,)if j==W else (-1,)if j==T else (-1,0,1)if (j<32 or j==B)else (0,1))for j in D}
 num=Counter();mins={};seen=set()
 def col(k,price2):
  num[k]+=1;mins[k]=min(mins.get(k,0),price2)
 rhs=sum(n[j]*val('n',j) for j in O)+sum((2*comb(n[j],2))*val('OOu',j,j)for j in O if n[j]>1)+sum(2*n[i]*n[j]*val('OOu',i,j)for i,j in combinations(O,2))
 rhs+=sum(-8*val('pEig',j,j)for j in P)+sum(2*val('PP',i,j)for i,j in combinations(P,2))+sum(val('F',*S)for S,y in d.F)+sum(6*val('G',s)for s,y in d.G)
 rhs+=sum(n[j]*val('nfin',j)for j in D)+7*val('plus')+6*val('Tqp')+3*val('mm')+2*val('pcap')
 words=lambda j:31 if j==W else j
 AB=set()
 for k in I:
  for w in range(32):
   if w>>k&1:continue
   f=tuple(j for j in O if not ((words(j)^w)&~(1<<k)))
   if sum(n[j]for j in f)>=2:AB.add(f)
 aux=[('F',tuple(S),y)for S,y in d.F]+[('G',(j,),y)for j,y in d.G]
 rhs+=sum(val('apos',*f)for f in AB)+sum(val('aFmax',*f)+2*val('aFmin',*f) for f,y in d.F)
 for v in O:
  for M,rt,b,zz,H in d.stars(v):
   num['generated']+=1
   fsum=0;ok=True
   for S,y in d.F:
    if v in S:continue
    h=y[v]+sum(H.get(s,0)for s in S)
    if h not in(-1,0,1,2)or (y[v]==1 and h!=1):ok=False;break
    fsum+=val('F',*S)*(h*(h-1)//2)
   if not ok:continue
   for s,y in d.G:
    if v==s:continue
    h=y[v]-H.get(s,0)
    if (y[v]==-2 and H.get(s,0)) or h*(h+1)//2>6:ok=False;break
    fsum+=val('G',s)*(h*(h+1)//2)
   if not ok:continue
   pp=[p for p in P if M>>(p-36)&1]
   ax=z[v]+rt;co=fsum+val('n',v)-val('on'+str(ax),v);halves=0
   for h,j in H.items():
    assert h!=v
    co+=j*(val('ER',v,h)-val('oz'+str(ax),v,h));halves+=j*val('OOu',v,h)
    if j>=2:co+=comb(j,2)*val('OOu',h,h)
   for a,b1 in combinations(H,2):co+=H[a]*H[b1]*val('OOu',a,b1)
   for p in pp:co+=sum(val('pEig',p,j)*x[v][j-36]for j in P)
   for p,q in combinations(pp,2):co+=val('PP',p,q)-val('PPc',p,q)
   co-=sum(j*val('oz'+str(ax),v,h)for h,j in [(p,1)for p in pp]+[(T,rt),(B,b),(Z,zz)])
   col('star',2*co+halves)
 for i,j in combinations(O,2):col('OE',-2*(val('ER',i,j)+val('ER',j,i)))
 for p,q in combinations(P,2):col('PE',2*(2*(val('pEig',p,q)+val('pEig',q,p))+val('PP',p,q)+val('PPc',p,q)))
 C=[]
 for j in D:
  for a in specs[j]:
   C.append((j,a));rt=0 if j==T else a-z[j]
   co=val('nfin',j)-rt*val('rt'+str(a),j)-14*val('deg'+str(a),j)+(4*a+2)*val('aeig'+str(a),j)
   co+=int(a==1)*val('plus')+comb(rt,2)*val('Tqp')-(1 if a==1 else 4 if a==-1 else 3)*val('amin'+str(a),j)
   if j in O:co+=val('on'+str(a),j)
   else:co+=(4*z[j]+8)*val('zf'+str(a),j)+sum(4*x[j][p-36]*val('df'+str(a),j,p)for p in P)
   if j in O:
    co+=sum(val('apos',*f)for f in AB if j in f and a==1)
    co+=sum(a*(val('aFmax',*f)-val('aFmin',*f))for f,y in d.F if j in f)
   else:co-=sum(val('aux'+t+'mass'+str(a),j,*f)for t,f,y in aux)
   col('population',2*co)
 col('e125',2*(val('pcap')-val('pp')-val('mm')))
 for (u,g),(v,h)in combinations_with_replacement(C,2):
  if u==v and n[u]<2:continue
  if u==T and (v==T or h==z[v])or v==T and(g==z[u]or u==T):continue
  if u in O and v in O and ((31 if u==W else u)^(31 if v==W else v)).bit_count()<=1:continue
  if {u,v}=={T,W}:continue
  co=(g==h==1)*val('pp')+(g==h==-1)*val('mm')
  for a,s,b,t in((u,g,v,h),(v,h,u,g)):
   w=str(s);co+=(b==T)*val('rt'+w,a)+val('deg'+w,a)+t*val('aeig'+w,a)+(t==1)*val('amin'+w,a)
   if a in O:co+=val('oz'+w,a,b)
   else:co+=z[b]*val('zf'+w,a)+sum(x[b][p-36]*val('df'+w,a,p)for p in P)
   if a not in O:
    co-=sum(val('aux'+t0+'edge'+w,a,*f)for t0,f,yy in aux if b in f)
  col('actual_edges',2*co)
 bounds={'star':40,'OE':693,'PE':10,'population':99,'e125':2,'actual_edges':693}
 for j,g in C:
  if j in O:continue
  for typ,f,y in aux:
   for r in range(4 if typ=='F'else 3):
    h=y[j]+r if typ=='F'else y[j]-r
    if typ=='F'and(h not in(-1,0,1,2) or(y[j]==1 and r)):continue
    if typ=='G'and y[j]==-2 and r:continue
    if typ=='G'and h*(h+1)//2>6:continue
    v=val('aux'+typ+'mass'+str(g),j,*f)+r*val('aux'+typ+'edge'+str(g),j,*f)
    v+=val(typ,*f)*(h*(h-1)//2 if typ=='F'else h*(h+1)//2)
    col('outside'+typ,2*v)
 bounds.update(outsideF=59*len(d.F),outsideG=59*len(d.G))
 print('fibers',len(AB),len(d.F),len(d.G),'outside stars',sum(n[j]for j in D if j not in O))
 assert sum(n[j]for j in D if j not in O)==59
 lower=sum(bounds[k]*mins[k]for k in bounds)
 print(idx,'stars',num['generated'],num['star'],'other literal columns',dict(num),'price terms',len(price),'two-minima',mins,'lower',lower,'two-rhs',2*rhs,'gap',lower-2*rhs,flush=True)
 assert lower>2*rhs
if __name__=='__main__':
 for p in map(int,sys.argv[1:] or (0,)):proof(p)
