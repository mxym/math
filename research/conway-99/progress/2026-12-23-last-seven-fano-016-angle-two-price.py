"""Unique 24-site signed-support union for orthogonal Fano lines."""
from itertools import product, combinations
V=range(24)
blocks=[set(range(i,i+5)) for i in (4,9,14,19)]
sides=[a|b for a,b in zip(({0,1},{2,3},{0,2},{1,3}),blocks)]
def labeled(mask):
    N=[set() for _ in V]
    def add(i,j):
        N[i].add(j);N[j].add(i)
    ns=(2,1,3,4,5,6,7)
    for a,b in ((0,1),(2,3)):
        for t,x in enumerate(sorted(sides[a]),1):
            for n,y in zip(ns,sorted(sides[b])):
                if (t&n).bit_count()%2:add(x,y)
    for k,(a,b) in enumerate(product((0,1),(2,3))):
        aa=[x for x in sorted(blocks[a]) if not N[x]&sides[b]]
        bb=[y for y in sorted(blocks[b]) if not N[y]&sides[a]]
        assert len(aa)==len(bb)==2
        for x,y in zip(aa,bb[::-1] if mask>>k&1 else bb):add(x,y)
    return N
def check():
    allowed=[]
    for mask in range(16):
        N=labeled(mask)
        if any(len(N[i]&N[j])>2-(j in N[i]) for i,j in combinations(V,2)):continue
        allowed.append(mask)
    assert allowed==[15]
    N=labeled(15)
    def safe(x,j):
        if x in sides[j]|sides[j+1]:return True
        p,=N[x]&sides[j]
        n,=N[x]&sides[j+1]
        return n in N[p]
    good=[x for x in V if safe(x,0) and safe(x,2)]
    assert good==[0,1,2,3,5,10,15,20]
    for i,j in ((0,3),(1,2)):assert j in N[i] and not N[i]&N[j]
    print("16 signed charts; unique survivor 15; 8 jointly safe in core, 2 distinct forced safe caps outside.")
if __name__=='__main__':check()

N=labeled(15);vi=[[int(i in sides[a])-int(i in sides[a+1])for i in V]for a in (0,2)]
z=(1,2)
D=[[3*int(i==x)-int(i in N[x])for i in V]for x in z]
def subs(a,k):return [set(v)for v in combinations(sorted(a),k)]
from collections import Counter
ct=Counter();Ls=[]
for n0,p3 in product(range(2),repeat=2):
 for b0,b2,b1,b3 in product(subs(blocks[0],4-n0),subs(blocks[2],4-n0),subs(blocks[1],1-p3),subs(blocks[3],1-p3)):
  M=b0|b2|({0}if n0 else set());P=b1|b3|{1,2}|({3}if p3 else set());h=[int(i in P)-int(i in M)for i in V]
  ct[0]+=1
  if any(N[i]&M for i in M)or any(N[i]&P - ({1,2}if i in z else set()) for i in P):continue
  ct[1]+=1
  if any(len(N[i]&P)>2 or len(N[i]&P)+5-len(P)<2 for i in M):continue
  ct[2]+=1
  T=[[h[i]+v[i]-d[i]for i in V]for v,d in zip(vi,D)]
  if any(max(map(abs,t))>1 or any(t[i] and any(t[j]==t[i]for j in N[i])for i in V)for t in T):continue
  ct[3]+=1
  if any(any(sum(t[i]*t[j]<0 for j in N[i])>4 for i in V if t[i]) or max(t.count(-1),t.count(1))>8 for t in T):continue
  ct[4]+=1;Ls.append(h)
assert [ct[i] for i in range(5)]==[3250,117,56,4,4]
print("two-Fano owner cases",ct)

def pack(Q):return [{i for i,s in enumerate(v)if s==e}for v,e in Q]
def dat(h):
 T=[[h[i]+v[i]-d[i]for i in V]for v,d in zip(vi,D)]
 C=(sides[0]|sides[1])&(sides[2]|sides[3]);J=[]
 for j in [0,2]:J.append([set()]+[{a,b}for a in sides[j]for b in sides[j+1]])
 masks=[a|b for a,b in product(*J)if a&C==b&C]
 NC=[(i,k) for i in V for k in range(i)]
 fields=[h]+T
 # actual integer sum of neighbors of one physical field at any vertex
 def tgt(v,i):return (-2 if v is h else 0)-4*v[i]
 rows=[('N',None,75)]+[('d',i,14-len(N[i]))for i in V]+[('p',(i,k),2-(k in N[i])-len(N[i]&N[k]))for i,k in NC]
 for j,q in enumerate(fields):
  for s,b in [(1,5 if j==0 else 8),(-1,16 if j==0 else 8)]:
   rows.append(('pop',(j,s),b-q.count(s)))
  for i in V:rows.append(('f',(j,i),tgt(q,i)-sum(q[a]for a in N[i])))
 # using only true016s, eight high2 stations independent, every supported site sees2 high2; check all known heights not determined for t outside support until more neighbors included -- do not mark now!
 cols=[]
 for c in masks:
  if any(len(c&N[i])+(i in c)>2 for i in V) or any(i in c and k in c and len(N[i]&N[k])+int(k in N[i])==2 for i,k in NC):continue
  hh=bool(c&sides[0])and bool(c&sides[2]); d1=int(z[0]in c);d2=int(z[1]in c)
  for x in ([-1,0,1]if hh else [0]):
   vals=[x,x+d1,x+d2]
   if max(map(abs,vals))>1:continue
   if x>0 and any(h[i]>0 for i in c) or x<0 and (any(h[i]<0 for i in c) or sum(h[i]>0 for i in c)>2):continue
   if any(v and (any(t[i]==v for i in c) or sum(t[i]==-v for i in c)>4)for t,v in zip(T,vals[1:])):continue
   def co(k,a):
    if k=='N':return 1
    if k=='d':return int(a in c)
    if k=='p':return int(a[0]in c and a[1]in c)
    if k=='pop':return int(vals[a[0]]==a[1])
    if k=='f':return vals[a[0]]*int(a[1]in c)
   cols.append([co(k,a)for k,a,b in rows])
 return [b for k,a,b in rows],cols

certs=[(624, {28: 1, 301: 1, 303: 1, 308: -1, 318: -1, 323: -1, 324: -1, 327: 2, 339: -2, 340: -1, 341: -1, 344: -1, 346: -1, 353: 1, 360: -1, 362: -1, 375: -1, 377: -1}, -16), (632, {318: -1, 356: 1}, -2), (528, {360: 1}, -2), (565, {306: 1}, -1)]
seen=set()
for h in Ls:
 b,M=dat(h);ncol=len(M);_,c,d=next(x for x in certs if x[0]==ncol)
 assert len(b)==379 and ncol not in seen
 seen.add(ncol)
 assert sum(b[i]*v for i,v in c.items())==d<0
 assert all(sum(z[i]*v for i,v in c.items())>=0 for z in M)
 print('PASS',ncol,d)
assert len(seen)==4
