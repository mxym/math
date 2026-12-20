"""Exact four-dimensional two-mark checker for a fixed near-only native field. Python 3, NumPy and Node. Invoke as python generate.py ID [ray_start [ray_stop]]."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd
from functools import reduce
import numpy as np,sys

def lcm(a,b):return a*b//gcd(a,b)

def bits(w):
 while w:
  b=w&-w;yield b.bit_length()-1;w-=b

def intmat(adj,scale,diag,unit):
 return [[diag*(i==j)+scale*(adj[i]>>j&1)+unit for j in range(len(adj))] for i in range(len(adj))]

def inv(A):
 n=len(A);t=[[F(v) for v in row]+[F(j==i) for j in range(n)] for i,row in enumerate(A)]
 for i in range(n):
  j=next(j for j in range(i,n) if t[j][i]);t[j],t[i]=t[i],t[j]
  h=t[i][i];t[i]=[a/h for a in t[i]]; r=t[i]
  for j in range(n):
   if j!=i and t[j][i]:
    v=t[j][i];t[j]=[x-v*y for x,y in zip(t[j],r)]
 den=reduce(lcm,(a.denominator for r in t for a in r[n:]),1)
 return den,[[int(a*den) for a in r[n:]] for r in t]

def p7(A):
 t=[[x%7 for x in r] for r in A];p=[];d=1;n=len(A)
 for j in range(len(t[0])):
  k=len(p);rs=[i for i in range(k,n) if t[i][j]]
  if not rs:continue
  i=rs[0];t[i],t[k]=t[k],t[i];d=d*(1 if i==k else -1)*t[k][j]%7
  z=pow(t[k][j],-1,7);t[k]=[a*z%7 for a in t[k]]
  for i in range(n):
   if i!=k and t[i][j]:z=t[i][j];t[i]=[(a-z*b)%7 for a,b in zip(t[i],t[k])]
  p.append(j)
  if len(p)==n:break
 return p,d,t

def submatrix(A,p):return [[A[i][j] for j in p] for i in p]

def gramrank(A):
 p,_,_=p7(A);_,disc,_=p7(submatrix(A,p));return len(p),disc

def dots(v,n):return [(v>>i)&1 for i in range(n)]

def psd_profile(t):
 # Fraction-free symmetric Schur elimination; a zero diagonal of a PSD
 # remainder forces a zero row. Every negative and such nonzero row is a NO.
 A=[r.copy() for r in t];piv=[];den=1;n=len(A)
 for i in range(n):
  h=A[i][i]
  if h<0:return None
  if h==0:
   if any(A[i][j] for j in range(i+1,n)):return None
   continue
  piv.append(i)
  for j in range(i+1,n):
   for l in range(j,n):
    z=h*A[j][l]-A[j][i]*A[i][l];assert z%den==0
    A[j][l]=A[l][j]=z//den
  den=h
 return piv

def triH(case):
 pi=case['pi'];h=case['h'];A=[0]*39
 def e(i,j):
  assert i!=j;A[i]|=1<<j;A[j]|=1<<i
 for i,j in combinations(range(3),2):e(i,j)
 for i in range(12):
  for j in range(3):e(j,3+12*j+i)
  e(3+i,3+(i^1));e(15+i,15+(i^3));e(27+i,27+h[i]);e(3+i,15+i);e(3+i,27+i);e(27+i,15+pi[i])
 return A
def matrix(a):return np.array([dots(v,len(a)) for v in a],np.int16)

def fastbank(pi):
 A=triH(pi);n=39;H=matrix(A);I=np.eye(n,dtype=np.int64);K=12*I+2-H-H@H;assert np.min(K)>=0
 pairs=[[v for v in combinations(range(3+12*j,15+12*j),2) if not H[v]] for j in range(3)]
 ops=[]
 for s,d,u in [(-9,27,1),(11,44,-2)]:
  T=intmat(A,s,d,u);p=psd_profile(T);assert p is not None
  p=np.array(p);op=np.array([i for i in range(n) if i not in p]);D,J=inv(submatrix(T,p));J0=np.zeros((39,39),dtype=object);J0[np.ix_(p,p)]=np.array(J,dtype=object)
  # diagonal gap polynomial alpha + sum linear[p] + sum two[p,q]
  one=J0.sum(1);alpha=(d+u)*D-u*u*one.sum();lf=-2*u*s*one-s*s*J0.diagonal();sq=-2*s*s*J0
  # omitted-column consistency: a mass plus six row contributions
  T=np.array(T,dtype=object);Z=J0@T[:,op]
  ox=u*(Z.sum(0)-D); oz=s*(Z-D*np.eye(n,dtype=int)[:,op])
  ops.append((alpha,lf,sq,ox,oz,u,s,D,J0))
 vals=[];wc=[];qs=[]
 for pair in pairs[0]:
  ix=np.array([pair+b+c for b in pairs[1] for c in pairs[2]],dtype=int)
  ok=np.ones(len(ix),dtype=bool)
  for i,j in combinations(range(6),2):ok &= K[ix[:,i],ix[:,j]]>0
  ix=ix[ok]; v=np.zeros((len(ix),39),np.int16);v[np.arange(len(ix))[:,None],ix]=1;ix=ix[(v@(H+I)<=2).all(1)]
  q=[]
  for a,f,ss,ox,oz,*_ in ops:
   norm=a+f[ix].sum(1)
   for i,j in combinations(range(6),2):norm+=ss[ix[:,i],ix[:,j]]
   mask=(norm>=0)&(oz[ix].sum(1)+ox==0).all(1)
   ix=ix[mask];q=[z[mask] for z in q]+[norm[mask]]
  vals.extend(ix.tolist());qs.extend(zip(*[r.tolist() for r in q]))
 W=np.array(vals,dtype=np.int64);V=np.zeros((len(W),39),dtype=np.int16);V[np.arange(len(W))[:,None],W]=1
 M=intmat(A,-1,3,4);P,_,_=p7(M);r=len(P);dsc=gramrank(M)[1];M0=submatrix(M,P);_,_,uu=p7([r0+[int(i==j) for j in range(r)] for i,r0 in enumerate(M0)])
 J=np.array([u[r:] for u in uu],dtype=np.int16);U=4-V[:,P];Y=U@J%7;nr=(-np.sum(Y*U,axis=1))%7
 return A,H,W,V,np.array(qs,dtype=object),ops,pairs,U,Y,nr,dsc


from itertools import permutations,product
def local_group(H):
 W=H[3:,3:];N=np.array([[next(i for i in range(12*j,12*j+12)if W[k,i])for j in range(3)]for k in range(36)],int)
 todo=set(range(36));cc=[]
 while todo:
  q=[min(todo)];v={q[0]}
  for a in q:
   for u in N[a]:
    if u not in v:q.append(int(u));v.add(u)
  todo-=v;cc.append(sorted(v))
 cc.sort(key=len);FS=[]
 for perm in permutations(range(3)):
  choices=[]
  for comp in cc:
   maps=[]
   for j in comp:
    if j//12!=perm[comp[0]//12]:continue
    t={comp[0]:j};q=[comp[0]];ok=True
    for a in q:
     for c in range(3):
      u=N[a,c];v=N[t[a],perm[c]]
      if u in t:
       if t[u]!=v:ok=False
      else:t[u]=v;q.append(u)
    if ok:maps.append(t)
   choices.append(maps)
  for opts in product(*choices):
   f=dict((int(i),int(j))for dic in opts for i,j in dic.items());assert len(set(f))==len(set(f.values()))==36
   FS.append([f[i]for i in range(36)])
 return FS


def null(X):
 p,_,T=p7((X%7).tolist());f=[i for i in range(X.shape[1])if i not in p];B=np.zeros((X.shape[1],len(f)),int)
 for j,t in enumerate(f):
  B[t,j]=1
  for i,u in enumerate(p):B[u,j]=-T[i][t]%7
 assert not np.any(X@B%7);return B

def export(A,H,Kfull,W,V,Q,ops,Y,P,rho,mu,oms):
 opts=[]
 for si in range(3,39):
  cc=[int(t)for t in np.flatnonzero(H[si]) if t>=3 and (t-3)//12!=(si-3)//12]
  if H[cc[0],cc[1]]:continue
  sz=[int(V[:,si]@V[:,u])for u in cc];bl=[int(V[~np.any(mu,axis=1),si]@V[~np.any(mu,axis=1),u])for u in cc]
  if min(bl):continue
  opts.append((sz[0]*sz[1],int(V[:,si].sum()),si,min((sz[i],int(u))for i,u in enumerate(cc)if not bl[i])[1]))
 if not opts:return None
 cost,count,s,capmin=min(opts);idx=np.flatnonzero(V[:,s]);w=W[idx];v=V[idx];n=len(idx);wide0=np.zeros((len(V),41),int);wide0[:,P]=Y;wide=wide0[idx,:39];nr=rho
 K=(12*np.eye(39,dtype=np.int16)+2-H-H@H)[s]
 def enc(q):
  ret=[[],[]]
  for v0 in q:
   mask=sum(1<<int(i) for i in np.flatnonzero(v0));ret[0].append(mask%2**32);ret[1].append(mask//2**32)
  return ret
 cap=[u for u in bits(A[s]) if u>=3 and (u-3)//12!=(s-3)//12];assert len(cap)==2 and H[cap[0],cap[1]]==0 and K[cap[0]]==K[cap[1]]==1
 assert not np.any(V[idx,cap[0]]*V[idx,cap[1]])
 data={'om':oms[idx].tolist(),'k3':(wide0[idx,39]-wide0[idx,40]).tolist(),'s':s,'caps':cap,'idx':idx.tolist(),'w':w.tolist(),'nr':nr[idx].tolist(),'K':K.tolist(),'Y':wide.tolist(),'base':(4*wide.sum(1)%7).tolist(),
  'mask':enc(v),'sat':enc(v@(H+np.eye(39,dtype=int))>=2),'one':enc(np.array([(K==1).astype(int)])),'forms':[],'mu':np.c_[mu[idx],np.zeros(len(idx),int)].tolist()}
 for k,(_,lf,sq,_,_,unit,sc,dd,J0) in enumerate(ops):
  t=(unit+sc*v).astype(object)@J0;z0=dd*unit-unit*t.sum(1);z1=z0+dd*sc;lin=-sc*t;qs=Q[idx,k]
  bw=max(max(abs(int(a)).bit_length() for a in ar.flat) for ar in (z0,z1,lin,qs));S=1<<max(0,bw-18)
  data['forms'].append({'z0':(z0//S).astype(int).tolist(),'z1':(z1//S).astype(int).tolist(),'f':(lin//S).astype(int).tolist(),'q':((qs+S-1)//S).astype(int).tolist(),'eps':0 if S==1 else 7})

 data['capmin']=capmin;data['classes']=[[int(i),1]for i in np.flatnonzero(V[:,s]*V[:,capmin])]
 return data

def run(x,cands):
 A,H,W,V,Q,ops,pairs,U,Y,nr,disc=fastbank(x);G=np.array(intmat(A,-1,3,4),dtype=int);L=3*np.eye(36,dtype=int)-H[3:,3:];E=np.kron(np.eye(3,dtype=int),np.ones((1,12),int));M=np.r_[L,E];B=np.zeros((39,3),int);B[3:27]=null(M[:,:24])
 Kfull=12*np.eye(39,dtype=int)+2-H-H@H;V=V.astype(np.int32)
 for ia,data in cands:
  co,sz,v=data;k=((np.array(v)+3)%7)-3
  for l in k.reshape(3,12):
   while l.sum():sg=int(np.sign(l.sum()));i=np.argmax(l*sg);l[i]-=7*sg
  h=np.r_[np.zeros(3,dtype=int),k];K=3*np.eye(39,dtype=int)-H;a=K@h;m=a//7;n=h-m;mn=int(h@a//7);nn=int(h@h-mn);mm=-V@h
  assert not np.any(a%7) and mn%7==nn%7==0
  keep=mm%7==0;om=mm[keep]//7;on=-om;wa=np.flatnonzero(keep);v0=V[keep]
  Wraw=np.c_[4-v0,om,on]
  um=(m@B)%7;un=(n@B)%7;fixed=B@null(np.array([um,un]));fixed=np.r_[fixed,np.zeros((2,2),int)];assert fixed.shape==(41,2)
  hres=Wraw@fixed%7;outs=[]
  for g in range(7):
   T=np.zeros((41,41),int);T[:39,:39]=G;T[:39,39]=T[39,:39]=m;T[:39,40]=T[40,:39]=n;T[39,39]=mn//7;T[40,40]=-nn//7;T[39,40]=T[40,39]=g
   P=p7(T.tolist())[0];r=len(P);disc=gramrank(T.tolist())[1]
   if r+4>38 or (r==34 and disc not in (1,2,4)):
    print("VGRAM",x["j"],ia,g,r,disc,"reject",flush=True);continue
   print("VGRAM",x["j"],ia,g,r,disc,"pass",flush=True)
   assert r==34 and not np.any(T@fixed%7)
   reg=T[np.ix_(P,P)];_,_,zi=p7(np.c_[reg,np.eye(r,dtype=int)].tolist());J=np.array(zi,dtype=int)[:,r:];Y=Wraw[:,P]@J%7;rho=-np.sum(Y*Wraw[:,P],axis=1)%7
   Z=Wraw@null(T)%7
   # All kernel evaluations must be generated by those of the two fixed independent radical marks.
   piv,_,_=p7(np.c_[hres,Z].tolist());assert piv[:2]==[0,1];ex=piv[2:]
   assert len(ex)<=2, (r,piv)
   # The first extra linear form is already a necessary homogeneous combination of the marked evaluations.
   if not ex:forms=np.zeros((len(Z),0),int)
   else:forms=Z[:,np.array(ex)-2]
   out=[];tot=0
   for lam in product(range(7),repeat=2*len(ex)):
    cf=np.array(lam,int).reshape(2,-1)
    ok=np.all((hres@cf-forms)%7==0,axis=1)&(np.any(hres,axis=1)|(rho==0))
    V1=v0[ok];N=V1.T@V1
    if np.any(N<Kfull):continue
    # for each station its selected ten words must provide every pair margin and not overshoot joint ones
    # no guess of a basis beyond two independent radical marks
    z=export(A,H,Kfull,W[wa[ok]],V1,Q[wa[ok]],ops,Y[ok],P,rho[ok],hres[ok],om[ok])
    if z is None:
     out.append([list(lam),len(V1),'no-centre']);continue
    pp=subprocess.run(['node','-e',JS],input=json.dumps(z,separators=(',',':')),text=True,capture_output=True)
    if pp.returncode:
     print('FAILED',pp.stdout[-300:],pp.stderr[-1000:],flush=True);raise RuntimeError('node')
    ln=next((r for r in pp.stdout.splitlines() if r.startswith('V4DONE')or r.startswith('TR6END')),None);assert ln is not None
    print('VCAP',x['j'],ia,list(lam),z['s'],len(z['w']),ln,flush=True);out.append([list(lam),len(V1),ln])
   print('V39',x['j'],ia,g,r,disc,len(ex),len(v0),len(out),out[:2],flush=True)
   outs.append([g,len(ex),out])
  assert len(outs)==1 and outs[0][1]==1
  for lam,n,ln in outs[0][2]:
   parts=ln.split();assert parts[0]=='V4DONE' and list(map(int,parts[-1].split('/')))[3:]==[0,0]
  print('V39FULL',x['j'],ia,json.dumps(outs,separators=(',',':')),flush=True)
import sys,json,subprocess
from pathlib import Path
HERE=Path(__file__).resolve().parent;JS=(HERE/'star.js').read_text()
j=int(sys.argv[1]);x=next(t for t in json.loads((HERE/'charts.json').read_text()) if t['j']==j)
begin=int(sys.argv[2]) if len(sys.argv)>2 else 0;end=int(sys.argv[3]) if len(sys.argv)>3 else len(x['native'])
assert 0<=begin<end<=len(x['native'])
run(x,[(i,x['native'][i])for i in range(begin,end)])
