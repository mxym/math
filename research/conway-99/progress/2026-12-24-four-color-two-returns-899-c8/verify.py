# Required NumPy/SciPy. Run "python3 verify.py [shard n-shards]".
# Optional: --prices prints complete integral row multiplier vectors per exclusion.
import numpy as np,itertools,sys
PRINT_PRICES='--prices' in sys.argv
if PRINT_PRICES:sys.argv.remove('--prices')
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
def go(ms):
 sg=np.array([tuple(1 if i==j else -1 for j in range(3)) for i in range(3)]+[tuple(d*(i==j) for j in range(3)) for d in [1,-1] for i in range(3)]+[(0,0,0),(0,0,0),(0,1,1)])
 z=np.array([1]*3+[-1]*3+[0]*3+[-1,0,-1])
 n=np.array([1]*3+[m-1-int(i>0) for i,m in enumerate(ms)]+[m-2 for m in ms]+[40-sum(ms),0,1]);n[10]=99-sum(n)
 cols=[]
 for c in range(12):
  for t in itertools.product(range(2),repeat=3):
   t=np.array(t);rho=sum(t)
   for hh in range(2):
    for ga in itertools.product(range(5),repeat=3):
     ga=np.array(ga);eta=ga+np.array([0,hh,hh])+2*t-rho+4*sg[c];Y=6+4*z[c]+rho-sum(ga)-hh;O=14-rho-sum(ga)-sum(eta)-Y-hh
     d=np.array([*t,*ga,*eta,Y,O,hh])
     if np.min(d)<0 or np.any(d>n-np.eye(12,dtype=int)[c]):continue
     po=ga+t+np.array([0,hh,hh]);ne=eta+rho-t
     if any((sg[c,j]==1 and (po[j] or ne[j]!=4)) or(sg[c,j]==-1 and (ne[j] or po[j]!=4)) or (sg[c,j]==0 and po[j]>(2 if ms[j]==8 else 3)) for j in range(3)):continue
     Cf=np.array([(3 if c==j else -t[j])-z[c]-sg[c,j] for j in range(3)])
     if min(Cf)<0 or max(Cf)>1:continue
     if sum(Cf)>=2 and z[c]!=-1:continue
     cols.append((c,d,Cf))
 return cols
from collections import defaultdict
def models(ms):
 for adj0 in range(2):
  for c in itertools.product(range(3),repeat=3):
   if c[1]>c[2]:continue
   for g in range(3):
    ns={}
    def put(j,t,n):
     if n:ns[j,t]=n
    for i,m in enumerate(ms):
     a,b=[j for j in range(3) if j!=i];u=4-adj0*int(i>0 and a==0);v=4-adj0*int(i>0 and b==0)
     put(i,0,1);put(i+3,0,m-1-int(i>0)-u-v+c[i]);put(i+3,1<<a,u-c[i]);put(i+3,1<<b,v-c[i]);put(i+3,7^(1<<i),c[i]);put(i+6,0,m-6);put(i+6,1<<i,4)
    L=40-sum(ms)
    for i in range(3):
     put(9,7^(1<<i),2-c[i]-g);put(9,1<<i,sum(c)-c[i]-2+g+int(i==0)*adj0)
    put(9,7,g);put(9,0,L-adj0-sum(c)-g);put(11,adj0,1);put(10,0,99-sum(ns.values()))
    if min(ns.values())>0:yield c,g,adj0,ns
def run(ms,bs,ns,solve=True):
 gkeys=sorted(ns)
 l=len(gkeys);gix={x:i for i,x in enumerate(gkeys)}
 sizes=np.array([ns[g] for g in gkeys]);gby=[[gix[k] for k in gkeys if k[0]==s] for s in range(12)]
 def wbit(i,t):return [(t>>j)&1 for j in range(3)]
 def vals(s):
  return [((1 if s==j else -1) if s<3 else (int(s==3+j)-int(s==6+j)+int(s==11 and j>0))) for j in range(3)]
 def zval(s):return 1 if s<3 else -1 if s in (3,4,5,9,11) else 0
 val=[vals(s) for s,t in gkeys]
 coc=[sum((3*int(s==j)-((t>>j)&1)-zval(s)-val[i][j])<<j for j in range(3)) for i,(s,t) in enumerate(gkeys)]
 cb=defaultdict(list)
 for s,d,Cf in bs:
  t=sum(int(d[j])<<j for j in range(3));cb[s,t].append(d)
 total=[];tms=[[((t>>j)&1) for j in range(3)] for _,t in gkeys]
 for ix,(s,t) in enumerate(gkeys):
  if s<3:
   total.append((ix,[(j,int(n)) for j,((gs,gt),n) in enumerate(zip(gkeys,sizes)) if gt>>s&1]));continue
  tar=[2-((t>>j)&1) for j in range(3)]
  sub=[]
  for k in range(3,12):
   gg=[j for j in gby[k] if not(coc[j]&coc[ix]) and not(any(a*b>0 for a,b in zip(val[ix],val[j]))) and ((gkeys[j][1]&t).bit_count()<2)]
   sub.append(gg)
  def options(gg,count,tar):
   if not gg:
    if not count:yield [],tar
    return
   j=gg[0];bb=tms[j];mn=count if len(gg)==1 else 0
   mx=min(count,sizes[j]-int(j==ix),*(a for a,b in zip(tar,bb) if b),99)
   for h in range(mn,mx+1):
    nt=[a-h*b for a,b in zip(tar,bb)]
    for ans,nnt in options(gg[1:],count-h,nt):
     yield ([(j,h)]+ans if h else ans),nnt
  for d in cb[s,t]:
   seq=sorted(range(3,12),key=lambda k:(len(sub[k-3]),-d[k]))
   def rec(i,ts,terms):
    if i==9:
     if not any(ts):total.append((ix,terms))
     return
    k=seq[i]
    for out,nt in options(sub[k-3],d[k],ts):rec(i+1,nt,terms+out)
   rec(0,tar,[(j,1) for j in range(3) if t>>j&1])
  if not total or total[-1][0]!=ix:return ('nosource',ix,len(total))
 if not solve:return gkeys,sizes,coc,total

import itertools,numpy as np
from collections import Counter,defaultdict
B=[53,77,83,106,154,166,169,212]
AA=np.zeros((16,16),int)
for i in range(8):
 for j,c in enumerate(B):
  AA[i,8+j]=AA[8+j,i]=(c>>i)&1
AU=[]
for p in itertools.permutations(range(8)):
 cb=[sum(((x>>i)&1)<<p[i] for i in range(8)) for x in B]
 if sorted(cb)==B:AU.append(tuple(p)+tuple(8+B.index(x) for x in cb))
def cr(x):return min((a[r],min(a[u],a[v]),max(a[u],a[v])) for r,u,v in [x] for a in AU)
rr=Counter(cr((r,c,d)) for r in range(8) for c,d in itertools.combinations(range(8,16),2) if AA[r,c]+AA[r,d]==0 and int(AA[c]@AA[d])==2)
assert sorted(rr.values())==[8]*5
print('orbits',rr,flush=True)

import gc,os
from scipy.sparse import csr_matrix,vstack
def base(ms):
 bs=go(ms); ns=next(d for c,g,adj,d in models(ms) if (c,g,adj)==((2,2,2),0,1));return run(ms,bs,ns,False)
def solve_c8(rt,data):
 kk,nn,cc,ll=data
 r,c,d=rt
 C=[kk.index((0 if i==r else 1 if i==c else 2 if i==d else 3 if i<8 else 6,0 if i in rt else 2*AA[i,c]+4*AA[i,d] if i<8 else AA[i,r])) for i in range(16)]
 oldcore=set(C); exc=[j for j in range(len(kk)) if j not in oldcore];nn2=np.r_[np.ones(16,int),nn[exc]]
 G=len(nn);I=len(nn2);eye=np.eye(G,dtype=int)[C]
 Tmask=defaultdict(list)
 def key(mu):return tuple((mu@eye)[i] for i in sorted(oldcore))
 for he in range(3):
  for P in itertools.combinations(range(8),he):
   if he==2 and AA[P[0]]@AA[P[1]]==2:continue
   for N in itertools.combinations(range(8,16),he):
    if he==2 and AA[N[0]]@AA[N[1]]==2:continue
    v=np.zeros(16,int);v[list(P+N)]=1
    if max(v+AA@v)>2:continue
    Tmask[key(v)].append(v)
 ix=[];rows=[]
 for j,dd in ll:
  od=np.zeros(G,np.int8);od[[a for a,b in dd]]=[b for a,b in dd]
  k=tuple(od[i] for i in sorted(oldcore))
  if j in oldcore:fl=[(i,AA[i]) for i in range(16) if C[i]==j and key(AA[i])==k]
  else:fl=[(16+exc.index(j),v) for v in Tmask[k]]
  for i,v in fl:
   ix.append(i);rows.append(np.r_[v,od[exc]])
 D=np.array(rows,dtype=np.int16).T.copy();ix=np.array(ix);del rows
 g_arr=np.array([kk[c][0] for c in C+exc],int)
 sig=np.array([[(1 if k==j else -1) if k<3 else int(k==j+3)-int(k==j+6)+int(k==11 and j>0) for k in g_arr] for j in range(3)])
 # enforce the actual equitable law at intersection eleven; at other distances impose only coclique neighbors
 coc=np.array([cc[k] for k in C+exc],int);Dco=np.array([D[(coc&(1<<j))!=0].sum(axis=0) for j in range(3)])
 ok=np.all(Dco==np.array([np.where((coc[ix]&(1<<j))!=0,0,4) for j in range(3)]),axis=0)
 for a,b in itertools.combinations(range(3),2):
  A=(coc>>a)&1;B=(coc>>b)&1;nJ=nn2[A*B==1].sum()
  if nJ!=11:continue
  ds=D[(A==1)&(B==0)].sum(axis=0);ds0=np.where(B[ix],4,0)
  ok &= np.where(A[ix]+B[ix]==0,(ds==1)|(ds==2),ds==4*((B[ix]==1)&(A[ix]==0)))
 D=D[:,ok];ix=ix[ok];J=D.shape[1]
 print('start',rt,J,[(i,int((ix==i).sum())) for i in range(I) if not np.any(ix==i)],flush=True)
 E=(np.arange(I)[:,None]==ix)
 if not np.all(E.any(axis=1)):return ('NO',J)
 rows=[];rhs=[];names=[]
 def add(a,b,n):
  if not np.any(a) and not b:return
  rows.append(csr_matrix(a));rhs.append(b);names.append(n)
 for i in range(I):
  add(E[i],nn2[i],('c',i))
  for j in range(i+1):
   if i!=j:add(E[i]*D[j]-E[j]*D[i],0,('e',i,j))
   add(D[i]*D[j]+E[i]*D[j],2*nn2[i]*nn2[j]+12*(i==j)*nn2[i],('p',i,j))
 M=vstack(rows,format='csr',dtype=np.int32);rhs=np.array(rhs);del rows;gc.collect()
 from scipy.sparse import eye,hstack
 sol=linprog(np.r_[np.zeros(J),np.ones(2*len(rhs))],A_eq=hstack((M,eye(len(rhs)),-eye(len(rhs)))),b_eq=rhs,method='highs')
 print(rt,'PRICE',None if sol.x is None else sol.fun,flush=True)
 if sol.x is None or sol.fun<1e-7:return ('NO_PRICE',J)
 z=np.rint(-1000000*sol.eqlin.marginals).astype('int64');sl=M.T@z
 for i in range(I):z[names.index(('c',i))]+=max(0,-min(sl[ix==i]))
 assert max(abs(int(v)) for v in z)*max(int(abs(M).sum(axis=0).max()),sum(abs(int(v)) for v in rhs))<2**62
 assert (M.T@z).min()>=0 and rhs@z<0
 if PRINT_PRICES: print('INT PRICE',[(n,int(v)) for n,v in zip(names,z) if v],flush=True)
 print("exact",rt,int(rhs@z),sum(z!=0),flush=True);return ('YES',J)
data=base((8,9,9))
for ni,rt in enumerate(rr):
 if ni%int(os.environ.get("nsh","1"))!=int(os.environ.get("sh","0")):continue
 result=solve_c8(rt,data); print('FIN',rt,result,flush=True)
 assert result==('YES',{(0,11,12):5526,(0,11,13):5494,(0,12,13):5427,(0,12,15):5488,(0,13,15):5463}[rt])
print('PASS (selected C8 shard)',flush=True)
