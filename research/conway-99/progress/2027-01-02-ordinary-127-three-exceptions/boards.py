from itertools import chain
from itertools import combinations,permutations,product
from functools import cache
from collections import Counter
C=combinations;ix=range(4);J=range(5);pc=int.bit_count
def bit(ls):return sum(1<<int(i)for i in ls)
def bits(x):return [i for i in range(x.bit_length())if x>>i&1]
def graph(a):
 n=len(a);return [x<<n for x in a]+[bit(i for i in range(n)if a[i]>>j&1)for j in range(n)]
D=graph([43,86,89,101,149,172,178,202])
def fac():
 opt=[]
 for i in ix:
  A=31^1<<i
  opt.append([(s,A^s)for s in range(32)if s&A==s and pc(s)==2 and s<A^s])
 return [F for F in product(*opt)if len(set(sum(F,())))==8]
F=fac();assert len(F)==6
perms=list(permutations(ix))
def boards():
 B=[]
 for t in product([3,5,6,9,10,12],repeat=4):
  if len(set(t))!=4 or any(sum(x>>i&1 for x in t)!=2 for i in ix):continue
  B.append(tuple(t))
 assert len(B)==72
 norm=lambda t: min(tuple(bit(v[j] for j in bits(t[v.index(i)]))for i in ix)for v in perms)
 return list(sorted(set(map(norm,B))))
def rows(t):
 return graph([15^(1<<i) | 1<<(4+i)for i in ix]+[1<<i |16*t[i]|256 for i in ix]+[240])
def table():
 out={}
 for p in range(8):
  for q in range(8,16):
   if D[p]>>q&1:continue
   plus=[i for i in range(8)if i!=p and not(D[q]>>i&1)];minus=[i for i in range(8,16)if i!=q and not(D[p]>>i&1)]
   assert len(plus)==len(minus)==3
   for a,b,c in permutations(plus):
    for d,e,f in permutations(minus):
     o=(p,a,b,q,d,e)
     H=tuple(bit(j for j in range(6)if D[i]>>o[j]&1)for i in o)
     cn=tuple(pc(D[o[k]]&D[o[l]])for k,l in C(range(6),2));out.setdefault(H,set()).add(cn)
 return out
table=table()
def checker(N,i,u,v):
 # p plus, ys norm n negative, q minus, xs n positive
 o=(i,*[13+j for j in bits(v)],i+9,*[4+j for j in bits(u)])
 H=tuple(bit(j for j in range(6)if N[x]>>o[j]&1)for x in o)
 plus,minus=bit(o[:3]),bit(o[3:]);s=plus|minus
 for j,a in enumerate(N):
  if not(s>>j&1) and max(pc(a&plus),pc(a&minus))>2:return False
 cn=tuple(2-(N[o[k]]>>o[l]&1)-pc(N[o[k]]&N[o[l]]&~s)for k,l in C(range(6),2))
 return any(all(x<=y for x,y in zip(c,cn))for c in table.get(H,[]))
def packs(t):
 N=rows(t);yes=cache(lambda i,u,v:checker(N,i,u,v))
 P=[]
 for A,B in product(F,F):
  L=[[((a[0],b[z]),(a[1],b[1-z])) for z in (0,1)if yes(i,a[0],b[z])and yes(i,a[1],b[1-z])]for i,(a,b)in enumerate(zip(A,B))]
  P.extend(product(*L))
 return P
def enc(u,v,i):return (i,*[13+j for j in bits(v)],i+9,*[4+j for j in bits(u)])
@cache
def templates():
 out={}
 for p in range(8):
  for q in range(8,16):
   if D[p]>>q&1:continue
   A=[i for i in range(8)if i!=p and not(D[q]>>i&1)];B=[i for i in range(8,16)if i!=q and not(D[p]>>i&1)]
   for a,b,c in permutations(A):
    for d,e,f in permutations(B):
     o=(p,a,b,q,d,e);E=lambda m:bit(j for j in range(6)if m>>o[j]&1)
     H=tuple(E(D[i])for i in o);cn=tuple(pc(D[o[k]]&D[o[l]])for k,l in C(range(6),2))
     rem=tuple(sorted(set((int(i>=8),E(D[i]))for i in range(16)if i not in o)))
     out.setdefault(H,set()).add((cn,rem))
 return out
def known(N,o):
 s=bit(o);H=tuple(bit(j for j in range(6)if N[x]>>o[j]&1)for x in o)
 cn=tuple(2-(N[o[k]]>>o[l]&1)-pc(N[o[k]]&N[o[l]]&~s)for k,l in C(range(6),2))
 return sorted(set(chain.from_iterable(b for a,b in templates().get(H,[])if all(x<=y for x,y in zip(a,cn)))))
def outreach(N):
 C0={(i,j):2-((N[i]>>j)&1)-pc(N[i]&N[j])for i,j in C(range(18),2)}
 valid=lambda M:all(C0[i,j] for i,j in C(bits(M),2))and all(pc(x&M)<=2-(M>>i&1)for i,x in enumerate(N))
 cand=[bit(a+b)for k in range(4)for a in C(range(9),k)for b in C(range(9,18),k)if valid(bit(a+b))]
 return C0,cand
def build(N,pk,cand):
 o=[enc(u,v,i)for i,X in enumerate(pk)for u,v in X]
 masks=[(bit(a[:3]),bit(a[3:]))for a in o];signs=[known(N,a) for a in o]
 forbid=[[0]*2 for a in o]
 # per distinct parents unique ++, --, +-, -+ cells. within a ticket holds identically
 for i in range(8):
  for z in range(2):
   forbid[i][z]=bit(2*j+v for j in range(i)for v in range(2)if masks[i][z]&masks[j][v])
 def row(M):
  T=[]
  for (a,b),l,h in zip(masks,o,signs):
   s=bit(j for j in range(6)if M>>l[j]&1);T.append({q for q in (0,1)if(q,s)in h}|({2}if max(pc(a&M),pc(b&M))<=2 else set()))
  K=[]
  for j in ix:
   val=(M>>(9+j)&1)-(M>>j&1)
   opts=[(2,2),(0,1),(1,0)]if val==0 else [(v,2)for v in [int(val<0)]]+[(2,int(val<0))]
   K.append([(x,y)for x,y in opts if x in T[2*j]and y in T[2*j+1]])
  R=[]
  for zz in product(*K):
   z=sum(zz,());s=0
   for i,v in enumerate(z):
    if v==2:continue
    if forbid[i][v]&s:break
    s|=1<<(2*i+v)
   else:R.append(s)
  return R
 return [(M,r)for M in cand if(r:=row(M))]

@cache
def allterms():
 out={}
 for p in range(8):
  for q in range(8,16):
   if D[p]>>q&1:continue
   A=[i for i in range(8)if i!=p and not(D[q]>>i&1)];B=[i for i in range(8,16)if i!=q and not(D[p]>>i&1)]
   for a,b,c in permutations(A):
    for d,e,f in permutations(B):
     o=(p,a,b,q,d,e);E=lambda m:bit(j for j in range(6)if m>>o[j]&1)
     H=tuple(E(D[i])for i in o);cn=tuple(pc(D[o[k]]&D[o[l]])for k,l in C(range(6),2))
     rem=tuple(sorted((int(i>=8),E(D[i]))for i in range(16)if i not in o))
     out.setdefault(H,set()).add((cn,rem))
 return out
def configs(N,o):
 s=bit(o);H=tuple(bit(j for j in range(6)if N[x]>>o[j]&1)for x in o)
 cn=tuple(2-(N[o[k]]>>o[l]&1)-pc(N[o[k]]&N[o[l]]&~s)for k,l in C(range(6),2))
 return sorted(set(b for a,b in allterms().get(H,[])if all(x<=y for x,y in zip(a,cn))))
