"""Construct every physical input directly from the 24+12 atlas and check
mixed-map superset, the 24 A2 exceptions, their explicit isomorphisms and exact certificates.
Run in a copy of the earlier A6 folder, with this overlay installed."""
from pathlib import Path
import json,itertools as I,subprocess,sys
from functools import lru_cache
import numpy as np
from mmeta import domain,fromhex,INPUT,UU,ker7
from check_farkas import certificate
D=Path(__file__).resolve().parent
SM={13:([2,3,0,1],[1,0,3,2],[0,3,2,1]),26:([2,3,0,1],[3,2,1,0],[0,1,3,2]),27:([2,3,0,1],[3,2,1,0],[0,2,1,3])}

def small(j):
 q,r,t=SM[j];B=np.zeros((12,12),dtype=int)
 def e(u,v):B[u,v]=B[v,u]=1
 for i in range(4):
  e(i,i^1);e(4+i,4+q[i]);e(8+i,8+r[i]);e(i,4+i);e(4+i,8+i);e(8+i,t[i])
 return B

@lru_cache(None)
def assemble(a,j):
 h=fromhex(INPUT[UU[a]]);A=np.array([[int(l in h[i])for l in range(24)]for i in range(24)]);_,H,*_=domain(a,0);B=small(j);g=ker7(np.vstack([3*np.eye(12,dtype=int)-B,np.ones(12,dtype=int)]));assert len(g)==1
 rr=['4']+[' '.join(str(x)for x in r)for r in [*A,*B,*H,g[0],np.zeros(12,dtype=int)]]+['0'];s='\n'.join(rr)+'\n';(D/f'chart{a}-{j}.in').write_text(s);return s,A,B,H,g[0]
def vector(H,f):return np.array([f//7**i%7 for i in range(4)])@H%7

def normal(x,y,g):
 p=np.flatnonzero(x)[0];i=np.flatnonzero(g)[0];q=x*pow(int(x[p]),-1,7)%7;t=pow(int(g[i]),-1,7);return tuple(np.r_[q,(y-y[p]*q)*t,g*t]%7)
def verifyiso(reached):
 rr=json.loads((D/'isomorphisms.json').read_text());seen=set()
 def image(v,a):x=np.empty_like(v);x[a]=v;return x
 for orbit,f in zip(rr,[112,168,1092]):
  _,A,B,H,g=assemble(2,13);x=vector(H,463);y=vector(H,f)
  for w in orbit:
   a,b=w['a'],w['b'];j,z,s=w['row'];_,T,U,K,h=assemble(2,j)
   assert sorted(a)==list(range(24))and sorted(b)==list(range(12));assert np.array_equal(A,T[np.ix_(a,a)])and np.array_equal(B,U[np.ix_(b,b)])
   pi=[a[8*c]//8 for c in range(3)];assert sorted(pi)==[0,1,2]and all(a[i]//8==pi[i//8]for i in range(24))and all(b[i]//4==pi[i//4]for i in range(12))
   assert normal(image(x,a),image(y,a),image(g,b))==normal(vector(K,z),vector(K,s),h);assert (j,z,s)not in seen;seen.add((j,z,s))
 assert seen==reached;print('CERTIFIED ORBITS',[len(v)for v in rr])

def main():
 args=list(map(int,sys.argv[1:]))or [0,1,2,3,4,5,6];found=set()
 for a in args:
  subprocess.run([sys.executable,str(D/'mmeta.py'),str(a)],cwd=D,check=True)
  for j in (13,26,27):
   s,*_=assemble(a,j);o=subprocess.run([str(D/'joinpfcheck'),'1','2401','1','1','150','1',str(D/f'mmeta{a}.in')],input=s,text=True,stdout=subprocess.PIPE,check=True).stdout
   ex={tuple(map(int,l.split()[1:3]))for l in o.splitlines()if l.startswith('OPENM ')};q=next(l for l in o.splitlines()if l.startswith('ACSTARS ')).split();assert len(ex)==int(q[2]);
   if a==2:assert len(ex)==8;found.update((j,f,g)for f,g in ex)
   else:assert not ex
   print(a,j,[l for l in o.splitlines()if l.startswith(('ACSTARS','SUMMARYJOIN'))],flush=True)
 if 2 in args:
  verifyiso(found);rec=json.loads((D/'certificates.json').read_text());
  for f in (112,168,1092):certificate(D/'chart2-13.in',D/'mmeta2.in',rec[str(f)],f)
if __name__=='__main__':main()
