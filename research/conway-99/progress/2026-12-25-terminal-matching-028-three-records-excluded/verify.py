"""Physical A2 height layers, exact regenerated Python integers."""
from physical import dom,starinput,starrows
from edgerows import edgecheck
from itertools import permutations,product
from collections import Counter
from pathlib import Path
import subprocess,json,sys,tempfile
def canon(C):
 return min(sorted((tuple(cs[k]for k in p),sum((ep>>k&1)<<l for l,k in enumerate(p)),s,t,m,n)for (cs,ep,s,t,m),n in C)for p in permutations(range(3)))
def F(n,s): q,r=divmod(s,n);return n*q*q+r*(2*q+1)
def cap(e):return 288-14*e-3*(F(6,24-e)+F(4,16-e))
def label(C):
 L=[g[0][0]for g in C];D=[i for i,c in enumerate(L)if c==(-1,-1,-1)];I=[i for i,c in enumerate(L)if c==(1,1,1)];A=[];B=[];Q=[]
 for h in range(3):
  A.append([i for i,c in enumerate(L)if c[h]==1 and c.count(1)==1]);Q.append(next(i for i,c in enumerate(L)if c[h]==0 and c.count(1)==2))
  B.append([Q[-1]]+[i for i,c in enumerate(L)if c[h]==-1 and c.count(-1)==1])
 return D,I,A,B,Q
def boxes(C):
 D,I,A,B,Q=label(C)
 for e,hit,du in product(range(11,15),product(range(3),repeat=3),range(-2,5)):
  qh=sum(t>0 for t in hit);dv=13-e-du;ds=[du,dv]
  if qh<e-11 or cap(e)<68-4*e+4*qh or min(ds)<-1 or max(ds)>4:continue
  for b,u in enumerate(D):
   nums=[int(bool(C[u][0][1]&(1<<h)))+(hit[h]==b+1)for h in range(3)]
   if min(nums)+ds[b]<0 or not 2<=6-ds[b]-hit.count(b+1)<=6:break
  else:
   rem=cap(e)-(68-4*e+4*qh)-sum(x*(x-1)for x in ds)
   if rem>=0:yield e,hit,ds,rem
def stars(C,exe):
 m=len(C);raw=subprocess.run([str(exe)],input=starinput(C).encode(),stdout=subprocess.PIPE,check=True).stdout;L=[];v=0
 for z in range(m):
  n=int.from_bytes(raw[v:v+4],sys.byteorder);v+=4;L.append([raw[t:t+m]for t in range(v,v+m*n,m)]);v+=m*n
 assert v==len(raw);return L
def verify(C,L,k,p):
 e,hit,ds,rem=k;D,I,A,B,Q=label(C);inside={i for cs in A+B for i in cs};m=len(C);M=[]
 for i,S in enumerate(L):
  Z=[]
  for s in S:
   d=sum(s[j]for j in A[0])-sum(s[j]for j in B[0])
   if i in D:
    t=D.index(i)
    if d!=ds[t]or any(s[Q[h]]!=(hit[h]==t+1)for h in range(3)):continue
   if i in Q:
    t=Q.index(i)
    if any(s[D[h]]!=(hit[t]==h+1)for h in range(2)):continue
   if i not in inside and i not in I+D and d*(d-1)>rem:continue
   Z.append(s)
  M.append(Z)
 if p[0]=='empty':assert len(p)==2 and not M[p[1]];return 0
 R=starrows(C);m0=len(R);R=R+[(6+h,0,0,e)for h in range(3)]
 assert p and len(dict(p))==len(p)and all(type(r)is type(v)is int and 0<=r<len(R)for r,v in p)and sum(R[r][-1]*v for r,v in p)<0
 for t,S in enumerate(M):
  v0=0;l=[0]*m;qq=[];cc=[]
  for r,scale in p:
   typ,i,j,rhs=R[r]
   if typ==0:v0+=scale*(i==t)
   elif typ==1:
    if t==i:l[j]+=scale
    elif t==j:l[i]-=scale
   elif typ==2:
    if t==i:l[j]+=scale
    qq.append((i,j,scale))
   elif typ in(3,4,5):
    if C[t][0][0][typ-3]==1:
     if i==j:cc.append((i,scale))
     else:qq.append((i,j,scale))
   else:
    h=typ-6
    if t in A[h]:
     for j in B[h]:l[j]+=scale
  l=[(j,z)for j,z in enumerate(l)if z]
  for s in S:
   v=v0+sum(z*s[j]for j,z in l)+sum(z*s[i]*s[j]for i,j,z in qq)+sum(z*(s[i]*(s[i]-1)//2)for i,z in cc)
   assert v>=0,(t,v)
 return sum(map(len,M))
def main():
 pth=Path(sys.argv[1])if len(sys.argv)>1 else Path('prices.json')
 if pth.is_dir():P={p.stem:json.loads(p.read_text())for p in pth.glob('*.json')}
 else:P=json.loads(pth.read_text())
 D=[(n,j,C)for i,n,j,C in dom()if i==21 and n in(1,2,3) and j in(9,31,39)]
 rep=[(j,C)for n,j,C in D if n==1 and j in(9,39)]
 assert len(D)==9 and len(set(str(canon(C)) for n,j,C in D))==2 and canon(rep[0][1])!=canon(rep[1][1])
 labeled=set();done=set();tot=Counter();full=Counter()
 with tempfile.TemporaryDirectory()as tmp:
  exe=Path(tmp)/'s';subprocess.run(['c++','-O3','-std=c++17','hstar.cpp','-o',str(exe)],check=True)
  for j,C in rep:
   L=stars(C,exe)
   for k in boxes(C):
    e,hit,ds,rem=k;name='%d-%d-%s-%d-%d'%(j,e,''.join(map(str,hit)),ds[0]+2,ds[1]+2);assert name not in labeled;labeled.add(name);full[e]+=1
    if name not in P:continue
    v=P[name]
    if v[0]=='mix':n=edgecheck(C,k,v[1],label);kind='mix'
    else:n=verify(C,L,k,v);kind='empty' if not n else 'star'
    done.add(name);tot['cols']+=n;tot[kind]+=1;tot[e]+=1
 assert full=={11:6,12:128,13:62,14:12} and done==set(P)
 print('PASS exact real A2 split',dict(tot),'against',dict(full),'unpriced',len(labeled-done))
 if not len(sys.argv)>1:assert len(done)==208
if __name__=='__main__':main()
