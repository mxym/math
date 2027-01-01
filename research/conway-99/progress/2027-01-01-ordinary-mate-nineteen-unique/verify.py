"""Exclude two 19-pairs on thirteen active tips. See README.md."""
from itertools import product,combinations
from functools import lru_cache
from collections import defaultdict,Counter
r=set(range(9))
def bit(a,b):a,b=sorted((a,b));return 1<<(b*(b-1)//2+a)
def mat(U):
    if not U:yield ();return
    x=min(U)
    for y in U-{x}:
        for q in mat(U-{x,y}):yield ((x,y),)+q
def missing(M=()):
    if len(M)==4:yield M;return
    for a in range(max(M,default=-1)+2):yield from missing(M+(a,))
def private(a,b,high):
    pool=set([a,b])
    for n in ([1,2] if high else [2]):
        yield from map(frozenset,combinations(sorted(pool),n))
@lru_cache(None)
def panels(x,p,q,l=0):
    # One crossing: a matching of the eight pool vertices other than x.
    # l>0 only on the first crossing; endpoints l..7 are interchangeable.
    result=[];keys=set()
    for m in mat(r-{x}):
        if l:
            k=tuple(sorted((min(l,i),9 if j==8 else min(l,j))for i,j in m))
            if k in keys:continue
            keys.add(k)
        bad=False;F=P=0
        for i,j in m:
            hits=sum(int(h in s)for h in (i,j)for s in (p,q))
            if hits>1:bad=True;break
            if hits:F|=bit(i,j)
            else:P|=bit(i,j)
            if j==8:t=i
        if not bad:result.append((F,P,t))
    return result
@lru_cache(None)
def singles(t1,t2,forbid,req,n):
    # n blocks each on one principal tip, the lone tip 8 and a pair in 0..7.
    # Return full and private pool edges and the pairs used with 8.
    if t1==t2:return []
    done=[]
    for M in combinations(combinations(sorted(set(range(8))-{t1,t2}),2),n):
        if len(set().union(*M))<2*n or not req<=set().union(*M):continue
        full=tr=0;ways=[]
        for a,b in M:
            d=bit(a,b);e=bit(a,8);f=bit(b,8)
            full|=d|e|f;tr|=d
            k=int(a in forbid)+int(b in forbid)
            if k==0:ways.append([d,e,f])
            elif k==1 and ({a,b}&req):ways.append([0])
            else:break
        else:
            for pris in product(*ways):
                X=sum(pris);done.append((full-X,X,tr))
    return done
def sides(A,choices,req,n,fr):
    # Index all completions around one load-ten tip by their forced full graph.
    a,b,t=A;box=defaultdict(set)
    for F,P,T in choices:
        old=a|b|F|P
        if old.bit_count()!=8:continue
        for f,p,mask in singles(t,T,fr,req,2):
            if (f|p)&old:continue
            full=a|F|f
            if full.bit_count()!=n:continue
            box[full].add((P|p,T,mask,F,P))
    return box
def close(k,j,X,c,e,miss,pr,idx,used):
    a,b,t=X;F,P,T,mask=used
    for f,p,m in singles(t,T,pr[idx],pr[idx]&{miss[c]}&{miss[e]},1):
        if (a|b|F|P)&(f|p) or m&mask or p&(j|k) or f&~k:continue
        yield p,m
if not __debug__:raise RuntimeError("enable assertions")
counts=Counter()
# Four crossings in order XU, XV, YU, YV; X and U are the two high ends.
for M in missing():
    for p,q,u,v in product(private(*M[:2],1),private(*M[2:],0),private(M[0],M[2],1),private(M[1],M[3],0)):
        counts[0]+=1
        P=(p,q,u,v)
        for A in panels(M[0],p,u,1+max(M)):
            counts[1]+=1
            left=sides(A,panels(M[1],p,v),p&{M[0]}&{M[1]},sum(map(len,P)),p)
            right=sides(A,panels(M[2],q,u),u&{M[0]}&{M[2]},sum(map(len,P)),u)
            for F in left.keys()&right.keys():
                for l,h in product(left[F],right[F]):
                    p1,t1,m1,f1,r1=l;p2,t2,m2,f2,r2=h
                    if p1&p2 or m1&m2:continue
                    counts[2]+=1
                    R=p1|p2|A[1]
                    for f3,p3,T in panels(M[3],q,v):
                        if f3&~F or f3&(f1|f2) or p3&(F|R):continue
                        for x,z in close(F,R|p3,(f2,r2,t2),2,3,M,P,1,(f3,p3,T,m1|m2)):
                            for x2,z2 in close(F,R|p3|x,(f1,r1,t1),1,3,M,P,3,(f3,p3,T,m1|m2|z)):
                                counts[3]+=1
record=[counts[i] for i in range(4)]
print(record)
assert record==[43,170,2048,0]
print("PASS: at most one pair of combined load at least 19 on <=13 active tips")
