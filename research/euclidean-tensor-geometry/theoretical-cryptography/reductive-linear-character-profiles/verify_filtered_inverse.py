from itertools import product, combinations
from random import Random


def rho(p,e,i):
    return min(p*i,i+e)


def iterate(p,e,i,j):
    for _ in range(j):
        i=rho(p,e,i)
    return i


def count_query(p,e,f,rel,lim,a):
    e_star=p*e//(p-1)
    indices=[i for i in range(1,e_star) if i%p]
    layers=indices*f+[e_star]
    caps=[]
    for i in layers:
        c=0
        while c<a and i<lim:
            i=rho(p,e,i)
            c+=1
        caps.append(c)
    Mod=[p**c for c in caps]
    known_base=p**sum(caps)
    relation={i:p**b for i,b in rel}
    vectors=[relation.pop(i,0)%m for i,m in zip(layers,Mod)]
    assert not relation
    # Compute the order of this element in the *actual* product of
    # cyclic groups, rather than use a corner formula.
    order=1
    while any(vectors):
        vectors=[p*v%m for v,m in zip(vectors,Mod)]
        order*=p
    return known_base//order


def base_power(p,e,f,lim,a):
    e_star=p*e//(p-1)
    score=0
    for j in range(a):
        low,high=0,e_star
        while high-low>1:
            middle=(high+low)//2
            if iterate(p,e,middle,j)<lim:
                low=middle
            else:
                high=middle
        score+=f*(low-low//p)
        score+=int(iterate(p,e,e_star,j)<lim)
    return p**score


def exponent(p,k):
    ans=0
    while k%p==0:
        ans+=1;k//=p
    assert k>=1
    return ans


def inverse(p,e,f,query):
    es=p*e//(p-1)
    B=exponent(p,es)
    L=es+e*B+1
    marks=[]
    prev=L+1
    calls=0
    for a in range(1,B+2):
        left,right=0,L+1
        while right-left>1:
            m=(left+right)//2
            calls+=1
            if query(m,a)<base_power(p,e,f,m,a):
                right=m
            else:
                left=m
        if right < prev:
            matches=[i for i in range(1,es+1) if iterate(p,e,i,a-1)==right-1]
            assert len(matches)==1
            marks.append((matches[0],a-1))
        prev=right
    return sorted(marks),calls


def relations(p,e):
    es=p*e//(p-1)
    B=exponent(p,es)
    i0=es//p**B
    iset=[i for i in range(i0+1,es) if i%p]+[es]
    q=[]
    def next(i,h,b,path):
        q.append(path)
        for k in range(1,b):
            for z in iset:
                inz=iterate(p,e,z,k)
                if z>i and inz>h:
                    next(z,inz,k,path+[(z,k)])
    next(i0,es,B,[(i0,B)])
    return q


def jump_identification():
    n=calls=0
    examples=[]
    rng=Random(75)
    for p, es in [(2,(1,2,3,4,6,8,12,16,18,24,32,64)),
                  (3,(2,4,6,8,12,18,24,36,54)),
                  (5,(4,8,12,20,24,40,100))]:
        for e in es:
            rs=relations(p,e)
            if len(rs)>42:
                rs=rng.sample(rs,42)
            for f,r in product((1,2,4),rs):
                got,k=inverse(p,e,f,lambda L,a:count_query(p,e,f,r,L,a))
                assert r==got
                n+=1;calls+=k
            # Include genuinely multi-corner patterns in the replay.
            examples.append(max(map(len,rs)))
    assert max(examples)>=4
    return n,calls,max(examples)


def mixed(p,q,a,l):
    if p==2 and l>a+1:
        return 2*q**a
    return q**min(a,l-1)


def combined_signs():
    n=0
    for p,f in [(2,1),(2,2),(2,3),(3,1),(3,2),(5,1),(7,2)]:
        q=p**f
        for vals in combinations(range(1,9),3):
            a=min(vals)
            for l in range(1,22):
                A=B=1
                for b in vals:
                    A*=mixed(p,q,b,l)
                    B*=q**(l-(l+p**b-1)//p**b)
                if p!=2 or q>2:
                    predicted=0 if l<a+2 else 1
                    if p==2 and a==1 and l==3:
                        predicted=-1
                elif a==1:
                    predicted=-1 if l==3 else 1 if l>=6 else 0
                else:
                    predicted=int(l >= (6 if a==2 else a+3))
                assert ((B>A)-(B<A))==predicted
                n+=1
    return n


def projective_rank_two(ell, split):
    m=1<<ell
    def add(x,y):
        return x^y if split else (x+y)%m
    def neg(x):
        return x if split else -x%m
    def ring(x,y):
        if not split:
            return x*y % m
        z=0
        while x:
            if x&1:
                z^=y
            x>>=1;y<<=1
        return z%m
    unit=(1,0,0,1)
    units=list(range(1,m,2))
    invu={u:next(v for v in units if ring(u,v)==1) for u in units}
    def normalize(x):
        u=next(v for v in x if v&1)
        return tuple(ring(v,invu[u]) for v in x)
    def mul(x,y):
        return normalize(tuple(add(ring(x[2*i],y[j]),ring(x[2*i+1],y[2+j]))
                        for i in range(2) for j in range(2)))
    def inv(x):
        a,b,c,d=x
        return normalize((d,neg(b),neg(c),a))
    def cc(x,y):
        return mul(mul(mul(x,y),inv(x)),inv(y))
    def close(gen):
        result={unit};todo=[unit]
        while todo:
            x=todo.pop()
            for y in gen:
                z=mul(x,y)
                if z not in result:
                    result.add(z);todo.append(z)
        return result
    generators={(1,1<<j,0,1) for j in range(ell)} | {(1,0,1<<j,1) for j in range(ell)}
    generators|={normalize((u,0,0,1)) for u in units}
    whole=close(generators)
    direct={normalize(A) for A in product(range(m),repeat=4)
            if add(ring(A[0],A[3]),neg(ring(A[1],A[2])))&1}
    assert whole==direct
    seed={cc(x,y) for x,y in product(generators,repeat=2)}
    seed={mul(mul(x,y),inv(x)) for x,y in product(whole,seed)}
    dg=close(seed)
    assert len(whole)//len(dg)==2*sum(ring(u,u)==1 for u in units)
    return len(whole),len(dg),len(whole)//len(dg)


print("filtered-relation recoveries / threshold queries / largest corner count:", jump_identification())
print("mixed/equal combined coroot-sign cases:", combined_signs())
print("PGL2 over q=2, mixed/split length 1..3 (order/derived/linear):",
      [[projective_rank_two(l,s) for l in range(1,4)] for s in (False,True)])
