"""Exact eliminations on all remaining 75 physical stations. No optimizer used."""
from pathlib import Path
from hashlib import sha256
import sys,runpy,json,itertools,collections
import numpy as np
here=Path(__file__).resolve().parent
lib=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else here.parent/'2027-01-02-native339-fork-compact042'
assert sha256((lib/'verify.py').read_bytes()).hexdigest()=='b784a14faad6a6c93257a44d0a56624a4a50943f4049577b92933311dd31d959'
save=sys.argv[:];sys.argv=sys.argv[:1] if len(save)<3 else [sys.argv[0],save[2]]
cp=runpy.run_path(str(lib/'verify.py'));sys.argv=save
pats=((np.arange(64,dtype=np.int64)[:,None]>>np.arange(6))&1).astype(np.int16)
def system(co,ks,J,h,trip):
 idx,g,M,oldb,A,ne,F,sg=co
 m=np.asarray(M,dtype=np.int64);V0=((m[:,None]>>np.arange(18))&1).astype(np.int16)
 ad=((np.asarray(g,dtype=np.int64)[:,None]>>np.arange(18))&1).astype(np.int16)
 T=V0[J];K=np.block([[ad,T.T],[T,h]]);z=np.array([b for x,b in F.values()],dtype=np.int16).T
 G=np.vstack([np.array([x for x,b in F.values()],dtype=np.int16).T,z[J]])
 pos=G==1;doub=G==-2;neg=G<0;ddi=np.flatnonzero(doub.any(0));full=np.flatnonzero((pos|doub).sum(0)==3)
 for f in ddi:
  ds=np.flatnonzero(doub[:,f]);assert len(ds)==1;assert not np.any(pos[:,f]&(K[ds[0]]==0)) and not np.any((G[:,f]==-1)&(K[ds[0]]!=0))
 k6=pats@cp['sig'];mv=[];ind=[]
 for j in range(len(m)):
  r=int(m[j])&63
  if r in (5,17,20,10,34,40)or (r in (9,18,36)and j not in ks):continue
  col=z[j];bits=pats[k6==-int(V0[j]@cp['old'])]
  if not len(bits)or any(col[f]==-2 for f in ddi)or any(col[f]in(-2,1)for f in full):continue
  v=np.column_stack([np.broadcast_to(V0[j],(len(bits),18)),bits]);ok=(v@K+v<=2).all(1)
  for f in ddi:
   t=np.flatnonzero(doub[:,f])[0]
   if col[f]==1:ok&=v[:,t]==1
   if col[f]==-1:ok&=v[:,t]==0
  for f in np.flatnonzero(col==-2):
   ok&=(v[:,pos[:,f]].sum(1)==int(pos[:,f].sum()))&(v[:,neg[:,f]].sum(1)==0)
  if ok.any():mv.extend(v[ok]);ind.extend([j]*int(ok.sum()))
 v=np.asarray(mv,dtype=np.int16);ij=np.asarray(ind,dtype=np.int64);res=np.asarray(oldb,dtype=np.int64)-A[:,J].sum(1);R=[];bb=[]
 def eq(v,b):R.append(v);bb.append(int(b))
 for j in sorted(set(ks)-set(J)):eq(ij==j,ks.count(j))
 for i in range(18,24):
  eq(v[:,i],14-K[i].sum())
  for j in range(i):eq(v[:,i]*v[:,j],2-K[i,j]-K[i]@K[j])
  for c in range(G.shape[1]):eq(v[:,i]*z[ij,c],-4*G[i,c]-6-K[i]@G[:,c])
 neq=ne+len(R);AA=np.vstack([A[:ne,ij],R,A[ne:,ij]]);B=np.r_[res[:ne],bb,res[ne:]]
 if trip:
  U=[];ub=[]
  for i,j,k in itertools.combinations(range(24),3):
   row=v[:,i]*v[:,j]*v[:,k];r=1-int(np.sum(K[i]*K[j]*K[k]));assert r>=0
   if row.any():U.append(row);ub.append(r)
  AA=np.vstack([AA,U]);B=np.r_[B,ub]
 return AA.astype(np.int64),B.astype(np.int64),neq
def main():
 total=cc=nnz=0;gap=None;rows2=[];ends=[]
 for co in cp['prior']['P']['corebanks']():
  idx=co[0];cert=json.loads((here/('prices'+str(idx)+'.json')).read_text())
  _,profiles=cp['prior']['domains'](co);remaining=[];got=set();c=0
  for row,ks0 in enumerate(profiles):
   ks=list(ks0);J,choices=cp['cases'](co,ks)
   if not choices:continue
   tag,h=choices[0]
   if str(row)not in cert:
    assert tag==1 and tuple(co[2][j]for j in J)==(131077,529,20,10,34,40);remaining.append(row);continue
   trip,p=cert[str(row)];assert trip in (0,1) and len(dict(p))==len(p)
   AA,b,n=system(co,ks,J,h,trip);y=np.zeros(len(b),dtype=np.int64)
   for i,w in p:assert type(i)is int and type(w)is int and 0<=i<len(y) and abs(w)<10**9;y[i]=w
   size=sum(abs(int(u))for u in y)*(1+max(int(abs(AA).max()),int(abs(b).max())));assert size<2**61
   assert np.all(y[n:]>=0)and min(y@AA)>=0 and int(y@b)<0
   cc+=AA.shape[1];nnz+=len(p);total+=1;c+=1;got.add(str(row));gap=-int(y@b) if gap is None else min(gap,-int(y@b))
  assert got==set(cert);print(idx,c,remaining,flush=True);ends.append(len(remaining));rows2.extend(remaining)
 print('TOTAL',total,'weighted columns',cc,'terms',nnz,'minimum gap',gap,'remaining',ends,flush=True)
 assert ends==[11,3,11,4,3] and (total,cc,nnz,gap)==(53,57053,4445,1)
if __name__=='__main__':main()
