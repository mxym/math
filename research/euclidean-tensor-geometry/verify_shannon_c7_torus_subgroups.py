"""Direct finite group packings of side-2/7 cubes in T^d, d<=5. Python 3.9+.

python3 verify_shannon_c7_torus_subgroups.py --jobs 4
No third-party modules. Optional --range A B selects orders for a partial replay.
"""
from argparse import ArgumentParser
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations_with_replacement, permutations, product
from math import gcd, lcm, prod
from collections import Counter

def check(v,m):
    if not v:raise ValueError(m)
def band_bounds(delta):
    p,q=delta;ub=[1]
    for _ in range(5):ub.append(ub[-1]*q//p)
    return ub
DELTA=(2,7);PEAK=(54,191)
H=band_bounds(DELTA)
WIN=(1,3,10,31,105,343)
def partitions(e,lo=1):
    if e==0:yield [];return
    for j in range(lo,e+1):
        for rest in partitions(e-j,j):yield [j]+rest
def groups(n):
    q=n;f=[];p=2
    while p<=q:
        e=0
        while q%p==0:q//=p;e+=1
        if e:f.append((p,e))
        p+=1
    for parts in product(*(partitions(e)for p,e in f)):
        r=max(map(len,parts))
        rows=[[1]*(r-len(z))+[p**v for v in z]for z,(p,e)in zip(parts,f)]
        yield tuple(prod(col)for col in zip(*rows))

def cover(task):
    d,n,ds,delta=task;p0,q0=delta;bounds=band_bounds(delta)
    check(d in (3,4,5)and prod(ds)==n and all(y%x==0 for x,y in zip(ds,ds[1:])),'invariant factors')
    if len(ds)>d:return 0
    L=lcm(*ds)
    def norm(a):
        a=tuple(a);return min(a,tuple(-x%h for x,h in zip(a,ds)))
    reps=[a for a in product(*(range(h)for h in ds))if any(a)and a==norm(a)]
    def order(a):return lcm(*(h//gcd(x,h)for x,h in zip(a,ds)))
    # A band of ceil(delta*e) adjacent character levels spans strictly less than delta.
    # All its points must be separated by a remaining coordinate.
    A=[a for a in reps if n*((p0*order(a)+q0-1)//q0)<=bounds[d-1]*order(a)]
    if not A:return 0
    def value(a,b):return sum((L//h)*x*y for x,y,h in zip(a,b,ds))%L
    def mask(a):
        return sum(1<<j for j,b in enumerate(reps)if q0*min((v:=value(a,b)),L-v)>=p0*L)
    M=[mask(a)for a in A];na=len(A);ix={a:i for i,a in enumerate(A)}
    # Verified elementary automorphisms of the character group. Full generation is unnecessary.
    U=[[v for v in range(1,h)if gcd(v,h)==1]for h in ds]
    def orbit(start):
        Q=[start];out={start}
        for a in Q:
            def add(w):
                u=norm(w);check(u in ix,'orbit respects band bound')
                if u not in out:Q.append(u);out.add(u)
            for i,h in enumerate(ds):
                for k in U[i]:
                    w=list(a);w[i]=k*a[i]%h;add(w)
                for j,g in enumerate(ds):
                    if i==j:continue
                    v=h//gcd(h,g);w=list(a);w[i]=(w[i]+v*w[j])%h;add(w)
        return sorted(ix[x]for x in out)
    unseen=set(range(na));orbits=[]
    while unseen:
        oc=orbit(A[min(unseen)]);check(set(oc)<=unseen,'orbit partition');unseen-=set(oc);orbits.append(oc)
    orbits.sort(key=lambda c:(-len(c),c[0]))
    # Last two coordinates are an unordered pair. Bit P on row t means that pair separates t.
    pairs=list(combinations_with_replacement(range(na),2));nb=len(pairs);per=[bytearray((nb+7)//8)for _ in A]
    for z,(i,j)in enumerate(pairs):
        h=1<<(z%8);per[i][z//8]|=h;per[j][z//8]|=h
    per=[int.from_bytes(b,'little')for b in per];P=[]
    for t in range(len(reps)):
        z=0
        for i,m in enumerate(M):
            if (m>>t)&1:z|=per[i]
        P.append(z)
    universe=(1<<len(reps))-1;allpairs=(1<<nb)-1;tests=0
    for k,oc in enumerate(orbits):
        f=oc[0];remaining=[v for c in orbits[k:]for v in c]
        if d==3:prefixes=((),)
        elif d==4:prefixes=((i,)for i in remaining)
        else:prefixes=combinations_with_replacement(remaining,2)
        for pre in prefixes:
            missing=universe&~M[f]
            for i in pre:missing&=~M[i]
            candidates=allpairs;tests+=1
            while missing and candidates:
                b=missing&-missing;candidates&=P[b.bit_length()-1];missing-=b
            if candidates:
                i,j=pairs[(candidates&-candidates).bit_length()-1];w=(f,*pre,i,j)
                ck=0
                for a in w:ck|=M[a]
                check(ck==universe and len(w)==d,'reconstructed cover')
                raise ValueError('unexpected packing '+str((d,n,ds,[A[a]for a in w])))
    return tests

def cyclic_equal(d,n):
    A=list(range(n//2+1));U=[u for u in range(1,n)if gcd(u,n)==1];W=range(1,n//2+1);full=(1<<len(W))-1
    M=[sum(1<<i for i,t in enumerate(W)if 7*min(a*t%n,(-a*t)%n)>=2*n)for a in A]
    counts=Counter()
    for rows in combinations_with_replacement(A,d):
        mask=0
        for a in rows:mask|=M[a]
        if mask==full:
            can=min(tuple(sorted(min(a*u%n,(-a*u)%n)for a in rows))for u in U)
            counts[can]+=1
    return counts
def rank_three_equal():
    p=7;I=[(1,0,0),(0,1,0),(0,0,1)]
    norm=lambda a:min(tuple(a),tuple(-x%7 for x in a))
    A=[v for v in product(range(7),repeat=3)if v==norm(v)]
    V=[v for v in product((0,1,6),repeat=3)if any(v)and v==norm(v)]
    dot=lambda x,y:sum(a*b for a,b in zip(x,y))%7
    C={a:sum(1<<i for i,v in enumerate(V)if dot(a,v)not in (0,1,6))for a in A}
    good={(a,b)for a,b in combinations_with_replacement(A,2)if (C[a]|C[b])==(1<<len(V))-1}
    def inverse_columns(rows):
        X=[list(u)+list(v)for u,v in zip(rows,I)]
        for j in range(3):
            h=next((i for i in range(j,3)if X[i][j]),None)
            if h is None:return
            X[j],X[h]=X[h],X[j];u=pow(X[j][j],-1,7);X[j]=[a*u%7 for a in X[j]]
            for i in range(3):
                if i!=j:
                    u=X[i][j];X[i]=[(a-u*b)%7 for a,b in zip(X[i],X[j])]
        return list(zip(*(w[3:]for w in X)))
    rep=((1,1,3),(2,4,1));orbit=set();R=I+list(rep)
    for p in permutations(range(5),3):
        cols=inverse_columns([R[i]for i in p])
        if cols is None:continue
        T=[tuple(dot(a,c)for c in cols)for i,a in enumerate(R)if i not in p]
        for e in product((1,-1),repeat=3):
            orbit.add(tuple(sorted(norm(tuple(x*y%7 for x,y in zip(a,e)))for a in T)))
    check(len(V)==13 and len(good)==240 and good==orbit,'unique order-343 class')
    old=tuple(sorted(norm(a)for a in ((2,2,2),(2,4,6))))
    check(old in orbit,'Baumert et al., Theorem 7 representative')
def cyclic_382_peak():
 n,k=382,108
 A=range(n//2+1);W=range(1,n//2+1);V=[sum(1<<i for i,t in enumerate(W)if min(a*t%n,(-a*t)%n)>=k)for a in A]
 univ=(1<<len(W))-1;pairs=list(combinations_with_replacement(A,2));li=len(pairs);le=(li+7)//8
 B=[bytearray(le)for _ in A]
 for h,(a,b)in enumerate(pairs):
  B[a][h//8]|=1<<(h%8);B[b][h//8]|=1<<(h%8)
 B=[int.from_bytes(z,'little')for z in B];P=[]
 for t in range(len(W)):
  v=0
  for j,a in enumerate(A):
   if V[a]>>t&1:v|=B[j]
  P.append(v)
 units=[u for u in range(1,n)if gcd(u,n)==1]
 # Orbit under cyclic-domain units is determined by gcd(a,n); zero may occur among the other rows.
 used=sorted({gcd(a,n)for a in A if a});fixed=[g for g in used if g<=n//2]
 raw=set();ops=0;allp=(1<<li)-1
 for f in fixed:
  for a,b in pairs:
   x=univ&~(V[f]|V[a]|V[b]);z=allp
   while x and z:
    w=x&-x;z&=P[w.bit_length()-1];x-=w
   while z:
    w=z&-z;u,v=pairs[w.bit_length()-1];rows=tuple(sorted((f,a,b,u,v)));raw.add(rows);z-=w;ops+=1
 def canonical(q):
  return min(tuple(sorted(min(x*t%n,(-x*t)%n)for x in q))for t in units)
 cls=sorted(set(map(canonical,raw)))
 check(len(raw)==1 and cls==[(1,7,39,49,109)],"unique optimal cyclic 382-word shape")
 ref=(1,7,49,pow(7,3,n),pow(7,4,n))
 check(canonical(ref)==cls[0] and min(max(min(a*t%n,(-a*t)%n)for a in ref)for t in range(1,n))==108,"old 382-word minimum")


def main():
    ap=ArgumentParser();ap.add_argument('--jobs',type=int,default=1);ap.add_argument('--range',nargs=2,type=int)
    args=ap.parse_args();q=args.range or (0,10**6);tasks=[]
    check(H==[1,3,10,35,122,427]and band_bounds(PEAK)==[1,3,10,35,123,435],'arc cutoffs')
    for d in (3,4):
        for n in range(WIN[d]+1,H[d]+1):
            tasks.extend((d,n,ds,DELTA)for ds in groups(n))
    # All orders above 343 are tested at the LOWER threshold. The successful cyclic order is treated separately.
    for n in range(344,band_bounds(PEAK)[5]+1):
        if n!=382:tasks.extend((5,n,ds,PEAK)for ds in groups(n))
    check(list(groups(382))==[(382,)],'382 is squarefree')
    tasks.extend((5,343,ds,DELTA)for ds in groups(343)if ds!=(7,7,7))
    check(sum(d==5 and n>343 for d,n,ds,delta in tasks)==193,'scope of 5D enumeration')
    tests=[t for t in tasks if q[0]<=t[1]<=q[1]]
    check(args.jobs>=1,'workers')
    if args.jobs==1:res=list(map(cover,tests))
    else:
        with ProcessPoolExecutor(max_workers=args.jobs)as pool:res=list(pool.map(cover,tests))
    print('negative group types',len(tests),'orbit-prefix tests',sum(res))
    checks=[{(1,):1},{(1,3):1},{(1,3,9):15},{(1,3,10,30):24,(1,3,10,31):24}]
    for d,z in enumerate(checks,1):check(cyclic_equal(d,WIN[d])==z,'cyclic equality '+str(d))
    rank_three_equal();cyclic_382_peak()
    print('equality: 1,1,1,2,1 classes; 240 normalized pairs in the 343 orbit; unique 382 seed')
    if len(tests)==len(tasks):print('PASS: full torus-subgroup maxima 3,10,31,105,343; above 343 points the sharp 5D distance is 54/191')
    else:print('PARTIAL: only orders',q,'tested')
if __name__=='__main__':main()
