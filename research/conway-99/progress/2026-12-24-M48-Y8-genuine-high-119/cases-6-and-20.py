import numpy as np,sys,json,zlib,base64,itertools,collections
from pathlib import Path


from itertools import product,combinations
import sympy as sp
import math
from collections import Counter
D,free,V,G0=json.loads(zlib.decompress(Path(sys.argv[1]).read_bytes()));G={tuple(k):dict(r)for k,r in G0}
F=len(free);I=range(8);P=[(1,0),(2,2),(0,1),(5,2),(6,0),(5,5),(0,6),(2,5)];FS=G[1,23,0,0];CS=G[2,22,0,0]
def tfs(ds):return [(8 if dd==13 else 0) for dd in ds]
xx=np.array([x for x in product((-1,6,13),repeat=8)if sum(x[::2])==sum(x[1::2])],int);cc=np.array([x for x in product((5,12),repeat=8)if sum(x[::2])==sum(x[1::2])],int)
from fractions import Fraction as Q
import hashlib, ast
ordinary=Path(sys.argv[2]).read_bytes()
assert hashlib.sha256(ordinary).hexdigest()=='32bbc98cf15ba38b1ad36e59d783d62edd3d0bc79e3a80ffc34204bf59ae6938'
stock={}
for ln in ordinary.decode().split('START\n')[1].splitlines():
 if not ln.startswith('('):continue
 q,s=ln.split(') ',1);ab=ast.literal_eval(q+')')
 m=sp.sympify(s); names={str(v):v for v in m.free_symbols}
 stock[ab]=max([math.ceil(8*m.subs({v:{'M':48,'Y':1,'t':0,'W':W}[str(v)] for v in m.free_symbols}))for W in (522,588)])
freecaps={slot:min([stock[tuple(c[:2])] for c,ls in G0 if slot in dict(ls).values()]) for slot in free}
def reprise(E,U,be,bu,L,xf,st,cl,k,Wcol,origL):
 boxes=[(0,freecaps[free[i%(F+1)]]) if i%(F+1)<F else (-9724,9724) for i in range(Wcol)]+[(522,588)]+[(0,588)]*(st-xf)+[(0,99)]*(cl-st)+[(0,48)]*(origL-cl)+[(0,max(stock.values()))]*(L-origL)
 u,e=[{int(i):int(w)for i,w in a.items()}for a in json.loads(zlib.decompress(base64.b64decode(CERT[k])))]
 assert min(u.values())>=0
 co=Counter();cost=Q(0)
 for rs,vs,mu in [(U,bu,u),(E,be,e)]:
  for i,v in mu.items():
   cost-=v*vs[i]
   for j,h in rs[i].items():co[j]+=v*h
 for j,(l,h) in enumerate(boxes):cost+=co[j]*(l if co[j]>=0 else h)
 assert cost>0,(k,cost)
 print('EXACT',k,len(u),len(e),str(cost),flush=True)
def more(M,x,sx,c,xf,st,cl,bs,L,row,val,atom,isps,k,types):
 GG=sp.Matrix(9*M-99);kk=GG.nullspace();Bs=[[int(q*sp.ilcm(*[a.q for a in b])) for q in b]for b in kk]
 def eqadd(a,b,aux,val):
  for j,v in a.items():aux[j]+=b*v
  return b*val
 def slots(a,n,rx,ry):return [G.get((a,n,(u*rx+v*ry)%7,(u*ry-v*rx)%7),{})for u,v in P]
 # Same absolute shell count and exact eight-way linear relation on first moments.
 for (a,n,rx,ry) in G:
  sl=slots(a,n,rx,ry)
  for be in Bs:
   ro=Counter();r=0
   for i in I:
    if not be[i]:continue
    for d,slot in sl[i].items():
     aa,rr=atom(i,slot);r+=eqadd(aa,be[i]*(9*d-33*a),ro,rr)
   if ro or r:row(dict(ro),-r)
  # equality of absolute shell mass, true even if no formal rotational symmetry in graph.
  if (a,n,rx,ry)==(0,22,1,2):
   for i in range(1,8):
    ro=Counter();rr=0
    for j,sign in [(0,1),(i,-1)]:
     for d,v in sl[j].items():
      aj,r=atom(j,v);rr+=eqadd(aj,sign,ro,r)
    row(dict(ro),-rr)
 xdic={tuple(ds):idx for idx,ds in enumerate(x)}
 md=0;nn=0;S0=sp.Matrix(9*M-99);pc=list(S0.rref()[1])
 for (a,n,rx,ry) in G:
  if (a,n) not in types or not (rx or ry):continue
  # actual q=0 rows for r and -r correspond under negation, model may keep both (no incorrect double count).
  sl=slots(a,n,rx,ry);vals=[list(t)for t in sl];Y=np.array(list(product(*vals)),int)
  for beta in Bs:
   Y=Y[((9*Y-33*a)@np.array(beta))==0]
  # all columns tested by exact integer Schur, no preliminary floating screening.
  # exact Schur condition (including radical) after conservative projection shortlist.
  Y=Y[isps(Y,a,n)]
  dim=len(Y);src=[];count=0
  for yy in Y:
   cols=None
   if (a,n)==(2,32) and (rx,ry) in P:
    j=P.index((rx,ry))
    if yy[j]==22:
     d=tuple(M[:,j]-yy);ii=xdic.get(d)
     cols=[] if ii is None else [xf+ii,st+ii]
   if cols is None:cols=[L];L+=1;count+=1;bs.append((0,None))
   src.append(cols)
  for i in I:
   for d,slot in sl[i].items():
    rr=Counter()
    for j in np.flatnonzero(Y[:,i]==d):
     for v in src[j]:rr[v]-=1
    val(i,slot,0,dict(rr))
  md+=dim;nn+=count
 print('MULTI',k,md,nn,L,flush=True)
 return L

def LP(N,M,k):
 M=np.array(M,int);hs=xx==13
 good=np.ones(len(xx),bool)
 for i,j in product(I,I):good&=(~hs[:,j]) |np.isin(M[i,j]-xx[:,i],list(G[2,32,*P[(j-i)%8]]))
 GM=sp.Matrix(9*M-99);p =list(GM.rref()[1]);K=GM.extract(p,p);ad=np.array(K.adjugate().tolist(),dtype=object);de=int(K.det());mat=np.array(GM.extract(p,I).tolist(),dtype=object)
 def isps(X,q,n):
  v=(9*X-33*q).astype(object);b=v[:,p]@ad
  return np.all(b@mat==de*v,axis=1)&((b*v[:,p]).sum(axis=1)<=(9*n-11*q*q)*de)
 good&=isps(xx,1,23);x=xx[good];c=cc[isps(cc,2,22)];sx=x.copy()
 # columns are nonnegative real counts. PZ coefficient is allowed free and orientation-dependent.
 zs=8*(F+1)+1;Wcol=8*(F+1);bs=[(0,None)]*zs;bs[Wcol]=(522,588)
 for i in I:bs[i*(F+1)+F]=(None,None)
 xf=zs;st=xf+len(x);cl=st+len(sx);L=cl+len(c)
 bs +=[(0,None)]*(L-zs)
 def atom(i,slot):
  a={};right=0
  for j,v in V[slot]:
   y=Q(v,D[slot])
   if j==F+2:right=y
   else:
    k=(i*(F+1)+j if j<F else Wcol if j==F else i*(F+1)+F)
    a[k]=a.get(k,0)+y
  return a,right
 U=[];E=[];bu=[];be=[]
 def val(i,slot,value,add=None,le=False,minus=False):
  a,r=atom(i,slot)
  if add:
   for j,v in add.items():a[j]=a.get(j,0)+v
  if minus:a={j:-v for j,v in a.items()};value,r=-value,-r
  (U if le else E).append(a);(bu if le else be).append(value-r)
 def row(a,r):E.append(a);be.append(r)
 for i in I:
  for h in range(len(D)):val(i,h,0,le=True,minus=True)
  for j in I:
   for d,slot in G[3,35,*P[(j-i)%8]].items():val(i,slot,int(M[i,j]==d))
  val(i,FS[13],N[i])
  for d,slot in FS.items():
   a={xf+j:-1 for j in np.flatnonzero(x[:,i]==d)};a.update({st+j:-1 for j in np.flatnonzero(sx[:,i]==d)});val(i,slot,0,a)
  for d,slot in CS.items():
   val(i,slot,0,{cl+j:-1 for j in np.flatnonzero(c[:,i]==d)})
  for j in I:
   for d,slot in G[2,32,*P[(j-i)%8]].items():
    a={xf+l:-1 for l in np.flatnonzero((x[:,j]==13)&(M[i,j]-x[:,i]==d))};a.update({st+l:-1 for l in np.flatnonzero((sx[:,j]==13)&(M[i,j]-sx[:,i]==d))});val(i,slot,0,a,True,True)
  for d,v in [(-1,34),(6,64),(13,1)]:row({st+j:1 for j in np.flatnonzero(sx[:,i]==d)},v)
  for j in range(i):
   zz=((sx[:,i]-6)//7)*((sx[:,j]-6)//7);row({st+l:int(zz[l])for l in np.flatnonzero(zz)},int(M[i,j]))
 terms=1;ts=([[],[(2,32)],[(0,22)],[(1,25)],[(2,30)],[(2,32),(0,22),(1,25),(2,30)]][terms])
 origL=L
 L=more(M,x,sx,c,xf,st,cl,bs,L,row,val,atom,isps,k,ts)
 reprise(E,U,be,bu,L,xf,st,cl,k,Wcol,origL)
assert __debug__ and hashlib.sha256(zlib.decompress(Path(sys.argv[1]).read_bytes())).hexdigest()=='cfdf43a2ff2a540c19388d01753264039a512490a1e538944adc5a5ccf7c8608'
expected=json.loads(zlib.decompress(base64.b64decode('eNrFl1mOwyAMhi/Ew5ApHXyWKPe/xrDjrdkorRRVVRxjf/mNcdZ1tX8mXs90uXTF/5tZ119nloex3tjFpB9rw41gCXeLzXabD4bwbLbFJasNoiE5h7vZ72Gcic/3VZPTTzDYJT+eTI94r4aK98uaLlhqoJxPzBJalinQtkWIr/AVmyQsbgiRuiFG6neC8okuSYlJMCUhKZSSpOUsUAgldaOUyC2/SU7SsuKK6JR5LTdfy5yp0LKGw5Qe2YiWYFC4Iy2fRrsKZcvWYi1JtjViyaBTtoiF0nOdkwchERUL7OUILRklyXU6JXqvrkHiEnCDjA4XQEN0hqx4iZBUq7LvFB3lnpzfeYjtuo53KeMGf9Fgg0pugDOtrINCMk4grTEV1BLzrqKNRqIimk9p2kOeJm3GQgrCdEy6K+oEUtz3lC5Eq5f2IVS9sNOJvlG9oPTbXU39/iB0SMoT7qi4zX+I9JWmGqjnoP6AUyrqT2H62+fnRUoyQ+mFu4xSLuoRymeoj1CO7M99TrY/MWir2jukaN1LTffMSSp6ypktOrEbAf1euTHjgjLj9pOUqQpjM26tlOmUfMYFOeOOMb6accle+CKh12WsXhiR2JiM/r2MaMi6O/iBMvi1nSlHPxgd/ajnGVqmmuff2Pj14m9s4qc0XK+fnvgbG5RvbH56Ckml3Bcoob4gHbMaFU7o3RaMZuzdVqteEliWrzBiWGoMtNs/LJYccQ==')))
CERT={6:'eNptV2uKHkcMvIrx7yy03lKuEnIS47unpDaB/VoGs2zt6FUqSTP//PpJ9fPvH1RMeoxC2P/68dMcWEkRSbhqQ06AIs8JpxNRgNQNGKdWsBp7P6bR7kqrTlKYAarQjsCHAv88TAHSoXZIhzW0lC3+oH6flRJ3OG6fxN5Ow6rYTY9Kg8oHYFsDSnhusI5+hkdpU2F6knEg0TEvnxrdQqoi9ZrHVInAjgSYG+Q0esrkdP4MxJlTKFHKOYXfslEwO4VKpZMfGoKB3kLVQAj+xk2oiLw1SRR9hpIkeTHpOvm4hwNH3EGjAyXIFJLyyUky26UXMzjBX053jmTSN6o0OYn40099Gooe30KDzETJbexTbqH4VdP8jGyA3kK7NZls3AkYfn56tRuJwHu1HAEPmleLImAK9NOAQ0kc9E7wP7kFyufJ1N1sel+V5GLU1h4jEiQaxfBxTg6qN33Yiwu6rRe96cdB9+BFu08YAf3ep99//fj188rcTqCtgtFpe0BfELdDNoS/AcpmPu2kcUH9LbsJDIVQojFco/nOO1WJudTrjDrb2f9BR1w2/jFSIRKnzhXsU7JEK4MNsj7HZIZXH2+3VDpZagn1t+X0JBTe4elQ52EjPa6wdDA9/eyQ3NsjNNy6cptsCUylSoK426MntThPHnkmD0wQBh69bsvsoIw9QaqCmW2oK3BIPUC2xjwV00Kk4Cg2a9ZPs5vosxbGrzrmyPeTtoonNzo2itI2Tzw52BTGgh5je/CZHUN3dOpIx/a7teipjFimNDsOQkCY3vU2YkZYD/ibTTSL4JM+EnlzVL6zaBnYPGdkS9PKCJAFf1l3YT7jAT7aFotB+Byyu1h9gnhBAhiRuA92fYYFCK7Ub9oeC4s0/fxI8U9DGcn0AZnu0XQ0ONm5BIIbrF0WJtIilP+ont4ZorrCb2e9aKgVjaPxDsh08JNHPu+IMF/Ge/AVvb27n5tc78yxsfmu7hm6jzHhuTGJHeyGpXJvhLwnQuVuEzJEhkTPgJsccRffHP0dWnZ/+38PpvftxgnFEW8sZm4N9RlWqYxx3B5+myu0pD1iH2prYAacZ9geHvPNUcb6qwg3aviSafRXX349Pmcu7UFmUYI8XIYz62NUKBAlmLJZ+rd4Q5WC8zvIZI/ysHKzBslLJXKXuZ42THw5ioJM7kWZRmNQC7tqrOJKDEWazIWYcf76fkooF6xejHnBZF2GvjwZL3Z3wQdGC2bP/ZPN3VKILiF0CTF75QNaQthiagsvc50/sSvJb69bbkvOvjgc1XxiC81/lPPRkFhYiKWUWOQRtnpc8o5FNPm8tnou3ORiWkvStdBQi796qcHyXTBaMF0wW7BcsLcOvDQtmCzYkjMvOfNiy0vOvPl7NR3vNg9Z3MlCwTJxoUu5utjqkp5u/hZK7fsbyCxEXJmnDlti2EKBLzTPd+FX4qzg9Q8va/f9eOHeF7L8eSWJZd4iFq5i4Wo+dT5zWcYtcikkl5xzIWGZt/s58okt9dbm721mLjOYywzmedZxns3dS0Eu43Y/Kj/4y2Xe8PPFlhnMZd6SbcE2f0shy9XLZeDuN+cntpCwnL1UWbCljuXu5TKY+fGl+/vf/wDQ61I9',20:'eNptV12unTcI3EqU516Jf3C3UnUlVfZejG+kHHui5GUCBmbw+Dv//PeT18+/f4QlabgI118/fgY3xFrhFKUqDTHxgOkhxqsqc6MSa0LdY7knyU7nJRtdSe6WpTKhK/cBQrkySGytBkXTX3DJRIaahqxSjkaVc02oqlv/c9ttqSo9B2jpO5NWvVMZqzVo3XBRH6K7U5PyN7LbeOd3KjC/i9FzgKe9pHiul5Qg202lrj0AM+3xIw2QkuzX+L/++tGS7lBXttWzBI0mMxJZeskyipEkG/tirhDtQ/Ww7wfcBIsGkw4lU4UkVWiJbyj2gYtpN0Pqw1ztXCGr1X8rFm1wPRO67txoMhcrue3zfE2udc/LjVx3YO0OO7MpN1nMDQ1h7MmaZk3OYDo9Zy51MvUpsuyAqrxXpgeaNZ59s+ax2/Pi4WGugBIZrWrVzmbvM5s9N0tz1xhwyNFeFBO16rHPJdjpfUoYdVdD96zll7ZsYspUtFvi4fES5hB5KXOYvKThSKANF71KcAmQgksfLXg4vsQQ4kdwGepuhWQo+ZRI5vpfGsncn1skMaSShDyCSMQriEQBQY4pfQrSg7zCSxlQyeKbu2wuyQ50NkxLtIuMIUyRTyjfxDX71itiOTZkq6a3aiP4thC6Af5MSd4R7Wkeqd/IXHBvS+UjWFP9IPFknSvW69cN7n1IOVvajff27KySY5JNGhUPYKOltRjd0yDHSlqQNqiTVLMt0VYrE/Jtyn8AfOfoc676VVqPnURk2ExQ9vuil0mOQZjfiMuVtc7cXFaRnjksnzempeboG2I20GRemAFsavZ/qWb1n8HOhSXtp4FYRvzzDH71xNYLpEE+XvV7Sf64hEsVpA8hV23Np+1D04WtF5tH6Wr7+/p91rUj8CcWKLBAIKjsL9cOuHbAtfubmiDs0O/9iNuiWDrgbmULzm2kh/wgMMbc9xvTt0i8vYwp3WFAj2MWn9wft7jqjk3d25GBwATp8xZ89fziahwx2Bhv9BeD9ucKJQ1o3+71xyfKmu+eOzsBNp9XH9AChZcATN9UUHUFaG+s8zOQaezzxmZiyVRijYjz8pOCSENHBgLz7ahfNoIogwMYlWKH+WhQXihUUCkBkwoqL7C8oPmVEMhvoWNlN2gg0FFggkBEx3Gzj1vWID/XrEFFkc9dbixQILhmja7HMvrTUlDo+di9QQOl3EH3wO0aXG/3gQgJ8Ng0qqjRCIhOfenPO+d+apr3gRNVS37b+na5j8e3UQORjo5MNEAWavUY3YNCCgoVqwACVIHIsbsbYxQId2J+mzwgWr+V78PWaN0vW2PrvSVM7wVl5Hnnd9GNBQpEPtjVQSiD4iwo0NCZ7Ci0EIiskQWVEoWhqJS8VsSCyiNr5O+fO1chZI6sgHtF3I8R3hhi3hiBgjoyNLoFDIU0O5reEff+PgLsqLwnAj+H//Xv/6CWiBE='}
LP(*expected[6],6)
LP(*expected[20],20)
print('VERIFIED 6 and 20 ruled out by actual 232 inventory; only 21 remains at saturation.')

