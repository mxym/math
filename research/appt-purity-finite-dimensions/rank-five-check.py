"""Check the rank-five Schatten comparison and coverage. Python 3.10+."""
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
from runpy import run_path

here = Path(__file__).parent
pre = run_path(str(here/"five-concentration-check.py"))
rank, row, check, c, alpha, p0, delta = (pre[key] for key in
    ("rank","row","check","c","alpha","p0","delta"))
x, X, H, positive = (row[key] for key in ("x","X","H","positive"))
s0, kap = Q(".94"), Q(".87")
caps = {**rank["ratios"],**pre["caps"]}
table = "rank-five-parameters.txt"


def nu_min(v0):
    return max([Q(0)]+[m for v,m in caps.items() if v <= v0])


def integral(f):
    from math import lcm
    d = lcm(*(v.denominator for v in f.values()))
    return row["Poly"]({k:int(v*d) for k,v in f.items()})


@lru_cache(None)
def forms(m,f,delta,xi,r,tau):
    check(0 <= f <= 1 and 0 <= delta <= 1 and 0 <= tau <= 1)
    check(xi >= 0 and r >= 0 and 0 < m <= Q(".8"))
    j, p = H-f*X, H-delta*X
    z = 2*j*X*(1-m)+(2*r-2+xi)*H
    sign = (4-2*tau)*p*x+Q(13,16)*j*X-H
    cost = 15/(7*(1-m))
    scale = H*X*j*z

    def polynomial(t,m0,l):
        b, q = t-m0,x*l
        g = t+X*m0-(H-x)*l
        return (scale*(Q(".5")*l*l-j*q*(m0-l)-(j*H-1)*(m0-l)**2)
                +z*(j*j*X+r*H*j*Q(".5"))*g*g
                +z*j*j*X*(-g*q*Q(1,4)+q*q*Q(1,32)+b*q*Q(1,3))
                +z*f*X*X*j*Q(25,4)*b*b
                +(4-2*tau)*z*X*j*p*l*g+2*z*X*X*j*delta*cost*b*l
                +6*z*X*X*x*(delta*cost*m)**2*b*l
                +4*X*X*j*(tau*l)**2*p*p)

    return z, sign, *row["complete"](polynomial,scale)


def row_test(v0,v,m,coefs,args):
    start,end,f,delta,xi,r,tau,index = args
    check(index in (0,1) and start < end)
    interval = (int(start*10**5),int(end*10**5),10**5)
    z,sign,neg,den,a,d,b = forms(m,f,delta,xi,r,tau)
    beta = [(H*H)*Q(".2"),(Q(".06")*H+Q(".82"))*X][index]
    # The lower coefficient of d_i^2 is 2 / (8*(2+.584*H)).
    A,B,F,T = coefs
    tests = [z,sign,neg,b]
    for y in (v0,v):
        p = A*H*H+(B+T*(y*y-4))*H-F
        diff = y*y*den-a
        tests += [diff*beta*beta-d*beta*p-b*p*p,
                  2*diff*H*H-8*(2+Q(".584")*H)*xi*den*p]
    return sum(positive(integral(eq),interval) for eq in tests)


def check_rows(v0,v,m,coefs,rows):
    A,B,F,T = coefs
    check(T == Q(1,8) and B+T*(v0*v0-4) > 0 and F >= 0)
    count = 0
    ends = [Q(".96"),Q("1.71557")]
    for args in rows:
        k = args[-1]
        check(0 < args[0] <= ends[k])
        count += row_test(v0,v,m,coefs,args)
        ends[k] = max(ends[k],args[1])
    beta = lambda z:(Q(".06")+Q(".82")/(1+z*z))*z*z/(1+z*z)
    check(beta(Q("1.71557")) >= Q(".2") >= beta(Q("1.71558")))
    check(Q(".52")*(1+Q(".96")**2) < 1)
    check(ends[0] >= Q("1.71558"))
    h = max(Q(".08"),1/(1+ends[1]**2))
    top = B+T*(v*v-4)
    check(top > 2*F*h and A+top*h-F*h*h < 0)
    return count


def quartic(lo,hi,v,rho,J,B,depth=0,c=c,alpha=alpha,kap=kap):
    """Homogenize both sides of the coupled remainder bound in t."""
    if not J:
        return 0
    add,mul,scale = rank["add"],rank["mul"],rank["scale"]
    t,w = [lo,hi],[Q(1),Q(1)]
    lam = [1-lo,1-hi]
    lin = add(mul(w,w),scale(-1-rho,mul(w,t)),scale(kap,mul(lam,lam)))
    lhs = add(mul(lin,lin),scale(-J*rho,mul(mul(t,t),mul(w,w))))
    cost = (1-c)*(1+kap*kap)-2*kap*(c+alpha)
    budget = add(scale(cost,mul(w,w)),scale(-2,mul(w,t)),scale(1+v*v,mul(t,t)))
    diff = add(scale(B,lhs),scale(-J,mul(budget,mul(w,w))))
    if min(lhs)>0 and min(diff)>0:
        return 1
    check(depth < 14)
    mid = (lo+hi)/2
    return (quartic(lo,mid,v,rho,J,B,depth+1,c,alpha,kap)
            +quartic(mid,hi,v,rho,J,B,depth+1,c,alpha,kap))


def trace_test(G,v0,v,m0,coefs,args):
    lo,hi,rho,L,J,B,mask = args
    z = 1-(1+rho)*hi
    check(0 <= lo < hi <= Q(".1433") and 0 < rho <= 8)
    check(0 <= L*rho*hi <= (1+rho)*z and min(J,B) >= 0)
    count = quartic(lo,hi,v,rho,J,B)
    a,b,F,T = coefs
    b += T*(v*v-4)
    check(b > 0 and 0 <= T <= 1/rho and rho >= J+2*F)
    upper = (v*v-p0*p0*(1+rho)**2)/rho+(rho-J)/2-L*p0*p0+B
    adj = rank["adjacency"](G)
    n = len(adj)
    N = 4 if n == 4 else 3
    mat = [[((rho-J)/2-F*int(i<N))*int(i==j)-(L+J)*adj[i][j]/2
            -b*(int(i>=N)+int(j>=N))/(2*s0)
            for j in range(n)] for i in range(n)]
    zero = [Q(0)]*(n-2)
    constraints = []
    if m0:
        constraints.append(([Q(1),m0]+zero,m0))
    nu = nu_min(v0)
    if nu:
        constraints.append(([nu,Q(1)]+zero,nu))
    constraints.extend([([Q(1),Q(-1)]+zero,Q(0)),(zero+[Q(0),Q(1)],Q(0))])
    check(0 <= mask < 2**len(constraints))
    D,H0 = rank["support"](mat,[p for j,p in enumerate(constraints) if mask & (1<<j)])
    check(H0 >= 0)
    for s in (s0,Q(1)):
        gap = a*N+b*s-Q(".2")-upper+D*s*s+H0*s*(1-s)
        check(gap > Q(".00001"))
    return count


def read_table():
    data = iter((here/table).read_text().splitlines())
    for i,line in enumerate(data):
        code,j,*items,r,t = line.split()
        check(code=="P" and int(j)==i and len(items)==8)
        v0,v,m0,m,*coefs = [Q(int(k),10**5) for k in items]
        rows,traces = [],[]
        for group,n,tag,tail in [(rows,r,"R",2),(traces,t,"T",1)]:
            for _ in range(int(n)):
                info = next(data).split()
                check(info[0]==tag and int(info[1])==i and len(info)==8+tail)
                group.append([Q(int(k),10**5) for k in info[2:8]]+list(map(int,info[8:])))
        yield i,v0,v,m0,m,coefs,rows,traces


def coverage(boxes):
    for n in (4,5):
        points = sorted({Q("1.65"),Q("2.23"),*(u for a,b,l,r in boxes[n] for u in (a,b))})
        for a,b in zip(points,points[1:]):
            last = nu_min(a)
            for l,r in sorted((l,r) for x,y,l,r in boxes[n] if x <= a and b <= y):
                check(l <= last)
                last = max(last,r)
            check(last >= Q(".8"))


def main():
    rank["graphs"]["positive_pivots"]((1,4),Q(5,2))
    row["check_simple"](Q("1.65"),Q("2.23"),Q(".027"))
    check(Q(".5")/(1-Q(".1433")) < Q(".584"))
    boxes = {4:[],5:[]}
    r,t,b,q = 0,0,0,0
    for i,v0,v,m0,m,coefs,rows,traces in read_table():
        check(Q("1.65") <= v0 < v <= Q("2.23") and 0 <= m0 < m <= Q(".8"))
        G = (2,3) if rows else (1,4)
        boxes[max(G)+1].append((v0,v,m0,m))
        if rows:
            b += check_rows(v0,v,m,coefs,rows)
        else:
            check(coefs == list(map(Q,("-.027",".515",".5",".0875"))))
        last = Q(0)
        for args in traces:
            check(args[0] <= last)
            q += trace_test(G,v0,v,m0,coefs,args)
            last = max(last,args[1])
        for h in (last,Q(".1433")):
            check(2*h-(1+v*v)*h*h > delta)
        r += len(rows)
        t += len(traces)
    coverage(boxes)
    print(f"OK: {sum(map(len,boxes.values()))} blocks, {r} row tests, {t} trace tests, "
          f"{b} polynomial intervals, {q} quartic intervals")


if __name__ == "__main__":
    main()
