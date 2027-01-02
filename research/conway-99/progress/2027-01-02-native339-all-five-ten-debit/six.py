"""Integer 24-site signed support generated from all six rim distance-two witnesses."""
import numpy as np,collections,itertools,sys
from itertools import combinations,product,combinations_with_replacement as cwr
from named import C,Y,pf,boards,rows,calc,here
s6=np.array([1,1,1,-1,-1,-1],dtype=np.int16);old=np.array([-2,2,-2,2,-2,2]+[x for x in (1,-1,1,-1,1,-1) for _ in range(2)],dtype=np.int16);R=np.r_[old,s6]
bits6=((np.arange(64)[:,None]>>np.arange(6))&1).astype(np.int16)
graphs=np.zeros((32768,6,6),dtype=np.int16);pairs=list(combinations(range(6),2))
for j,(a,b) in enumerate(pairs):graphs[:,a,b]=graphs[:,b,a]=(np.arange(32768)>>j)&1
sg=lambda a: tuple(map(int,a))
tg=collections.defaultdict(list)
for i,v in enumerate(graphs@s6):tg[sg(v)].append(i)
Pa=np.array([i for i,j in combinations(range(24),2)]);Pb=np.array([j for i,j in combinations(range(24),2)])
D24=np.eye(24,dtype=np.int16)*3
def prep(idx,g,ms):
 n=len(ms);M=np.array(ms,dtype=np.int32);rim=M&63;V=((M[:,None]>>np.arange(18))&1).astype(np.int16);K0=((np.array(g)[:,None]>>np.arange(18))&1).astype(np.int16)
 S=(g,ms,dict(rows.static()[0]),Y.tolist());F=[(x,z)for typ,c,x,z in rows.fields(S,ms)if typ==(3,39)];ofs=np.array([x for x,z in F],dtype=int).T
 ex=np.array([z for x,z in F],dtype=np.int16).T; xy=(ofs==1).sum(0);dd=(ofs==-2).sum(0)
 cells=[[k for k,m in enumerate(rim)if m==a]for a in (5,17,20,10,34,40)]; occ=[];hist=collections.Counter()
 for j0 in product(*cells):
  j=np.array(j0);T=V[j];f=ex[j];ax=xy+(f==1).sum(0);dm=dd+(f==-2).sum(0)
  if max(ax+dm)>3 or max(dm)>1:continue
  if not np.array_equal(K0@old+T.T@s6,-4*old):continue
  target=sg(-4*s6-T@old);tags=tg.get(target,[])
  if not tags:continue
  must=(f==1).astype(np.int16)@(f==-2).T.astype(np.int16);must|=must.T.copy()
  no=(f<0).astype(np.int16)@(f==-2).T.astype(np.int16);no|=no.T.copy()
  v=graphs[tags];tb=v@v+v+(T@T.T)[None,:,:];ok=((v*no==0)&((1-v)*must==0)).all((1,2))
  for i,h in pairs:ok&=tb[:,i,h]<=2
  ok&=(v@T+T@K0+T<=2).all((1,2))
  if (K0@K0+K0+T.T@T-np.eye(18,dtype=np.int16)*18>2).any():continue
  for w in np.flatnonzero(ok):
   L=np.vstack((ofs,f));K=np.block([[K0,T.T],[T,v[w]]]);occ.append((j,sg(j),tags[w],K,L,ex))
 return M,V,occ
