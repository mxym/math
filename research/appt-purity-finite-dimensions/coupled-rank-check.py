"""Exact matrix, polynomial and coverage checks for ranks 4, 7 and 8. Python 3.10+."""
from fractions import Fraction as Q
from functools import lru_cache
from math import lcm
from pathlib import Path
from runpy import run_path

here = Path(__file__).parent
five = run_path(str(here / "rank-five-check.py"))
rank, row, check = (five[k] for k in ("rank", "row", "check"))
x, X, H, Poly = (row[k] for k in ("x", "X", "H", "Poly"))
weights = row["base"]["weights"]
caps = sorted(five["caps"].items())
switch = Q("1.7156")
products = [(0,1),(0,3),(0,4),(1,3),(2,3),(2,4),(3,6),(1,4),(0,2),(0,5)]


def constants(k):
    if k == 4:
        return tuple(map(Q,(".3136",".28",".56",".865",".136",".10685","6.05","2.171")))
    ell, p, kap, t, a, r, bound = map(Q, {
        7: ("3.0861301",".5832237",".85",".139",".1157","6","3.087"),
        8: ("3.3234042",".5875004",".844",".143",".1195","5.89","3.324")
    }[k])
    return ell**2/(4*k), ell/(2*k), p, kap, t, a, r, bound


def trace_end(k, v, end):
    c, alpha, _, _, t, *_ = constants(k)
    check(0 < end <= t)
    if end < t:
        for z in (end,t):
            check(2*z-(1+v*v)*z*z > 1-c-(c+alpha)**2/(1-c))


def concentration(k):
    c, alpha, p, kap, t, a, r, bound = constants(k)
    if k == 4:
        check(c == p*p and alpha == p/2 and Q(".444")*(1+4*c) > 1)
        A,B,D = map(Q,(".34",".326",".008"))
        check(A+2*B+D == 1)
        values = [(A*B,".16534"),(B*B,".15975"),(A*D,".00796")]
        for z,w in values:
            check(z**9 > Q(w)**11)
        check(alpha**18 < Q(".12456")**11)
        check(sum(Q(w) for _,w in values)+Q(".16534") > 4*Q(".12456"))
        check(Q(".444") < (1-t)**2*Q(".625"))
        check(Q(".444") < (1-t)*Q(".52"))
        check(min(Q("1.60")**2*Q(".82")**2-Q("1.42"),
                  Q("1.60")**2-Q("1.85"),2*Q("1.60")**2*Q(".82")-4) > 0)
        for G in rank["graphs"]["partitions"](k):
            rank["graphs"]["positive_pivots"](G,bound)
        trace_end(k,Q("1.60"),a)
        rank["pre"]["compare"](p,Q("1.60"),a,bound,r)
        m,v = Q(".88"),Q("2.28")
        check(m*(1-Q(".52")) > Q(".36"))
        check((1-Q(".19")*t)**2*2*m*m/(1+m)**2 > 1-2*c)
        d = 1-2*(c-v*v*t*t)/(1-t)**2
        check(d < m*m/(1+m*m))
        return mass_bound(c,alpha,kap,t,v,Q(".282"),bound,d,Q(".91"))
    check(0 < p and p*p < c and Q(".424")*(1+4*c) > 1)
    check(Q(".424") < (1-t)**2*Q(".58"))
    check(2*Q(".424") < 1-t)
    for G in rank["graphs"]["partitions"](k):
        rank["graphs"]["positive_pivots"](G,bound)
        if G != {7:(1,2,4),8:(1,3,4)}[k]:
            rank["graphs"]["positive_pivots"](G,2*k*alpha)
    trace_end(k,Q("1.60"),a)
    rank["pre"]["compare"](p,Q("1.60"),a,bound,r)
    for v,m in [("2.50",".88"),("2.28",".75"),("2.23",".75")]:
        v,m = Q(v),Q(m)
        d = 1-2*(c-v*v*t*t)/(1-t)**2
        check(d < 2*m*m/(1+m)**2)
    check(d < Q(".36") == m*m/(1+m*m))
    return mass_bound(c,alpha,kap,t,v,Q(".3128"),bound,d,Q(".89"))


def mass_bound(c,alpha,kap,t,v,b,bound,d,s0):
    boxes = rank["omitted"](Q(0),t,v,b,c=c,alpha=alpha,kap=kap)
    check((1-2*b*b)/(1+bound) > Q(".14"))
    check((1-d)/2-b*b > Q(1,8))
    check(s0 > Q(".5") and s0*(1-s0) > b*b)
    return boxes


def basis(n):
    return [tuple(int(i == j) for j in range(n)) for i in range(n)]


def linear(*terms):
    """Linear combination, allowing polynomial coefficients."""
    return tuple(sum(a*v[i] for a,v in terms) for i in range(len(terms[0][1])))


def quadratic(n, terms):
    """Twice the symmetric matrix of the sum of the products."""
    mat = [[0]*n for _ in range(n)]
    for a,v,w in terms:
        if a:
            for i,r in enumerate(v):
                if r:
                    for j,s in enumerate(w):
                        if s:
                            mat[i][j] += a*r*s
    return [[mat[i][j]+mat[j][i] for j in range(n)] for i in range(n)]


def positive(matrix):
    """Fraction-free symmetric elimination on an integer matrix."""
    a = matrix
    last = 1
    while a:
        p = a[0][0]
        check(p > 0)
        a = [[(p*a[i][j]-a[i][0]*a[0][j])//last
              for j in range(1,len(a))] for i in range(1,len(a))]
        last = p


@lru_cache(None)
def substitution(lo,hi):
    d = lcm(lo.denominator,hi.denominator)
    return [weights(9,i,int(lo*d),int(hi*d),d) for i in range(10)]


def polynomial_positive(mat,lo,hi):
    """All ten homogeneous coefficient matrices must be positive definite."""
    n = len(mat)
    W = substitution(lo,hi)
    den = lcm(*(v.denominator for r in mat for f in r if f for v in f.values()))
    coeffs = [[[0]*n for _ in range(n)] for _ in range(10)]
    for i,r in enumerate(mat):
        for j in range(i+1):
            if not r[j]:
                continue
            for (a,b),v in r[j].items():
                check(0 <= a <= 9 and b == 0)
                value = v.numerator*(den//v.denominator)
                for s,matrix in enumerate(coeffs):
                    matrix[i][j] += value*W[a][s]
                    matrix[j][i] = matrix[i][j]
    for matrix in coeffs:
        positive(matrix)


def beta_test():
    top = 1/(1+switch**2)
    bottom = 1/(1+Q("3.39")**2)
    beta = lambda h: (Q(".06")+Q(".82")*h)*(1-h)
    check(beta(Q(".5")) > Q(".2") > beta(top) >= Q(".19999"))
    check(Q(".08") < bottom < top < Q(".46"))
    check(beta(bottom) >= Q("1.44")*bottom)


def row_test(params, nu, args, high, max_mu, four):
    v0,v,_,m1,rmax,T,eta = params
    lo,hi,m,A,B,a1,b1,a2,b2,r0,r1,r2,j,*mul = args
    check(len(mul) == len(products))
    check((Q(".96") if four else 1) <= lo < hi <= 5 and min(a1,b1,a2,b2,r0,r1,r2,*mul) >= 0)
    hmax = min(high,m1*(1-nu)/(1-m1*nu))
    check(0 < m <= max_mu and m >= min(m1,hmax*(1+lo*lo)/(lo*lo)))
    k = a1+b1+a2+b2
    check(r1+r2 <= k and 2*r2 <= eta)
    check(r0+hi*hi/(1+hi*hi)*(r1+r2) <= k)
    # beta below is multiplied by H^2.
    if hi <= switch:
        beta = (Q(".19996") if four else Q(".19999"))*H*H
    elif lo >= Q("3.39"):
        beta = Q("1.44")*H
    else:
        check(switch <= lo < hi <= Q("3.39"))
        beta = (Q(".06")*H+Q(".82"))*X
    t,M,L,r,d,w = basis(6)
    b = linear((1,t),(-1,M))
    e = linear((1,M),(-1,L))
    g = linear((1,b),(H,e),(x,r))
    vlist = [linear((1,g),(-2*x,d)),d,b,linear((1,L),(-1,r)),
             linear((1,L),(-1,w)),r,w]
    # Clear H^2 times F. U accounts for one power of h.
    F = (2 if four else 4)+2*high*H
    U = H*F
    D = H*U
    C = Q(15,7)
    u = min(m,Q(".5"))
    C1,C2 = C+u/(1-u),(C-Q(".5"))*m/(1-u)
    det = (k-r0)*D-X*U*(r1+r2)
    z = [
        (F*beta,t,M),((4/rmax)*H*H-2*eta*U,d,d),
        (-k*D,L,L),(Q(".5")*k*D,r,r),
        (-2*k*D,d,d),(-k*D,e,e),
        (-4*r0*D-2*det,L,g),(-4*x*det,L,d),
        (-2*X*U*(r1*C/(1-m)+r2*C1),b,L),
        (-2*X*U*(r1*C*2*m/(1-m)+r2*C2),b,w),
        (j*D,L,L),(-j*D,r,r),(-j*D,w,w)
    ]
    for a,f,s in [(a1,b1,Q(".25")),(a2,b2,Q(".5"))]:
        Z = a*D+f*U
        z.extend([
            (-Z,g,g),(Z*x*H,r,e),(Z*s*x,g,r),
            (-Z*(s*s/2)*X,r,r),(-Z*(s/(1-s))*x,b,r),
            (Z*2*X*(1-m),d,d),(Z*H*H,e,e),
            (-f*X*U*Q(25,4),b,b)
        ])
    z += [(-q*D,vlist[i],vlist[l]) for q,(i,l) in zip(mul,products)]
    for y in (v0,v):
        scalar = (k*y*y-A)*D-(B+T*(y*y-v0*v0))*U
        polynomial_positive(quadratic(6,z+[(scalar,t,t)]),lo,hi)


def pieces(rows, params, high):
    """Affine lower bounds at the upper endpoint in y, including zero."""
    v0,v,_,_,_,T,_ = params
    last = Q(0)
    segments = []
    for lo,hi,_,a,b,*_ in reversed(rows):
        left,right = 1/(1+hi*hi),1/(1+lo*lo)
        right = min(high,right)
        check(last <= left < right <= high)
        if last < left:
            segments.append((last,left,0,0))
        b += T*(v*v-v0*v0)
        ends = [left,right]
        if b and left < -a/b < right:
            ends.insert(1,-a/b)
        for l,r in zip(ends,ends[1:]):
            if a+b*(l+r)/2 >= 0:
                segments.append((l,r,a,b))
            else:
                segments.append((l,r,0,0))
        last = right
    if last < high:
        segments.append((last,high,0,0))
    return segments


def lower_quadratic(coef, low, high, segments):
    a,b,d = coef
    check(0 <= low <= high <= segments[-1][1])
    for l,r,u,v in segments:
        s,t = max(low,l),min(high,r)
        if t < s:
            continue
        pts = [s,t]
        if d < 0 and s < (v-b)/(2*d) < t:
            pts.append((v-b)/(2*d))
        for z in pts:
            check(a+b*z+d*z*z <= u+v*z)


def graph_test(k, G, params, nu, segments, args):
    lo,hi,rho,L,J,B,*tail = args
    v0,v,m0,m,rmax,T,eta = params
    c,alpha,p,kap,tmax,*_ = constants(k)
    check(0 <= lo < hi <= tmax and 0 < rho <= rmax)
    check(0 <= J <= rho and B >= 0)
    check(0 <= L*rho*hi <= (1+rho)*(1-(1+rho)*hi))
    count = five["quartic"](lo,hi,v,rho,J,B,c=c,alpha=alpha,kap=kap)
    adj = rank["adjacency"](G)
    n = len(adj)
    high,s0 = (Q(".52"),Q(".91")) if k == 4 else (Q(".5"),Q(".89"))
    hmax = min(high,m*(1-nu)/(1-m*nu))
    start = max(m0,nu)
    limits = [(start/(1+start),hmax), (nu*(1-hmax),m/(1+m))]
    for i in range(2,n):
        limits.append((0,min(Q(1,i+1),m/(1+m),(1-2*nu/(1+nu))/(i-1))))
    coeffs = [tail[3*i:3*i+3] for i in range(n)]
    t,*u = basis(n+1)
    S = (0,)+(1,)*n
    # Nonnegative linear constraints, then their products with mass constraints.
    l = linear((1,S),(-s0,t))
    r = linear((1,t),(-1,S))
    xx = [l,r,u[-1]]
    xx += [linear((1,a),(-1,b)) for a,b in zip(u,u[1:])]
    xx += [linear((1,u[1]),(nu,u[0]),(-nu,t)),
           linear((1,u[0]),(m0,u[1]),(-m0,t)),
           linear((m,t),(-1,u[0]),(-m,u[1])),
           linear((high,t),(-1,u[0]))]
    cuts = [(x,t) for x in xx]+[(l,r)]+[(x,y) for x in xx[2:] for y in (l,r)]
    multipliers = tail[3*n:]
    check(len(multipliers) == len(cuts) and min(multipliers) >= 0)
    terms = [(-z,x,y) for z,(x,y) in zip(multipliers,cuts)]
    top = (v*v-p*p*(1+rho)**2)/rho+(rho-J)/2-L*p*p+B
    terms.append((-Q(".2")-top,t,t))
    for i,(a,b,d) in enumerate(coeffs):
        lower_quadratic((a,b,d),*limits[i],segments)
        terms.extend([(a,t,t),(b,t,u[i]),(d+(rho-J)/2,u[i],u[i])])
        for j in range(i):
            if adj[i][j]:
                terms.append((-(J+L),u[i],u[j]))
    mat = quadratic(n+1,terms)
    den = lcm(*(x.denominator for row in mat for x in row))
    positive([[int(den*x) for x in row] for row in mat])
    return count


def blocks(table):
    block = None
    for line in (here/table).read_text(encoding="ascii").splitlines():
        tag,*nums = line.split()
        nums = list(map(int,nums))
        if tag == "P":
            if block is not None:
                yield block
            block = ([Q(a,10**6) for a in nums],[],{})
        elif tag == "R":
            block[1].append([Q(a,10**9) for a in nums])
        else:
            check(tag == "G")
            k,j,*z = nums
            block[2].setdefault((k,j),[]).append([Q(a,10**8) for a in z])
    yield block


def run(four):
    beta_test()
    if four:
        ranks,limit,max_mu,high = (4,),Q("2.28"),Q(".88"),Q(".52")
        table = "rank-four-range-parameters.txt"
        check((Q(".06")+Q(".82")*high)*(1-high) >= Q(".2"))
    else:
        ranks,limit,max_mu,high = (7,8),Q("2.23"),Q(".75"),Q(".5")
        table = "ranks-seven-eight-parameters.txt"
    row["check_simple"](Q("1.60"),limit,Q(".037"))
    all_graphs = {(k,j):G for k in ranks
                  for j,G in enumerate(rank["graphs"]["partitions"](k))}
    check(len(all_graphs) == (2 if four else 11))
    omitted = sum(concentration(k) for k in ranks)
    print(f"OK: ranks {ranks}, omitted-square interval count {omitted}")
    coverage = {}
    np = nr = ng = nq = 0
    for params,rows,tests in blocks(table):
        v0,v,m0,m,rmax,T,eta = params
        check(Q("1.60") <= v0 < v <= limit)
        check(0 <= m0 < m <= max_mu and rmax > 0 and 0 <= T*rmax <= 1)
        if four:
            # h/[(h+b)(2h+b)] <= 1/[(3+2 sqrt(2)) b] < 1/3 for b=.52.
            check(Q(1,3) <= eta*rmax and 2*high*eta*rmax <= 1)
            check((3+2*Q("1.4"))*high > 3 and Q("1.4")**2 < 2)
        else:
            check(0 <= Q("1.5")*eta*rmax <= 1)
        nu = five["nu_min"](v0)
        coverage.setdefault((v0,v),[]).append((m0,m))
        np += 1
        for args in rows:
            row_test(params,nu,args,high,max_mu,four)
            nr += 1
        seg = pieces(rows,params,high)
        check(set(tests) == set(all_graphs))
        for (k,j),G in all_graphs.items():
            end = Q(0)
            for args in tests[k,j]:
                check(args[0] == end)
                nq += graph_test(k,G,params,nu,seg,args)
                ng += 1
                end = args[1]
            trace_end(k,v,end)
    end = Q("1.60")
    for (v0,v),ranges in sorted(coverage.items()):
        check(v0 == end)
        end = v
        mu = five["nu_min"](v0)
        for a,b in sorted(ranges):
            check(a <= mu)
            mu = max(mu,b)
        check(mu >= max_mu)
    check(end == limit)
    print(f"OK: {np} blocks, {nr} row intervals ({20*nr} coefficient matrices)")
    print(f"OK: {len(all_graphs)} graphs, {ng} quadratic forms, {nq} quartic intervals")


if __name__ == "__main__":
    run(False)
    run(True)
