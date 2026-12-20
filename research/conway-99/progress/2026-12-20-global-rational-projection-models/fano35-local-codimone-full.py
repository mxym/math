"""Necessary local rational isometry of a lifted 43-dimensional candidate in the full 44-dimensional rational positive space I_42 plus <7,7>. Input: exact rational Schur data and valid twin palette."""
import sys,math,collections,itertools
import sympy as s
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
def hilbert(a,b,p):
 if a==0 or b==0:raise ValueError('diagonal form must be nonsingular')
 def val(x):
  x=F(x);n,d=x.numerator,x.denominator
  v=0
  while n%p==0:n//=p;v+=1
  while d%p==0:d//=p;v-=1
  return v,(n*pow(d,-1,8 if p==2 else p))%(8 if p==2 else p)
 va,ua=val(a);vb,ub=val(b)
 if p==2:return (-1)**(((ua-1)//2*((ub-1)//2)+va*((ub*ub-1)//8)+vb*((ua*ua-1)//8))%2)
 leg=lambda u:1 if pow(u,(p-1)//2,p)==1 else -1
 return (-1 if p%4==3 and va%2 and vb%2 else 1)*(leg(ua) if vb%2 else 1)*(leg(ub)if va%2 else 1)
def run(path,receipt):
 doc=[list(map(int,l.split()))for l in Path(receipt).read_text().splitlines()]
 rank,h,cls,n,_=doc[0];assert rank==41
 ids,mask=doc[1:3];A=s.Matrix(rank,rank,lambda i,j:27*(i==j)-9*((mask[ids[i]]>>ids[j])&1)+1)
 # Symmetric fraction-free elimination. Leading quotient products are the diagonal entries of a rational congruent form.
 a=[[int(x)for x in r]for r in A.tolist()];old=[];d=1
 for k in range(rank):
  v=a[k][k];assert v>0;old.append(F(v,d))
  for i in range(k+1,rank):
   for j in range(k+1,rank):a[i][j]=(v*a[i][j]-a[i][k]*a[k][j])//d
  d=v
 assert d==math.prod(old)
 @lru_cache(None)
 def oldeps(p):
  ep=1;prev=1
  if d%p and p!=2:return 1
  for u in old:
   ep*=hilbert(prev,u,p);prev*=u
  return ep
 inv=doc[3:3+rank];rows=doc[3+rank:];dat=[l.split()for l in Path(path).read_text().splitlines()]
 feet={int(w[1]):int(w[8])for w in dat if w[0]=='FOOT'};pairs=[(int(w[1]),int(w[2]))for w in dat if w[0]=='PAIR']
 assert all(feet[i]==rows[i][-1] for i in feet)
 X={i:[1-9*(((m|(3<<21))>>j)&1)for j in ids]for i,m in feet.items()}
 MX={i:[sum(a*b for a,b in zip(y,x))for y in inv]for i,x in X.items()};dot=lambda x,y:sum(a*b for a,b in zip(x,y));diag={i:28*h-dot(z,X[i])for i,z in MX.items()};fixedbad={int(p) for p in s.factorint(d*h)}
 print('old fixed primes',sorted(fixedbad),'twins input',len(pairs),'denominator',h,flush=True)
 rejected=collections.Counter();alive=[];examples={}
 for i,j in pairs:
  x,y=diag[i],diag[j];z=h-dot(MX[i],X[j]);e=x*y-z*z
  assert e>=0
  if e==0:alive.append((i,j,'singular'));continue
  alpha=F(x,h);delta=F(e,h*h)
  primes=sorted(fixedbad|{2,7}|{int(p) for p in s.factorint(e)}|{int(p) for p in s.factorint(x)})
  # At each prime q_full=q_old ⊥ <α,Δ/α> ⊥ <det_old Δ>. The last equality is up to multiplying by a rational square.
  for p in primes:
   hs=oldeps(p)*hilbert(alpha,-delta,p)*hilbert(d,delta,p)*hilbert(d*delta,-1,p)
   if hs!=( -1 if p in (2,7) else 1):
    rejected[p]+=1;examples.setdefault(p,(i,j,diag[i],diag[j],z,e));break
  else:alive.append((i,j,'regular'))
 print('obstructions by first p',sorted(rejected.items()),'survive',len(alive),'ranks',collections.Counter(k for _,_,k in alive),flush=True)
 print('first certificates',list(examples.items())[:4],flush=True)
 print('surviving identities',alive,flush=True)
 print('raw necessary W-pair capacity after local tests')
 ii=list(range(21))+list(range(29,43));avail=set(i for i,j,_ in alive)|set(j for i,j,_ in alive)
 insufficient=[]
 for a,b in itertools.combinations(ii,2):
  k=2-((mask[a]>>b)&1)-(mask[a]&mask[b]).bit_count();f=(1<<a)|(1<<b);n=sum(m&f==f for i,m in feet.items()if i in avail)
  if n<k:insufficient.append((a,b,k,n))
 print('short cells',len(insufficient),'first few',insufficient[:10]);return alive
if __name__=='__main__':run(sys.argv[1],sys.argv[2])
