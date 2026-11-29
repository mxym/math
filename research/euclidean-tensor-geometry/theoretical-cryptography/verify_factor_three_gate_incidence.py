#!/usr/bin/env python3
"""Exact Q(zeta_8) regressions for the physical gate-incidence boundary."""
from collections import Counter, defaultdict, deque
from fractions import Fraction
from itertools import product
import random

if not __debug__:
    raise RuntimeError("Run without -O")

Z = (0,0,0,0)
ONE = (1,0,0,0)
W = (0,1,0,0)
NEG = (-1,0,0,0)
HVAL = (0,Fraction(1,2),0,Fraction(-1,2))  # (zeta-zeta^3)/2
HNEG = tuple(-x for x in HVAL)
H = ((HVAL,HVAL),(HVAL,HNEG))
T = ((ONE,Z),(Z,W))
G = ((ONE,Z,Z,Z),(Z,Z,ONE,Z),(Z,ONE,Z,Z),(Z,Z,Z,NEG))
CZ = ((ONE,Z,Z,Z),(Z,ONE,Z,Z),(Z,Z,ONE,Z),(Z,Z,Z,NEG))
GS = {"H":H, "T":T, "G":G, "C":CZ}

def add(a,b):
    return tuple(x+y for x,y in zip(a,b))

def conj(a):
    return (a[0],-a[3],-a[2],-a[1])

def mul(a,b):
    v = [0]*4
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if y:
                    if i+j<4: v[i+j] += x*y
                    else: v[i+j-4] -= x*y
    return tuple(v)

def advance(v, typ, sites):
    matrix = GS[typ]
    w = {}
    mask = sum(1<<p for p in sites)
    for x,z in v.items():
        incoming = 0
        for p in sites:
            incoming = 2*incoming+((x>>p)&1)
        for o,r in enumerate(matrix):
            if r[incoming] == Z:
                continue
            padding = 0
            for j,p in enumerate(reversed(sites)):
                padding |= ((o>>j)&1)<<p
            y = (x & ~mask)|padding
            w[y] = add(w.get(y,Z),mul(r[incoming],z))
    return {k:z for k,z in w.items() if z != Z}

def sim(gates, begin=0):
    u = {begin:ONE}
    for name,*qs in gates:
        u = advance(u,name,qs)
    return u

def output_prob(state,q):
    p = Z
    for k,a in state.items():
        if (k>>q)&1:
            p = add(p,mul(a,conj(a)))
    return p

def cz_gadget_tests():
    ident = [('G',0,1),('G',0,1)]
    gate = [('H',0),('G',0,1),('H',1),('T',1),('T',1),('H',1),
            ('G',0,1),('H',0)]+[('T',0)]*6+[('T',1)]*6
    for b in range(4):
        assert sim(ident,b) == {b:ONE}
        assert sim(gate,b) == {b:NEG if b==3 else ONE}
    assert sim([('G',0,1)],0) == {0:ONE}
    assert sim([('G',0,1)],1) == {2:ONE}
    return 10

def fixed_compile(w,s,L,source):
    rows = defaultdict(list)
    native_edges = []
    end = 2*w*s*L
    def pulse(row,c,h):
        rows[row].append((h,row*w+c))
    for i in range(s):
        b = 2*w*i*L
        inst = source[i] if i < len(source) else ("I",)
        if inst[0] in ('H','T'):
            pulse(b+1,inst[1],inst[0])
        for j in range(1,w):
            y0,y1 = b+(2*j-1)*L,b+2*j*L
            u,v = j-1,j
            for y in (y0,y1):
                rows[y].append(('G',y*w+u,y*w+v))
            if inst[0]=='C' and tuple(inst[1:])==(u,v):
                pulse(y0-1,u,'H')
                for d,typ in enumerate("HTTH",1):
                    pulse(y0+d,v,typ)
                pulse(y1+1,u,'H')
                for d in range(2,8):
                    pulse(y1+d,u,'T')
                    pulse(y1+d,v,'T')
    word = []
    for row in range(end+1):
        word += rows[row]
        if row<end:
            for c in range(w):
                word.append(('G',row*w+c,(row+1)*w+c))
    n = (end+1)*w
    return n,word

def min_cycle(n,edges):
    adj = [set() for _ in range(n)]
    for a,b in edges:
        assert b not in adj[a]
        adj[a].add(b)
        adj[b].add(a)
    result = n+1
    for root in range(n):
        dist = {root:0}
        parent = {}
        todo = deque([root])
        while todo:
            v = todo.popleft()
            if 2*dist[v]+1>=result:
                continue
            for w in adj[v]:
                if w not in dist:
                    parent[w]=v
                    dist[w]=dist[v]+1
                    todo.append(w)
                elif parent.get(v)!=w and parent.get(w)!=v:
                    result = min(result,dist[w]+dist[v]+1)
    return result

def calendar_tests():
    rand = random.Random(184103)
    count = 0
    for w,s,L in [(2,3,32),(2,6,33),(3,4,32),(4,4,32)]:
        base_edges = None
        for t in range(5):
            source = []
            for _ in range(s-t//2):
                case = rand.randrange(3)
                k = rand.randrange(w)
                if case == 0:
                    source.append(('H',k))
                elif case == 1:
                    source.append(('T',k))
                else:
                    k %= w-1
                    source.append(('C',k,k+1))
            n,word = fixed_compile(w,s,L,source)
            assert max(Counter(q for _,*qs in word for q in qs).values())<=3
            edges = [tuple(qs) for h,*qs in word if h=='G']
            if base_edges is None:
                assert min_cycle(n,edges)==2*L+2
                base_edges=edges
            assert edges==base_edges
            degree = Counter(q for e in edges for q in e)
            assert sum(d==3 for d in degree.values())==4*s*(w-1)
            for a,b in edges:
                assert b-a==w or (b-a==1 and a//w==b//w)
            x,y = sim(source),sim(word)
            assert all((q & ((1<<(n-w))-1))==0 for q in y)
            assert x == {q>>(n-w):a for q,a in y.items()}
            assert output_prob(x,0)==output_prob(y,n-w)
            count += 1
    return count

def channel(U):
    d = len(U)
    return [[mul(U[k//d][l//d],conj(U[k%d][l%d])) for l in range(d*d)] for k in range(d*d)]

def grouped_U_index(a,b):
    # Convert (ket_A,bra_A),(ket_B,bra_B) to joint basis ket_AB,bra_AB.
    k = 2*(a//2) + b//2
    j = 2*(a%2) + b%2
    return 4*k+j

def mvec(M,v):
    ans={}
    for i,r in enumerate(M):
        s=Z
        for j,z in v.items():
            if r[j]!=Z:
                s=add(s,mul(r[j],z))
        if s!=Z:
            ans[i]=s
    return ans

def effect(v,output):
    return v.get(3,Z) if output else add(v.get(0,Z),v.get(3,Z))

def contract(n,circuit,out,bitstr):
    graph=defaultdict(list)
    lines=defaultdict(list)
    es = []
    for typ,*qs in circuit:
        U=GS[typ]
        ch=channel(U)
        if len(qs)==1:
            lines[qs[0]].append(("one",ch))
        else:
            u,v=qs
            e=len(es)
            es.append((u,v))
            graph[u].append(e)
            graph[v].append(e)
            lines[u].append(("unit",e))
            blocks = [[[ch[grouped_U_index(a,h)][grouped_U_index(b,k)]
                        for k in range(4)] for h in range(4)]
                      for a,b in product(range(4),repeat=2)]
            lines[v].append(("block",(e,blocks)))
    def local(q,indices):
        v={3 if (bitstr>>q)&1 else 0: ONE}
        for name,info in lines[q]:
            if name=="one":
                v=mvec(info,v)
            elif name=="unit":
                a,b=divmod(indices[info],4)
                v={a:v[b]} if b in v else {}
            else:
                e,blocks=info
                v=mvec(blocks[indices[e]],v)
        return effect(v,q==out)
    seen=set()
    ans=ONE
    for start in sorted(range(n),key=lambda q: len(graph[q])):
        if start in seen:
            continue
        deg=len(graph[start])
        assert deg<=2
        if deg==0:
            seen.add(start)
            ans=mul(ans,local(start,{}))
            continue
        # Walk a path from an endpoint or a cycle from an arbitrary vertex.
        order=[]
        q=start
        prev=None
        while q not in seen:
            seen.add(q)
            rest=[e for e in graph[q] if e!=prev]
            assert len(rest)<=1 or (q==start and deg==2)
            e=rest[0] if rest else None
            order.append((q,prev,e))
            if e is None:
                q=None
                break
            u,v=es[e]
            q,prev=(v if u==q else u),e
        closed_edge = prev if q==start else None
        assert q is None or closed_edge is not None
        if closed_edge is not None:
            order[0]=(start,closed_edge,order[0][2])
        tensors={}
        for q,e,f in order:
            idx=tuple(i for i in (e,f) if i is not None)
            tensors[q]={js:local(q,dict(zip(idx,js))) for js in product(range(16),repeat=len(idx))}
        component=Z
        for first in range(16) if closed_edge is not None else (None,):
            v={first:ONE}
            for q,e,f in order:
                w={}
                for a,z in v.items():
                    ends=(None,) if f is None else ((first,) if f==closed_edge else range(16))
                    for b in ends:
                        elem=tensors[q][tuple(i for i in (a,b) if i is not None)]
                        if elem!=Z:
                            w[b]=add(w.get(b,Z),mul(z,elem))
                v=w
            assert len(v)<=1
            component=add(component,v.get(first,Z))
        ans=mul(ans,component)
    return ans

def network_tests():
    rand=random.Random(184281)
    count=0
    shapes = [
        [(0,1),(1,2),(2,3)],
        [(0,1),(1,2),(2,3),(3,0)],
        [(0,1),(1,0),(2,3)],
        [(0,1),(1,0),(2,3),(3,2),(4,5)],
    ]
    for pairs in shapes:
        n=max(max(x) for x in pairs)+2 # at least one isolated qubit
        for trial in range(7):
            rand.shuffle(pairs)
            circuit=[]
            for p,q in pairs:
                for _ in range(2):
                    circuit.append((rand.choice("HT"),rand.randrange(n)))
                circuit.append((rand.choice("CG"),p,q))
            for _ in range(3):
                circuit.append((rand.choice("HT"),rand.randrange(n)))
            out=rand.randrange(n)
            bitstr=rand.randrange(1<<n)
            assert contract(n,circuit,out,bitstr)==output_prob(sim(circuit,bitstr),out)
            count+=1
    return count

if __name__ == "__main__":
    print("PASS",cz_gadget_tests(),"tile/transport columns,",calendar_tests(),
          "fixed-calendar full compiled states,",network_tests(),"Liouville graph examples")
