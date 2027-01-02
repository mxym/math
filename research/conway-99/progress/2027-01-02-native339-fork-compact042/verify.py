"""All 15 edge bits of the actual six residual sites. Requires only the previous public pair atlas."""
from pathlib import Path
from hashlib import sha256
import sys,runpy,itertools,collections
import numpy as np
here=Path(__file__).resolve().parent
lib=Path(sys.argv[1]).resolve()if len(sys.argv)>1 else here.parent/'2027-01-02-native339-fork-rare-pairs'
assert sha256((lib/'verify.py').read_bytes()).hexdigest()=='7c0ecf1db0f17bcaba584877a9f31f091e81678b05d59c0ddf420be8af35bb6a'
saved=sys.argv[:];sys.argv=sys.argv[:1];prior=runpy.run_path(str(lib/'verify.py'));sys.argv=saved
sig=np.array([1,1,1,-1,-1,-1],dtype=np.int16)
old=np.array([-2,2,-2,2,-2,2]+[x for x in (1,-1,1,-1,1,-1)for _ in range(2)],dtype=np.int16)
pairs=list(itertools.combinations(range(6),2));bits=np.arange(1<<len(pairs),dtype=np.int32)
init=np.zeros((len(bits),6,6),dtype=np.int16)
for j,(a,b)in enumerate(pairs):init[:,a,b]=init[:,b,a]=(bits>>j)&1
def cases(co,sel):
 idx,g,ms,b,A,ne,F,s=co;sel=list(sel)
 m=np.asarray(ms,dtype=np.int64);V=((m[:,None]>>np.arange(18))&1).astype(np.int16);ad=((np.asarray(g)[:,None]>>np.arange(18))&1).astype(np.int16)
 J=[next(k for k in sel if ms[k]&63==a) for a in (5,17,20,10,34,40)];T=V[J]
 ze=(np.isin(m&63,[5,17,20]).astype(np.int16)-np.isin(m&63,[10,34,40]).astype(np.int16))
 G=np.asarray(F[(1,0,0,0,0,0,0,0)][0],dtype=np.int16);E=np.asarray(F[(1,0,0,0,0,0,0,0)][1],dtype=np.int16)
 even=np.zeros(18,dtype=np.int16);even[[0,2,4]]=1
 assert np.array_equal(G-3*even+ad@even,old)and np.array_equal(E+V@even,ze)
 assert int(old@old)+int(sig@sig)==42 and sum(old)==sum(sig)==0
 assert np.array_equal(ad@old+T.T@sig,-4*old)
 target=-4*sig-T@old
 z=np.array([v for x,v in F.values()],dtype=np.int16).T[J]
 p=(z==1).astype(np.int16);d=(z==-2).astype(np.int16);n=(z<0).astype(np.int16)
 must=p@d.T>0;must|=must.T.copy();forbid=n@d.T>0;forbid|=forbid.T.copy()
 forbid[2,4]=forbid[4,2]=True
 ok=(init@sig==target).all(axis=1)
 for a,b in pairs:
  if must[a,b]:ok&=init[:,a,b]==1
  if forbid[a,b]:ok&=init[:,a,b]==0
 hs=init[ok];tags=bits[ok];w=(hs@hs)+hs+(T@T.T)[None,:,:]
 for a,b in pairs:ok=w[:,a,b]<=2;hs=hs[ok];tags=tags[ok];w=w[ok]
 if len(tags):ok=(hs@T+T@ad+T<=2).all(axis=(1,2));hs=hs[ok];tags=tags[ok]
 for tag,h in zip(tags,hs):
  assert tag in (1,8192)
  hits=tuple(int((ms[J[i]]>>6&3).bit_count()) for i in (0,1,3,5))
  assert hits==((0,0,0,0)if tag==1 else (1,1,1,1))
  assert sum(int(x)for x in h.flatten())==2
 return J,list(zip(map(int,tags),hs))
def main():
 atlas=[]
 for co in prior['P']['corebanks']():
  _,profiles=prior['domains'](co);words=set();tot=collections.Counter()
  for row in profiles:
   _,out=cases(co,row);assert len(out)<=1
   for j,h in out:words.add((tuple(co[2][k]for k in row),j));tot[j]+=1
  assert len(words)==17;atlas.append(words);print(co[0],len(profiles),dict(tot),len(words),flush=True)
 assert len(set.intersection(*atlas))==len(set.union(*atlas))==17
 print('PASS same seventeen actual 18-bit profiles with uniquely determined signed six-vertex graph')
if __name__=='__main__':main()
