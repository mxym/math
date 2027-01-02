"""Reconstruct all 32 surviving profiles. Degree checks on old eighteen use all six actual opposite-witness signatures; no LP."""
from pathlib import Path
from hashlib import sha256
import numpy as np
import sys,runpy,json,collections,itertools
here=Path(__file__).resolve().parent
names=['2027-01-02-native339-fork-single-24-core','2027-01-02-native339-fork-compact042','2027-01-02-native339-fork-rare-pairs']
paths=[Path(sys.argv[i+1]).resolve() if i+1<len(sys.argv) else here.parent/s for i,s in enumerate(names)]
assert sha256((paths[0]/'verify.py').read_bytes()).hexdigest()=='6e9474aaa5e00355e367bd50aacfd39233d0a7165ca527e38c2f921490090f46'
args=sys.argv[:];sys.argv=[sys.argv[0],str(paths[1]),str(paths[2])]
prior=runpy.run_path(str(paths[0]/'verify.py'));sys.argv=args
cp=prior['cp'];pats=((np.arange(64)[:,None]>>np.arange(6))&1).astype(int)
def main():
 seq=[];ew=collections.Counter();recv=collections.Counter()
 for co in cp['prior']['P']['corebanks']():
  idx,g,ms,b,A,ne,F,seed=co;mask=np.asarray(ms,dtype=np.int64)
  profiles=cp['prior']['domains'](co)[1];cert=json.loads((paths[0]/('prices%d.json'%idx)).read_text())
  E,Fother=list(F)[0],None
  old=(np.asarray(g)[:,None]>>np.arange(18))&1
  G=F[(1,0,0,0,0,0,0,0)];Gp=F[(0,1,0,0,0,0,0,0)]
  trip=0
  for row,ks0 in enumerate(profiles):
   if str(row) in cert:continue
   ks=list(ks0);J,ch=cp['cases'](co,ks)
   if not ch:continue
   assert len(ch)==1 and ch[0][0]==1 and tuple(mask[J])==(131077,529,20,10,34,40)
   T=(mask[J,None]>>np.arange(18))&1;ad=np.block([[old,T.T],[T,ch[0][1]]]);D=3*np.eye(24,dtype=int)-ad
   R=np.r_[cp['old'],cp['sig']]
   vG=np.r_[G[0],np.asarray(G[1])[J]];vGp=np.r_[Gp[0],np.asarray(Gp[1])[J]]
   assert np.array_equal(vG+vGp,D[:,:6].sum(1))
   assert np.array_equal(np.asarray(G[1])+np.asarray(Gp[1]),-np.array([int(m&63).bit_count() for m in mask]))
   us=[]
   for p in [1,3,5]:
    m=(p+3)%6;u=R-D[:,p]+D[:,m];assert max(abs(u))==1
    B=np.array([(p-1)%6,p,(p+1)%6]);S=np.array([(m-1)%6,m,(m+1)%6])
    assert np.all(u[B]==-1)and np.all(u[S]==1)
    assert np.array_equal(D[:,B].sum(1)+u,vG)and np.array_equal(D[:,S].sum(1)-u,vGp)
    om=[j for j in ks if (int(mask[j])&63)==((1<<m)|(1<<p))]
    assert len(om)==2
    h=((mask[om,None]>>np.arange(18))&1).sum(0)
    dp=2-ad[:18,p]+ad[:18]@((u==1).astype(int)-ad[:,p])-h
    dp[p]+=12
    dm=dp+4*u[:18]
    for sign,path,degr in ((1,S,dp),(-1,B,dm)):
     who=u[:18]==sign
     assert list(degr[path])==[1,2,1] and min(degr[who])>=0
     assert int((degr[who]*(degr[who]-1)//2).sum())==1
     other=B if sign==1 else S
     k2=0
     for v in (int(other[0]),int(other[2])):
      t,w=6+2*v,7+2*v
      assert u[t]==sign and u[w]==sign and ad[t,v]and ad[w,v]
      if ad[t,w]:
       assert degr[t]==degr[w]==1;k2+=1
     assert k2==(2 if sign==-1 or p==3 else 1)
     ew[sign,k2]+=1
    # For any vertex off the old 24, even+odd identities use only the rim mask.
    base=((mask[:,None]>>np.arange(6))&1)
    rest=np.array([i for i in range(len(mask))if (int(mask[i])&63)not in(5,17,20,10,34,40)])
    z=base[:,p]-base[:,m]
    assert np.array_equal((-base[:,B].sum(1)+z)[rest],np.asarray(G[1])[rest])
    assert np.array_equal((-base[:,S].sum(1)-z)[rest],np.asarray(Gp[1])[rest])
    us.append((p,m));trip+=1
   Gd=21*np.eye(6,dtype=int)-7*old[:6,:6]+2
   ds=np.eye(6,dtype=int);Delta=np.array([ds[p]-ds[m] for p,m in us]);dd=Delta@Gd@Delta.T
   assert np.array_equal(42-28-28+dd,28*np.eye(3,dtype=int))
  recv[idx]=trip//3;seq.append(trip//3)
 print('parent profiles',dict(recv),'roles',dict(ew),'axes',3*sum(seq),flush=True)
 assert seq==[11,3,11,4,3] and ew=={(-1,2):96,(1,2):32,(1,1):64}
if __name__=='__main__':main()
