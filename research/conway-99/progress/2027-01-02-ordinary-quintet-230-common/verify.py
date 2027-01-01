from functools import lru_cache
import itertools as I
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
si=[1,-1,1,-1,-1,1,1,-1,-1,-1,1,1,-1,-1,1,1]
def ids(m):
 while m:b=m&-m;yield b.bit_length()-1;m^=b
def commonQ(t):
 return [sum(1<<i for i in [u,v,a,b])for u,v in combinations([i for i in range(4,16)if si[i]==1],2)for a,b in combinations([i for i in range(4,16)if si[i]==-1 and (t[u]&t[v])>>i&1],2)]
QMS=[commonQ(t) for t in T];pos=sum(1<<i for i in range(4,16)if si[i]==1)
assert all((q&240).bit_count()<=3 for qq in QMS for q in qq)
assert all(all((q>>(8+2*i)&3).bit_count()==1 for i in range(4)) for qq in QMS for q in qq if q&240==0)
from itertools import product
vs=tuple(range(-4,2));os=(-4,-2,-1,0,1)
e=(0,-4,4,4,4);z=(2,-2,1,1,-6)
def dot5(a,b):return (3*sum(x*y for x,y in zip(a,b))+4*sum(a)*sum(b))%7
def gr(mode):
 s2=vs if mode=='FF'else os;rect=[[(x,j-x)for x in vs if j-x in s2 and (i not in (2,3) or min(x,j-x)>=-1)]for i,j in enumerate(z)]
 good=[]
 for s in product(*rect):
  v,w=zip(*s)
  for u,t in product(range(7),repeat=2):
   if (dot5(v,v)+u*u)%7 or (dot5(w,w)+t*t-(14 if mode=='FF'else 16))%7 or (dot5(v,w)+u*t-(4 if mode=='FF'else 3))%7:continue
   for a in range(5):
    b=4-a
    if mode=='FD' and b==3:continue
    if (a-dot5(e,v)-3*u)%7==0 and (b-dot5(e,w)-3*t)%7==0:good.append((v,w,a,b,u,t))
 return good
V=tuple(range(16));sg=si
def bit(a): return sum(1<<x for x in a)
def sub(m):return tuple(i for i in V if m>>i&1)
@lru_cache(None)
def outs(t):
 D=T[t];p=bit(i for i in V if sg[i]>0);n=65535^p; TT=[]
 for ap in I.chain([()],I.combinations(sub(p),1),I.combinations(sub(p),2)):
  for am in I.combinations(sub(n),len(ap)):
   a=bit(ap+am)
   if a&15 or any((D[i]&a).bit_count()>2-((a>>i)&1)for i in V):continue
   if any((D[i]&D[j]).bit_count()>=2-(D[i]>>j&1)for i,j in I.combinations(sub(a),2)):continue
   TT.append(a)
 return TT
@lru_cache(None)
def sums(t,y):
 L=outs(t);return {(a|b,a&b)for a in ([T[t][y.bit_length()-1]]if y else L)for b in L}
@lru_cache(None)
def charts(t,pin,j,y):
 d=T[t];other=2-pin;ans=[]
 for m in ({abs(j)} if abs(j)>=2 else ({1,3} if abs(j)==1 else {2,4})):
  v=[i for i in range(4,16)if not(d[other]>>i&1)]
  for rest in I.combinations(v,m-1):
   h=bit(rest)|1<<pin
   if y&~h:continue
   for bb in range(1<<len(rest)):
    P=bit(x for k,x in enumerate(rest)if bb>>k&1);N=h^P
    if abs(j)<=2 and any(sum(1 for i in sub(U) if sg[i]==k)>1 for U,k in I.product((P,N),(-1,1))):continue
    if y&~P:continue
    if sum(sg[i]*(1 if P>>i&1 else -1)for i in sub(h))!=j:continue
    if any(d[i]&P for i in sub(P))or any(d[i]&N for i in sub(N)):continue
    if any(not(h>>i&1)and max((d[i]&P).bit_count(),(d[i]&N).bit_count())>1 for i in V):continue
    # opposite-sign Fano parents cannot be non-neighbours if probed second-neighbour intersection already 3 etc
    ans.append((P,N))
 return ans
@lru_cache(None)
def arm(t,role,q,v,w):
 D=T[t];R=0 if role not in ('i','j') else bit(i for i in (5,6)if not q>>i&1)
 if (role in ('i','j') and R.bit_count()!=1)or (role=='k' and any(not q>>i&1 for i in (5,6))):return ()
 py=bit(i for i in V if sg[i]==1);zy=bit(i for i in range(4,8)if not q>>i&1) if role in ('i','j','k')else 0
 um=(q & ~255) if role in ('i','j','k')else (65280^q if role=='r' else 65280)
 C=[(3 if i in (0,2)else -(D[i]&5).bit_count())- (2*sg[i] if i<4 else (sg[i] if um>>i&1 else (-sg[i]if zy>>i&1 else 0)))for i in V]
 gP=q&(py if role!='r'else 65535^py);gN=q^gP
 LI=[]
 for (P,N),(p,n)in I.product(charts(t,0,v,R),charts(t,2,w,R)):
  if P&p!=R or P&n or N&p:continue
  l=[3*int(R>>i&1)-int(P>>i&1)+int(N>>i&1)-int(p>>i&1)+int(n>>i&1)-C[i]for i in V]
  if min(l)<0 or max(l)>2:continue
  a,b=bit(i for i,x in enumerate(l)if x>0),bit(i for i,x in enumerate(l)if x==2)
  if b!=(N&n)or (a,b)not in sums(t,R):continue
  def leng(X):return (X&65520).bit_count()
  ds=[leng(P),leng(N),leng(p),leng(n),leng(N&n),((gP&P).bit_count()+(gN&N).bit_count()-(gP&N).bit_count()-(gN&P).bit_count()),((gP&p).bit_count()+(gN&n).bit_count()-(gP&n).bit_count()-(gN&p).bit_count())]
  ds+= [(q&F).bit_count()for F in ((P|N),(p|n))]; LI.append(tuple(ds))
 return tuple(set(LI))
if __name__=='__main__':
 assert __debug__ and len(T)==10 and len(gr('FF'))==8 and not gr('FD')
 for va,wa,kg,lg,_,_ in gr('FF'):
  local=[]
  for role,v,w in zip('orijk',va,wa):
   opts=set()
   for t in range(10):
    qs=[0]if role=='o'else[q for q in QMS[t]if ((q&240).bit_count()==0 if role=='r'else (q&240).bit_count()in(2,3))]
    for q in qs:opts.update(arm(t,role,q,v,w))
   local.append(opts)
  # Aggregate the four disjoint private cores and the omitted core.
  combos={tuple(map(sum,zip(*rows)))for rows in I.product(*local)}
  pre=[x for x in combos if all(y<=z for y,z in zip(x,(7,6,7,6,2)))and x[5:7]==(kg,lg)]
  stay=[x for x in pre if all(x[7+idx]==abs(j) for idx,j in enumerate((kg,lg)) if abs(j) in (2,3,4))]; assert not stay; print(va,wa,len(combos),len(pre),len(stay))
 print('PASS eight Fano/Fano Gram extensions with no common receipt, and no mixed Fano/ordinary Gram extension.')
