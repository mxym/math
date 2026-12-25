"""Independent exact witness replay; build the two optional necessary filters from source."""
from pathlib import Path
from itertools import combinations, product
from collections import Counter, defaultdict
from math import isqrt
from subprocess import run
from tempfile import TemporaryDirectory
base=Path(__file__).resolve().parent
def energy(k,s):
    q,r=divmod(s,k)
    return (k-r)*q*q+r*(q+1)**2
def missing(a,n):
    s=(a+4)//9
    n+=99*s*s-22*a*s
    a=abs(a-9*s)
    return n < (0,23,28,33,46)[a] or (a,n) in {(0,24),(1,25),(1,27),(3,35),(3,37)} or a==0 and 0<n<22
def legal(a,n,u):
    if u*u+energy(98,-11*a-u)>n:return False
    if (a,n)==(1,23) and u not in (-1,0,1,3):return False
    if (a,n)==(3,33) and u not in (-1,0):return False
    if (a,n) in ((2,28),(2,30),(2,34)) and abs(u)>1:return False
    if (a,n) in ((3,39),(4,46)) and u not in (-2,-1,0,1):return False
    return all(not missing(a+e,n+23+2*e*(7*u+2*a)) for e in (-1,1))
def contradiction(row,wit):
    m,alpha,*b=row
    idx,n,*u=wit;t=u[:m];v=u[m:2*m];k,c,l=u[2*m:]
    T,V=sum(t),sum(v);L=T+V;a0=2*L+c;a=a0-9*l;e=1 if a>=0 else -1
    dot=sum(t[i]*b[i*m+j]*v[j] for i in range(m) for j in range(m))
    assert n==8*L*L+28*sum(i*i for i in t+v)-14*dot+23*c*c+8*c*L-22*a0*l+99*l*l+26*k*k+28*k*(T-V)
    if missing(a,n):return True
    a=abs(a)
    R=[sum(b[i*m+j] for j in range(m)) for i in range(m)]
    S=[sum(b[i*m+j] for i in range(m)) for j in range(m)]
    xx=[4*t[i]-sum(b[i*m+j]*v[j] for j in range(m))+2*(k+l) for i in range(m)]
    yy=[4*v[j]-sum(b[i*m+j]*t[i] for i in range(m))+2*(-k+l) for j in range(m)]
    pp=4*T-10*V+13*(k+l); qq=4*V-10*T+13*(-k+l)
    fx=3*c+l; near=-4*L-14*c+14*l
    if not legal(a,n,e*fx):return True
    energy0=fx**2+energy(13-2*m,pp-sum(xx))+energy(13-2*m,qq-sum(yy))
    bounds=[w for w in range(-isqrt(n),isqrt(n)+1) if legal(a,n,w)]
    for s in xx+yy:
        ppair=[i*i+j*j for i,j in product(bounds,repeat=2) if i+j==e*s and
            not ((a,n)==(1,23) and (i==3 and j!=-1 or j==3 and i!=-1 or i==j==1)) and
            not ((a,n)==(2,28) and i==j==1)]
        if not ppair:return True
        energy0+=min(ppair)
    outside=-11*a*e-pp-qq-fx
    if energy0+energy(14,near)+energy(58,outside-near)>n:return True
    low=-sum(i*j for i,j in zip(t,R))-sum(i*j for i,j in zip(v,S))-2*c+30*l
    return m==4 and energy0+energy(30,low)+energy(42,outside-low)>n
def canon(r):
    from itertools import permutations
    m,a,*b=r
    M=[b[j*m:(j+1)*m] for j in range(m)]
    return min(tuple(sorted(tuple(row[i] for i in p) for row in M)) for p in permutations(range(m)))
with TemporaryDirectory() as td:
    d=Path(td)
    for name in ['matchingmacro','macrofield','macrorect']:
        run(['g++','-std=c++17','-O2',str(base/(name+'.cpp')),'-o',str(d/name)],check=True)
    out=run([d/'matchingmacro'],capture_output=True,check=True)
    raw=out.stdout; mother=[list(map(int,line.split())) for line in raw.splitlines()]
    assert Counter(r[0] for r in mother)=={1:3,2:21,3:244,4:4281}
    assert len({canon(r) for r in mother})==4549
    witnesses=[list(map(int,x.split())) for x in (base/'excluded.txt').read_text().splitlines()]
    excluded=set()
    for w in witnesses:
        assert w[0] not in excluded and contradiction(mother[w[0]],w),w
        excluded.add(w[0])
    assert len(excluded)==1857
    expect=[(i,*r) for i,r in enumerate(mother) if i not in excluded]
    actual=run([d/'macrofield'],input=raw,capture_output=True,check=True).stdout
    assert [tuple(map(int,x.split())) for x in actual.splitlines()]==expect
    assert Counter(x[1] for x in expect)=={1:3,2:21,3:208,4:2460}
    print('Exact genuine-field witnesses: 4549 - 1857 = 2692; by m: 3,21,208,2460.')
    stat=run([d/'macrorect'],input=actual,capture_output=True,check=True).stdout
    hist=defaultdict(lambda:[0,0,0,0])
    for line in stat.splitlines():
        key,n,p,a=map(int,line.split()); row=hist[key//625];row[0]+=n;row[1]+=p;row[2]+=1;row[3]+=(p>0)
    assert dict(hist)=={1:[27,25,9,9],2:[1701,1087,36,36],3:[130000,55798,64,64],4:[9763740,2328842,81,81]}
    print('Placed tag tests (tested, retained, histograms, nonempty histograms):',dict(hist))
    print('PASS; not a complete exclusion.')
