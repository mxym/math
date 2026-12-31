from itertools import combinations,permutations,product
from collections import Counter
rows0=[43,86,89,101,149,172,178,202]
def edge(a,b):return (rows0[max(a,b)-8]>>(min(a,b))&1) if min(a,b)<8<=max(a,b) else 0
def lex(A):return tuple(sum(edge(x,y)<<j for j,y in enumerate(A)) for x in A)
def types():
 out={}
 for a,c in permutations(range(8),2):
  common=[j for j in range(8,16) if edge(a,j) and edge(c,j)]
  if len(common)!=2:continue
  for b,d in permutations(common):
   S=[a,b,c,d];B=[t for t in range(16)if t not in S and not any(edge(x,t)for x in S)]
   W=[[t for t in range(16)if t not in S and edge(i,t)]for i in S]
   for p,q in permutations(B[:2]):
    for r,s in permutations(B[2:]):
     # dark order prev+ (field -), prev- (field +), next+ (field +), next− (field −)
     key=min(lex(S+[r,p,q,s]+list(sum(L,()))) for L in product(*(permutations(v) for v in W)))
     out[key]=1
 return sorted(out)

def trans(m,P):
 oldW=lambda j:(8+2*j,9+2*j)
 def lex2(names):return tuple(sum((m[x]>>y&1)<<j for j,y in enumerate(names)) for x in names)
 opts=[]
 for neg in permutations([4,7] if P[0]%2==0 else [5,6]):
  for pos in permutations([5,6] if P[0]%2==0 else [4,7]):
   for W in product(*(permutations(oldW(k)) for k in P)):
    opts.append(lex2(list(P)+[neg[0],pos[0],pos[1],neg[1]]+list(sum(W,()))))
 return min(opts)
ts=sorted({trans(m,list(range(4)))for m in types()});D={v:i for i,v in enumerate(ts)}

from itertools import combinations,permutations,product
from collections import Counter
from itertools import combinations_with_replacement
T=ts
D={v:i for i,v in enumerate(T)}
G=[tuple(D[trans(m,[(k+d*i)%4 for i in range(4)])]for m in T)for k,d in product(range(4),(1,-1))]
assert len(T)==10 and all(sorted(g)==list(range(10))for g in G)
ws=[w for w in combinations_with_replacement(range(10),5) if all(tuple(sorted(g[i]for i in w))>=w for g in G)]
assert len(ws)==351
si=[1,-1,1,-1,-1,1,1,-1,-1,-1,1,1,-1,-1,1,1]
def ids(m):
 while m:b=m&-m;yield b.bit_length()-1;m^=b
def commonQ(t):
 return [sum(1<<i for i in [u,v,a,b])for u,v in combinations([i for i in range(4,16)if si[i]==1],2)for a,b in combinations([i for i in range(4,16)if si[i]==-1 and (t[u]&t[v])>>i&1],2)]
Q=[commonQ(t) for t in T];pos=sum(1<<i for i in range(4,16)if si[i]==1)
assert all((q&240).bit_count()<=3 for qq in Q for q in qq)
assert all(all((q>>(8+2*i)&3).bit_count()==1 for i in range(4)) for qq in Q for q in qq if q&240==0)
def board(ts):
 vs=[]
 for rr,oo in permutations(range(5),2):
  for qneg in [m for m in Q[ts[rr]]if m&240==0]:
   for q2 in range(5):
    if q2 in [rr,oo]:continue
    L=[[qneg] if i==rr else [0] if i==oo else [m for m in Q[ts[i]]if (m&240).bit_count()==(2 if i==q2 else 3)]for i in range(5)]
    for qs in product(*L):
     if any(sum((m>>(8+2*k)&3).bit_count()for i,m in enumerate(qs) if i!=rr)!=1 for k in range(4)):continue
     pp=sum(((m&(~pos if i==rr else pos))>>4)<<(i*12)for i,m in enumerate(qs))
     nn=sum(((m&(pos if i==rr else ~pos))>>4)<<(i*12)for i,m in enumerate(qs))
     v=tuple(0 if i==oo else -4 if i==rr else 4 for i in range(5))
     vs.append((v,rr,pp,nn))
 assert len(vs)==len(set(vs))
 if not vs:return 0,0,0,0
 near=[]
 for i,t in enumerate(ts):
  for j in range(4,16):near.append(((T[t][j]>>4)<<(i*12)))
 def isQ(p,n):
  if p.bit_count()!=2 or n.bit_count()!=2:return False
  # Retain all unknown cross-arm adjacencies.
  for a in ids(p):
   for b in ids(n):
    if a//12==b//12 and (near[a]>>b&1)==0:return False
  return True
 V=[(v,r,p,n,x)for v,r,p,n in vs for x in (3,4)] # 3^2=2
 adj=[0]*len(V)
 for i,(v,r,p,n,a)in enumerate(V):
  for j,(w,k,P,N,b)in enumerate(V[:i]):
   # Equal lifts or the same negative role are not prepruned.
   d=(p&P).bit_count()+(n&N).bit_count()-(p&N).bit_count()-(n&P).bit_count()
   if d not in (-4,-2,-1,0,1,2,4)or(d-3*sum(x*y for x,y in zip(v,w))-4*64-a*b)%7:continue
   keep=True
   for t,pp,nn,op,on in [(d,p&P,n&N,p&N,n&P),(-d,p&N,n&P,p&P,n&N)]:
    if pp.bit_count()>=2 or nn.bit_count()>=2:
     if t not in (2,4) or not isQ(pp,nn):keep=False
   if not keep:continue
   assert k!=r and v[k]==w[r]==4
   assert d==(2 if v.index(0)==w.index(0) else 0)
   adj[j]|=1<<i
 def dfs(left,s):
  if not left:return s
  best=s
  while left:
   h=left&-left;left^=h;i=h.bit_length()-1;best=max(best,dfs(left&adj[i],s+1))
  return best
 return len(vs),sum(x.bit_count()for x in adj),dfs((1<<len(V))-1,0),len(set(i[1]for i in vs))
if __name__=='__main__':
 c=Counter();total=0;arr=Counter()
 for w in ws:
  n,e,k,r=board(w);c[k]+=1;total+=e;arr[r]+=1
 assert c=={0:177,1:54,2:120} and total==46444
 assert arr=={0:177,1:30,2:26,3:34,4:48,5:36}
 print('C8 host types 10; five-arm multisets modulo D4/S5',len(ws))
 print('number of exceptional satellites (clique upper bound):',sorted(c.items()))
 print('compatible lifted pairs:', total,'; no triple.')
 print('PASS: singleton sources; all four-contact outsiders have the 3+1 sign split and there are at most two.')
