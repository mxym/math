"""K1/K1, two common labels. Exact integers and rational arithmetic only."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from collections import Counter
from pathlib import Path
import json

assert __debug__
base=Path(__file__).resolve().parent
I=range(14)
# In either octad put L0,R0 first, then L1..L3, R1..R3.
def relabel(m):
    return sum((m>>j&1)<<i for i,j in enumerate((0,4,1,2,3,5,6,7)))
def join(m,n):
    assert (m^n)&3==0
    return m|(n>>2)<<8
q={0:17}
for i,j in product(range(4),repeat=2):
    q[relabel((1<<i)|(16<<j))]=1 if i==j else 6
for i in range(16):
    if i.bit_count()==2:
        q[relabel(i|((15^i)<<4))]=1
assert len(q)==23 and sum(q.values())==99
def low(m):return m&255
def high(m):return (m&3)|((m>>8)<<2)
def inside(i,j):return sum(h for m,h in q.items() if (m>>i)&(m>>j)&1)
def size(i,j):
    if i>j:return size(j,i)
    if j<8:return inside(i,j)
    if i<2 or i>=8:return inside(i if i<2 else i-6,j-6)
    return 1 if ((i-2)//3==(j-8)//3)==((i-2)%3==(j-8)%3) else 8
U=[[size(i,j) for j in I] for i in I]
H=[[(9*u-44)//7 for u in r] for r in U]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def mv(A,v):return [dot(r,v) for r in A]
def at(m,i):return m>>i&1

def project():
    # Choose an independent principal basis; return rational inverse.
    A=[list(map(F,r)) for r in H]
    idx=[]
    for i in I:
        if not A[i][i]:
            assert not any(A[i][i:])
            continue
        assert A[i][i]>0
        idx.append(i)
        for j in range(i+1,14):
            f=A[j][i]/A[i][i]
            for k in range(i+1,14):
                A[j][k]-=f*A[i][k]
    assert len(idx)==12
    G=[[H[i][j] for j in idx]+[F(i==j) for j in idx] for i in idx]
    G=[list(map(F,r)) for r in G]
    for i in range(len(G)):
        a=G[i][i]
        assert a>0
        G[i]=[v/a for v in G[i]]
        for j,r in enumerate(G):
            if i!=j:
                G[j]=[x-r[i]*y for x,y in zip(r,G[i])]
    inv=[r[12:] for r in G]
    def lift(y):
        z=mv(inv,[y[i] for i in idx])
        return [z[idx.index(i)] if i in idx else 0 for i in I]
    return lift
lift=project()
def possible(m):
    y=[9*at(m,i)-2 for i in I]
    c=lift(y)
    return mv(H,c)==y and dot(c,y)<=28

K=[join(a,b) for a in q for b in q if (a^b)&3==0 and possible(join(a,b))]
assert len(K)==173
caps=[min(q[low(m)],q[high(m)]) for m in K]
def relabelings():
    for p in permutations(range(3)):
        for s,u in product(range(2),repeat=2):
            pi=[s,1-s]+[2+6*(b^u)+3*(side^s)+p[j]
                         for b in range(2) for side in range(2) for j in range(3)]
            assert all(U[i][j]==U[pi[i]][pi[j]] for i in I for j in I)
            yield tuple(pi)
group=list(relabelings())
def move(m,p):return sum(at(m,i)<<p[i] for i in I)
def orbit(m):return {move(m,p) for p in group}
for pi in group:
    assert {move(m,pi) for m in K}==set(K)
    for fun in (low,high):
        # Read the other projection instead when the two words are exchanged.
        src=(high if fun is low else low) if pi[2]>=8 else fun
        image={src(v):fun(move(v,pi)) for v in K}
        assert set(image)==set(image.values())==set(q)
        assert all(image[src(v)]==fun(move(v,pi)) for v in K)
        assert all(q[y]==q[image[y]] for y in q)

def flags(m):return [int((b&m)==m) for b in K]
def signed(eq):return eq+[([-v for v in row],-r) for row,r in eq]
def population_rows(cuts):
    eq=[]
    for fun in (low,high):
        for a,h in q.items():eq.append(([int(fun(b)==a) for b in K],h))
    for i,j in product(range(2,8),range(8,14)):
        eq.append((flags(1<<i|1<<j),U[i][j]))
    rows=signed(eq)
    for i,j,k in combinations(I,3):
        v=min(U[i][j],U[i][k],U[j][k])
        row=flags(1<<i|1<<j|1<<k)
        rows.append((row,1 if v==1 else 4))
        if v==8:rows.append(([-z for z in row],-3))
    assert len(rows)==564
    for k,d in cuts:
        assert k in I and len(d)==14 and all(type(z)==int for z in d) and d[k]==0
        r=sum(d[i]*d[j]*(27*H[i][j]+H[k][i]*H[k][j]+18*(U[k][i]+U[k][j])-88)
              for i in I for j in I)
        rows.append(([81*at(b,k)*sum(at(b,i)*d[i] for i in I)**2 for b in K],r))
    return rows

def lower(rows,weights,cap,i=None,sign=1,d=1):
    a=[0]*len(K)
    if i is not None:
        assert 0<=i<len(K) and type(d)==int and d>0 and sign in (1,-1)
        a[i]=sign*d
    z=0
    for j,w in weights:
        assert 0<=j<len(rows) and type(w)==int and w>0
        c,r=rows[j];z+=w*r
        a=[v+w*y for v,y in zip(a,c)]
    return dot([min(0,v) for v in a],cap)-z

def population():
    cuts,first,second,x=json.loads((base/'unique.json').read_text())
    rows=population_rows(cuts)
    assert len(x)==len(K) and all(type(v)==int and 0<=v<=b for v,b in zip(x,caps))
    assert all(dot(a,x)<=b for a,b in rows)
    assert all(x[K.index(y)]==x[i] for i,b in enumerate(K) for y in orbit(b))
    left=[0]*len(K);right=caps.copy()
    for stage in (first,second):
        cap=right.copy()
        for i,s,d,w,gap in stage:
            l=lower(rows,w,cap,i,s,d)
            assert l-d*(s*x[i]-1)==gap>0
            for b in orbit(K[i]):
                j=K.index(b)
                if s==1:left[j]=max(left[j],x[i])
                else:right[j]=min(right[j],x[i])
    assert left==right==x
    assert len(cuts)==74 and len(first)==9 and len(second)==15
    assert sum(len(p[3]) for p in first+second)==622
    assert Counter(x)=={0:105,1:37,2:31} and sum(x)==99
    print('Unique necessary joint population: 173 masks, 105 zero, 37 single, 31 doubled.')
    return x

def exterior_rows(s):
    h=[1 if at(s,i) else 8 for i in I]
    rows=signed([([1]*len(K),22)]+[(flags(1<<i),h[i]) for i in I])
    for i,j in combinations(I,2):
        v=min(h[i],h[j],U[i][j])
        r=flags(1<<i|1<<j)
        rows.append((r,1 if v==1 else 4))
        if v==8:rows.append(([-y for y in r],-3))
    return rows

def external(x):
    good=[a for a,v in q.items() if a and (v==6 or a.bit_count()==4)]
    initial={join(a,b) for a in good for b in good if (a^b)&3==0}
    assert len(initial)==108
    removed=set()
    for s,w,delta in json.loads((base/'outside.json').read_text()):
        assert lower(exterior_rows(s),w,x)==delta>0
        assert orbit(s)<=initial
        removed.update(orbit(s))
    keep=initial-removed
    assert len(keep)==18 and keep=={m for m in initial if m.bit_count()==7}
    assert all(low(m).bit_count()==high(m).bit_count()==4 for m in keep)
    print('Exterior singleton signatures:',len(initial),'->',len(keep))
    return sorted(keep)

def residual(keep):
    # Generate the forbidden four-overlap word by an integral label translation.
    h={s:[-5 if at(s,i) else 4 for i in I] for s in keep}
    p={s:lift(y) for s,y in h.items()}
    assert all(mv(H,p[s])==h[s] for s in keep)
    d={s:22-dot(p[s],h[s]) for s in keep}
    assert Counter(d.values())=={F(90,11):6,F(156,11):12}
    s=3642
    t=s^16383
    c=[-1,1,-1,0,0,1,0,0,-1,0,0,1,0,0]
    assert dot(c,c)==6 and sum(c)==0
    assert sum(abs(i) for i in c[:8])==4
    assert sum(abs(c[i]) for i in (0,1,8,9,10,11,12,13))==4
    assert [a+b for a,b in zip(h[s],mv(H,c))]==h[t]
    assert 2*dot(c,h[s])+dot(c,mv(H,c))==0
    assert 22+dot(c,h[s])==-5
    assert orbit(s)=={v for v in keep if d[v]==F(90,11)}
    rest=set(keep)-orbit(s)
    assert rest==orbit(3670)
    assert all(at(v,i)+at(v,j)==1 for v in rest
               for i,j in ((0,1),(2,5),(3,6),(4,7),(8,11),(9,12),(10,13)))
    # Repetitions of signatures are allowed. Each pair of distinct labels
    # has a positive definite residual Gram, even without checking feasibility.
    gaps=[d[u]*d[v]-(j-dot(h[u],p[v]))**2
          for u,v,j in product(rest,rest,(-5,4))]
    print('Remaining signatures:',len(rest),'minimum residual determinant:',min(gaps))
    assert min(gaps)>0

if __name__=='__main__':
    x=population()
    residual(external(x))
    print('PASS')
