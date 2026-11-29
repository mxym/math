"""Exhaust separator tails by literal determinants over finite chain rings."""
from collections import Counter
from itertools import combinations, permutations, product


class Ring:
    def __init__(self,p,L,mode):
        self.p,self.L,self.mode=p,L,mode
        self.m=p**L
        if mode=="ram":
            self.A=p**((L+1)//2); self.B=p**(L//2)
        self.add=[[self._add(a,b) for b in range(self.m)] for a in range(self.m)]
        self.mul=[[self._mul(a,b) for b in range(self.m)] for a in range(self.m)]
        self.neg=[next(b for b in range(self.m) if self.add[a][b]==0)
                  for a in range(self.m)]
        self.vs=[self._Val(a) for a in range(self.m)]
    def prefs(self,a):
        p,L=self.p,self.L
        return [(a//p**i)%p for i in range(L)]
    def _add(self,a,b):
        if self.mode=="mixed": return (a+b)%self.m
        if self.mode=="ram":
            A,B=self.A,self.B
            return (a%A+b%A)%A + A*((a//A+b//A)%B)
        p=self.p
        return sum((x+y)%p*p**i for i,(x,y) in enumerate(zip(self.prefs(a),self.prefs(b))))
    def _mul(self,a,b):
        p,L=self.p,self.L
        if self.mode=="mixed": return a*b%self.m
        if self.mode=="ram":
            A,B=self.A,self.B
            x,y=a%A,a//A
            z,t=b%A,b//A
            return (x*z+p*y*t)%A+A*((x*t+y*z)%B)
        S=[0]*L
        for i,x in enumerate(self.prefs(a)):
            for j,y in enumerate(self.prefs(b)[:L-i]): S[i+j]+=x*y
        return sum(x%p*p**i for i,x in enumerate(S))
    def _Val(self,a):
        def v(a):
            if not a: return self.L
            z=0
            while a%self.p==0: a//=self.p; z+=1
            return z
        if self.mode=="ram":
            return min(self.L,2*v(a%self.A),1+2*v(a//self.A))
        return v(a)
    def uniformpow(self,b):
        pi=self.A if self.mode=="ram" and self.B>1 else (0 if self.mode=="ram" else self.p%self.m)
        y=1
        for _ in range(b): y=self.mul[y][pi]
        return y
    def vwed(self,*cols):
        k,r=len(cols),len(cols[0])
        ans=self.L
        for rows in combinations(range(r),k):
            d=0
            for a in permutations(range(k)):
                y=1
                for i,j in enumerate(a): y=self.mul[y][cols[j][rows[i]]]
                if sum(v>w for i,v in enumerate(a) for w in a[i+1:])%2: y=self.neg[y]
                d=self.add[d][y]
            ans=min(ans,self.vs[d])
        return ans


def exponent(r,b,a,S,T,w):
    z=max(a,S,T,w)
    if not b: return (r-2)*z+max(a,S)+max(a,T)
    c=max(a,S)
    return (r-2)*z+max(c,T)+max(a,min(c,T)-b,0)


def fixture(R,r):
    L,q=R.L,R.p
    E=(1,)+(0,)*(r-1)
    F=(0,1)+(0,)*(r-2)
    ran=range(R.m)
    count=tests=0
    for b in range(L+1):
        V=F if b==0 else (1,R.uniformpow(b))+(0,)*(r-2)
        h=Counter()
        for W in product(ran,repeat=r):
            ac=min(R.vs[x] for x in W)
            a,t,z=(R.vwed(E,W), R.vwed(V,W), R.vwed(E,F,W))
            assert R.vwed(E,V,W)==min(L,b+z)
            h[ac,a,t,z]+=1
            count+=1
        for a,S,T,w in product(range(L+1),repeat=4):
            found=sum(c for k,c in h.items() if all(x>=y for x,y in zip(k,(a,S,T,w))))
            assert found==q**(L*r-exponent(r,b,a,S,T,w))
            tests+=1
    # Initial pair: use real primitive vectors (no analytic conditioning).
    h=Counter(R.vwed(E,W) for W in product(ran,repeat=r)
              if any(R.vs[x]==0 for x in W))
    for S in range(L+1):
        lhs=sum(v for b,v in h.items() if b>=S)
        assert lhs==q**(L*r-(r-1)*S)-q**(L*r-1-(r-1)*max(1,S))
    return count,tests,L+1


if __name__=="__main__":
    fixtures=[(2,1,"mixed",3),(2,2,"mixed",3),(2,3,"mixed",3),
              (3,2,"mixed",3),(2,3,"equal",3),(3,2,"equal",3),
              (2,3,"ram",3),(3,2,"ram",3),(2,2,"mixed",4)]
    out=[fixture(Ring(p,L,s),r) for p,L,s,r in fixtures]
    print("Ring-rank panels / literal child vectors / lower tails / root tests:",
          len(out),*(sum(x[i] for x in out) for i in range(3)))
