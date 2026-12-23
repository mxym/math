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
 if not solve:return ('cols',len(total))
 # sparse column assembly
 from scipy.sparse import coo_matrix
 rows=[];vs=[];cs=[];keys={};rhs=[]
 def r(k,b=0):
  if k not in keys:keys[k]=len(keys);rhs.append(b)
  return keys[k]
 for a in range(l):
  r(('c',a),sizes[a])
  for b in range(a+1):
   if a!=b:r(('e',a,b))
   r(('p',a,b),2*sizes[a]*sizes[b]+12*(a==b)*sizes[a])
 # pair exact common-in-known-root budget; full pair rows enough
 for col,(a,dd) in enumerate(total):
  def add(i,x):rows.append(i);vs.append(x);cs.append(col)
  add(keys['c',a],1)
  for b,h in dd:
   if a!=b:add(keys['e',max(a,b),min(a,b)],h if a>b else -h)
   if a>=b:add(keys['p',a,b],h)
   for k,hk in dd:
    if b>=k:add(keys['p',b,k],h*hk)
 A=coo_matrix((vs,(rows,cs)),shape=(len(keys),len(total))).tocsr()
 starts=np.cumsum([0]+[sum(a==i for a,_ in total) for i in range(l)])
 LB=np.zeros(A.shape[0],dtype='int64');UB=LB.copy()
 for i in range(l):
  V=A[:,starts[i]:starts[i+1]].tocsr()
  LB+=sizes[i]*V.min(axis=1).toarray().ravel();UB+=sizes[i]*V.max(axis=1).toarray().ravel()
 bad=[(k, int(LB[v]),int(UB[v]),int(rhs[v])) for k,v in keys.items() if not(LB[v]<=rhs[v]<=UB[v])]
 if bad:return ('one',len(total),bad[:5])
 from scipy.sparse import eye,hstack
 Aplus=hstack([A,eye(len(rhs)),-eye(len(rhs))],format='csr');sol=linprog(np.r_[np.zeros(len(total)),np.ones(2*len(rhs))],A_eq=Aplus,b_eq=rhs,method='highs')
 if sol.fun<1e-6: return ('NO_PRICING',len(total))
 if sol.x is None or sol.eqlin.marginals is None:raise AssertionError("dual not available")
 k=np.rint(-100000*np.array(sol.eqlin.marginals)).astype('int64')
 q=(A.T@k); 
 for i in range(l):
  delta=max(0,-q[starts[i]:starts[i+1]].min());k[keys['c',i]]+=delta
 assert max(map(abs,k.tolist()))*max(np.abs(A).sum(axis=0).A1.max().item(),sum(map(abs,rhs)))<2**62
 assert (A.T@k).min()>=0 and np.dot(rhs,k)<0
 import math
 D=math.gcd(*map(int,k));k=k//D
 R=[(nm,int(k[v])) for nm,v in keys.items() if k[v]]
 if PRINT_PRICES:print('FULL DUAL',R)
 return ('exact',len(total), int(np.dot(rhs,k)),len(R))
for ms in [(9,9,9),(8,9,9)]:
 bs=go(ms);print('models',ms,len(list(models(ms))),flush=True)
 for idx,(c,g,adj,ns) in enumerate(models(ms)):
  if len(sys.argv)==3 and idx%int(sys.argv[2])!=int(sys.argv[1]):continue
  out=run(ms,bs,ns);print('BOARD',ms,c,g,adj,len(ns),out,flush=True)
  if (c,g,adj)==((2,2,2),0,1):
   assert out[1]=={(9,9,9):14318,(8,9,9):11157}[ms]
   assert out[0]=='NO_PRICING'
  else: assert out[0] in ('one','nosource','exact')
 assert len(list(models(ms)))=={(9,9,9):23,(8,9,9):18}[ms]
print('PASS (selected shard)',flush=True)
