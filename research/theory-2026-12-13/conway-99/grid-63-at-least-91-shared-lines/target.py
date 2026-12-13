"""Integer check: four clean core types at exactly 64 grids."""
from hashlib import sha256
from pathlib import Path
from itertools import permutations
import json
if not __debug__:raise RuntimeError('use assertions')
if sha256(Path('pairs.py').read_bytes().replace(b'\r\n',b'\n')).hexdigest()!='c6e47bb2c9b8aedbc28cad1563f2c8bbcfc236c90255138ca792c0ca1e90466b':
    raise RuntimeError('use the pinned two-family checker')
import pairs as ag
Q=((0,2),(0,3),(0,4),(1,2),(1,3),(1,4))
shapes=[Q+((0,5),(1,6)),Q+((0,5),(5,6)),
        Q+((2,5),(3,5),(4,5)),Q+((0,5),(1,6),(5,6))]
def copies(S):
    return {frozenset(tuple(sorted((p[i],p[j])))for i,j in S)for p in permutations(range(7))}
sets=[copies(S)for S in shapes]
assert len(set.union(*sets))==sum(map(len,sets))
for i,S in enumerate(shapes):
    # One control of each sign, preserving the labelled degree at every axis.
    E=frozenset(S)
    F=(E-{(0,2),(1,3)})|{(0,1),(2,3)}
    assert E in sets[i]and not any(F in T for T in sets)
    assert all(sum(t in e for e in E)==sum(t in e for e in F)for t in range(7))
    assert frozenset(tuple(sorted((6-a,6-b)))for a,b in E)in sets[i]
print('controls',len(shapes),'positive, reversed and degree-preserving negative')
tags=[]
for z,c in ag.universe:
    t=set()
    if z[0]=='p':
        d,E=z[1:]
        F=frozenset(E)
        i=next((j for j,T in enumerate(sets)if F in T),None)
        if i is not None:
            t.add('ABCD'[i]);t.add('X')
            assert not c.get('KF')
    if z[0]=='g':
        u,v,m=z[1:]
        if u.count(1)+v.count(1)==2:
            assert (u.count(1),v.count(1))==(1,1)
            if m:t.add('M')
    tags.append(t)
print('marked (2,2) columns',sum('M'in t for t in tags),flush=True)
print('forms',list(map(len,sets)),[sum(v in t for t in tags)for v in 'ABCD'],flush=True)
cases=((False,'X',2),(True,'X',3))
def model(key):
    sq,event,upper=key
    b,sg,A=ag.model(64)
    assert b.count(-64)==1 and sg[b.index(-64)]
    sg[b.index(-64)]=False
    if sq:
        for t,c in zip(tags,A):
            if 'M'in t:c[len(b)]=1
        b.append(0);sg.append(True)
    for t,c in zip(tags,A):
        if event in t:c[len(b)]=1
    b.append(upper);sg.append(True)
    return b,sg,A
def verify(cert):
    assert len(cert)==len(cases)
    for key,x in zip(cases,cert):
        b,sg,A=model(key)
        assert len(b)==len(x)and all(type(t)is int for t in x)
        assert all(u>=0 for t,u in zip(sg,x)if t)
        rhs=sum(t*u for t,u in zip(b,x))
        low=min(sum(x[i]*v for i,v in c.items())for c in A)
        assert low>=0 and rhs<0
        assert x[-1]>0 and (not key[0]or x[-2]>0)
        print(*key,len(b),len(A),low,rhs,x[-1],(x[-2]if key[0]else 0))
if __name__=='__main__':
    verify(json.loads(Path('target-certificate.json').read_text()))

