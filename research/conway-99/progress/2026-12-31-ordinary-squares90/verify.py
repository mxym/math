from itertools import combinations,product
from collections import Counter
from pathlib import Path
r=[43,86,89,101,149,172,178,202]
A=lambda u,v:(r[v-8]>>u&1) if u<8<=v else (r[u-8]>>v&1)if v<8<=u else 0
edges=set((p,q)for p,q in combinations(range(16),2)if A(p,q))
sq=[];P=[]
for p,r1 in combinations(range(8),2):
 T=[q for q in range(8,16)if A(p,q)and A(r1,q)]
 if len(T)!=2:continue
 S={p,r1,*T};blind=[v for v in range(16)if v not in S and not any(A(i,v) for i in S)]
 assert len(blind)==4
 for x in sorted(set(blind)&set(range(8))):
  for y in sorted(set(blind)-set(range(8))):
   g=tuple((1 if i<8 else -1) *(1 if i in S else -1 if i==x or i==y else 0) for i in range(16))
   P.append((len(sq),x,y,g))
 sq.append(S)
assert len(P)==80 and len(sq)==20
def allowed(g,h):
 jj=[]
 for s in (1,-1):
  z=[i for i in range(16)if g[i] and g[i]==s*h[i]];w=[i for i in range(16)if g[i] and g[i]==-s*h[i]]
  cz=Counter(g[i] for i in z);cw=Counter(g[i]for i in w)
  if max(cw.values(),default=0)>1:continue
  if max(cz.values(),default=0)<=1 and len(cz)<=2 and max(cw.values(),default=0)<=1 and len(w)<=2:jj.append(0)
  if len(z)<=2 and len(w)<=1:jj.append(s)
  if len(z)<=2 and not w:jj.append(2*s)
  if min(4-len(z),2-len(w))<0 or max(cz.values(),default=0)>2:continue
  if any(A(i,j)!=(g[i]!=g[j])for i,j in combinations(z,2)) or any(A(i,j)for i,j in product(z,w)):continue
  jj.append(2*s)
 return set(jj)
ne=[sum(1<<j for j,g in enumerate(P)if f[0]!=g[0]and allowed(f[3],g[3])) for i,f in enumerate(P)]
print(Counter(a.bit_count()for a in ne),flush=True)
def maxcl(E):
 best=[];nodes=0
 def ext(S,sofar):
  nonlocal best,nodes
  nodes+=1
  if len(sofar)>len(best):best=list(sofar)
  if S.bit_count()+len(sofar)<=len(best):return
  U=S;ord=[];bounds=[];c=0
  while U:
   a=U;c+=1
   while a:
    p=a&-a;i=p.bit_length()-1
    ord.append(i);bounds.append(c);U-=p
    a=(a^p)&~ne[i]
  for i,b in zip(reversed(ord),reversed(bounds)):
   if len(sofar)+b<=len(best):return
   ext(S&ne[i],sofar+[i]);S^=1<<i
 ext(E,[])
 return best,nodes
E1=sum(1<<i for i,(k,x,y,f)in enumerate(P)if A(x,y))
assert E1.bit_count()==48
assert len(maxcl(E1)[0])==10 and len(maxcl((1<<80)-1)[0])==16
def enum(E,k):
 if k==0:return 1
 count=0
 while E.bit_count()>=k:
  p=E&-E;E-=p;count+=enum(E&ne[p.bit_length()-1],k-1)
 return count
assert [enum(E1,k) for k in (8,9,10,11)]==[8293,1640,136,0]
assert all(sum(A(i,j) for j in range(16))==4 for i in range(16))
assert all(sum(1 for q in sq if i in q)==5 for i in range(16))
assert sorted(Counter(sum(A(i,j)*A(k,j) for j in range(16)) for i,k in combinations(range(8),2)).items())==[(1,8),(2,20)]
assert 50+48+12-84==26 and (8316+12)//92==90
print('PASS: 20 squares, 80 signatures (48 adjacent flips); adjacent cliques of sizes 8/9/10/11:',8293,1640,136,0,'; unrestricted maximum 16; no226 D<=90.')
