"""Integer-only replay. No optimizer or floating-point computation is used."""
from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from lifts import gen, K, dt, mv, sg
from itertools import combinations_with_replacement,product
from collections import Counter
from functools import lru_cache
def sparse(w):return tuple((j,x)for j,x in enumerate(w)if x)
def wd(w,v):return sum(x*v[j]for j,x in w)
def Gram(row):
 a,b,c,d,be,R=row;t=(1 if K[a][b]>0 else -1);r=(1 if K[c][d]>0 else -1)
 # M is the Gram in Q,W[7],Q',V[7]. W and V are doubled midpoint fields, integral.
 M=[[0]*16 for _ in range(16)]
 for k in (0,8):
  M[k][k]=22
  for i,j in product(range(7),repeat=2):M[k+1+i][k+1+j]=2*K[i][j]
 for j in range(7):M[0][9+j]=K[c][j]-r*K[d][j];M[j+1][8]=K[a][j]-t*K[b][j]
 for j,ts in R:
  for i in range(7):M[i+1][9+j]=ts[i]
 for i in range(7):M[i+1][9+c]=be*(K[a][i]+t*K[b][i]);M[i+1][9+d]=r*M[i+1][9+c]
 for j in range(8,16):
  for i in range(8):M[j][i]=M[i][j]
 # Two times each basis vector below: 2Q ; Q+W_i ; Q'+V_j at the five new columns.
 U=[(0,0)]+[(0,1+i)for i in range(7)]+[(8,9+j)for j,ts in R]
 H=[[sum(M[i][j]for i in u for j in v)for v in U]for u in U];assert all(n%4==0 for u in H for n in u);H=[[x//4 for x in u]for u in H]
 return H,U
def stations():
 def go():
  for q in sg:
   for v in product(sg,repeat=7):yield(q,*v)
  for j,v in product(range(7),sg):yield(0,*(2*v*(i==j)for i in range(7)))
  yield(0,)*8
 return list(go())
states=stations()
@lru_cache(None)
def join(a,b,c,d,be):
 t=(1 if K[a][b]>0 else -1);r=(1 if K[c][d]>0 else -1)
 return [u+v for u,v in product(states,repeat=2)if 2*v[0]==u[1+a]-t*u[1+b]and 2*u[0]==v[1+c]-r*v[1+d]and be*(u[1+a]+t*u[1+b])==v[1+c]+r*v[1+d]]
def cert(row,pr):
 H,U=Gram(row);assert pr['base']==list(range(13));D=len(H);assert D==13
 def n2(c):assert len(c)==D;return dt(c,mv(H,c))
 if 'v'in pr:
  assert n2(pr['v'])==pr['n']==24
  return 24,0,0
 # It suffices that every used integer field has the proved norm; no assertion that all short combinations were enumerated.
 sh=pr['sh'];ds=pr['D'];assert all(n2(c)==n and n in(14,18,22)for n,c in sh)
 assert all(n2(c)==26 for c in ds)
 app=[(j,sparse(c))for j,c in sh];S=[q for n,q in sh if n==18];sd=[sparse(c)for c in ds]
 tie=[[dt(s,mv(H,d))for s in S]for d in ds];s18=[sparse(s)for s in S]
 pairs=list(combinations_with_replacement(range(D),2));target=[99]+[0]*D+[H[i][j]for i,j in pairs]
 w=pr['w'];u=pr['u'];assert len(w)==len(target)and len(u)==3*len(ds)and min(u)>=0
 rhs=dt(w,target)+sum(-u[3*i]+u[3*i+1]+u[3*i+2] for i in range(len(ds)))
 assert rhs==pr['rhs']<0
 # Evaluate the exact signed normal on every potential physical station pattern.
 base=sparse(w[:1+D]);quad=[(x,*p)for x,p in zip(w[D+1:],pairs)if x]
 nn=0;minv=None
 for z in join(*row[:5]):
  a=[z[i]+z[j]for i,j in U];assert all(x%2==0 for x in a);a=[x//2 for x in a]
  if any(abs(wd(c,a))>1 for _,c in app):continue
  v=[wd(q,a)for q in sd]
  if any(abs(h)>2 for h in v):continue
  val=[wd(c,a)for c in s18]
  if any(abs(7*x-(h//2)*s)>9 for i,h in enumerate(v)if abs(h)==2 for x,s in zip(val,tie[i])):continue
  zz=[1]+a;cc=wd(base,zz)+sum(k*a[i]*a[j]for k,i,j in quad)
  cc+=sum(-u[3*i]+u[3*i+(1 if h==2 else 2)]for i,h in enumerate(v)if abs(h)==2)
  assert cc>=0;minv=cc if minv is None else min(minv,cc);nn+=1
 assert nn==pr['cols']
 return rhs,nn,minv
def main():
 real=gen();p0=Path(__file__).with_name('receipts.jsonl')
 lines=[json.loads(l)for l in p0.read_text().splitlines()]
 key=lambda row:json.dumps(row,separators=(',',':'))
 docs={key(rec['pl']):rec['cert']for rec in lines}
 assert len(lines)==len(docs)==len(real)==22 and set(docs)==set(map(key,real))
 results=[]
 for i,row in enumerate(real):
  r=cert(row,docs[key(row)]);print(i+1,*r,flush=True);results.append(r)
 assert Counter(z[0] for z in results)==Counter([24]*15+[-931,-1080,-120,-22,-120,-1013,-941])
 print('PASS 22/22: 15 explicit integral norm-24 vectors, 7 exact nonunit-026 joint-site prices; no doubly pure seven box',flush=True)
if __name__=='__main__':main()
