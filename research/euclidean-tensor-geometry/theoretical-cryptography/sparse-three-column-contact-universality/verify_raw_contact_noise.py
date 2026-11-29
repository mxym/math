"""Integrate labelled raw charts by independent finite error coordinates."""
from itertools import combinations, product
from math import gcd
from random import Random


def valdet(U):
    (a,d,g),(b,e,h),(c,f,i) = U
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)


class PanelSystem:
    def __init__(self, p, h, L, rng):
        self.p, self.m, self.L = p, p**h, L
        self.r = rng
        self.units = tuple(a for a in range(self.m) if a % p)
        self.coords = [(1,0,0),(0,1,0),(0,0,1),(1,1,1)]
        self.D = tuple(tuple(rng.randrange(self.m) for _ in range(3))
                       for _ in range(3))
        while gcd(valdet(self.D),p) != 1:
            self.D = tuple(tuple(rng.randrange(self.m) for _ in range(3))
                           for _ in range(3))
        self.scales = [rng.choice(self.units) for _ in range(3)]+[1]
        self.raw = [self.emit(P,u) for P,u in zip(self.coords,self.scales)]
        self.frame = tuple(range(4))
        self.marks, self.errs, self.tests = {}, [], []
        for a in combinations(range(4),3):
            self.mark(a, "unit")
        self.cal = None
        self.panel()

    def emit(self, P, u):
        return tuple(u*sum(self.D[i][j]*P[i] for i in range(3)) % self.m
                     for j in range(3))

    def rawdet(self, ids):
        return valdet(tuple(self.raw[i] for i in ids)) % self.m

    def det(self, P, pair):
        return valdet((P, *(self.coords[i] for i in pair))) % self.m

    def mark(self, ids, kind):
        k = tuple(sorted(ids))
        assert len(set(ids)) == 3 and k not in self.marks
        self.marks[k] = kind
        if kind == "unit":
            assert self.rawdet(ids) % self.p

    def noise(self, cal=False):
        step = self.p**(self.L if self.L else int(cal))
        return step*self.r.randrange(self.m//step)

    def affine(self, pairs, fixed, errors, x=None):
        base = [0]*3
        base[fixed] = 1
        variables = [i for i in range(3) if i != fixed]
        if x is not None:
            assert fixed == 2 and len(pairs) == 1
            base[0] = x
            variables.remove(0)
        def eps(j):
            B = base.copy()
            B[j] += 1
            return B
        M = [[(self.det(eps(j), k)-self.det(base,k)) % self.m for j in variables]
             for k in pairs]
        b = [(e-self.det(base,k)) % self.m for e,k in zip(errors,pairs)]
        if len(variables) == 1:
            base[variables[0]] = b[0]*pow(M[0][0],-1,self.m) % self.m
        else:
            (a,c),(d,e) = M
            inv = pow((a*e-c*d) % self.m,-1,self.m)
            base[variables[0]] = inv*(e*b[0]-c*b[1]) % self.m
            base[variables[1]] = inv*(a*b[1]-d*b[0]) % self.m
        assert tuple(self.det(base,k) for k in pairs) == errors
        return tuple(base)

    def point(self, pairs, guard, fixed=2, calibrated=(), x=None):
        errors = tuple(self.noise(j in calibrated) for j in range(len(pairs)))
        P = self.affine(pairs,fixed,errors,x)
        id = len(self.coords)
        self.coords.append(P)
        u = self.r.choice(self.units)
        self.scales.append(u)
        self.raw.append(self.emit(P,u))
        self.mark((id,*guard), "unit")
        for k,e in zip(pairs,errors):
            ids = (id,*k)
            self.mark(ids,"error")
            fac = valdet(self.D)
            for i in ids:
                fac *= self.scales[i]
            assert self.rawdet(ids) == fac*e % self.m
        self.errs.append((id,pairs,errors))
        return id

    def panel(self):
        A,B,O,I = self.frame
        if self.cal is not None:
            A,B,O,I = self.frame = (
                self.point(((A,B),(A,O)), (B,O), 0, (0,1)),
                self.point(((A,B),(B,O)), (A,O), 1, (0,1)),
                self.point(((O,A),(O,B)), (A,B), 2, (0,1)),
                self.point(((I,A),(I,B)), (A,B), 2, (0,1)))
        Z = self.point(((O,A),(O,B)), (A,B), calibrated=(0,1))
        E = self.point(((O,A),(I,B)), (A,B), calibrated=(0,1))
        F = self.point(((O,B),(I,A)), (A,B), calibrated=(0,1))
        dm = self.point(((A,B),(E,F)), (B,O), 0, (0,1))
        dp = self.point(((A,B),(O,I)), (B,O), 0, (0,1))
        self.cal = Z,E,F,dm,dp

    def inp(self,x):
        self.panel()
        A,B,O,_ = self.frame
        return self.point(((O,A),), (A,B), x=x)

    def gate(self, kind, a, b=None):
        self.panel()
        A,B,O,_ = self.frame
        Z,E,F,dm,dp = self.cal
        u = (A,B)
        if kind == "copy":
            return self.point(((O,A),(a,B)),u)
        if kind == "neg":
            q = self.point(((O,B),(a,dp)),u)
            return self.point(((q,dm),(O,A)),u)
        q = self.point(((O,B),(b,dm)),u)
        if kind == "add":
            M = self.point(((a,B),(q,A)),u)
            return self.point(((M,dm),(O,A)),u)
        assert kind == "mul"
        M = self.point(((E,B),(q,A)),u,calibrated=(0,))
        T = self.point(((a,B),(O,M)),u)
        S = self.point(((T,A),(O,B)),u)
        return self.point(((S,dm),(O,A)),u)

    def monitor(self,a):
        p = self.gate("copy",a)
        _,B,O,_ = self.frame
        self.mark((p,B,O),"read")
        e_id,pairs,errors = self.errs[-1]
        assert p == e_id
        self.tests.append((p,pairs,errors,(B,O)))
        return p

    def read_frame(self):
        # Infer the root gauge from only the raw columns and their determinants.
        def solve(U,c):
            i = pow(valdet(U) % self.m,-1,self.m)
            return tuple(i*valdet(U[:j]+(c,)+U[j+1:]) % self.m for j in range(3))
        U = tuple(self.raw[:3])
        t = solve(U,self.raw[3])
        D = tuple(tuple(t[i]*v % self.m for v in U[i]) for i in range(3))
        assert D == self.D
        for C,P,u in zip(self.raw,self.coords,self.scales):
            assert solve(D,C) == tuple(u*z % self.m for z in P)


def frame_panels():
    rng = Random(2601129)
    panels = markcount = coordcount = pairs_checked = unrestricted = 0
    for p,h,L in [(2,3,1),(2,3,2),(2,3,3),(3,3,1),(3,3,2),(3,3,3),(2,3,0),(3,3,0)]:
        for _ in range(8):
            S = PanelSystem(p,h,L,rng)
            x = rng.randrange(S.m)
            P = S.inp(x)
            Copy = S.gate("copy",P)
            Q = S.gate("mul",P,Copy)
            S.panel()
            E = S.cal[1]
            F = S.gate("add",Q,E)
            V = S.gate("neg",F)
            G = S.gate("neg",V)
            S.monitor(F)
            S.monitor(G)
            S.read_frame()
            incidence = [0]*len(S.coords)
            for triple in S.marks:
                for i in triple:
                    incidence[i] += 1
            assert max(incidence) <= 64
            panels += 1
            markcount += len(S.marks)
            coordcount += len(S.coords)
            if not L:
                unrestricted += 1
                continue
            step = p**L
            want = set(range((x*x+1) % step,S.m,step))
            got = []
            for id,pairs,(e0,e1),outpair in S.tests:
                ary = []
                for d in range(0,S.m,step):
                    P1 = S.affine(pairs,2,(e0,d))
                    ary.append(S.det(P1,outpair))
                assert len(ary) == len(set(ary)) and set(ary) == want
                assert S.det(S.coords[id],outpair) in want
                got.append(ary)
            pairset = set(product(*got))
            assert pairset == set(product(want,repeat=2))
            pairs_checked += len(pairset)
    return panels,markcount,coordcount,pairs_checked,unrestricted


def residue_roots():
    p = 3
    out = []
    for f,power_reduction in [(1,(0,)),(2,(2,0)),(3,(2,1,0)),(4,(1,2,0,0))]:
        q = p**f
        def dig(a):
            return [(a//p**i) % p for i in range(f)]
        def mul(a,b):
            c = [0]*(2*f-1)
            for i,x in enumerate(dig(a)):
                for j,y in enumerate(dig(b)):
                    c[i+j] += x*y
            for i in range(2*f-2,f-1,-1):
                for j,a in enumerate(power_reduction):
                    c[i-f+j] += a*c[i]
            return sum(c[i] % p*p**i for i in range(f))
        assert all(mul(a,b) for a,b in product(range(1,q),repeat=2))
        out.append(sum(mul(a,a)==2 for a in range(q)))
    assert out == [0,2,0,2]
    return out


def ramification_counts():
    tests = 0
    for p in (3,5,7):
        for L in range(1,7):
            m = p**L
            a,b = p**((L+1)//2),p**(L//2)
            base = sum((x*x-p) % m == 0 for x in range(m))
            ram = sum((x*x+p*y*y-p) % a == 0 and (2*x*y) % b == 0
                      for x,y in product(range(a),range(b)))
            assert base == (1 if L==1 else 0)
            assert ram == (1 if L==1 else p if L==2 else 2*p)
            tests += 1
    return tests


def pole_checks():
    from fractions import Fraction as F

    def rem(a,b):
        a = a[:]
        while a and len(a) >= len(b):
            j = len(a)-len(b)
            scale = a[-1]/b[-1]
            for i,v in enumerate(b):
                a[j+i] -= scale*v
            while a and not a[-1]:
                a.pop()
        return a

    rational = coefficients = 0
    for q,k in product((2,3,5,9),range(1,31)):
        den = [F(1)]+[F(0)]*(k-1)+[-F(1,q)]
        num = [F(0)]+[F(1,q)]*k
        a,b = den,num
        while b:
            a,b = b,rem(a,b)
        assert len(a)==1
        rational += 1
        vals = [F(0)]
        for L in range(1,101):
            v = (num[L] if L < len(num) else F(0))+(F(1,q)*vals[L-k] if L>=k else F(0))
            assert v==F(1,q**((L+k-1)//k))
            vals.append(v)
            coefficients += 1
    return rational,coefficients


if __name__ == "__main__":
    print("Labelled panels / raw marks / raw columns / terminal coset pairs / heterogeneous panels:",
          *frame_panels())
    print("Residue-degree root counts / ramification comparisons:",
          *residue_roots(), ";", ramification_counts())
    print("Exact reduced-pole polynomials / threshold coefficients:", *pole_checks())
