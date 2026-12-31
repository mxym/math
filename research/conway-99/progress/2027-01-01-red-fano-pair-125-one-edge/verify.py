"""Exact rank-free support and integer-count audit. Python >=3.10 and a C++17 compiler."""
from pathlib import Path
import sys,json,tempfile,subprocess,itertools,collections
from collections import Counter
from itertools import combinations,permutations,product
if not __debug__: raise RuntimeError("do not disable assertions")
P=Path(__file__).resolve().parent
Y=[8,10,12];Z=[21,23,25];v=range(33)
e0=[(i+13*(t and i>0),j+7+13*t)for t in (0,1)for i in range(7)for j in range(7)if ((i+1)&(j+1)).bit_count()%2]
def makes(G):
 A=[0]*33
 for i,j in G:A[i]|=1<<j;A[j]|=1<<i
 return A
def matched(t):
 if not t:yield [];return
 for j in t[1:]:
  for m in matched([x for x in t[1:]if x!=j]):yield [(t[0],j)]+m
nf={7,9,11,13};ng={20,22,24,26}
def boards(g):
 A=makes(e0+g);n0=[i for i in range(27)if A[0]>>i&1];F=list(range(7,14));G=list(range(20,27))
 need=lambda i:2-(A[i]>>0&1)-(A[i]&A[0]).bit_count()
 bx={i:need(i)for i in F};by={i:need(i)for i in G};ds={}
 for i in F:
  l=[]
  for j in G:
   if not by[j] or i in nf and j in ng:continue
   if (A[i]&A[j]).bit_count()+(A[i]>>j&1)>=2:continue
   N=(1<<i)|(1<<j)|1
   if any((a&N).bit_count()>2-(N>>k&1)for k,a in enumerate(A[:27])):continue
   l.append(j)
  if bx[i]:ds[i]=list(combinations(l,bx[i]))
 I=sorted(ds,key=lambda i:len(ds[i]))
 def rec(k,H):
  if k<len(I):
   i=I[k]
   for B in ds[i]:
    if any(by[j]==0 for j in B):continue
    for j in B:by[j]-=1
    yield from rec(k+1,H+[(i,j)for j in B])
    for j in B:by[j]+=1
   return
  assert len(H)==6 and not any(by.values())
  E1=[27+t for t,(i,j)in enumerate(H)if i not in nf and j not in ng]
  for pairs in matched(E1):
   if any(set(H[i-27])&set(H[j-27])for i,j in pairs):continue
   B=makes(e0+g+[(k,i)for k,e in enumerate(H,27)for i in (0,*e)]+pairs)
   if all((r&B[i]).bit_count()<=2-(r>>i&1)for j,r in enumerate(B)for i in range(j)):yield B
 yield from rec(0,[])
def support():
 tr=[[[]]+[[i+13*bool(t and i),7+j+13*t]for i in range(7)for j in range(7)if not (i==0)]for t in (0,1)]
 return sorted({sum(1<<i for i in set(a+b))for a,b in itertools.product(*tr)})
D0=support();assert len(D0)==43**2
def dom(A):
 n=len(A);B=[[2-(A[i]>>j&1)-(A[i]&A[j]).bit_count()for j in range(n)]for i in range(n)];E=list(itertools.combinations(range(n),2));T=[B[i][j]for i,j in E]
 FORB=[sum(1<<j for j in range(n)if i!=j and B[i][j]<=0)for i in range(n)]
 W=[]
 for x in D0:
  H=[i for i in range(27)if x>>i&1]
  if any(y&x for y in [FORB[z]for z in H]):continue
  d=2-(x&A[0]).bit_count()
  if d<0:continue
  for t in itertools.combinations(range(27,33),d):
   g=x+sum(1<<k for k in t);hh=H+list(t)
   if any(FORB[z]&g for z in t):continue
   if any((g&y).bit_count()>2-(g>>z&1)for z,y in enumerate(A)):continue
   W.append(g)
 return E,T,W
itr=itertools.combinations
cs=lambda T:sum(1<<x for x in T)
p0=[cs(range(7)),1|cs(range(14,20))];m0=[cs(range(7,14)),cs(range(20,27))]
def oldroles(A,i,h):
 v=1<<i
 return 0 if p0[h]&v else 1 if m0[h]&v else 2 if not A[i]&(p0[h]|m0[h]) else 3
cap=((0,4,0,10),(4,0,0,10),(0,0,0,14),(1,1,3,9))
def cols(A,sel):
 E,T,D=dom(A);A=A[:];n=33
 for h in sel:
  Z=[];slot=h&A[0];F=[(y&h).bit_count()for y in A];hard=cs(j for j,r in enumerate(F)if r==2-(h>>j&1))
  
  for d in D:
   if d&A[0]==slot:continue
   E=(d&h).bit_count()
   if E>2:continue
   Z.append(d)
   if E>1 or d&hard:continue
   if any((d&A[j]).bit_count()>=2-(d>>j&1) for j in range(n)if h>>j&1):continue
   # genuinely outside f,g with neither pair seeing the other
   if any(not(d&(p0[t]|m0[t]))and not(h&(p0[t]|m0[t])) for t in range(2)):continue
   Z.append(d|1<<n)
  D=Z;A=[a|((h>>i&1)<<n) for i,a in enumerate(A)]+[h];n+=1
 return A,D
def rows(A,D):
 n=len(A);C=len(D);U=(1<<C)-1;inc=[cs(y for y,d in enumerate(D)if d>>i&1)for i in range(n)]
 r=[];app=lambda S,v:r.append((S,v))
 for i,s in enumerate(inc):app(s,14-A[i].bit_count())
 for i,j in itr(range(n),2):
  rhs=2-(A[i]>>j&1)-(A[i]&A[j]).bit_count();app(inc[i]&inc[j],rhs)
 # enough to use separate blind populations and common-blind row
 bl=[cs(y for y,d in enumerate(D)if not d&(p0[h]|m0[h]))for h in range(2)]
 for h in range(2):
  binn=cs(i for i in range(n)if oldroles(A,i,h)==2)
  app(bl[h],15-binn.bit_count())
  for i,s in enumerate(inc):
   t=oldroles(A,i,h);app(s&bl[h],cap[t][2]-(A[i]&binn).bit_count())
 app(bl[0]&bl[1],3-sum(all(oldroles(A,i,h)==2 for h in range(2))for i in range(n)))
 return r
def model(A,sel):
 A,D=cols(A,sel);d=collections.defaultdict(list)
 for j,y in enumerate(D):d[y&A[0]].append(j)
 assert len(d)<=99-len(A)
 if len(d)!=99-len(A):return None,None,D
 S=[cs(d[k])for k in sorted(d)];R=rows(A,D)
 return S,R,D
def subsets(x):
 while x:
  y=x&-x;yield y.bit_length()-1;x^=y
def prop(S,R):
 nn=0
 while 1:
  moved=False
  for r,T,ls in R:
   hi=0;lo=0;v=[]
   for k in ls:
    a=S[k];b=a&r
    if a==b:hi+=1;lo+=1
    elif b:hi+=1;v.append((k,b))
   if T<lo or T>hi:return False
   if v and (T==lo or T==hi):
    for k,b in v:S[k]=b if T==hi else S[k]^b
    moved=True
  if not moved:return True
def audit(R,i,cert):
 C=len(R);T=sum(v*R[int(j)][1] for j,v in cert.items());assert T<0,(i,T)
 pos=collections.defaultdict(int);coll=0
 for j,v in cert.items():
  r,_=R[int(j)];coll|=r
  for k in subsets(r):pos[k]+=v
 assert all(v>=0 for v in pos.values()),i
 return len(cert)
def direct(A,D,cert):
 S=[cs(j for j,d in enumerate(D)if d>>i&1)for i in range(33)]
 R=[((1<<len(D))-1,66)]+[(r,14-A[i].bit_count())for i,r in enumerate(S)]
 for i,j in combinations(range(33),2):R.append((S[i]&S[j],2-(A[i]>>j&1)-(A[i]&A[j]).bit_count()))
 R+=[(cs(j for j,d in enumerate(D)if not d&((1<<27)-1)),3)]
 return audit(R,'direct',cert)
def tree(A,sel,v,tally):
 AA,D=cols(A,sel);R=rows(AA,D)
 if 'eq' in v:
  tally['priced']+=1;tally['terms']+=audit(R,sel,v['eq']);return
 S,R2,D2=model(A,sel);assert D2==D
 good=S is not None and prop(S,[(r,t,[i for i,a in enumerate(S)if a&r])for r,t in R2])
 if 'prop' in v:assert not good;tally['prop']+=1;return
 assert good
 slot=v['slot'];S0=[a for a in S if slot==D[next(subsets(a))]&A[0]];assert len(S0)==1
 options={D[j] for j in subsets(S0[0])};assert options==set(map(int,v['leaves']))
 for d in sorted(options):tree(A,sel+(d,),v['leaves'][str(d)],tally)
def verify():
 with tempfile.TemporaryDirectory() as w:
  binary=Path(w)/'atlas'
  subprocess.run(['g++','-O3','-std=c++17',str(P/'atlas.cpp'),'-o',str(binary)],check=True)
  lines=subprocess.check_output([str(binary)],text=True).splitlines()
 keys=[x for x in lines if x.startswith('B')];assert keys==['B 14 14','B 14 42','B 14 44','B 42 42','B 42 44','B 44 44']
 L=[list(map(int,x.split()))for x in lines if not x.startswith('B')];assert len(L)==4846
 c0=json.loads((P/'s2-prices.json').read_text());c1=json.loads((P/'branches.json').read_text())
 st=Counter();ids=set();tally=Counter()
 for i,row in enumerate(L):
  g=[divmod(x,27)for x in row]
  sig=sum(u in Y and v in Z for u,v in g);st[sig]+=1
  if sig!=2:continue
  B=list(boards(g))
  if not B:continue
  assert len(B)==1 and i not in ids;ids.add(i);A=B[0]
  if str(i) in c0:
   _,_,D=dom(A);tally['direct_terms']+=direct(A,D,c0.pop(str(i)));tally['direct']+=1
  else:
   v=c1.pop(str(i))
   if 'base' in v:v={'eq':v['base']}
   tree(A,(),v,tally)
 assert not c0 and not c1 and len(ids)==40 and st[2]==368
 print('PASS',sorted(st.items()),len(ids),sorted(tally.items()),flush=True)
if __name__=='__main__':verify()
