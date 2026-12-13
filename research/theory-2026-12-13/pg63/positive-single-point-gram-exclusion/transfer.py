"""The projected rank-zero marked flags are covered by the second chart."""
from check import *
assert __debug__
def rows(s):return [tuple(map(int,row))for row in s.split()]
N=rows('00212 20000 00012 12000 00220')
M0=rows('00211 22000 00121 02000 00022')
assert rk(N)==rk(M0)==5
assert all(dot(u,v)==int(i==j) for i,u in enumerate(zip(*N))for j,v in enumerate(zip(*M0)))
def flag_orbit():
 acts=[]
 idh={x:i for i,x in enumerate(Hill)}
 for g in G:
  a=[idh[norm(matmul(g,x))]for x in Hill]
  assert rank(g)==6 and sorted(a)==list(range(56))
  acts.append(a)
 avail={(s,j)for s in small for j in range(56)if not s>>j&1}
 root=18304704040009921,Hill.index((0,0,1,1,0,2))
 assert root in avail
 q=[root];seen={root}
 for s,j in q:
  idx=[i for i in range(56)if s>>i&1]
  for a in acts:
   z=(mask(a[i]for i in idx),a[j])
   if z not in seen:seen.add(z);q.append(z)
 assert seen==avail and len(seen)==2520
 print('MARKED FLAGS',root,len(seen),sha256(repr(q).encode()).hexdigest())
 return root[0],Hill[root[1]]
def proj(s,b,r):
 C=[x for j,x in enumerate(Hill)if not s>>j&1]
 assert len(C)==45 and b in C
 assert all((sum(x[i]*x[j]for x in C)-r*b[i]*b[j])%3==0 for i in range(6)for j in range(6))
 k=b.index(1)
 D=[tuple((x[j]-x[k]*b[j])%3 for j in range(6)if j!=k)for x in C]
 assert Counter(not any(d)for d in D)=={True:1,False:44}
 assert len({norm(d)for d in D if any(d)})==44
 return D
def projnorm(d):return norm(d)if any(d)else d
def fill():
 assert sha256(Path('verify.py').read_bytes()).hexdigest()=='f0161da4ef789d1b2bea61695044790461225a52f9ed06ba675f2ab9abfb8c32'
 s,b=flag_orbit()
 t=6912543368
 c,h=profile(t)
 U=proj(s,b,0);V=proj(t,c,1)
 u=[projnorm(matmul(M0,x))for x in U];v=[projnorm(x)for x in V]
 assert Counter(u)==Counter(v)
 out=[]
 for i,x in enumerate(U):
  y=matmul(M0,x);j=v.index(u[i])
  assert y==V[j]or y==tuple((-z)%3 for z in V[j])
  print('LABEL',i,j,('+'if y==V[j]else '-'),''.join(map(str,x)),''.join(map(str,V[j])))
 for p in F:
  z=matmul(N,p);p1=norm(z)
  I=[i for i,x in enumerate(U)if not dot(p,x)]
  J=[j for j,y in enumerate(V)if not dot(p1,y)]
  assert len(I)==len(J)==h[p1] and Counter(u[i]for i in I)==Counter(v[j]for j in J)
  # All quotient normals q, not merely one per line through p.
  left=Counter(tuple(-dot(q,U[i])**2%3 for q in F)for i in I)
  right=Counter(tuple(-dot(matmul(N,q),V[j])**2%3 for q in F)for j in J)
  assert left==right
  out.append((p,p1,len(I),sorted(left.items())))
 print('DIRECTIONS',len(out),Counter(t[2]for t in out),'GRAM candidates',sum(t[2]for t in out),'all 121 evaluations',sha256(repr(out).encode()).hexdigest())
 print('END')
if __name__=='__main__':fill()
