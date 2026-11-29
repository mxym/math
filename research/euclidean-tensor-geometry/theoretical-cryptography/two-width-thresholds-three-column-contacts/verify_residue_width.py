#!/usr/bin/env python3
"""Check the first-layer transition and width-six mask by literal determinants."""

from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from random import Random

rng = Random(810613)


def field(q):
    if q in (2, 3, 5):
        return (lambda a,b:(a+b)%q), (lambda a,b:(a*b)%q), (lambda a:(-a)%q)
    irreducible = {4: 0b111, 8: 0b1011, 16: 0b10011, 32: 0b100101}[q]
    def mul(a,b):
        s = 0
        while b:
            if b & 1:
                s ^= a
            b >>= 1
            a <<= 1
            if a & q:
                a ^= irreducible
        return s
    assert all(any(mul(a,b)==1 for b in range(1,q)) for a in range(1,q))
    return (lambda a,b:a^b), mul, (lambda a:a)


def plane(q):
    add,mul,neg = field(q)

    @lru_cache(maxsize=None)
    def det(a,b,c):
        value = 0
        for i in range(3):
            j,k = (i+1)%3,(i+2)%3
            d = add(mul(b[j],c[k]),neg(mul(b[k],c[j])))
            value = add(value,mul(a[i],d))
        return value

    points = [(1,a,b) for a,b in product(range(q),repeat=2)]
    points += [(0,1,a) for a in range(q)] + [(0,0,1)]
    return points,det


def boundary(q,points,det,labels):
    anchors = tuple(dict.fromkeys(labels))
    assert len(labels) <= 5
    pairs = tuple(combinations(range(len(anchors)),2))
    lines = {}
    for i,j in pairs:
        block = frozenset(k for k,o in enumerate(anchors)
                              if not det(anchors[i],anchors[j],o))
        lines.setdefault(block,(i,j))
    sets = tuple(lines)
    representatives = tuple(lines.values())
    expected = Counter({('old',i):1 for i in range(len(anchors))})
    for h,H in enumerate(sets):
        other = [k for k,K in enumerate(sets) if k!=h and not H & K]
        expected['new',(h,)] = q+1-len(H)-len(other)
        for k in other:
            if k > h:
                expected['new',(h,k)] = 1
    expected['new',()] = len(points)-sum(expected.values())
    assert all(z>=0 for z in expected.values())
    seen = Counter()
    for p in points:
        if p in anchors:
            key = ('old',anchors.index(p))
        else:
            at = tuple(h for h,(i,j) in enumerate(representatives)
                             if not det(anchors[i],anchors[j],p))
            key = ('new',at)
        seen[key] += 1
        # Verify all labelled pair equalities and new triples, not just totals.
        for a,b in combinations(labels,2):
            allowed = a==b or (key[0]=='old' and not det(a,b,anchors[key[1]]))
            if a!=b and key[0]=='new':
                i,j=anchors.index(a),anchors.index(b)
                h=next(h for h,H in enumerate(sets) if {i,j} <= H)
                allowed = h in key[1]
            assert allowed == (not det(a,b,p))
        if key[0]=='old':
            assert [p==a for a in labels] == [anchors[key[1]]==a for a in labels]
        else:
            assert all(p!=a for a in labels)
    assert seen == +expected
    return len(seen)


def validate_mask():
    E1,E2,E3='E1','E2','E3'
    E=(E1,E2,E3)
    O='O'
    Ux,Vx,Uy,Vy,Uz,Vz,P,Q=('Ux','Vx','Uy','Vy','Uz','Vz','P','Q')
    values=(Ux,Vx,Uy,Vy,Uz,Vz,P,Q)
    guards=list(combinations(E+(O,),3))
    guards += [pair+(a,) for a in values for pair in combinations(E,2)]
    marks=[(E1,O,Us) for Us in (Ux,Uy,Uz)]
    marks += [(E3,O,Vs) for Vs in (Vx,Vy,Vz)]
    marks += [(E2,Us,Vs) for Us,Vs in ((Ux,Vx),(Uy,Vy),(Uz,Vz))]
    marks += [(E3,Ux,P),(E1,Vx,P),(E2,Uy,P)]
    marks += [(E3,Uy,Q),(E1,Vx,Q),(E2,Uz,Q),(E2,Uz,O)]
    bags=[{O,Ux,Vx,P},{O,Vx,P,Uy},{O,Uy,Vy},{O,Vx,Uy,Q},{O,Q,Uz,Vz}]
    bags=[bag|set(E) for bag in bags]
    edges=[(0,1),(1,2),(1,3),(3,4)]
    assert max(map(len,bags))==7
    assert all(len(set(m))==3 and any(set(m)<=bag for bag in bags)
               for m in guards+marks)
    for v in E+(O,)+values:
        occ={i for i,bag in enumerate(bags) if v in bag}
        reached={min(occ)}
        while True:
            extended=reached|{j for i,j in edges+[(b,a) for a,b in edges]
                              if i in reached and j in occ}
            if extended==reached:
                break
            reached=extended
        assert reached==occ
    return E,O,values,guards,marks


def literal_realizations(q):
    E,O,values,guards,marks=validate_mask()
    points,det=plane(q)
    assignment=dict(zip(E+ (O,),((1,0,0),(0,1,0),(0,0,1),(1,1,1))))
    # Fix the displayed projective frame; all later points are literal tests.
    assert all(det(*(assignment[x] for x in m)) for m in guards[:4])
    chart=[p for p in points if all(p)]
    for p in points:
        assert (p in chart) == all(det(assignment[i],assignment[j],p)
                                   for i,j in combinations(E,2))
    order=('Ux','Vx','P','Uy','Vy','Q','Uz','Vz')
    def dfs(i):
        if i==len(order):
            return 1
        label=order[i]
        ans=0
        for p in chart:
            assignment[label]=p
            if all(not all(x in assignment for x in m)
                   or not det(*(assignment[x] for x in m))
                   for m in marks if label in m):
                ans += dfs(i+1)
        del assignment[label]
        return ans
    count=dfs(0)
    assert count == (3 if (q-1)%3==0 else 1)
    # Independent projective frame count, including non-generic exclusions.
    frames=0
    if q in (2,3):
        for tup in product(points,repeat=4):
            frames+=all(det(*tri) for tri in combinations(tup,3))
        assert frames==q**3*(q*q-1)*(q**3-1)
        det.cache_clear()
    return count,frames,len(guards),len(marks)


def three_children(q):
    points,d=plane(q)
    # Width-five completion: the leaves G,H share ABCDE.
    # Guards include a dependent triple and equal boundary labels.
    labels='ABCDEFGH'
    rows=(('ABD',0),('BCD',1),('ADE',0),('CEF',0),('ABF',1),
          ('ABG',0),('CDG',0),('CEG',1),('BDH',0),('ACH',1),('ABH',0))

    def test(a):
        return (('E' not in a or a['E']==a['A']) and
                all(bool(d(*(a[x] for x in t)))==flag
                    for t,flag in rows if all(x in a for x in t)))

    # Enumerate original labels directly and compare with gluing through
    # exact weights of indistinguishable incidence states on ABCDE.
    def state(a):
        return (tuple(a[x]==a[y] for x,y in combinations('ABCDE',2)),
                tuple(bool(d(a[x],a[y],a[z])) for x,y,z in
                      combinations('ABCDE',3)))

    packed={}
    count=0
    for p in product(points,repeat=4):
        a=dict(zip('ABCD',p)); a['E']=a['A']
        if not test(a):
            continue
        counts=tuple(sum(test(dict(a,**{x:y})) for y in points) for x in 'FGH')
        sig=state(a)
        if sig in packed:
            assert packed[sig][0]==counts
        else:
            packed[sig]=[counts,0]
        packed[sig][1]+=1
        count+=sum(test(dict(a,F=f,G=g,H=h)) for f,g,h in product(points,repeat=3))
    assert count==sum(f*g*h*m for ((f,g,h),m) in packed.values())
    assert count > 0
    return len(packed),count


if __name__=='__main__':
    for q in (2,3,5):
        points,det=plane(q)
        populations=[comb for n in range(6) for comb in combinations(points,n)]
        if q>3:
            populations = [tuple(rng.choices(points,k=rng.randrange(6)))
                           for _ in range(1200)]
        else:
            populations += [tuple(rng.choices(points,k=rng.randrange(6)))
                            for _ in range(200)]
        score=sum(boundary(q,points,det,p) for p in populations)
        print('boundary',q,len(populations),score)
    for q in (2,3,4,8,16,32):
        print('width-six',q,*literal_realizations(q))
    for q in (2,3):
        print('three children',q,*three_children(q))
