#!/usr/bin/env python3
from charts import *
from concurrent.futures import ThreadPoolExecutor
import base64,gzip
R18=(542,544,560,670,672,674,683,691,1120,2665,3253,3264,3265,3267,3308,3310,3311,3313)
SS=json.loads(gzip.decompress(base64.b64decode(''.join(p.read_text().strip()for p in sorted(H.glob('receipts-*.b64'))))))
st=collections.Counter()
def pay(X,b,e,h,pr):
 gap,y=pr;coef=np.zeros(len(b),dtype=np.int64)
 for i,z in y:assert 0<=i<len(b)and coef[i]==0 and z;coef[i]=z
 assert np.all(coef[~e]<=0)
 # Integer safety before the exact sparse matrix product; use Python integers for all dot products with bounds and targets.
 assert int(abs(X.data).max(initial=0))*int(abs(coef).max(initial=0))*len(coef)<2**62
 v=X.T@coef;delta=sum(int(a)*int(q)for a,q in zip(b,coef))-sum(max(0,int(a))*int(q)for a,q in zip(v,h))
 assert delta==gap and gap>0,(delta,gap)
 st['prices']+=1;st['columns']+=X.shape[1];st['least']=min(st.get('least',10**100),gap)
def reject(X,b,e,h,pr,sym=None):
 if pr[0] not in ('ib','dual','sym'):
  pay(X,b,e,h,pr);return
 v=propagate(X,b,e,h)
 if pr[0]=='ib':assert v==pr[1] and v.startswith('EMPTY');st['interval']+=1;return
 assert not isinstance(v,str);lo,hi=v;un=hi>lo
 if pr[0]=='dual':
  _,k,p=pr;assert k==len(h)-sum(un)
  pay(X[:,un].tocsr(),b-X@lo,e,(hi-lo)[un],p);return
 _,sel,k,p=pr;assert len(set(sel))==len(sel) and all(0<=i<len(b)for i in sel)
 j,c,a,bb0,data=sym;vv,K=groupcols(j,c,a,bb0,data)
 # Prove propagation bounds are invariant on every orbit before averaging real solutions.
 l=np.full(K,-1);u=l.copy();l[vv]=lo;u[vv]=hi;assert np.array_equal(l[vv],lo)and np.array_equal(u[vv],hi)
 x=(X@coo_matrix((np.ones(len(h),int),(np.arange(len(h)),vv)),shape=(len(h),K))).tocsr()
 used=u>l;assert sum(used)==k;pay(x[sel][:,used].tocsr(),(b-x@l)[sel],e[sel],(u-l)[used],p);st['sym']+=1
def review(j):
 s=SS[str(j)];c=s['axis'];U=[]
 for key,rec in s['one'].items():
  cc=int(key);z,nb=united(j,cc);assert len(z[-1])==len(rec)
  for a,p in enumerate(rec):
   if p is None:continue
   X,b,e,h,_=mak(z,nb,cc,z[-1][a]);reject(X,b,e,h,p);st['single_checks']+=1
  U.append((cc,[i for i,x in enumerate(rec)if x is None]))
 if len(U)==1:assert U[0]==(c,[])and not s['pairs'];st['single_closed']+=1;return
 U=dict(U);assert set(U)=={c,c+2}
 across={(a,bb)for a in U[c]for bb in U[c+2]if pt(j,c,a)==pt(j,c+2,bb)};st['balance']+=len(U[c])*len(U[c+2])-len(across)
 assert set(s['pairs'])=={f'{a}/{bb}'for a,bb in across}
 for a,bb in sorted(across):
  p=s['pairs'][f'{a}/{bb}'];v=pairmodel(j,c,a,bb)
  if isinstance(v[0],str):assert list(v)==p;st['empty']+=1;continue
  X,b,e,h,data=v;reject(X,b,e,h,p,(j,c,a,bb,data));st['joint_checks']+=1
 st['double_closed']+=1
def main():
 assert set(map(int,SS))<=set(R18)
 compile('bounds');compile('all4')
 for j in R18:
  if str(j)not in SS:continue
  review(j);print('proved',j,flush=True)
 print('CLOSED',sorted(map(int,SS)),'REMAIN',sorted(set(R18)-set(map(int,SS))),'COUNTS',dict(st),flush=True)
if __name__=='__main__':main()
