"""Exact DFA construction of the fixed two-phase fixtures."""
from fractions import Fraction as Q
from itertools import product
from math import floor, ceil
from collections import deque

DS=list(product(range(-1,2),repeat=2))
L0=('L',0,0); R0=('R',0,0); dead=('D',0,0)

def centers(w,b,margin):
    # All later centers (after division when |w| <= 1) have magnitude <=1.
    pts=set(range(ceil(-1-margin),floor(1+margin)+1))
    x=Q(w)
    while abs(x)>1:
        pts.update(range(ceil(x-margin),floor(x+margin)+1))
        x/=b
    return pts

def graph(P):
    L=set([L0]);R=set([R0])
    a,b=P[0];c,d=P[1]
    # Integral first-phase x has |x|<2. Post-bridge integer y has |y|<=1/2
    # and is zero, so (P LEFT)_y is an integer in [-1,1].
    for x,q in product(range(-1,2),repeat=2):
        y=Q(q-c*x,d)
        if y.denominator!=1:continue
        y=int(y)
        L.update(('L',u,v) for u,v in product(range(-1,2),centers(y,2,Q(1))))
        for dx in range(-1,2):
            wx=a*x+b*y+dx
            R.update(('R',v,0) for v in centers(wx,3,Q(3,2)))
    labels=list(product("APB",DS))
    S=sorted(L|R|{dead});id={s:i for i,s in enumerate(S)}
    adj=[]
    for s,x,y in S:
        row=[]
        for op,(u,v) in labels:
            dest=dead
            if s=='L':
                if op=='A' and x%2==0:dest=('L',x//2+u,2*y+v)
                if op=='P':dest=('R',a*x+b*y+u,c*x+d*y+v)
            if s=='R' and op=='B' and x%3==0:dest=('R',x//3+u,3*y+v)
            row.append(id.get(dest,id[dead]))
        adj.append(row)
    reach={id[L0]}; todo=deque(reach)
    while todo:
        for j in adj[todo.popleft()]:
            if j not in reach:reach.add(j);todo.append(j)
    cls={i:int(i==id[R0]) for i in reach}
    while 1:
        dd={};new={}
        for i in sorted(reach):
            key=cls[i],tuple(cls[a] for a in adj[i])
            new[i]=dd.setdefault(key,len(dd))
        if len(dd)==len(set(cls.values())):break
        cls=new
    return len(dd),len(S),S,adj

vals=[2**j+1 for j in (2,4,7,10,16,27,39,62)]
panels=0;smin=smax=0
for t,r in product(vals,range(1,4)):
    w=t**r
    for P in [((1,0),(w,1)),((1,w),(0,1))]:
        ns,nb,_,_=graph(P)
        assert w.bit_length()//3<=ns<=nb<=45*(1+w.bit_length())
        panels+=1;smin+=ns;smax=max(smax,ns)
zero=0
canonical=graph(((1,4),(1,5)))
for t in vals+[2**121+71,10**100+1]:
    assert graph(((1,t),(1,t+1)))==canonical
    zero+=1
print("exact logarithmic finite-word automata:",panels,"; sum/minimal-state peak:",smin,smax)
print("identical constant-solution transition tables:",zero,"; constant-state count:",canonical[0])
