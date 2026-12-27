# Python >=3.10. Standard library only. Every final separation uses Python integers.
from itertools import combinations,permutations,product
from collections import Counter
from functools import cache
P=range(6); pairs=list(combinations(P,2))
def patterns(v):
 A=(0,1,2);B=(3,4,5)if v==0 else(2,3,4)
 U=[{*A},{*B}]
 deg=[6-sum(i in u for u in U) for i in P]
 cap=[2-sum(set(pair)<=u for u in U) for pair in pairs]
 perms=[pp for pp in permutations(P) if {frozenset(pp[i]for i in g) for g in U}=={frozenset(g)for g in U}]
 maps=[[pairs.index(tuple(sorted((pp[i],pp[j]))))for i,j in pairs]for pp in perms]
 def rec(k,ds,partial):
  if k==len(pairs): 
   if any(ds):return
   p=tuple(partial)
   if all(p<=tuple(p[i] for i in mp)for mp in maps):yield p
   return
  i,j=pairs[k]
  for a in range(min(ds[i],ds[j],cap[k])+1):
   ds[i]-=a;ds[j]-=a
   if all(ds[t]<=sum(cap[z] for z,e in enumerate(pairs[k+1:],k+1) if t in e)for t in (i,j)):
    yield from rec(k+1,ds,partial+[a])
   ds[i]+=a;ds[j]+=a
 return rec(0,deg,[])
from fractions import Fraction as F
from math import gcd,lcm
from itertools import combinations_with_replacement
from collections import Counter

def graph(v,p):
    A=(0,1,2);B=(3,4,5) if v==0 else (2,3,4)
    Q=[A,B]+[edge for edge,freq in zip(pairs,p) for _ in range(freq)]
    assert len(Q)==17
    C=[[0]*23 for _ in range(23)];C[6][7]=C[7][6]=1
    for j,X in enumerate(Q,6):
        for i in X:C[i][j]=C[j][i]=1
    return C,Q


# Build supergraph recipes from the 62 global s graphs, for a double-positive
# anchor pair with exactly one outside common site (in all cases studied below).
def recipes():
 rec=set()
 perml=[tuple(z) for z in permutations(range(4))]
 for v in [0,1]:
  for pattern in patterns(v):
   _,Q=graph(v,pattern)
   for p,q in combinations(range(6),2):
    rest=[x for x in range(6) if x not in (p,q)]
    zero=[i for i,a in enumerate(Q) if p not in a and q not in a]
    both=[i for i,a in enumerate(Q) if p in a and q in a]
    for outside in [*zero,*both]:
     t=int(outside in both); b=len(both)-t
     if b not in (0,1):continue
     nr=[i for i in zero if i!=outside]
     if len(nr)>6 or len(nr)<4:continue
     poss=[tuple(sorted(sum(1<<j for j in range(4) if rest[pi[j]] in Q[i]) for i in nr)) for pi in perml]
     rec.add((b,t,min(poss)))
 return sorted(rec)
def load_rec():
 L=recipes()
 print('(+,+), l=1: signed R base types',len(L),Counter((b,t)for b,t,pat in L),flush=True)
 return L


def subsets(k):return [i for i in range(1<<k)]
def adjacency(base,i,j):
 base[i]|=1<<j;base[j]|=1<<i
def ok_edges(G):
 for i in range(10):
  a=G[i]
  for j in range(i):
   if (a&G[j]).bit_count()+(a>>j&1)>2:return False
 return True
def boards(pat):
 neg=len(pat); n=4+neg
 B=[0]*10
 for i,row in enumerate(pat):
  for j in range(4):
   if row>>j&1:adjacency(B,j,4+i)
 tri=[4+i for i,row in enumerate(pat) if row.bit_count()==3]
 assert len(tri)<=2
 if len(tri)==2:adjacency(B,*tri)
 if n==10:yield B[:];return
 zrows=[]
 for w in subsets(n):
  h=(w&15).bit_count()
  if h>2 or (w>>4).bit_count()>h+2:continue
  if any((B[j]&w).bit_count()+(w>>j&1)>2 for j in range(n)):continue
  zrows.append(w)
 for ww in combinations_with_replacement(zrows,10-n):
  for zedge in range(2 if n==8 else 1):
   G=B[:]
   for z,w in enumerate(ww,n):
    G[z]=w
    for j in range(n):
     if w>>j&1:G[j]|=1<<z
   if zedge:adjacency(G,8,9)
   if sum(x.bit_count() for x in G)<28:continue
   if ok_edges(G):yield G

ET={114:(12,),115:(12,13),116:(13,14),117:(14,15),118:(14,15,16)}
def signatures(neg):
 out=[]
 for i,j in combinations(range(10),2):out.append(('00',((i,-1),(j,-1))))
 for i in range(10):out.append(('-1',((i,-2),)))
 # j=-2 impossible at an s-positive, j=+2 impossible at an s-negative.
 for i in range(4,10):
  for j in range(10):
   if i!=j and not 4<=j<4+neg:out.append(('pm2',((i,-3),(j,1))))
 return out
def triangle_stats(G):
 deg=[x.bit_count() for x in G]
 tr=[sum((v&G[j]).bit_count() for j in range(10) if v>>j&1)//2 for v in G]
 return deg,tr,sum(tr)//3
def original():
 H=Counter();examples={}; record=[]
 for b,t,pat in load_rec():
  neg=len(pat)
  sig=signatures(neg)
  for G in boards(pat):
   ds,tr,trr=triangle_stats(G);a=sum(ds)//2;H['R']+=1
   if trr>4:continue
   for name,deltas in sig:
    # y_i=1+d_i; here use transfer-inequality slack for contacts to common sites.
    J=dict(deltas)
    S=[2-d-4*J.get(i,0)-sum(j for x,j in deltas if v>>x&1) for i,(d,v) in enumerate(zip(ds,G))]
    if min(S)<0:continue
    if name=='pm2':
     assert ((G[deltas[1][0]]>>(deltas[0][0]))&1) and ds[deltas[1][0]]==1
    # Nonanchor triangles: 12 anchored, trr wholly internal, and an additional
    # triangle can meet at most two R vertices. Rowwise deficits use real degree.
    # A neighbor cannot meet both common sites (they already share p,q).
    states={(0,0,0,0)}
    for i,sl in enumerate(S):
     opts=[(0,0,ds[i]-3-tr[i])]
     if sl>=2:opts.append((1,0,ds[i]-4-tr[i]))
     if sl>=3:opts.append((0,1,ds[i]-5-tr[i]))
     ns=set()
     for ji,jo,sm,mx in states:
      for ii,oo,du in opts:
       h=max(0,du);k=ji+ii;m=jo+oo
       if a+100-k-2*m<114:continue
       if k+m>10 or sm+h>2*(4-trr) or max(mx,h)>4-trr:continue
       ns.add((k,m,sm+h,max(mx,h)))
     states=ns
     if not states:break
    sols=set()
    for ji,jo,sm,mx in states:
     e=a+100-ji-2*jo
     for tt in ET.get(e,()):
      if trr+max(mx,(sm+1)//2)<=tt-12:sols.add((e,tt))
    if sols:
     assert t==0 and name=='00'
     for tmask in range(1<<10):
      if any(S[i]<2 for i in range(10) if tmask>>i&1):continue
      coable=sum(1<<i for i in range(10) if S[i]>=3 and not tmask>>i&1)
      sub=coable
      while True:
       ji=tmask.bit_count();jo=sub.bit_count();e=100+a-ji-2*jo
       dS=[ds[i]+4-((tmask>>i)&1)-2*((sub>>i)&1) for i in range(10)]
       ei=sum((G[i]&tmask).bit_count() for i in range(10) if tmask>>i&1)//2
       knownTR=[tr[i]+((G[i]&tmask).bit_count() if tmask>>i&1 else 0) for i in range(10)]
       missing=[max(0,d-7-k) for d,k in zip(dS,knownTR)]
       rcERR=False
       for w in (tmask,sub):
        if any((a0&w).bit_count()+(w>>i&1)>2 for i,a0 in enumerate(G)):rcERR=True
       if not rcERR:
        for ee,tt in sols:
         if e!=ee or trr+ei+max(max(missing),(sum(missing)+1)//2)>tt-12:continue
         if b and any((tmask>>i&1) and (sum(1 for j in range(4) if G[i]>>j&1)==2 or (G[i]>>4 & ((1<<neg)-1))) for i in range(4,4+neg)):continue
         if b and (tmask&15).bit_count()>1:continue
         if not b and (tmask&15).bit_count()>0:continue # a zero common site already touches both positive anchors; height<=2
         if (sub&15):continue # surviving ordinary common site is zero
         record.append((b,t,list(pat),G,list(deltas),tmask,sub,e,tt))
       if not sub:break
       sub=(sub-1)&coable
    for e,tt in sols:
     H[b,t,name,e,tt]+=1
     examples.setdefault((b,t,name,e,tt),(pat,G,deltas,a,trr))

 assert H['R']==37562
 stages=Counter({k:v for k,v in H.items() if isinstance(k,tuple)})
 assert sum(stages.values())==362 and len(record)==362
 print('37,562 R boards; intermediate signatures',sorted(stages.items()))
 return record
from collections import Counter
from itertools import combinations,product
import json,zlib,base64
def columns(row):
 b,t,pat,G,deltas,mi,mo,e,T=row; assert t==0
 J=dict(deltas);neg=len(pat); N=((1<<neg)-1)<<4; P=15; maskall=(1<<10)-1
 ir=lambda m,i:m>>i&1
 BC=int.bit_count
 v=[1+J.get(i,0) for i in range(10)]
 d=[BC(w)for w in G];dr=[d[i]+4-ir(mi,i)-2*ir(mo,i) for i in range(10)]
 rim=[sum(BC(G[i]&G[j]) for j in range(10) if ir(G[i],j))//2 for i in range(10)];trr=sum(rim)//3
 rri=[BC(G[i]&mi)*ir(mi,i) for i in range(10)]
 RRC=sum(rri)//2; extra=T-12-trr-RRC
 slack=[6-4*v[i]-sum(v[j]for j in range(10)if ir(G[i],j))-2*ir(mi,i)-3*ir(mo,i)for i in range(10)]
 rem=[max(0,dr[i]-7-rim[i]-rri[i])for i in range(10)]
 degN=[]
 for i in range(10):
  ht=BC(G[i]&15)
  needed=6 if i<4 else ht-2 if ir(N,i) else ht+2
  degN.append(needed-BC(G[i]&N)-b*ir(mi,i))
 if min(degN)<0:return None
 pairs=list(combinations(range(10),2));pairCaps=[2-ir(G[i],j)-BC(G[i]&G[j])-ir(mi,i)*ir(mi,j)-ir(mo,i)*ir(mo,j) for i,j in pairs]
 if min(pairCaps)<0:return None
 eq=[24,12-2*b,2,2,2]+[4-2*ir(mi|mo,i) for i in range(10)]+slack
 up0=[1,extra,2*extra]+degN+[1-x for x in degN]+pairCaps+[sum(degN[:4])-2,3-sum(degN[:4]),1-sum(degN[4:4+neg])]
 A=[];B=[];tags=[]
 pieces=[sum(1<<i for i in range(10) if rem[i])] # R subset for joint triangle prices
 for i in range(10):
  if rem[i] and (1<<i) not in pieces:pieces.append(1<<i)
 up=up0+[extra-sum(rem[i] for i in range(10)if ir(sec,i)) for sec in pieces]
 for mask in range(1024):
  inc=[ir(mask,i)for i in range(10)];pc=BC(mask&P); nc=BC(mask&N)
  paired=[inc[i]*inc[j] for i,j in pairs]
  if any(p and a<1 for p,a in zip(paired,pairCaps)):continue
  kr=[inc[i]*BC(G[i]&mask) for i in range(10)]; kt=sum(kr)//2
  if kt>extra:continue
  for base in (2,3,4):
   mc=mo if base==2 else mi if base==3 else 0
   if any(BC(G[i]&mask)+inc[i]+ir(mc,i)>2 for i in range(10)):continue
   # The anchor already sees u and each of the two common neighbors.
   if BC(mask&mi)>(base!=3) or BC(mask&mo)>(base!=2):continue
   for sg in (0,1):
    if sg and (pc not in (1,2) or nc+b*(base==3)>pc-1):continue
    if not sg and (pc>1 or nc+b*(base==3)>pc+3):continue
    for g in range(-1,4):
     if g==3 and sg:continue
     if any((g+1)*s>q for s,q in zip(inc,slack)):continue
     need=max(0,base+sum(inc)-7-(base!=2)-kt)
     if need+2*kt>2*extra:continue
     pvec=[int(g==3),kt,2*kt+need]
     eqcol=[1,sg,g,int(base==2),int(base==3)]+inc+[(g+1)*s for s in inc]
     incol=pvec+[sg*s for s in inc]+[-sg*s for s in inc]+paired+[sg*pc,-sg*pc,-sg*nc]+[kt-sum(kr[i] for i in range(10)if ir(sec,i)) for sec in pieces]
     A.append(eqcol);B.append(incol);tags.append((mask,sg,g,base))
 return ([x+y for x,y in zip(A,B)],eq+up,len(eq)) if A else None


PRICES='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'

def replay():
 rows=original()
 prices=json.loads(zlib.decompress(base64.b64decode(PRICES)))
 assert len(prices)==len(rows)==362
 ncols=0;minimum=None
 for row,y in zip(rows,prices):
  result=columns(row)
  assert result is not None
  table,r,neq=result
  assert len(y)==len(r) and all(isinstance(k,int) for k in y)
  assert all(t<=0 for t in y[neq:])
  assert all(sum(a*b for a,b in zip(y,col))<=0 for col in table)
  gain=sum(a*b for a,b in zip(y,r))
  assert gain>0
  ncols+=len(table); minimum=gain if minimum is None else min(minimum,gain)
 print('PASS: all 362 strict integer certificates on',ncols,'exclusive-shore columns; minimum strict RHS',minimum)
 print('Selected E212/U35/M2/R6: exactly one outside common neighbor impossible; both common neighbors must be outside.')
if __name__=='__main__':replay()
