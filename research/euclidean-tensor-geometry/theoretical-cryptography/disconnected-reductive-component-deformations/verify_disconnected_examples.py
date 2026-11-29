from itertools import product


def scalar_ops(split):
    if not split:
        return (lambda a, b: (a+b) % 4, lambda a, b: a*b % 4, lambda a: -a % 4)
    def mul(a, b):
        x, y = a & 1, b & 1
        return (x*y) | (2*((x*(b >> 1)+(a >> 1)*y) & 1))
    return (lambda a, b: a ^ b, mul, lambda a: a)


def conjugate(mul, x, y, inverses):
    return mul(mul(x, y), inverses[x])


def comm(mul, x, y, inverses):
    return mul(conjugate(mul, x, y, inverses), inverses[y])


def generated(mul, unit, generators):
    known, todo = {unit}, [unit]
    while todo:
        x = todo.pop()
        for g in generators:
            z = mul(x, g)
            if z not in known:
                known.add(z)
                todo.append(z)
    return known


def first_example(split):
    add, ps, neg = scalar_ops(split)
    one = (1, 0, 0, 1)
    def mm(x, y):
        return tuple(add(ps(x[2*i], y[j]), ps(x[2*i+1], y[2+j]))
                     for i in range(2) for j in range(2))
    def det(x):
        return add(ps(x[0], x[3]), neg(ps(x[1], x[2])))
    def rho(x):
        return x[0], neg(x[1]), neg(x[2]), x[3]
    def mul(x, y):
        a, t = x
        b, u = y
        return mm(a, rho(b) if t else b), t ^ u
    def invmat(x):
        a, b, c, d = x
        return d, neg(b), neg(c), a
    elems = [(x, d) for x in product(range(4), repeat=4) if det(x)==1 for d in range(2)]
    unit = (one, 0)
    inverses = {x: ((rho(invmat(x[0])) if x[1] else invmat(x[0])), x[1]) for x in elems}
    assert all(mul(x, inverses[x]) == unit == mul(inverses[x], x) for x in elems)
    derived = generated(mul, unit, {comm(mul, x, y, inverses) for x, y in product(elems, repeat=2)})
    def residue(x):
        return (tuple(t&1 for t in x[0]), x[1])
    kernel = [x for x in elems if residue(x) == unit]
    def vec(x):
        a, b, c, d = x[0]
        assert a == d
        return a>>1, b>>1, c>>1
    def value(chi, x):
        return sum(a*b for a,b in zip(chi,vec(x))) % 2
    all_chars = list(product(range(2), repeat=3))
    invariant = [ch for ch in all_chars if all(value(ch,conjugate(mul,x,z,inverses))==value(ch,z)
                                              for x,z in product(elems,kernel))]
    extend = [ch for ch in invariant if all(value(ch,z)==0 for z in set(derived).intersection(kernel))]
    assert invariant == [(0,0,0), (1,1,1)]
    s, n = (one,1), ((0,1,neg(1),0),0)
    assert comm(mul,s,n,inverses) == ((neg(1),0,0,neg(1)),0)
    assert len(extend)==(2 if split else 1)
    assert len(elems)//len(derived) == 4*len(extend)
    return len(elems),len(derived),len(extend),len(elems)//len(derived)


def central_example(p):
    modulus = p*p
    units = [a for a in range(1,modulus) if a%p]
    comps = list(product(range(p), repeat=2))
    elems = [(a,i,j) for a in units for i,j in comps]
    def mul(x, y):
        a,i,j=x; b,k,l=y
        return (a*b*pow(1+p,i*l,modulus))%modulus, (i+k)%p, (j+l)%p
    def inv(x):
        a,i,j=x
        return pow(a*pow(1+p,i*(-j%p),modulus),-1,modulus), -i%p, -j%p
    identity=(1,0,0)
    all_k={(1+p*j,0,0) for j in range(p)}
    # Both connected coordinates are central. Component commutators therefore
    # suffice and can be computed on every pair of component representatives.
    reps=[(1,*d) for d in comps]
    inverses={x:inv(x) for x in reps}
    assert all(mul(x,inverses[x])==identity and mul(inverses[x],x)==identity for x in reps)
    found={comm(mul,x,y,inverses) for x,y in product(reps,repeat=2)}
    assert found == all_k == generated(mul,identity,found)
    assert len(elems)//len(found)==p*p*(p-1)
    return len(elems),len(found),len(elems)//len(found)


def normalizer_example():
    lines=[]
    for split in (False,True):
        _,mul,neg=scalar_ops(split)
        units=(1,3)
        elems=list(product(units,range(2)))
        def times(x,y):
            a,u=x; b,v=y
            return mul(mul(a,pow_unit(b,-1 if u else 1,mul)),neg(1) if u and v else 1),u^v
        orders=[]
        for x in elems:
            acc=x; n=1
            while acc!=(1,0):
                acc,n=times(acc,x),n+1
            orders.append(n)
        assert all(times(x,y)==times(y,x) for x,y in product(elems,repeat=2))
        lines.append(tuple(sorted(orders)))
    assert lines==[(1,2,4,4),(1,2,2,2)]
    return lines


def pow_unit(x,e,mul):
    if e==1:
        return x
    return next(y for y in (1,3) if mul(x,y)==1)


assert first_example(False)==(96,24,1,4)
assert first_example(True)==(96,12,2,8)
print("SL2 component actions, order/derived/extendible invariants/linear:",first_example(False),first_example(True))
print("central torus twists, order/derived/linear:",[central_example(p) for p in (2,3,5,7)])
print("torus normalizer element orders, mixed/split:",normalizer_example())
