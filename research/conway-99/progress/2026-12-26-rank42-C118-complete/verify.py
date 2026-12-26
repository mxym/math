from pathlib import Path
import sys
p=Path(sys.argv[3])/'verify.py'
import importlib.util,inspect,base64,zlib,json
import numpy as np
sp=importlib.util.spec_from_file_location('prior',p);ss=importlib.util.module_from_spec(sp);sp.loader.exec_module(ss)
src=inspect.getsource(ss.EQlow).replace('def EQlow(h,e,t,MM,aug=True):','def broad(h,degpop,aug=True):\n e=118;t=2;M=sum(i*i*k for i,k in degpop);MM={}')
src=src.replace('if i>=0:ms=[6,7]','if i>=0:ms=[d for d,nn in degpop]')
start=src.index(' for degi,ns in [(2,2)');end=src.index(' if aug:',start)
src=src[:start]+''' for degi,ns in degpop:add((K>=0)&(deg==degi),ns)
 add((K<0)*deg**2,2634-M)
 ib+=[-((K<0)&(deg==6)).astype(np.int16)];cb +=[-1]
'''+src[end:]
exec(src,ss.__dict__)

def strict(E,b,U,c,price):
 gap,rhs,entries=price
 assert type(gap)is int and gap>=0 and type(rhs)is int
 n=len(b); y=[0]*(n+len(c))
 for i,t in entries:
  assert type(i)is int and 0<=i<len(y) and y[i]==0 and type(t)is int and t and (i<n or t>0);y[i]=t
 norm=sum(map(abs,y));mx=max(1,*[int(np.abs(z).max())for z in (E,b,U,c)if z.size])
 assert norm*mx+99*gap<2**62
 w=np.array(y,dtype=np.int64);u=w[:n]@E+w[n:]@U
 assert np.all(u>=-gap) and int(w[:n]@b+w[n:]@c)+99*gap==rhs<0
 return rhs
def readfile(name):return json.loads(zlib.decompress(base64.b64decode((Path(__file__).parent/name).read_bytes())))
def scalarcheck():
 S=readfile('scalar.b64');BB=[ss.make34(rad,True)for rad in ((2,0,1,0,0,31),(4,0,0,0,0,30))]
 H=[ss.ch(bb)for B in BB for bb in B]
 idx={h for hs in H for h in hs};P={}
 for label,price in S.items():
  h=tuple(map(int,label.split(',')));assert h in idx;v=ss.broad(h,((6,9),(7,26)))
  if price==0:assert len(v)==1 and v[0]=='empty'
  else:
   E,b,k,K=v
   # Original scalar library gives E[k:]x>=b[k:], change signs ONCE to upper bounds.
   strict(E[:k],b[:k],-E[k:],-b[k:],price)
  P[h]=True
 todo=[i for i,hs in enumerate(H) if not any(h in P for h in hs)];c=len(BB[0])
 assert (len(S),len(BB[0]),len(BB[1]),len(todo),sum(i<c for i in todo))==(1287,41275,45031,5855,2553)
 assert todo==readfile("signed.b64")
 print("PASS both signed catalogues, all 1287 scalar prices: 86306 -> 5855; C: 41275 -> 2553")
 return BB[0],[i for i in todo if i<c]

def getmodel():
 spec=importlib.util.spec_from_file_location("themodel",Path(__file__).parent/"model.py");m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
def checkmodel(M,price):
 if price==0:assert M is None;return
 assert M is not None
 E,b,U,c=M[:4];strict(E,b,U,c,price)
def Pname(st):return f'plane{st}.b64'
def plane(stage,B,ids,m):
 st=int(stage);batch=ids[st:min(st+320,2553)]
 price=readfile(Pname(st));ps=set(map(int,price));assert ps<=set(batch)
 for i in sorted(ps):checkmodel(m.M0(B[i]),price[str(i)])
 return sorted(set(batch)-ps)
def tail(B,live,m):
 F={}
 for name in ('final0.b64','final1.b64'):
  d=readfile(name);assert not set(d)&set(F);F.update(d)
 assert set(map(int,F))==set(live)
 tt=sp=pair=em=0
 for i in sorted(live):
  assert i<len(B);Z=m.root_board(B[i]);p=F[str(i)];assert set(p)=={str(a)+str(b)for a,b in Z}
  if not Z:em+=1;continue
  mat=m.M3(B[i])
  for t,(r,s,up)in Z.items():
   tt+=1;ky=''.join(map(str,t));price=p[ky];v=m.rootmask(mat,(r,s,up),t)if mat is not None else None
   if type(price)is not dict:checkmodel(v,price);continue
   assert set(price)=={'nodes'} and v is not None;sp+=1;req=set();pp=price['nodes']
   for j,(ra,sa)in enumerate(up):
    for k,c0 in enumerate(m.pairspec(r[ra],s[sa],v[-1])):
     key=f'{j}_{k}';assert key not in req;req.add(key);pair+=1
     checkmodel(m.exactpair(v,r[ra],s[sa],c0),pp[key])
   assert req==set(pp)
 print('PASS final genuine root geometry: boards / empty-root boards / tags / split tags / leaves',len(live),em,tt,sp,pair)
if __name__=='__main__':
 mode=sys.argv[4]if len(sys.argv)>4 else 'all'
 if mode in ('scalar','all'):B,ids=scalarcheck()
 if mode!='scalar':
  if mode!='all':B=ss.make34((2,0,1,0,0,31),True);ids=[i for i in readfile('signed.b64')if i<len(B)]
  assert len(ids)==2553 and len(B)==41275
  m=getmodel();starts=list(range(0,2553,320))
  if mode.isdigit():
   st=int(mode);assert st in starts;print('PASS part',st,'survivors',plane(st,B,ids,m))
  else:
   assert mode in ('all','final')
   if mode=='final':sur=sorted(set(ids)-set.union(*(set(map(int,readfile(Pname(st))))for st in starts)))
   else:sur=sorted(i for st in starts for i in plane(st,B,ids,m))
   tail(B,sur,m)
