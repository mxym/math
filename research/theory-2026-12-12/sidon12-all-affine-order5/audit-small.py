from itertools import combinations_with_replacement, combinations, permutations,product
def rho(x):return ((x&119)<<1)^((x&136)>>3)^((x&136)>>2)
def orbit(x):
 for i in range(5):
  yield x
  x=rho(rho(rho(x)))
def pair(P):
 d={x^y for x,y in combinations(P,2)}
 assert 0 not in d and len(d)==len(P)*(len(P)-1)//2
 return d
def marks(m):
 t=tuple(m.count(i) for i in range(8))
 return "".join(map(str,t))
G={p for p in permutations(range(8)) if all(p[0]^p[i]^p[j]==p[i^j] for i in range(8) for j in range(8))}
assert len(G)==1344
E={marks(m) for m in combinations_with_replacement(range(8),8) if sum(x==y for x,y in combinations(m,2))<=5}
print(len(E),"eligible patterns")
P=[]
while E:
 t=min(E);P.append(t)
 E-={''.join(t[i] for i in p) for p in G}
print(len(P),P);assert len(P)==14
models=[[(1,3),(16,3),(17,5),(72,5),(19,6),(31,6),(67,7),(25,7),(23,8),(74,11),(41,14),(30,10)],[(1,0),(16,1),(17,2),(72,3),(44,4),(77,5),(78,6),(37,7),(23,8),(33,14),(41,11),(45,12)]]
def walsh(p):return max(abs(sum((-1)**((x&u).bit_count()) for x in p)) for u in range(1,4096))
for m in models:
 p=[v|(t<<8) for x,t in m for v in orbit(x)]
 d=pair(p)
 a=[x for x in range(4096) if x not in p and all((x^y) not in d for y in p)]
 assert len(a)==4 and all((x&255)==0 for x in a)
 print(len(d),[x>>8 for x in a],len(pair(p+a)),walsh(p),walsh(p+a))
def mul(a,b):
 x=0
 while b:
  if b&1:x^=a
  a<<=1
  if a>=256:a^=0x11b
  b>>=1
 return x
def powr(a,n):return mul(a,powr(a,n-1)) if n else 1
p=[x for x in range(256) if x==0 or powr(x,17)==1]+[x<<8 for x in orbit(1)]
print("fixed8",len(p),len(pair(p)))
