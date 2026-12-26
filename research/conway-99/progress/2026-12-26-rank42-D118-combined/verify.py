from pathlib import Path
import sys,base64,zlib,json,itertools
import numpy as np
oldref=Path(sys.argv[3])/'verify.py'
src0=oldref.read_text().split('CERTS={}')[0].replace('SILENT=2','SILENT=4')
env={};exec(src0,env)
Mix=env['Mix'];screen=env['screen'];gen=env['generate']
D=json.loads(zlib.decompress(base64.b64decode((Path(__file__).parent/'prices.b64').read_bytes())))
ids=[i for i,row in enumerate(Mix)if screen(row,4)]
assert len(ids)==36 and len(D)==34
price={}
for s,pr in D.items():
 i,f=map(int,s.split(':'));assert i in ids and i not in price and 0<=f<=4;price[i]=f
 R,n=gen(Mix[i]);assert R is not None
 A,b,U,c=R[:4];c=c.copy();c[-1]=f
 gap,rhs,rows=pr;assert isinstance(gap,int) and gap>=0;yr=[0]*(len(b)+len(c))
 for j,w in rows:
  assert type(j)is int and type(w)is int and w and j in range(len(yr)) and yr[j]==0 and (j<len(b) or w>0);yr[j]=w
 mat=np.vstack([A,U]);t=np.r_[b,c];bound=sum(map(abs,yr))*max(int(np.abs(mat).max()),int(np.abs(t).max()))+35*gap;assert bound<2**62
 y=np.asarray(yr,dtype=np.int64);assert int((y@mat).min())>=-gap and int(y@t)+35*gap==rhs<0
left=[i for i in ids if price.get(i,-1)<4];assert left==[4,5,6,15,16,17,18,130,131,139]
assert {i:price.get(i,-1)+1 for i in left}=={4:4,5:2,6:2,15:4,16:2,17:0,18:0,130:3,131:1,139:4}
print('PASS 1769 -> 36 -> ten, with 34 exact separation prices')
assert [(Mix[i][3],Mix[i][-1][0])for i in (4,15,139)]==[(161,(6,7)),(162,(6,7)),(162,(5,6,7))] or [(Mix[i][3],tuple(Mix[i][-1][0]))for i in (4,15,139)]==[(161,(6,7)),(162,(6,7)),(162,(5,6,7))]
for id in [4,15,139]:
 r=Mix[id];d,n,G,*_=r[-1]
 assert sum(max(7-i,0)*ni for i,ni in zip(d,n))==9 and max(d)==7
 for j,di in enumerate(d):
  if di%2==1 and di<7:assert n[j]==1 and G[j][j]==0 and all(h>=di for h in d)
v={};p=Path(sys.argv[1])/'verify.py';s=p.read_text().rsplit("if __name__=='__main__':",1)[0]
exec(s.replace('for e in range(n*(27+n)//18+1):','for e in [92]:'),v)
rr=[(M,c)for e,M,c,_ in v['both'](31,5,2,64)if v['walkcut'](31,5,e,2,M,c)]
assert (len(rr),min(c for m,c in rr))==(474,104)
assert max(Mix[i][3]-84+9+12+4 for i in (4,15,139))==103
print('PASS three matched-root cases, 31 sites / five directions / 92 edges / two triangles need at least 104 squares; all other numeric maxima <=103')

from scipy.sparse import coo_matrix,vstack,hstack,csr_matrix,block_diag
allstars=env['allstars'];extH=env['extH']

def coarse(row,inside,O):
 e,t,M,c,h,p=row;ds,ns,G,w,V,W,bd=p;aa,bb,ii,ib,cols,keys=inside
 def ctag(q):
  i,F,s,Z,cc=q;gn={d:0 for d in ds}
  for v,(a,b,l,t)in zip(Z,keys):gn[ds[b]]+=v
  return ds[i],tuple(gn[d]for d in sorted(ds))
 tags=[ctag(q)for q in cols];ts=sorted(set(tags));ix={x:i for i,x in enumerate(ts)}
 L=coo_matrix((np.ones(len(cols)),([ix[x]for x in tags],np.arange(len(cols)))),shape=(len(ts),len(cols))).tocsr()
 ext=allstars(e,t,M,h,O,False)
 if len(ext)<3:return None
 ey,by,uy,cy,(K,Ds,Q,k,nt)=ext
 p1=[(Ds[i],tuple(int(a)for a in Q[:k,j]))if i<k else None for j,i in enumerate(K)];sel=np.r_[[v is None or v in ix for v in p1],[True]*nt].astype(bool)
 ss=[v for i,v in enumerate(p1)if sel[i]];nn=[i for i,v in enumerate(ss)if v is not None]
 R=coo_matrix((-np.ones(len(nn)),([ix[ss[i]]for i in nn],nn)),shape=(len(ts),sum(sel))).tocsr()
 return vstack([block_diag([csr_matrix(aa),csr_matrix(ey[:,sel])]),hstack([L,R])],format='csr'),np.r_[bb,by,np.zeros(len(ts))],block_diag([csr_matrix(ii),csr_matrix(-uy[:,sel])],format='csr'),np.r_[ib,-cy],len(ib)-1

extra={}
for name in ['outer0.b64','outer1.b64','outer2.b64']:
 v=json.loads(zlib.decompress(base64.b64decode((Path(__file__).parent/name).read_bytes())));assert not set(v)&set(extra);extra.update(v)
lower={};seen=set();store_outer={};kcount=0
for idx in [5,6,16,17,18,130,131]:
 row=Mix[idx];inn,n=gen(row);assert inn is not None
 for j,o in enumerate(extH(*row[:3])):
  targets=[k for k in extra if k.startswith(f'{idx}/{j}/')];assert len(targets)==1
  nm=targets[0];assert nm not in seen;seen.add(nm);lim=int(nm.split('/')[-1]);assert lim in (1,4);lower[idx,j]=lim+1
  m=coarse(row,inn,o);assert m is not None;A,b,U,c,kc=m;c=c.copy();c[kc]=lim
  # True upper rows U. 35 inner, 99 full-neighborhood, 231 triangle columns in the joined model.
  yz=vstack([A,U],format='csr')
  assert np.all(yz.data==yz.data.astype(np.int64)) and np.all(b==b.astype(np.int64)) and np.all(c==c.astype(np.int64))
  yz=yz.astype(np.int64);tb=np.r_[b,c].astype(np.int64)
  gap,rhs,rr=extra[nm];w=[0]*len(tb);assert type(gap)is int and gap>=0 and type(rhs)is int
  for i,t in rr:assert type(i)is int and i in range(len(w))and w[i]==0 and type(t)is int and t and(i<len(b)or t>0);w[i]=t
  assert sum(map(abs,w))*max(int(abs(yz.data).max()),int(abs(tb).max()))+365*gap<2**62
  wi=np.asarray(w,np.int64);assert int(np.asarray(yz.T@wi).ravel().min())>=-gap and int(wi@tb)+365*gap==rhs<0
assert len(seen)==len(extra)==75
assert {i:[j for (k,j),l in lower.items()if k==i and l<5]for i in sorted({k for k,j in lower})}=={5:list(range(6)),6:list(range(6)),16:list(range(4)),17:[],18:[],130:[],131:[]}
print('PASS 75 outer-histogram prices: only #5 (6), #6 (6), #16 (4) remain; each requires two or more forced roots')
# Every surviving forced root has degree seven, no internal cap and no R-edge.
# Check common-pair spectral obstruction on all three mixtures; extended rows 1600,162 are printed but not required.
v={};p=Path(sys.argv[1])/'verify.py';s=p.read_text().rsplit("if __name__=='__main__':",1)[0]
exec(s.replace('for e in range(n*(27+n)//18+1):','for e in [105]:'),v)
s33={(e,T,M,c)for T in [2] for e,M,c,_ in v['both'](33,6,T,64)if v['walkcut'](33,6,e,T,M,c)}
S={(105,2,M-254+2*l,c-36+l//2)for M,c in [(1598,161),(1598,162),(1600,162)]for l in range(0,10,2)}
assert not(S&s33);print('PASS zero among all 15 source-indexed adjacent-pair deletion tests')
