from itertools import combinations_with_replacement, combinations
from math import comb
names=['P','N','I','p','n','i','C','M','D','X','H'];P,N,I,p,n,i,C,M,D,X,H=range(len(names))
def typ(r):
 sz=[3,3,3,4,4,12,4,8,58-14*r,4*r,10*r]
 out=[]; vals=[]
 for t in range(11):
  color= [0,1,2,0,1,2,3,3,3,3,3][t]; cp,cn,vw,br=[[0,4,0,10],[4,0,0,10],[0,0,0,14],[1,1,3,9]][color]
  for pp in range(min(cp,3)+1):
   for nn in range(min(cn,3)+1):
    for ff in range(min(vw,3)+1):
     if t in (P,N,I,D): hr=[(0,0,b,b)for b in range(5)]
     elif t in (p,n,i,C,M): hr=[(1,1,b,b)for b in range(4)]
     elif t==X: hr=[(1,0,5,0)]
     else: hr=[(2,0,b,b+2)for b in range(3)]
     for a,ao,b,bo in hr:
      A=a+(r-1)*ao;B=b+(r-1)*bo
      yy1=(t in (X,P))-(t in (H,C,n));yy2=(t in (X,N))-(t in (H,C,p));yy3=(t in (X,I))-(t in (H,M))
      cc=a+pp-b-(cn-nn)+4*yy1+2
      if cc!=a+nn-b-(cp-pp)+4*yy2+2:continue
      mm=a+ff-b+4*yy3+2
      dd=br-A-B-cc-mm
      row=[pp,nn,ff,cp-pp,cn-nn,vw-ff,cc,mm,dd,A,B]
      if min(row)<0 or any(xx>u-(k==t)for k,(xx,u)in enumerate(zip(row,sz))):continue
      if sum(row)!=14:continue
      # if C then actual common L is negative isolate => no B2 neighbors.
      if t==C and b:continue
      # Each X has precisely 1 common L,2 M,3 blank i,each sign 1 in p/n.
      if t==X and (pp or nn or ff or cc!=1 or mm!=2 or dd):continue
      # B0 layer private triple is Xblind, sees at most two H.
      if t in (P,N,I) and b>2:continue
      # B2 is always negative for its label, degree <=2 there.
      if t==H and b>2:continue
      # Within the Fano positive and negative tails, 7 shore sets are independent; Fano cell cols above.
      # Neighbor count in entire B1 recovers H_i-degree.
      u1=sum(row[j]for j in(p,n,i,C,M))
      if u1 != (8 if t==X else 8-2*a-2*b):continue
      key=(t,b,pp,nn,ff)
      vals.append(key);out.append(row)
 return sz,vals,out
def mat(r,get=False):
 s,v,A=typ(r)
 rows=[];rhs=[];K=len(s)
 for k in range(K):
  rows.append([int(t==k)for t,*_ in v]);rhs.append(s[k])
 for k,j in combinations(range(K),2):
  rows.append([a[j]*(t==k)-a[k]*(t==j)for (t,*_),a in zip(v,A)]);rhs.append(0)
 for k,j in combinations_with_replacement(range(K),2):
  rows.append([a[k]*(a[j]-(k==j))+a[j]*(t==k) for (t,*_),a in zip(v,A)]);rhs.append(2*s[k]*(s[j]-(k==j)))
 return s,v,A,rows,rhs

def refine(r,zs,cols):
 ans=[]
 for (t,b,pp,nn,ff),v in zip(zs,cols):
  a=1 if t in(p,n,i,C,M,X) else 2 if t==H else 0
  ao=0 if t in(X,H)else a
  zvec=[]
  for P0,L1,s in [(P,n,pp),(N,p,nn),(I,M,ff)]:
   cases=[(a,(t in(X,P0))-(t in (H,C,L1) if P0!=I else t in(H,M)))]
   if r>1:cases+= [(ao,(t==P0) -(t in (C,L1)if P0!=I else t==M))]*(r-1)
   count=0
   for h,y in cases:
    deg=h+s
    if (y==0 and deg>2)or(y==-1 and deg not in(2,3,4))or(y==1 and deg!=int(t==X)):
     count=None;break
    count+=int((y==0 and deg==2)or(y==-1 and deg==4))
   zvec.append(count)
  ans.append(zvec if all(v is not None for v in zvec)else None)
 return ans

ss,ps,cc,rows,bb=mat(2);zz=refine(2,ps,cc);ix=[k for k,q in enumerate(zz) if q is not None]
cpat=[ps[k] for k in ix];cval=[cc[k] for k in ix]
abase=[[row[k] for k in ix] for row in rows]+[[zz[k][j] for k in ix] for j in range(3)]
br=bb+[4,4,4]
from itertools import combinations,permutations,product,permutations
from collections import Counter,defaultdict
from math import comb
S=range(1,8)
def dot(p,l):return (p&l).bit_count()&1
def lm(p,z):return p[z-1]
def aids():
 out=[]
 for a,b,c in permutations(S,3):
  if a^b==c:continue
  F=tuple((a if j&1 else 0)^(b if j&2 else 0)^(c if j&4 else 0)for j in S)
  G=tuple(next(z for z in S if all(dot(F[j-1],z)==dot(j,h)for j in S))for h in S)
  out.append((F,G))
 return out
def fkey(tup):
 p,n=tup;return tuple(p),tuple(n)
def ft(a,g):
 p,n=g;return tuple(sorted(lm(a[0],x)for x in p)),tuple(sorted(lm(a[1],x)for x in n))
def fcan():
 dic={};A=aids()
 for p in combinations(S,3):
  for n in combinations(S,3):
   if (p,n) in dic:continue
   oo={ft(a,z)for a in A for z in [(p,n),(n,p)]}
   for t in oo:dic[t]=min(oo)
 return sorted(set(dic.values()))

def enc(mu,mat): return tuple(sorted(tuple(sorted((mu[i],mu[j])))for i,j in mat))
def ss(a,g):return tuple(sorted(tuple(sorted((lm(a[0],x),lm(a[1],y))for x,y in E))for E in g))
def tt(g):return tuple(sorted(tuple(sorted((y,x)for x,y in E))for E in g))
def cc(x):return tuple(sorted(x))
def configs(r):
 P,N=r;ps=cc(set(S)-set(P));ns=cc(set(S)-set(N)); mats=[((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]
 g=sorted({enc(tuple(zip(ps,j)),m)for j in permutations(ns)for m in mats})
 D={x:k for k,x in enumerate(g)}
 perms=[]
 for a in aids():
  if ft(a,r)==r:perms.append(tuple(D[ss(a,t)]for t in g))
  if ft(a,r[::-1])==r:perms.append(tuple(D[ss(a,tt(t))]for t in g))
 seen=set();out=[]
 for i in range(len(g)):
  for j in range(i,len(g)):
   if (i,j)in seen:continue
   orb={tuple(sorted((f[i],f[j])))for f in perms}
   seen.update(orb);out.append((g[i],g[j],len(orb)))
 return out
def mk(r,ga,gb):
 ps,ns=r; tt=[(x,y)for G in(ga,gb)for E in G for x,y in E];A=[0]*22
 def edge(i,j):A[i]|=1<<j;A[j]|=1<<i
 for x in S:
  for y in S:
   if dot(x,y):edge(x-1,7+y-1)
 for i,(x,y)in enumerate(tt):
  edge(14+i,x-1);edge(14+i,7+y-1)
 for i in (14,16,18,20):edge(i,i+1)
 for i,j in combinations(range(22),2):
  if (A[i]&A[j]).bit_count()+((A[i]>>j)&1)>2:return None
 return A

from functools import lru_cache
from pathlib import Path
import json, gzip,base64,hashlib,sys
f=((1,2,3),(1,4,5));gg=range(13)
P,N,I,p,n,i,C,M,D,X1,X2,H1,H2=gg
sizes=[3,3,3,4,4,12,4,8,30,4,4,10,10]
pairs=list(combinations(gg,2));p2=list(combinations_with_replacement(gg,2))
vv=[]
for j in range(2):
 for k in range(3):
  pos={9+j,k};neg={11+j}|[{6,4},{6,3},{7}][k]
  vv.append([int(t in pos)-int(t in neg)for t in gg])
def ids(m):
 while m:
  q=m&-m;yield q.bit_length()-1;m-=q
def msk(a):return sum(1<<i for i in a)
def bare(a,b):
 g=mk(f,a,b);t=[P if j in f[0]else p for j in range(1,8)]+[N if j in f[1]else n for j in range(1,8)]+[X1]*4+[X2]*4
 return g,t
au=aids();cr=sorted((x,y)for x in f[0]for y in f[1]if dot(x,y));GS=[]
for flip in range(2):
 for g in au:
  if ft(g,f[::-1]if flip else f)!=f:continue
  GS.append((flip,g))
def tr(flip,g,t):
 x,y=t
 if flip:x,y=y,x
 return(g[0][x-1],g[1][y-1])
def tag(g,p=None):
 if p is None:return tuple(tuple((x,y,-1)for x,y in e)for e in g)
 return tuple(tuple((x,y,p[2*i+j])for j,(x,y)in enumerate(e))for i,e in enumerate(g))
@lru_cache(None)
def im(flip,g,z):
 return tuple(sorted(tuple(sorted((*tr(flip,g,(x,y)),cr.index(tr(flip,g,cr[c]))if c>=0 else -1)for x,y,c in e))for e in z))
def can(aa,bb1=None):
 return min(tuple(sorted(im(flip,g,h)for h in [aa,bb1]if h is not None))for flip,g in GS)
def gbuild(zs):
 pp,nn=f;tc=[P if j in pp else p for j in range(1,8)]+[N if j in nn else n for j in range(1,8)]+[C]*4
 g=[0]*18
 def edge(i,j):g[i]|=1<<j;g[j]|=1<<i
 for a in range(7):
  for b in range(7):
   if dot(a+1,b+1):edge(a,7+b)
 for h,(a,b)in enumerate(cr):
  edge(h+14,a-1);edge(h+14,b+6)
 for c,z in enumerate(zs):
  for e in z:
   k=len(g)
   for a,b,h in e:
    q=len(g);g.append(0);tc.append(X1+c);edge(q,a-1);edge(q,b+6);edge(q,14+h)
   edge(k,k+1)
 if any((g[a]&g[b]).bit_count()>2-(g[a]>>b&1)for a,b in combinations(range(len(g)),2)):return None
 return g,tc
def prepare(board):
 if board is None:return None
 mcore,tc=board;k=len(tc);pool={j:[z for z,c in enumerate(tc)if c==j]for j in gg}
 pm=[msk(pool[c])for c in gg];counts={c:len(pool[c])for c in gg}
 full=[c for c in gg if counts[c]==sizes[c]];partial=[c for c in gg if c not in full]
 QP=list(combinations(range(k),2));key={p:j for j,p in enumerate(QP)};rr=[2-(mcore[u]>>v&1)-(mcore[u]&mcore[v]).bit_count()for u,v in QP]
 ur=len(rr);rr+= [1]*k;vr=len(rr);rr +=[0]*(k*len(partial));A0=len(rr)
 rr+= [*sizes,*[0]*78,*[2*sizes[a]*(sizes[b]-(a==b)) for a,b in p2],*[2]*6];cols=[];cmeta=[]
 def listbase(c):
  for it,(own,b,xx,yy,ii)in enumerate(cpat):
   if own!=min(c,X1) and not(own==10 and c in(H1,H2)):continue
   if c in(H1,H2) and own!=10:continue
   if c==X2 and own!=9:continue
   nr=cval[it]
   if c in(X1,X2): ex=(1,0)if c==X1 else(0,1); hs=(5,0)if c==X1 else(0,5)
   elif c in(H1,H2):ex=(2,0) if c==H1 else(0,2);hs=(b,2+b)if c==H1 else(2+b,b)
   else:ex=[nr[9]//2]*2;hs=[nr[10]//2]*2
   d=tuple([*nr[:9],*ex,*hs])
   L=[int(c==j)for j in gg]+[d[v]*(c==u)-d[u]*(c==v)for u,v in pairs]+[d[u]*(d[v]-(u==v))+d[v]*(c==u) for u,v in p2]
   for j in (0,1):
    for q in range(3):
     y=vv[3*j+q][c];h=ex[j]+d[q];L.append(int((y==0 and h==2)or(y==-1 and h==4)))
   LA=[(A0+j,z)for j,z in enumerate(L) if z]
   yield d,LA,it
 def tol(c,d,m):
  for p in gg:
   n=(m&pm[p]).bit_count()
   if not (n<=d[p]<=n+sizes[p]-counts[p]):return False
  return True
 for c in gg:
  for d,LA,it in listbase(c):
   for u in pool[c]:
    m=mcore[u]
    if tol(c,d,m):cols.append([(ur+u,1)]+[(vr+u*len(partial)+l,-d[j]+(m&pm[j]).bit_count()) for l,j in enumerate(partial)if d[j]!=(m&pm[j]).bit_count()]+LA);cmeta.append((c,m,u,d,it))
   if c not in partial:continue
   # enumerate candidate masks through all physical classes:
   us=[(j,[msk(sets)for h in range(max(0,d[j]-(sizes[j]-counts[j]-(c==j))),min(counts[j],d[j])+1) for sets in combinations(pool[j],h)]) for j in gg if pool[j]]
   for masks in product(*(arr for j,arr in us)):
    m=sum(masks);ix=list(ids(m))
    if any((x&m).bit_count()>2-((m>>j)&1) for j,x in enumerate(mcore)):continue
    xy=[key[t]for t in combinations(ix,2)]
    if any(not rr[q]for q in xy):continue
    cols.append([(q,1)for q in xy]+[(vr+u*len(partial)+partial.index(c),1)for u in ix]+LA);cmeta.append((c,m,None,d,it))
 for u in range(k):
  if not any(q[2]==u for q in cmeta):return None

 keep=[i for i,(t,m,u,d,it)in enumerate(cmeta)if not ((t==I and d[C])or(t==C and d[I])or(t==M and d[M]))]
 return rr,[cols[j]for j in keep]
def check_price(data,cert):
 b,A=data;price=dict(cert)
 target=sum(price[j]*b[j]for j in price)
 assert target<0
 for col in A:assert sum(price.get(i,0)*x for i,x in col)>=0
 return target
def no_caps_to_blind(cert):
 # 135 rows as published in the private-square lemma, plus 5 histograms per F class.
 ar=abase[:];rb=list(br)
 mp=[P if k in f[0]else p for k in range(1,8)]+[N if k in f[1]else n for k in range(1,8)]
 gm=[sum(1<<(7+y)for y in range(7)if dot(x+1,y+1))for x in range(7)]+[sum(1<<x for x in range(7)if dot(x+1,y+1))for y in range(7)]
 for t in(P,N,p,n):
  opposite=N if t in(P,p)else P
  for j in range(5):
   ar.append([int(x[0]==t and val[opposite]==j) for x,val in zip(cpat,cval)])
   rb.append(sum(int(mt==t and sum((gm[k]>>q)&1 for q,mu in enumerate(mp)if mu==opposite)==j)for k,mt in enumerate(mp)))
 z,raw=cert;w={int(k):x for k,x in raw.items()}
 assert z==7000 and sum(w[k]*rb[k]for k in w)==4416
 for j,x in enumerate(cpat):
  assert sum(w[k]*ar[k][j]for k in w)>=z*int(x[0]==C)*cval[j][I]
 assert len(ar)==155 and len(cpat)==110
def second_keys(sups,keep):
 return sorted(set(can(tag(g,u))for j in keep for g in sups[j]for u in permutations(range(4))))
def third_keys(sups,keep,singles,slots):
 base={singles[j]for j in slots};found=set()
 for j in keep:
  a,b=sups[j];opt=[[tag(g,u)for u in permutations(range(4))if can(tag(g,u))in base]for g in(a,b)]
  for ca,cb in product(*opt):found.add(can(ca,cb))
 return sorted(found)
def integer_chain(data,chain,final):
 b,A=data;remaining=set(range(len(A)))
 for raw,paid,given in chain:
  w=dict(raw);rhs=sum(w[j]*b[j]for j in w);assert rhs==paid>=0
  drop=set()
  for k in remaining:
   v=sum(w.get(j,0)*q for j,q in A[k]);assert v>=0
   if v>rhs:drop.add(k)
  assert drop and drop==set(given);remaining-=drop
 return check_price((b,[A[k]for k in sorted(remaining)]),final)
def ledger_round(keys,fun,ledger,phase):
 from collections import Counter
 ct=Counter();kept=[]
 for j,key in enumerate(keys):
  name=str(j);bank=ledger.get(name);board=fun(key)
  if board is None:
   assert bank is None;ct['graph']+=1;continue
  if bank is None:
   kept.append(j);ct['open']+=1;continue
  if bank=='missing':
   assert prepare(board) is None;ct['named no row']+=1;continue
  d=prepare(board);assert d is not None
  if isinstance(bank,dict):
   integer_chain(d,bank['cut'],bank['final']);ct['integer chain']+=1
  else:check_price(d,bank);ct['price']+=1
 print(phase,len(keys),dict(ct),flush=True)
 return kept
def read_bank():
 code=Path(__file__).with_name('prices.json.gz.b64').read_bytes();blob=gzip.decompress(base64.b64decode(code))
 assert hashlib.sha256(blob).hexdigest()==BANKSHA
 return json.loads(blob)
def replay():
 raw=read_bank();no_caps_to_blind(raw['cap'])
 sups=[(a,b)for a,b,m in configs(f)if mk(f,a,b)is not None];assert len(sups)==159
 oo=ledger_round(sups,lambda key:bare(*key),raw['bare'],'two keys, 22 named vertices')
 assert len(oo)==15
 sk=second_keys(sups,oo);assert len(sk)==36
 so=ledger_round(sk,gbuild,raw['single'],'one cap matching, 22 named vertices')
 assert len(so)==19
 rest=third_keys(sups,oo,sk,so);assert len(rest)==1309
 left=ledger_round(rest,gbuild,raw['double'],'both cap matchings, 26 named vertices')
 assert not left
 print('PASS: a genuine 230 cannot pay two different three-source 125 matching keys.')
BANKSHA='bf10ce88cdc6e371dadf55a904ac2841156b949eb5ccffd958cb70dfc6982430'
if __name__=='__main__':replay()
