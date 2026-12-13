"""Reconstruct all low rows and transfer the two new fixed left sections."""
from joint import *
assert __debug__
assert sha256(Path('low.log').read_bytes()).hexdigest()=='90abf9e6ff79f08badb1a7533be15d1589c0a128b76f3d10cf39f23e5621b123'
I=[tuple(int(i==j)for j in range(6))for i in range(6)]
def prod(M,N):return [tuple(dot(x,y)for y in zip(*N))for x in M]
def inv(M):
 A=[list(u)+list(v)for u,v in zip(M,I)]
 for j in range(6):
  k=next(k for k in range(j,6)if A[k][j])
  A[j],A[k]=A[k],A[j]
  A[j]=list(sc(A[j][j],A[j]))
  for k in range(6):
   if k!=j:A[k]=[(x-A[k][j]*y)%3 for x,y in zip(A[k],A[j])]
 out=[tuple(x[6:])for x in A]
 assert prod(M,out)==prod(out,M)==I
 return out
def img(M,x):return norm(matmul(M,x))
def basis(g):
 n=P[0]if not g else (0,0,0,1,1,1)
 k=n.index(1)
 C=I[:k]+I[k+1:]+[n]
 return inv(C)
def rebuild(g,m):
 C=inv(basis(g))
 F=[matmul(C,x)for x in Hill]
 D=sorted(norm(x[:5])for x in F if not x[5])
 A=sorted(sc(x[5],x[:5])for x in F if x[5])
 assert len(D)==20 and len(A)==36
 H=[x+(0,)for x in D]+[x+(1,)for x in A]
 return {norm(x)for j,x in enumerate(H)if not(1|(m<<20))>>j&1}
def incidence(X):
 cuts=[sum(not dot(n,x)for x in X)for n in P]
 assert len(X)==46 and max(cuts)==19
 W=[p for p,c in zip(P,cuts)if c==19]
 V=[p for p,c in zip(P,cuts)if c==18]
 Z={z for z in P if all(not dot(n,z) for n in W)}
 return W,V,Z
def inputs():
 total=Counter();records={}
 for line in Path('low.log').read_text().splitlines():
  if not line.startswith('LOW '):continue
  u,v=line.split('[');g,m,r,l,w,k=map(int,u.split()[1:])
  X=rebuild(g,m)
  W,V,Z=incidence(X)
  assert len(W)==w and len(V)==k and rank(W)==r
  assert set(P[t]for t in json.loads('['+v))==Z
  c=(k,len(Z),len(Z&X))
  assert c=={8:(72,4,2),10:(105,1,0),12:(69,1,0),20:(90,1,1)}[w]
  if w==8:
   assert all(dot(p,z)for z in Z-X for p in V)
   a,b=sorted(Z&X)
   assert a!=b and {a,b,norm(add(a,b)),norm(add(a,b,-1))}==Z
  total[w]+=1
  assert (g,m)not in records
  records[g,m]=X,W,V,Z
  print('ROW',g,m,w,k,sorted(P.index(z)for z in Z&X),sorted(P.index(z)for z in Z-X),[sum(dot(p,z)!=0 for p in V)for z in sorted(Z-X)])
 assert total=={8:12,10:1,12:6,20:3}
 print('COUNTS',sorted(total.items()))
 return records

def orbit(k):
 pos={x:i for i,x in enumerate(Hill)}
 acts=[[pos[img(g,x)]for x in Hill]for g in G]
 assert all(rank(g)==6 and sorted(a)==list(range(56))for g,a in zip(G,acts))
 start=(tuple(D[0]),(2,k))
 maps={start:()};q=[start]
 for flag in q:
  for j,p in enumerate(acts):
   h=tuple(tuple(sorted(p[i]for i in row))for row in flag)
   if h in maps:continue
   maps[h]=maps[flag]+(j,);q.append(h)
 return maps
def newleft(k,seq,records):
 maps=orbit(k)
 (g,m,r),_=seq[0]
 B=basis(g);X,W,V,Z=records[g,m]
 Y={img(B,x)for x in X};z=img(B,P[r])
 assert Y<=set(Hill) and z not in Y
 options=[]
 for n in P:
  if not dot(n,z)or sum(not dot(n,x)for x in Y)!=18:continue
  J=tuple(i for i,x in enumerate(Hill)if not dot(n,x))
  S=tuple(i for i in J if Hill[i]not in Y)
  if (J,S)in maps:options.append(maps[J,S])
 word=min(options,key=lambda t:(len(t),t))
 A=I
 for j in word:A=prod(G[j],A)
 L=prod(inv(A),B);left={img(L,x)for x in X}
 z0=img(L,P[r])
 assert left<=set(Hill)and len(left)==46 and z0 not in left and z0[5]
 h=mask(i for i,x in enumerate(Hill)if x not in left)
 assert h.bit_count()==10 and h&allcuts[0]==(1<<2)|(1<<k)
 assert max((c&~h).bit_count()for c in allcuts)==19
 print('LEFT',k,g,m,r,word,h,z0)
 data=[]
 for (g,m,r),Q in seq:
  X,W,V,Z=records[g,m]
  R=prod(L,Q)
  assert rank(R)==6 and {P[r]}==Z and P[r]not in X
  assert img(R,P[r])==z0 and {img(R,x)for x in X}==left
  n=norm(R[-1])
  assert n in V and dot(n,P[r])
  data.append([g,m,r,R])
  print('MAP',g,m,r,P.index(n),' '.join(''.join(map(str,row))for row in R))
 return [k,h,z0,data]
def main():
 R=inputs()
 groups=json.loads(Path('groups.json').read_text())
 answers=[newleft(k,groups[j],R)for k,j in [(3,14),(6,9)]]
 roots=[(g,m)for k,h,z,a in answers for g,m,r,T in a]
 assert len(roots)==7 and set(roots)=={t for t in R if len(R[t][1])in [10,12]}
 raw=(json.dumps(answers,separators=(',',':'))+'\n').encode()
 if Path('left.json').exists():assert Path('left.json').read_bytes()==raw
 else:Path('left.json').write_bytes(raw)
 print('END',len(roots),sha256(raw).hexdigest())
if __name__=='__main__':main()
