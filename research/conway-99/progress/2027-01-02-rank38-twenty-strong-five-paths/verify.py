"""Zhang, Yongxian. Equality in the F=25, h=20 deficit bound. Python 3.10+."""
from itertools import product


if not __debug__:
    raise RuntimeError("assertions required")


def candidates(h):
    price = 150-4*h
    # The three short size loops already use 3a+4b+3c <= price.
    for x in range(0, price//3+1, 2):
        if 0 < x < 8:
            continue
        for c in range(x+1):
            a = x-c
            if price < 46+2*x-4*c:
                continue
            for b in range((price-3*x)//4+1):
                Z = 46-a-2*b-3*c
                if Z >= 0 and Z%4 == 0:
                    yield a,b,c,Z//4


def feasible_totals(profile, price):
    # For a vertex of deficit i, generate all possible degrees to
    # the four nonzero deficit groups, and its charge i*w.
    size = (0,)+profile
    order = [i for i in range(4,0,-1) if size[i]]
    x = size[1]+size[3]
    budget = price-3*x-4*size[2]
    lists = {}
    for i in order:
        choices = []
        bounds = [range(size[j]+1-int(i==j)) for j in range(1,5)]
        for a,b,c,z in product(*bounds):
            if a+b+c+z>14 or (a+c)%2:
                continue
            if x==8 and a+c>(0 if i%2 else 2):
                continue
            w = 1-i+(a+2*b+3*c+4*z)//2
            if 0<=i*w<=budget:
                choices.append((i*w,a,b,c,z))
        lists[i]=sorted(choices)

    sums, rows = {}, {}
    def groups(at, left):
        if at==len(order):
            if left==0:
                yield tuple((j,rows[j]) for j in order)
            return
        i = order[at]
        prev = order[:at]
        def extend(start, count, rem, total, chosen):
            if count==0:
                if total[i]%2 or any(total[j]!=sums[j][i] for j in prev):
                    return
                # Sum of degrees on either side is a necessary capacity.
                positive = sum(d[i]>0 for d in chosen)
                if any(2*d[i]>total[i] or (d[i] and d[i]>=positive) for d in chosen):
                    return
                for j in prev:
                    for d in chosen:
                        if d[j]>sum(t[i]>0 for t in rows[j]):
                            return
                    for d in rows[j]:
                        if d[i]>sum(t[j]>0 for t in chosen):
                            return
                rows[i],sums[i] = chosen,total
                yield from groups(at+1, rem)
                return
            for k in range(start, len(lists[i])):
                r = lists[i][k]
                if r[0]*count>rem:
                    break
                if any(total[j]+r[j]>sums[j][i] for j in prev):
                    continue
                yield from extend(k,count-1,rem-r[0],
                                  tuple(u+v for u,v in zip(total,r)),chosen+(r,))
        yield from extend(0,size[i],left,(0,)*5,())
    yield from groups(0,budget)



# Local traces
import itertools as it
from collections import Counter
V=set(range(7))
edges=[(0,1),(0,2),(0,3),(0,4),(1,2),(3,4),(1,5),(3,5),(2,6),(4,6),(5,6)]
G=[{x[1-i]for x in edges for i in (0,1)if x[i]==j}for j in range(7)]
allY=[set(q) for q in it.combinations(V,4)if all(len(G[i]&set(q))==2 for i in q)]
allZ=[set(q) for q in it.combinations(V,3)if all(not G[i]&set(q)for i in q)]
def masks():
 for code in it.product(range(4),repeat=7): # 0 bright 1 blind 2 positive 3 negative
    S={i for i in V if code[i]>=2}; W={i for i in V if code[i]==1}
    for i in V:
        if i in S:
            if G[i]&W or any(code[j]==code[i]for j in G[i]): break
        elif i in W:
            if G[i]&(W|S):break
        else:
            if len(G[i]&W)>3 or any(sum(code[j]==v for j in G[i])>1 for v in (2,3)):break
    else: yield code,S,W
m=list(masks())
def pack(Y,Z):
 for u,p,w in m:
    v=len(w&Y)
    if len(p&Y)>2+v or len(p)<2*v:continue
    for t,n,a in m:
        if (n|a)&Z or len(p)-len(n)!=2*v or len(a)-len(w)!=v or u.count(2)-t.count(2)!=v:continue
        for c,d in [(u,t),(t,u)]:
            if d[0] and c[0] and (d[0]==1 or c[0]==1 or c[0]==d[0]):break
            if not c[0] and d[0] and any(c[i]==d[0] for i in G[0]) and d[0]>=2:break
            if not c[0] and d[0]==1 and all(c[i]==1 for i in G[0]):break
        else:
            yield v,p,w,n,a

# Enumerate the deficit groups and all degree rows.
pop=[]
sol=[]
for a,b,c,z in candidates(20):
    if a+5*b+10*c+16*z>124: continue
    pop.append((a,b,c,z))
    for rows in feasible_totals((a,b,c,z),70):
        sol.append(((a,b,c,z),dict(rows)))
assert len(pop)==12 and len(sol)==1
prof,data=sol[0]
assert prof==(16,0,6,3)
assert Counter(data[4])=={(0,0,0,2,0):3}
assert Counter(data[3])=={(0,0,0,0,1):6}
assert Counter(data[1])=={(0,0,0,0,0):12,(1,2,0,0,0):4}
print("profiles",len(pop),"degree ledgers",len(sol),prof)
assert (len(m),len(allY),len(allZ))==(178,4,2)
for Y,Z in product(allY,allZ):
    hist=Counter()
    for v,p,w,n,a in pack(Y,Z):
        hist[v,len(p),len(w)]+=1
        assert v in (0,1) and max(len(p),len(n))<=2
        if v:
            assert (len(p),len(w),len(n),len(a))==(2,1,0,2)
            assert w<=Y and not n and not a&Z
            assert len(p&Y)<=1
    assert set(hist)=={(0,2,0),(0,1,1),(0,2,1),(1,2,1),(0,1,0),(0,0,1),(0,0,0)}|({(0,0,2),(0,1,2)} if 0 in Y else set())
    print("square",sorted(Y),"holes",sorted(Z),"signed traces",sum(hist.values()),"exceptional",hist[1,2,1])
print("PASS")
