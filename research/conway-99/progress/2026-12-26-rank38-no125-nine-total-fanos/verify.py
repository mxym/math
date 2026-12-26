"""Conway-99: exact signed Petersen host audit. Standard library only."""
from itertools import combinations, combinations_with_replacement, product
from collections import Counter
from functools import lru_cache
from fractions import Fraction as F
from math import lcm
import base64,zlib,json
WORD="aaaaaaaaaaaaaccaacacaaaccaaaacaacaacacacaacaa"
def matr(w,n):
 h=[[7 if i==j else 0 for j in range(n)]for i in range(n)]
 for (i,j),k in zip(((i,j)for i in range(n)for j in range(i)),w):h[i][j]=h[j][i]={'a':1,'c':2}[k]
 return h
H=matr(WORD,10); hc=[r[1:]for r in H[1:]];n=9;ids=range(n);ed=list(combinations(ids,2))
ng=[tuple(j for j in ids if hc[i][j]==2)for i in ids];high=[i for i in ids if len(ng[i])==3];assert len(high)==6
# A rank-free local check of the three possible triangles of squares in Fano.
ff=[{(i+j)%7 for j in (0,1,2,4)}for i in range(7)]
squares=[(set(k),ff[k[0]]&ff[k[1]])for k in combinations(range(7),2)]
shapes=Counter()
for ss in combinations(squares,3):
 if not all(a[0]&b[0]and a[1]&b[1]for a,b in combinations(ss,2)):continue
 shapes[tuple(len(set.intersection(*(s[sh]for s in ss)))for sh in (0,1))]+=1
print('square triads',shapes);assert shapes=={(1,1):28,(1,0):28,(0,1):28}
def mask_has(m,i):return (m>>i)&1
def all_shores(bits):
 types=[]
 for m in range(1,1<<n):
  if m.bit_count()<2:continue
  if any(mask_has(m,i)and mask_has(m,j)and not mask_has(m,k)for i,j in ed if hc[i][j]==1 for k in set(ng[i])&set(ng[j])):continue
  if any(mask_has(m,i) and sum(mask_has(m,j)for j in ng[i]) not in ((0,1,3)if b else (0,2))for i,b in zip(high,bits)):continue
  types.append(m)
 pair=[tuple(k for k,(i,j) in enumerate(ed)if mask_has(m,i)and mask_has(m,j))for m in types];foot=[tuple(i for i in ids if mask_has(m,i))for m in types];ad=[[k for k,p in enumerate(pair)if l in p]for l in range(len(ed))]
 result=[];stats=[0]
 def search(d,left,path,used):
  stats[0]+=1
  if not any(d):
   result.append(tuple(sorted(path+[1<<i for i,c in enumerate(left)for _ in range(c)])));return
  best=None
  for j,c in enumerate(d):
   if c==0:continue
   opts=[k for k in ad[j]if k not in used and all(d[p]>0 for p in pair[k])and all(left[i]>0 for i in foot[k])]
   if not opts:return
   score=(len(opts),-c,j)
   if best is None or score<best[0]:best=(score,opts)
  (_,_,j),opts=best;us=used|set(opts)
  # Choose simultaneously the entire remaining multiset of station masks covering pair j.
  for ss in combinations_with_replacement(opts,d[j]):
   dd=d[:];ll=left[:]
   for k in ss:
    for h in pair[k]:dd[h]-=1
    for i in foot[k]:ll[i]-=1
   if min(dd)<0 or min(ll)<0:continue
   search(dd,ll,path+[types[k]for k in ss],us)
 search([hc[i][j]for i,j in ed],[7]*n,[],set())
 return sorted(set(result)),stats[0]
ALL={};total=0
for bits in product((0,1),repeat=6):
 sols,nodes=all_shores(bits);ALL[bits]=sols;total+=nodes
ok=[a for a in ALL if ALL[a]and ALL[tuple(1-x for x in a)]]
print('full64 directions',len(ok),total,[(a,len(ALL[a]),list(map(len,ALL[a])))for a in ok])
assert set(ok)=={(0,)*6,(1,)*6} and len(ALL[(0,)*6])==2 and len(ALL[(1,)*6])==3
def degrees(P,Q):
 return all(4*t.bit_count()-sum(max(0,(t&s).bit_count()-1) for s in Q)<=14 for t in P)
cases=[(P,Q)for P in ALL[(1,)*6] for Q in ALL[(0,)*6] if degrees(P,Q)and degrees(Q,P)]
assert len(cases)==4 and sorted(len(p)for p,q in cases)==[36,36,37,37]


def dec(s):return json.loads(zlib.decompress(base64.b64decode(s)))
p0,n0,archive=list(map(dec,["eNqLjjbUUQAiIzAy1lEwgSELGDI0g2JzIAbyjYDY2AiBzUwQ2BKk3giVsACKG4IkjAxAFpmaoRCWxiACZKSJAZCwMI3VUYC6Ce4sI7zOAmFL2jsrFgBQzjXl","eNqtjssNwDAIQ1fJADk0/EJmibL/GoVLBaK9VbJ9suy39+jtEQRRkAYNyUbIFspW74HWYLQftAaw1FiGg75PjKe33zFZK+or5mL7gesDc06b8y0CPucGo3k7og==","eNrtmWuO2zAMhC9kAx5Sz7MEe/9r1DFngm7Rtd3ETrLF/gkVx6IocSh9UC6XaZiGy/zpH8PFhvFqfBgxmxTfcnwrg82fdflsy2dfPjGFYV84LXsj0xbaSttoe1ibaPndp+E6qiOMLYM4O3uLp30xKSJIiB+TxVMPk+LHvkwwh9ccXnN4zfFmTmFymJhv5og5RswxYokRC+dWSjytYWJ1CidSY8gaQ9YYsvoSTuUiVTqqXKQanirXqNJV4xq1vPRuMWyLl1sM2/hu57udq9KZn8789Jhtj9n2mG2vi+POcTt9YZrUgBqxyJicNlEM6oKYNgDamDgQM8dNHzeB3BSCylckEWkEEglMcRjjMMZhjMPk1Qp/qLSNL8gnhQYqDZQarlqLBwrD1SUpDEkO1BwoOlB1SAojMYzEMBLDSCEoZLnMcplVUJnlCAoUVCgoUUijoEhBlYIyRUEsaJHLoiItykKJ+kBVHFVxVHWq6lQZR2UclXFU5k2yhXQLCRdNXhsXrHHBGhesacEoblDdoLzRGKj0DQkcUjg6fVLioMZBkaNrvTrXq8d62RTrZbO4Y0ty2kQbdWfaw8xcDWrX3NTIanA1LCU11F1JNyXdlHTL8pzVK8th1o5ZGKayacqmaWOyeS8Kqz7Krym/VhWNkmRKkjVF0zRC0wjKkzXNXBuPKQ/WOXi/bemTGlAjVtanStv0g/pAfXSwuPYJVxpcG4WbDjAlxi2pkdWIqPx20LhGcEXl6nQ7b5RE1x7g2gM8aai5xJc6deXXWeQ+F3n8ooS7Eu48gpy17cqyZ81S1e1ZMUgAXuLU9iJvKnAv3DNckvCS9USOS5zlXjrPVnlRxbsq3nVOuQ4q10nlko+r6l1V7xKUS1C+VP3HMJb5y7zt/jN3nEYcWCGOU4DD3w44fB04cBZw4Ac4bsDhz+ANFskqcPgTeCOg5j8BDj8VOKaI5Qc8fsBjH3jsAo7xfOLwR4gDBxMHPt10LBHEUR0HL4/WGFcH0jC+4I4DZxDHeDdynEUc4wZyjI9ccrz0juNR1Fgnja8B4wC+2MKLI24ztugCG3ARNblBFzuuM74LXIwP08UorBg/c0WhrXyTnDH1Qy46Mvfav1KGbUPGeDBlrECG3QMZ4w7KGO/BjOdRxg7I2IEWIgs+UHSf0MK+RgsQLcYVtnCyxddowQbvXK5KACHD/mQMPHSpsQBFXYACu4FCf5wIK/CCv07sXq6wNa7Ad7vKeIgr7FSu2LrJGP0JfMFDfoUz8HrO2HOLsQkaARJrpOHHkMYR9xgPkwbegTR4Yj9IGHXYcY/xRoTx/mDxfK5g4y6w+O3yAv9wd7ENGPvAwgkWIFjYETzx8Qt3fr4O"])); prices={(tuple(p0[i]),tuple(n0[j])):(v,t)for i,j,v,t in archive}
assert set(cases)==set(prices)
def inv(m):
 n=len(m); a=[[F(v) for v in row]+[F(j==i) for j in range(n)]for i,row in enumerate(m)]
 for i in range(n):
  k=next(j for j in range(i,n)if a[j][i]);a[i],a[k]=a[k],a[i]
  t=a[i][i];a[i]=[z/t for z in a[i]]
  for j in range(n):
   if i!=j and a[j][i]:
    v=a[j][i];a[j]=[x-v*y for x,y in zip(a[j],a[i])]
 return [r[n:] for r in a]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def mv(M,x):return [dot(r,x)for r in M]


ii=range(10);E=[(i,j)for i in ii for j in range(i)]
B=inv([[2*x for x in row] for row in H]);C=inv([[35 if i==j else -1 if H[i][j]==1 else -10 for j in ii] for i in ii]);d=lcm(9,*(v.denominator for row in B for v in row),*(126*v.denominator for row in C for v in row))
B=[[int(d*v)for v in row]for row in B];C=[[int(d*v/126)for v in row]for row in C]
rhs=[99]+[14]*10+[15]*10+sum(([2*H[i][j]]+[2 if H[i][j]==1 else 0]*3 for i,j in E),[])+[7]*10+sum(([H[i][j],int(H[i][j]==1),int(H[i][j]==1)]for i,j in E),[])
elig=[]
for u in product(range(3),repeat=10):
 sup=[i for i in ii if u[i]==1];blind=[i for i in ii if u[i]==2]
 if any(H[i][j]==2 and (u[i]==2 and u[j] or u[j]==2 and u[i]) for i,j in E):continue
 f=[int(x==1)for x in u];z=[int(x==2)for x in u];t=[-4+9*x+18*y for x,y in zip(f,z)]
 if dot(f,mv(B,f))+dot(t,mv(C,t))>4*d//9:continue
 bm=sum(1<<(i-1)for i in sup if i)
 base=[1]+f+z+sum(([f[i]*f[j],z[i]*f[j],f[i]*z[j],z[i]*z[j]]for i,j in E),[])
 for sign in ((1,-1)if sup else (1,)):
  positive=[a if sign==1 else 0 for a in f]
  row=base+positive+sum(([positive[i]*f[j],z[i]*positive[j],positive[i]*z[j]]for i,j in E),[])
  elig.append((sign*bm,[i for i,x in enumerate(row)if x]))
assert len(elig)==4897
stats=[]
for P,Q in cases:
 ct=Counter(list(P)+[-s for s in Q]);ct[0]=99-len(P)-len(Q)
 # Price layout equals the order of this deterministic exact counter (ascending P and ascending Q IDs).
 ix={k:len(rhs)+i for i,k in enumerate(ct)};target=rhs+list(ct.values())
 fee,expected=prices[(P,Q)];pr=[0]*len(target)
 for i,v in fee:pr[i]=v
 vals=[sum(pr[i]for i in r)+pr[ix[k]] for k,r in elig if k in ix]
 margin=dot(pr,target);assert min(vals)>=0 and margin==expected and margin<0
 print('physical case',len(P),len(Q),len(vals),min(vals),margin);stats.append(len(vals))
assert sorted(stats)==[1030,1030,1069,1069]
print('PASS: the last Petersen-minus-one plus isolated Fano mother cannot occur on the rank-38 fourth no-125 branch; at most nine ordinary Fano lines in the two no-125 supports.')
