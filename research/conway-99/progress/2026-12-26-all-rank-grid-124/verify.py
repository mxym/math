import itertools,collections,sys
from functools import lru_cache
from itertools import product,permutations,combinations
P=list(permutations(range(3)))
def mat(t):
 cs=tuple([P[0]]*3+[P[0],P[t[0]],P[t[1]]]+[P[0],P[t[2]],P[t[3]]])
 U=list(product(range(3),repeat=3))
 def adj(x,y):
  s,r,u=x;z,q,v=y
  return x!=y and ((s==z and (r==q or cs[3*s+r][u]==cs[3*z+q][v]))or (s!=z and r==q and u==v))
 N=[sum(1<<j for j,y in enumerate(U)if adj(x,y))for x in U]; R=[[int(j!=i)*(2-(N[i]>>j&1)-(N[i]&N[j]).bit_count())for j in range(27)]for i in range(27)]
 if min(map(min,R))<0:return
 I={x:i for i,x in enumerate(U)}
 C=[]
 for rs in P:
  for ns in product(range(3),repeat=3):
   cs0=tuple(I[s,r,u]for s,(r,u)in enumerate(zip(rs,ns)))
   if all(R[i][j]>0 for i,j in combinations(cs0,2)):C.append(cs0)
 return N,R,C
mul=lambda a,b:tuple(a[i]for i in b)
inv=lambda a:tuple(a.index(i)for i in range(3))
def orb(t):
 c=[[P[0]]*3,[P[0],P[t[0]],P[t[1]]],[P[0],P[t[2]],P[t[3]]]]
 ret=set()
 for sr in P:
  for rr in P:
   for perm in P:
    v=[]
    for s in sr[1:]:
     for r in rr[1:]:
      q=mul(inv(c[s][rr[0]]),mul(c[s][r],mul(inv(c[sr[0]][r]),c[sr[0]][rr[0]])))
      v.append(P.index(mul(perm,mul(q,inv(perm)))))
    ret.add(tuple(v))
 return ret
def solve(t):
 N,R,C=mat(t)
 f={}
 for rs in P:
  cell=[[9*s+3*r+t for t in range(3)]for s,r in enumerate(rs)]
  L=[[q for q in C if q[0]==i and q[1]==j and all((N[y]&sum(1<<v for v in q)).bit_count()<=2-int(y in q)for y in range(27))]for i in cell[0] for j in cell[1]]
  needs=[R[i][j]for i in cell[0] for j in cell[1]]
  D={(i,k):R[i][k]for i in cell[0]+cell[1]for k in cell[2]}
  result=[]
  def rec(ii,ls):
   if ii==9:
    if all(x==0 for x in D.values()):result.append(tuple(ls))
    return
   for u in combinations(L[ii],needs[ii]):
    for i,j,k in u:D[i,k]-=1;D[j,k]-=1
    if all(x>=0 for x in D.values()):rec(ii+1,ls+list(u))
    for i,j,k in u:D[i,k]+=1;D[j,k]+=1
  rec(0,[])
  f[rs]=result
 return f


def stab(t):
 c=[[P[0]]*3,[P[0],P[t[0]],P[t[1]]],[P[0],P[t[2]],P[t[3]]]]
 ans=[]
 for sr in P:
  for rr in P:
   for perm in P:
    v=[]
    for s in sr[1:]:
     for r in rr[1:]:
      q=mul(inv(c[s][rr[0]]),mul(c[s][r],mul(inv(c[sr[0]][r]),c[sr[0]][rr[0]])))
      v.append(P.index(mul(perm,mul(q,inv(perm)))))
    if tuple(v)!=t:continue
    a=[9*sr.index(s)+3*rr.index(r)+mul(perm,mul(inv(c[sr[0]][rr[0]]),c[sr[0]][r]))[u]for s,r,u in product(range(3),repeat=3)]
    ans.append((a,sr))
 return ans
def items(t):
 B={tuple(sorted(sum(S,())))for S in product(*solve(t).values())}
 M={(a,r)for a in B for r in range(3)};st=stab(t);out=[]
 while M:
  a,r=min(M);o={(tuple(sorted(tuple(sorted(mp[x]for x in q))for q in a)),sr.index(r))for mp,sr in st}
  assert o<=M;M-=o;out.append((a,r,len(o)))
 return out
def rotate(t,B,root):
 sr=[root]+[s for s in range(3)if s!=root]
 c=[[P[0]]*3,[P[0],P[t[0]],P[t[1]]],[P[0],P[t[2]],P[t[3]]]]
 v=tuple(P.index(mul(c[s][r],inv(c[root][r])))for s in sr[1:]for r in (1,2))
 mp=[9*sr.index(s)+3*r+c[root][r][u]for s,r,u in product(range(3),repeat=3)]
 return v,tuple(sorted(tuple(sorted(mp[x]for x in q))for q in B))

def mb(x):return sum(1<<i for i in x)
def sets(x):
 while x:
  b=x&-x;yield b.bit_length()-1;x^=b
@lru_cache(None)
def corecalc(t):return mat(t)[0]

def run():
 from pathlib import Path
 from tempfile import TemporaryDirectory
 from subprocess import run as go
 from collections import defaultdict,Counter
 from concurrent.futures import ThreadPoolExecutor
 src=Path(__file__).resolve().parent;D=[]
 mother=[(0,1,2,4),(0,1,3,4),(0,3,1,2),(1,2,2,1),(1,2,4,5),(3,4,4,3)]
 counts=[]
 for t in mother:
  I=items(t);counts.append((len(I),sum(z[2]for z in I)))
  for B,r,sz in I:
   v,Bnew=rotate(t,B,r);D.append((v,Bnew))
 assert counts==[(7,12),(63,108),(57,108),(270,972),(28,168),(13,192)]
 print("ROOTED representatives",counts,"total",len(D),flush=True)
 with TemporaryDirectory()as tmp:
  tmp=Path(tmp);exe=tmp/'solver'
  go(['c++','-O3','-std=c++17',str(src/'search.cpp'),'-o',str(exe)],check=True)
  files=[]
  for k in range(4):
   file=tmp/str(k);files.append(file)
   with file.open('w')as o:
    for i in range(k,len(D),4):
     t,B=D[i];o.write(str(i)+' '+' '.join(map(str,corecalc(t)))+'\n')
     for q in B:o.write(' '.join(map(str,q))+'\n')

  def one(f):return go([str(exe),str(f)],capture_output=True,text=True,check=True).stdout
  with ThreadPoolExecutor(4)as pool:outputs=list(pool.map(one,files))
  groups=defaultdict(set);seen=set();tot=[0]*5
  for out in outputs:
   for line in out.splitlines():
    a=line.split()
    if a[0]=='BEGIN':i=int(a[1]);continue
    if a[0]=='DONE':
     assert i==int(a[1]) and i not in seen;seen.add(i)
     for j,y in enumerate(a[2:7]):tot[j]+=int(y)
    elif a[0]=='COLOR':
     assert a[-2:]==['ROWOK','2'];groups[i,int(a[1])].add(mb(map(int,a[2:8])))
    else:raise AssertionError(line)
  assert seen==set(range(438)) and tot==[59431,36998,21385,1048,0]
 hist=Counter()
 for i in range(438):
  slots=[]
  for r in range(3):
   H=groups[i,r]
   assert all(m.bit_count()==6 for m in H)
   assert not any((p&q)==(p&s)==(q&s)==0 for p,q,s in combinations(H,3))
   slots.append(2 if any(p&q==0 for p,q in combinations(H,2)) else int(bool(H)))
  hist[tuple(sorted(slots))]+=1
 assert hist=={(0,0,1):163,(0,1,1):111,(1,1,1):67,(0,0,0):66,(0,1,2):15,(1,1,2):9,(0,0,2):6,(2,2,2):1}
 print("anchors 59431 -> 1048; at most two extra prisms:",dict(hist),flush=True)
 H=[]
 for u in range(232):
  for v in range((231-u)//2+1):
   for w in range((231-u-2*v)//3+1):
    n=u+2*v+3*w;d=924+2*n-6*125
    if 3*d>=594-6*n and d>=41*u+64*v+90*w:H.append((u,v,w,n,d))
 assert H==[(0,0,2,6,186)]
 # At a common cap two pendants already attach to the same partner. On the
 # remaining five directions enumerate completely (only ten free edges).
 for mask in range(1024):
  deg=[2,0,0,0,0]
  for k,(a,b) in enumerate(combinations(range(5),2)):
   if mask>>k&1:deg[a]+=1;deg[b]+=1
  assert deg!=[4]*5
 print("PASS: none of the nine intersection rows can be full; full-center balanced triples zero; G <= 124.")
if __name__=='__main__':run()
