#!/usr/bin/env python3
"""Exact replays for the uniform-record compiler and its target counts."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from random import Random

if not __debug__:
    raise RuntimeError("Run without -O.")

def par(x):
    return x.bit_count() & 1

def get(x, inds):
    return sum(((x >> j)&1)<<i for i,j in enumerate(inds))

def put(x, inds):
    return sum(((x >> i)&1)<<j for i,j in enumerate(inds))

def sign(x):
    return 1-2*(x&1)

# Derive directly by multiplying computational phases and Fourier summing.
WALSH = [[sum(sign((u==7)^((u^a)==7)^par(u&b)) for u in range(8))
          for b in range(8)] for a in range(8)]
assert sum(v!=0 for v in WALSH[0])==1
assert all(sum(v!=0 for v in row)==4 for row in WALSH[1:])

def physical_compiler(n, circuit):
    sites = list(range(n))
    size = n
    used = set()
    edges = set()
    triples = []
    timeline = []
    def step_h(w):
        nonlocal size
        v = sites[w]
        sites[w] = size
        timeline.append(('H',w,v,size))
        edges.add((v,size))
        size += 1
    def step_cz(w,q):
        timeline.append(('Z',w,q))
        e = tuple(sorted((sites[w],sites[q])))
        edges.symmetric_difference_update([e])
    for op, *ww in circuit:
        if op=='H':
            step_h(*ww)
        elif op=='Z':
            step_cz(*ww)
        elif op=='C':
            a,b = ww
            step_h(b)
            step_cz(a,b)
            step_h(b)
        else:
            assert op=='T' and len(ww)==3 and len(set(ww))==3
            for w in ww:
                if sites[w] in used:
                    step_h(w)
                    step_h(w)
            triple = tuple(sites[w] for w in ww)
            assert not used.intersection(triple)
            used.update(triple)
            triples.append(triple)
            timeline.append(('T',*ww))
    return size, tuple(sites), tuple(sorted(edges)), tuple(triples), tuple(timeline)

def static_character(comp, a, out):
    n, outs, edges, triples, _ = comp
    phase, shifts = 1, out
    for u,v in edges:
        if a>>u&1:
            shifts ^= 1<<v
        if a>>v&1:
            shifts ^= 1<<u
        phase *= sign((a>>u)&(a>>v))
    active = 0
    for tri in triples:
        x,z = get(a,tri),get(shifts,tri)
        k = WALSH[x][z]
        if not k:
            return None
        shifts ^= put(z,tri)
        phase *= 1 if k>0 else -1
        active += bool(x)
    return (phase, active) if shifts==0 else None

def backwards(comp, target):
    n, outs, edges, triples, timeline = comp
    A = [(0, 1<<target, 0, 1, 0)] # current X,Z; full shift key; sign; active
    first = {}
    arity = {'T':3,'H':1,'Z':2}
    for i,(op,*ww) in enumerate(timeline):
        for q in ww[:arity[op]]:
            first.setdefault(q,i)
    if target not in first:
        return {} # an untouched |+> target is orthogonal to Z
    for i in range(len(timeline)-1,-1,-1):
        op,*ww = timeline[i]
        terminal = sum(1<<q for q in ww[:arity[op]] if first[q]==i)
        new = []
        for a,b,x,s,r in A:
            if op=='H':
                q,u,v=ww
                ap,bp = (a>>q)&1,(b>>q)&1
                change = (ap^bp)<<q
                new.append((a^change,b^change,x|(bp<<u),s*sign(ap&bp),r))
                assert ((x>>v)&1)==ap
            elif op=='Z':
                u,v=ww
                au,av=(a>>u)&1,(a>>v)&1
                new.append((a,b^(au<<v)^(av<<u),x,s*sign(au&av),r))
            else:
                w=get(a,ww)
                for t,c in enumerate(WALSH[w]):
                    if c:
                        new.append((a,b^put(t,ww),x,s*(1 if c>0 else -1),r+bool(w)))
        A = [state for state in new if not (state[1] & terminal)]
    ans={}
    for a,b,x,s,r in A:
        assert b==0 and x not in ans
        ans[x] = s,r
    return ans

def exact_circuit(n, circ, target):
    amplitudes = [1]*(1<<n)
    for op,*ww in circ:
        if op=='H':
            mask=1<<ww[0]
            for j in range(1<<n):
                if not j&mask:
                    k=j|mask
                    u,v=amplitudes[j],amplitudes[k]
                    amplitudes[j],amplitudes[k]=u+v,u-v
        elif op=='C':
            u,v=map(lambda x:1<<x,ww)
            for j in range(1<<n):
                if j&u and not j&v:
                    amplitudes[j],amplitudes[j^v]=amplitudes[j^v],amplitudes[j]
        else:
            mask=put((1<<len(ww))-1,ww)
            for j in range(1<<n):
                if j&mask==mask:
                    amplitudes[j]*=-1
    norms=[0,0]
    for i,a in enumerate(amplitudes):
        norms[(i>>target)&1]+=a*a
    assert sum(norms)==1<<(n+sum(op=='H' for op,*_ in circ))
    return Fraction(norms[0]-norms[1],sum(norms))

def exact_projector(comp, target):
    n, outs, edges, triples, _ = comp
    keep = n-len(outs)
    meas = tuple(x for x in range(n) if x not in outs)
    terms = [put((1<<len(t))-1,t) for t in edges+triples]
    coeff = [[0]*(1<<keep) for _ in range(1<<len(outs))]
    for u in range(1<<n):
        coeff[get(u,outs)][get(u,meas)] += sign(sum(u&t==t for t in terms))
    for row in coeff:
        for j in range(keep):
            for i in range(1<<keep):
                if not i>>j&1:
                    k=i|(1<<j)
                    row[i],row[k]=row[i]+row[k],row[i]-row[k]
    assert all(sum(row[i]**2 for row in coeff)==1<<n for i in range(1<<keep))
    return Fraction(sum(sign(u>>target)*row[0]**2 for u,row in enumerate(coeff)),1<<n)

def direct_hit(comp,target):
    n,outs,edges,triples,_=comp
    allowed=((1<<n)-1)^sum(1<<x for x in outs)
    count=0
    for u in range(1<<(3*len(triples))):
        rows=[0]*n
        def edge(i,j):
            rows[i]^=1<<j
            rows[j]^=1<<i
        for i,j in edges:
            edge(i,j)
        for j,tri in enumerate(triples):
            for a in range(3):
                if u>>(3*j+a)&1:
                    edge(tri[(a+1)%3],tri[(a+2)%3])
        echelon={}
        for i,r in enumerate(rows):
            r=(r&allowed) | ((i==outs[target])<<n)
            while r & ((1<<n)-1):
                t=(r & ((1<<n)-1)).bit_length()-1
                if t not in echelon:
                    echelon[t]=r
                    break
                r^=echelon[t]
            else:
                if r:
                    break
        else:
            count+=1
    return Fraction(count,1<<(3*len(triples)))

def compare(width, circ, target, exact=False, projector=False, all_keys=False):
    comp=physical_compiler(width,circ)
    mask=1<<comp[1][target]
    d=backwards(comp,target)
    assert all(static_character(comp,x,mask)==v and not get(x,comp[1])
               for x,v in d.items())
    if all_keys:
        n, outs,*_=comp
        m=tuple(j for j in range(n) if j not in outs)
        direct = {a:v for z in range(1<<len(m))
                  if (v:=static_character(comp,a:=put(z,m),mask)) is not None}
        assert d==direct
    bias=sum((Fraction(s,1<<r) for s,r in d.values()),Fraction(0))
    if exact:
        assert bias==exact_circuit(width,circ,target)
    if projector:
        assert bias==exact_projector(comp,target)
    prob=sum((Fraction(1,1<<(2*r)) for s,r in d.values()),Fraction(0))
    assert 0<=prob<=1
    if all_keys and len(comp[3])<=3:
        assert prob==direct_hit(comp,target)
    return len(d),bias,prob

def cover(m, es, padded=False):
    # Most natural to give gates in reverse order, as Pauli constraints.
    t = 2*m+3*len(es)
    d = lambda e: 2*m+3*e
    rev = [('H',t)] + [('Z',t,d(e)) for e in range(len(es))]
    rev += [('T',t,i,m+i) for i in range(m)]
    rev += [('H',i) for i in range(m)]
    rev += [gate for e,(i,j) in enumerate(es)
            for gate in (('C',i,d(e)+1),('C',j,d(e)+2))]
    rev += [('T',d(e)+1,d(e)+2,d(e)) for e in range(len(es))]
    if padded:
        p,q=t+1,t+2
        rev = [('H',p),('T',p,t,q)] + rev + [('H',q)]
        return t+3, list(reversed(rev)), p
    return t+1,list(reversed(rev)),t

def forced_large(m):
    n=2*m+1
    circ=[('H',j) for j in range(n)] + [('H',0)]
    circ += [('T',0,2*j+1,2*j+2) for j in range(m)] + [('H',0)]
    return n,circ,0

def random_case(rng):
    n=rng.randrange(1,5)
    gates=[]
    for _ in range(rng.randrange(1,7)):
        ar=rng.randrange(1,min(3,n)+1)
        op=['H',rng.choice(['Z','C']),'T'][ar-1]
        gates.append((op,*rng.sample(range(n),ar)))
    return n,gates,rng.randrange(n)

def main():
    rng=Random(329)
    seen=shift_total=0
    for n in range(1,5):
        all_e=list(combinations(range(n),2))
        for mask in range(1<<len(all_e)):
            es=[e for i,e in enumerate(all_e) if mask>>i&1]
            total=sum(all(((a>>i)|(a>>j))&1 for i,j in es) for a in range(1<<n))
            for padded in (False,True):
                width,circuit,t=cover(n,es,padded)
                h=n+len(es)
                result=compare(width,circuit,t,exact=width<=13)
                if padded:
                    expected=2+2*total,1,Fraction(1,2)+Fraction(total,2*4**h)
                else:
                    expected=total,Fraction(total,2**h),Fraction(total,4**h)
                assert result==expected
                seen+=1
                shift_total+=result[0]
    for k in range(1,8):
        result=compare(*forced_large(k),exact=k<=5)
        assert result==(4**k,1,1)
        shift_total+=result[0]
    rec_count=0
    for _ in range(100):
        width,circ,t=random_case(rng)
        comp=physical_compiler(width,circ)
        small=comp[0]<=16
        count,*_=compare(width,circ,t,exact=True,projector=small,all_keys=small)
        rec_count+=small
        shift_total+=count
    print("PASS",seen,"cover circuits,",100,"random circuits,",rec_count,
          "all-record physical checks,",shift_total,"verified occupied shifts;",
          "through",4**7,"fixed-target histories")
if __name__=="__main__":
    main()
