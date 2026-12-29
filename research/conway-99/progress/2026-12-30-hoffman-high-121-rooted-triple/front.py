from itertools import combinations,permutations,product
from functools import lru_cache
from collections import Counter
import numpy as np,sys
def reduced(q,n):
 h=(q+4)//9
 return abs(q-9*h),n-22*q*h+99*h*h
def shellok(q,n):
 q,n=reduced(q,n)
 if n<11*q or (n-11*q)%2:return False
 if q==0:return (n==0 or n>=14 and n not in (16,20,24))
 if q==1:return n>=21
 if q==2:return n not in (24,26)
 return True
e=list((i,j)for i,j in combinations(range(14),2)if i//2!=j//2);ei={t:k+15 for k,t in enumerate(e)}
def edge(i,j):return ei[min(i,j),max(i,j)]
def match(a):
 if not a:yield [];return
 for j in range(1,len(a)):
  for r in match(a[1:j]+a[j+1:]):yield [(a[0],a[j])]+r
M=list(match(list(range(6))))
def valid(v,q):
 n=np.sum(v*v,axis=-1);aq=abs(q)
 res=np.array([shellok(q,int(m))for m in n])
 s=(v*np.sign(q))if q else v;lo,hi=s.min(1),s.max(1)
 if not q: res&=(n>24)|((lo>=-1)&(hi<=1))
 if aq==1:res&=(n!=21)|((lo>=-1)&(hi<=1))
 if aq==2:res&=(n>30)|((lo>=-1)&(hi<=1));res&=(n!=22)|(hi<=0)
 if aq==3:res&=(n>37)|((lo>=-1)&(hi<=1))
 # cost n with a given positive/negative double must translate to legal reduced one-step shell
 for val in range(1,5):
  yes=(s==val).any(1)
  for nm in set(n[yes]):
   if not shellok(aq-1,int(nm)+23-2*(7*val+2*aq)):res[(n==nm)&yes]=False
  yes=(s==-val).any(1)
  for nm in set(n[yes]):
   if not shellok(aq+1,int(nm)+23+2*(-7*val+2*aq)):res[(n==nm)&yes]=False
 return res
faridx=len(e);p=0;s=edge(0,2);t=edge(4,6);both={s,t};ct=[]
for q in range(8,14):
 for bits in product((0,1),repeat=2):
  free=[2*j+k for j,k in zip([j for j in range(4,7)if j!=q//2],bits)]
  neg={0,2,4,6,q^1,*free};empty=sorted(set(range(14))-neg-{q});assert len(empty)==6
  for mat in M:
   v=np.zeros(99,int);v[[p,q+1,s,t,edge(*free)]]=1;v[[u+1 for u in neg]+[edge(q,u)for u in empty]+[edge(empty[i],empty[j])for i,j in mat]]=-1;ct.append((q,v))
def refl(q):
 dq=np.r_[3,-np.ones(14,dtype=int),np.zeros(84,dtype=int)];dp=np.zeros(99,dtype=int);dp[0]=-1;dp[1+q]=3;dp[2+q if q%2==0 else q]=-1;dp[[edge(q,j)for j in range(14)if j//2!=q//2]]=-1
 return dp+dq
sets=np.array([z[1]for z in ct]);lf=np.array([refl(q)-z for q,z in ct]);qv=np.array([q for q,z in ct]);T=np.array([[int(i in ed)for ed in e]for i in range(14)])
def perms():
 idx={v.tobytes():i for i,v in enumerate(sets)}
 for z in range(2):
  for u in range(2):
   for v in range(2):
    a=[[0,1],[2,3]];a[0]=a[0][::1-2*u];a[1]=a[1][::1-2*v];a=a[::1-2*z];aim=sum(a,[])
    for frc in permutations((4,5,6)):
     for f in product(range(2),repeat=3):
      p=sum(([2*t+b,2*t+(b^1)]for t,b in zip([*aim,*frc],[0]*4+list(f))),[])
      pp=[0,*(x+1 for x in p),*(edge(p[i],p[j])for i,j in e)]
      tr=sets[:,pp]
      yield [idx[v.tobytes()]for v in tr]
def pair():
 group=list(perms());rs={(i,j)for i,j in combinations(range(360),2)if qv[i]!=qv[j]};out=[]
 while rs:
  i,j=min(rs);a={tuple(sorted((p[i],p[j])))for p in group};assert a<=rs;rs-=a
  zz=[]
  for u,v in [(sets[i],sets[j]),(sets[i],lf[j]),(lf[i],sets[j]),(lf[i],lf[j])]:
   dd=u-v;zz.append((int(dd@dd),int(np.max(abs(dd)))))
  if any((q==26 and z==1)or not valid(np.array([u-v]),0)[0]for (q,z),(u,v)in zip(zz,[(sets[i],sets[j]),(sets[i],lf[j]),(lf[i],sets[j]),(lf[i],lf[j])])):continue
  out.append([i,j,len(a),int(sets[i]@sets[j])])
 assert len(out)==130
 return out
bk=lambda e:tuple(sorted(e))
@lru_cache(None)
def core(i):
 q,Y=ct[i];QQ=[a for a in range(15,99) if Y[a]>0]; NN=[a for a in range(15,99) if Y[a]<0]
 wing=[z for z in NN if q in e[z-15]]; dark=[z for z in NN if q not in e[z-15]];assert len(wing)==6 and len(dark)==3
 ou=[]
 for p in set(permutations([0,0,1,1,2,2])):
  for d in permutations(range(3)):
   yes=[];no=[]
   for j,u in enumerate(QQ):
    for v,k in zip(wing,p):(yes if k==j else no).append(bk((u,v)))
    for v,k in zip(dark,d):(yes if k!=j else no).append(bk((u,v)))
   ou.append((tuple(yes),tuple(no)))
 assert len(ou)==540
 return ou
def single(i,j,material=False):
 # A fixed 99-wide exact first-star and two marked 121s + both physical reflections (known Y words, any unknown edge bits left possible).
 fs=np.array([sets[i],sets[j],lf[i],lf[j]],dtype=np.int16);q1=1+qv[i];q2=1+qv[j];roots=np.array([q1,q2,q1,q2])
 poss=np.ones((99,99),bool);np.fill_diagonal(poss,False);known=np.zeros((99,99),bool)
 known[0,1:15]=True
 for k in range(14):known[1+k,1+(k^1)]=True;known[1+k,[ee+15 for ee,uv in enumerate(e)if k in uv]]=True
 known|=known.T.copy()
 poss[:15]=known[:15];poss[:,:15]=known[:,:15]
 for yy,q in zip(fs,roots):
  nn=yy<0;pp=yy>0;mx=np.outer(nn,nn)|np.outer(pp,pp);mx[0,q]=mx[q,0]=False;poss&=~mx
  # A zero already adjacent to the root or its partner cannot see an additional positive.
  for z in np.flatnonzero(yy==0):
   P=np.flatnonzero((yy>0)&known[z])
   if len(P)>2:return False
   if len(P)==2 or q in P or 0 in P:poss[z,pp]=known[z,pp];poss[pp,z]=known[pp,z]
 if np.any(known&~poss):return False
 # representative pairs between candidates in 2*540, compare via bitmask of edges to any of their positive sites
 union=sorted(set(v for epos,eno in (core(i)[0],core(j)[0])for a,b in (*epos,*eno)for v in [a,b]))
 E=list(combinations(union,2));idx={z:k for k,z in enumerate(E)}
 def msk(xs):return sum(1<<idx[p]for p in xs)
 def norm(cc):
  out=[]
  for p,n in cc:
   if any(not poss[a,b]for a,b in p)or any(known[a,b]for a,b in n):continue
   E,nm=msk(p),msk(n);out.append((E,nm))
  return out
 X=norm(core(i));Z=norm(core(j))
 key=(i,j)
 if not(X and Z):return None if material else ('no singles',len(X),len(Z))
 # raw edge compatibility followed by mandatory codegrees with the 14 known stars
 # For any v in a core / for tip k, far required count 2−indicator(v~k)−indicator(v~mate k).
 mask=lambda seq:sum(1<<k for k in seq)
 d=Counter();work=[]
 for aa,Xs in [(0,X),(1,Z)]:
  for q,no in Xs:pass
 def edges(mask):
  while mask:
   t=(mask&-mask).bit_length()-1;yield E[t];mask&=mask-1
 # for fast scanning, convert 84*14 inequalities to each uint bit subset; only when at least one potentially restricted pair uses it.
 caps=[]
 for v in union:
  if not 15<=v:continue
  for k in range(14):
   ids=[ii for ii,p in enumerate(E)if v in p and 15<=sum(p)-v and k in e[sum(p)-v-15]]
   lim=2-(k in e[v-15])-((k^1)in e[v-15]);m=mask(ids)
   if len(ids)>lim:caps.append((m,lim))
 # same-shore positive C triple T independent, so own Y neg blocks etc, as encoded.
 kept=[]
 for p,n in X:
  if any((p&m).bit_count()>lim for m,lim in caps):continue
  for a,b in Z:
   if a&n or b&p:continue
   s=p|a
   if any((s&m).bit_count()>lim for m,lim in caps):continue
   kept.append((s,b|n))
 if material:return E,poss,known,fs,roots,kept
 return (len(X),len(Z),len(kept))

def emit(path):
 rr=pair(); count=nboard=0
 with open(path,'w')as out:
  for n,(i,j,_,z)in enumerate(rr):
   row=single(i,j)
   if not row or not isinstance(row[0],int) or not row[-1]:continue
   E,H,L,F,ro,ms=single(i,j,True)
   count+=1;nboard+=len(ms);print(n,len(ms),file=out)
   for ff,q in zip(F,ro):print(q,*ff,file=out)
   def mask(r):return format(sum(1<<int(i)for i in np.flatnonzero(r)),'x')
   for h,l in zip(H,L):print(mask(l),mask(h),file=out)
   for P,Q in ms:
    for m in [Q,P]:
     aa=[e for j,e in enumerate(E)if m>>j&1];print(len(aa),*(v for e in aa for v in e),file=out)
 assert (count,nboard)==(28,1315)
 print("360 complete signed words; 130 pair orbits, 28 nonempty core orbits, 1,315 typed adjacency glues")
if __name__=='__main__':emit(sys.argv[1])
