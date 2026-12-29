import itertools,collections
F=range(7)
def dot(x,y):return sum(a*b for a,b in zip(x,y))+2*x[-1]*y[-1]
V=[p for p in itertools.product(F,repeat=5)if dot(p,p)%7==5 and p<tuple(-t%7 for t in p)]
D=[[min((v:=dot(x,y)%7),7-v) for y in V]for x in V]
def bits(xs):return sum(1<<j for j in xs)
n=len(V);G=[bits(j for j,v in enumerate(l)if v in(0,1))for l in D];R=[bits(j for j,v in enumerate(l)if v==1)for l in D]
rr=[collections.Counter()for _ in range(9)]
full=[]
def audit8(L):
 I=[i for i in range(n)if L>>i&1]
 A=[[((dot(V[i],V[j])+3)%7)-3 if i!=j else 0 for j in I]for i in I]
 assert all(r.count(0)==2 for r in A)
 assert any(all(not A[i][j] or A[i][j]*b[i]*b[j]==-1 for i in range(8)for j in range(i))for b in itertools.product((1,-1),repeat=8))
 full.append(1)
def go(m,e,L,S):
 rr[m][e]+=1
 if m==8:
  if e>=24:
   assert e==24
   audit8(L)
  return
 while S:
  B=S&-S;S-=B;j=B.bit_length()-1
  go(m+1,e+(R[j]&L).bit_count(),L|B,S&G[j])
for t in range(2):
 b=D[0].index(t);go(2,t,1|1<<b,G[0]&G[b])
print('unoriented F7 points',n,'rooted normalized pair cells',[sum(v.values())for v in rr]);print([sorted(v)for v in rr])

expect=[[],[],[0,1],list(range(4)),list(range(7)),[0]+list(range(2,11)),list(range(4,16)),[6]+list(range(8,20))+[21],list(range(12,25))];assert len(V)==1225 and [sorted(v)for v in rr]==expect and len(full)==112
assert all(e<=3*k for k,c in enumerate(rr)for e in c)
print('PASS: all Y counts <=3m and all 112 rooted saturating eight-sets are switch-negative minus a matching')
