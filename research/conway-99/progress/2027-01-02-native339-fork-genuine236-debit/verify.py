"""Exact local 24-bit masks on opposite common neighbors. No optimizing or numerical inference."""
from pathlib import Path
from hashlib import sha256
import sys,runpy,json,itertools,collections
import numpy as np
here=Path(__file__).resolve().parent
names=['2027-01-02-native339-fork-single-24-core','2027-01-02-native339-fork-compact042','2027-01-02-native339-fork-rare-pairs']
paths=[Path(sys.argv[i+1]).resolve() if i+1<len(sys.argv) else here.parent/s for i,s in enumerate(names)]
assert sha256((paths[0]/'verify.py').read_bytes()).hexdigest()=='6e9474aaa5e00355e367bd50aacfd39233d0a7165ca527e38c2f921490090f46'
args=sys.argv[:];sys.argv=[sys.argv[0],str(paths[1]),str(paths[2])]
cp=runpy.run_path(str(paths[0]/'verify.py'))['cp'];sys.argv=args
extra=((np.arange(64)[:,None]>>np.arange(6))&1).astype(int)
def report(co,ks,J,h):
 idx,gg,ms,*_=co;ff=list(co[6].values());mask=np.array(ms,dtype=int)
 V0=(mask[:,None]>>np.arange(18))&1;K0=(np.array(gg)[:,None]>>np.arange(18))&1;T=V0[J]
 K=np.block([[K0,T.T],[T,h]]).astype(int);D=3*np.eye(24,dtype=int)-K;R=np.r_[cp['old'],cp['sig']]
 f=np.array([b for a,b in ff]).T;L=np.vstack([np.array([a for a,b in ff]).T,f[J]]);pos=L==1;dm=L==-2;neg=L<0
 pair=K@K+K
 bits={}
 for j in set(ks):
  if (int(mask[j])&63)not in (9,18,36):continue
  v=np.column_stack([np.tile(V0[j],(64,1)),extra]);F=f[j];ok=(v@R==0)&(v@K+v<=2).all(1)
  for x,y in itertools.combinations(range(24),2):
   if pair[x,y]==2:ok&=v[:,x]*v[:,y]==0
   assert pair[x,y]<=2
  for z in np.flatnonzero(dm.any(0)):
   j0=int(np.flatnonzero(dm[:,z])[0]);assert dm[:,z].sum()==1
   if F[z]==1:ok&=v[:,j0]==1
   if F[z]<0:ok&=v[:,j0]==0
  for z in np.flatnonzero(F==-2):
   ok&=(v[:,pos[:,z]].sum(1)==int(pos[:,z].sum()))&(v[:,neg[:,z]].sum(1)==0)
  bits[j]=v[ok]
 counts=[];pops=[]
 for p in (1,3,5):
  m=(p+3)%6;U=R-D[:,p]+D[:,m];a,b=[j for j in ks if (int(mask[j])&63)==(1<<p|1<<m)]
  out=set()
  for v,w in itertools.product(bits[a],bits[b]):
   if v@w!=2:continue
   H=v+w;dp=2-K[:,p]+K@((U==1).astype(int)-K[:,p])-H;dp[p]+=12
   es=[];n12=[]
   for s,r,q in ((1,p,dp),(-1,m,dp+4*U)):
    ids=np.flatnonzero(U==s);zero=np.flatnonzero((K[r]==1)&(U==0));assert len(ids)==8 and len(zero)==4
    old=int(q[ids].sum()-K[np.ix_(ids,ids)].sum()//2)
    free=int(K[np.ix_(zero,zero)].sum()//2+H[zero].sum())-1
    es.append(old+free);n12.append(free)
   if min(n12)<0 or es[0]!=es[1] or es[0]>5:continue
   e=es[0];tt=0
   for r0 in ((p-1)%6,(p+1)%6,(m-1)%6,(m+1)%6):
    x,y=6+2*r0,7+2*r0
    if not K[x,y]:continue
    s=int(U[x]);assert s==U[y] and U[r0]==-s and (K[x]*K[y]).sum()==1 and K[x,r0]*K[y,r0]==1
    assert (dp if s==1 else dp+4*U)[[x,y]].tolist()==[1,1]
    Z=D[:,x]+D[:,y]-s*U
    pp=np.flatnonzero(Z==1);edges=[(i,j)for i,j in itertools.combinations(pp,2)if K[i,j]]
    assert len(edges)==2 and (x,y)in edges and len(pp)==5 and abs(Z).max()==1
    u0,u1=next(z for z in edges if z!=(x,y))
    assert max(u0,u1)<6 and U[u0]==U[u1]==-s and (K[r0,u0]+K[r0,u1])==1
    # Consecutive rim cap, outside the 24, sees exactly this rim pair and has R=0.
    assert s*(int(p in (u0,u1))-int(m in (u0,u1)))==1
    assert Z[r0]==-1 and (D[:,u0]+D[:,u1]-Z)[r0]==0
    ds=dp if s==-1 else dp+4*U;off=np.flatnonzero((U==-s)&(Z!=1))
    upper=1+e-int(ds[off].sum()-K[np.ix_(off,off)].sum()//2);assert upper>=2
    if upper==2:tt+=1
   out.add((e,tt))
  counts.append(min((k for _,k in out),default=100));pops.append(tuple(sorted(out)))
 return counts,pops
def main():
 allp=[];cnt=collections.Counter();ed=collections.Counter();opens=[]
 for co in cp['prior']['P']['corebanks']():
  idx=co[0];cert=json.loads((paths[0]/('prices'+str(idx)+'.json')).read_text());ls=cp['prior']['domains'](co)[1];res={}
  for j,row in enumerate(ls):
   if str(j)in cert:continue
   ks=list(row);J,ch=cp['cases'](co,ks)
   if not ch:continue
   assert len(ch)==1 and ch[0][0]==1;rr,tmp=report(co,ks,J,ch[0][1]);allp.append(tmp)
   if 100 in rr:res[j]=0;continue
   assert all(len(k)==1 for k in tmp)
   e=tuple(k[0][0]for k in tmp);ed[e]+=1;res[j]=sum(rr);cnt[sum(rr)]+=1
  opens.append(sum(v>0 for v in res.values()));print(idx,sorted(res.items()),flush=True)
 print('TOTAL',len(allp),'live',opens,'edge triples',dict(ed),'distinct deficit receipts',dict(cnt),flush=True)
 assert len(allp)==32 and opens==[9,3,9,4,3] and sum(cnt.values())==28 and min(cnt)==4
 assert ed=={(4,4,4):10,(4,5,4):18} and cnt=={4:8,6:10,8:5,10:5}
if __name__=='__main__':main()
