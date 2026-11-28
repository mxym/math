from collections import deque, Counter
from fractions import Fraction as F
from itertools import product

def direct(A,x):
    d=len(A)-1
    r=len(A[0]);s=len(A[0][0])
    return tuple(tuple(sum(A[j][i][k]*x[t-j][k] for j in range(d+1) if 0<=t-j<len(x) for k in range(s))
                       for i in range(r)) for t in range(len(x)+d))

def edge(A,history,z):
    xs=history+(z,)
    return tuple(sum(a*v for M,u in zip(A,reversed(xs)) for a,v in zip(M[i],u)) for i in range(len(A[0])))

def maxabs(y): return max(abs(v) for row in y for v in row)

def shortest(A,B,T):
    s=len(A[0][0]); d=len(A)-1
    allz=list(product(range(-B,B+1),repeat=s))
    zz=(0,)*s; state=(zz,)*d
    Q=deque([(state,False)]); seen={(state,False):None}
    goal=(state,True)
    while Q:
        st=Q.popleft()
        if st==goal:
            out=[]
            while seen[st] is not None:
                st,z=seen[st];out.append(z)
            return tuple(reversed(out))[0:len(out)-d if d else len(out)]
        h,flag=st
        for z in allz:
            ed=edge(A,h,z)
            if max(map(abs,ed))>T:continue
            nxt=((h+(z,))[1:],flag or any(z))
            if nxt not in seen:seen[nxt]=(st,z);Q.append(nxt)
    return None

for A,B,expected in [
    ((((1,),),((-2,),)),2,2),
    ((((3,),),((-6,),),((2,),)),6,4),
    ((((1,),(1,)),((-1,),(1,))),1,1),
    ((((2,1),(0,2)),((0,1),(0,0))),3,2),
    ((((2,0),(0,3)),),3,2),
]:
    H=max(abs(a) for M in A for row in M for a in row)
    assert B>=1
    m=next(t for t in range(H+1) if shortest(A,B,t) is not None)
    assert m==expected,(A,m)
    x=shortest(A,B,m)
    assert x and any(any(v) for v in x) and maxabs(direct(A,x))==m
    opts=list(product(range(-B,B+1), repeat=len(A[0][0])))
    for n in range(1,len(x)):
        assert all(maxabs(direct(A,z))>m for z in product(opts,repeat=n) if any(any(v) for v in z))
print("minimum-height and shortest-width graph fixtures:",5)

def dp(A,choices,box):
    d=len(A)-1;s=len(A[0][0]);zero=(0,)*s
    table={(zero,)*d:(1,())}
    for t,Z in enumerate(choices+[(zero,)]*d):
        nxt={}
        for h,(cnt,y) in table.items():
            for v in Z:
                out=edge(A,h,v)
                if all(l<=z<=u for z,(l,u) in zip(out,box[t])):
                    nh=(h+(v,))[1:]
                    yy=y+(v,) if t<len(choices) else y
                    c,old=nxt.get(nh,(0,yy))
                    nxt[nh]=(c+cnt,min(old,yy))
        table=nxt
    return table.get((zero,)*d,(0,None))

cases=[
 (((2,),),((-1,),)),
 (((1,),(2,)),((-1,),(1,))),
 (((2,1),(0,2)),((0,1),(0,0))),
 (((3,),),((-6,),),((2,),)),
 (((1,),),((-1,),)),
]
scale=10**30
checked=0; valid=0; empty=0
for A in cases:
    dim=len(A[0][0])
    for n,offset,c1,c2 in product(range(1,4),(-scale,0,scale),range(3),range(4)):
        center=tuple(tuple(F(offset+t-k,1)+F((t+k+c1)%2,2) for k in range(dim)) for t in range(n))
        y0=direct(A,center)
        # Finite localized vector candidate sets; optional windows are chosen
        # independently from the output windows and can delete all candidates.
        choices=[tuple(v for v in product(*(range(int(center[t][k])-1,int(center[t][k])+2) for k in range(dim)))
                       if all(abs(v[k]-center[t][k])<=F(3+c1,2) for k in range(dim))) for t in range(n)]
        box=[[(v-F((t+i+c2)%3,2),v+F((2*t+i+c1+c2)%4,2)) for i,v in enumerate(row)] for t,row in enumerate(y0)]
        hits=[]
        for x in product(*choices):
            y=direct(A,x)
            if all(l<=v<=u for row,win in zip(y,box) for v,(l,u) in zip(row,win)):
                hits.append(x)
        cert=dp(A,choices,box)
        assert cert==(len(hits),min(hits) if hits else None)
        checked+=1
        valid+=bool(hits)
        empty+=not hits
print("exact layered-fibre counts / nonempty / empty:",checked,valid,empty)
