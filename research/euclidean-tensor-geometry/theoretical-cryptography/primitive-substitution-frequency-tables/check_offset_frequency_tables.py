from collections import Counter
from fractions import Fraction as F

MODELS=[
  ("Fibonacci square",5,(F(3,2),F(1,2)),{"a":"aba","b":"ab"},{"aa":(-2,1),"ab":(F(3,2),F(-1,2)),"ba":(F(3,2),F(-1,2))}),
  ("Thue-Morse",2,(2,0),{"a":"ab","b":"ba"},{"aa":(F(1,6),0),"ab":(F(1,3),0),"ba":(F(1,3),0),"bb":(F(1,6),0)}),
  ("Non-Pisot marker",2,(3,1),{"a":"aab","b":"abbbb"},{}),
  ("Coincident letter images",5,(F(3,2),F(1,2)),{"a":"abc","b":"abc","c":"ac"},
       {"ab":(-2,1),"bc":(-2,1),"ac":(F(7,2),F(-3,2)),"ca":(F(3,2),F(-1,2))})
]

class Tester:
    def __init__(self,D,beta,sigma,adj):
        self.D,self.beta,self.sigma,self.adj=D,beta,sigma,dict(adj)
        if not adj:
            self.adj={w:self.div(v,beta) for w,v in {"aa":(1,F(-1,2)),"ab":(1,0),"ba":(1,0),"bb":(0,F(3,2))}.items()}
        self.cached={}
    def add(self,u,v):return (u[0]+v[0],u[1]+v[1])
    def scale(self,u,r):return (u[0]*r,u[1]*r)
    def mul(self,u,v):return (u[0]*v[0]+self.D*u[1]*v[1],u[0]*v[1]+u[1]*v[0])
    def div(self,u,v):return self.scale(self.mul(u,(v[0],-v[1])),F(1,v[0]**2-self.D*v[1]**2))
    def app(self,w,rev=False):return ''.join(self.sigma[a][::-1] if rev else self.sigma[a] for a in w)
    def ex(self,w,k):
        for _ in range(k):w=self.app(w)
        return w
    def vals(self,n):
        if n in self.cached:return self.cached[n]
        k=0;image={a:a for a in self.sigma};z=(1,0)
        while min(map(len,image.values()))<n:
            k+=1;image={a:self.app(s) for a,s in image.items()};z=self.mul(z,self.beta)
        out={}
        for w,p in self.adj.items():
            x,y=image[w[0]],image[w[1]];p=self.div(p,z)
            co=Counter((x+y)[j:j+n] for j in range(len(x)))
            for v,t in co.items():out[v]=self.add(out.get(v,(0,0)),self.scale(p,t))
        self.cached[n]=out
        return out
    def detect_radius(self):
        for R in range(20):
            seen={}; C=R+1
            good=True
            for v in self.vals(2*C+1):
                w=self.app(v);p=len(self.app(v[:C]));a=v[C]
                for j in range(len(self.sigma[a])):
                    z=w[p+j-R:p+j+R+1];assert len(z)==2*R+1
                    if z in seen and seen[z]!=(a,j):good=False;break
                    seen[z]=(a,j)
                if not good:break
            if good:return R,len(seen)
        raise AssertionError("recognition radius")
    def norm(self,k):
        z=(1,0)
        for _ in range(k):z=self.mul(z,self.beta)
        return z
    @staticmethod
    def lcp(x,y):
        return next((i for i,(a,b) in enumerate(zip(x,y)) if a!=b),min(len(x),len(y)))
    def stats(self,k,n,C):
        mu=self.vals(2*C+1)
        x,y=(n-1)//2,n-1-(n-1)//2
        beta=self.norm(k)
        total=Counter(); counts=0
        for a in self.sigma:
            W=[w for w in mu if w[C]==a];g=len(W)
            ls=[self.ex(w[:C],k)[::-1] for w in W]
            rs=[self.ex(w[C+1:],k) for w in W]
            D=len(self.ex(a,k))
            L=[[self.lcp(u,w) for w in ls] for u in ls]; R=[[self.lcp(u,w) for w in rs] for u in rs]
            cuts={0,D}
            for i in range(g):
                for j in range(g):
                    cuts.add(max(0,min(D,x-L[i][j])))
                    cuts.add(max(0,min(D,D+R[i][j]-y)))
            cuts=sorted(cuts)
            for j,h in zip(cuts,cuts[1:]):
                if j==h:continue
                for i,w in enumerate(W):
                    I=[r for r in range(g) if x-j<=L[i][r] and y+j-(D-1)<=R[i][r]]
                    if not I or I[0]!=i:continue
                    mass=(0,0)
                    for r in I:mass=self.add(mass,mu[W[r]])
                    total[self.div(mass,beta)]+=h-j
                counts+=1
        return total,counts
    def cutchecks(self,R):
        d=max(R,1);H=d+1
        samples=0;nonempty=0
        for side in range(2):
            for a in self.sigma:
                contexts=sorted({(w[:4][::-1] if side else w[5:]) for w in self.vals(9) if w[4]==a})
                k=0
                while len(self.ex(a,k))<=d:k+=1
                for u in contexts:
                    for v in contexts:
                        if u==v:continue
                        x=self.ex(u,k) if not side else self.ex(u[::-1],k)[::-1]
                        y=self.ex(v,k) if not side else self.ex(v[::-1],k)[::-1]
                        w=self.lcp(x,y);c=x[:w];X=x[w:w+H];Y=y[w:w+H]
                        for r in range(3):
                            xx,yy=self.app(x,bool(side)),self.app(y,bool(side))
                            XX,YY=self.app(X,bool(side)),self.app(Y,bool(side))
                            dx=self.lcp(xx,yy);s=self.lcp(XX,YY)
                            assert s<=d and xx[:dx]==self.app(c,bool(side))+XX[:s]
                            assert XX[s:s+H]==xx[dx:dx+H] and YY[s:s+H]==yy[dx:dx+H]
                            c=xx[:dx];X=XX[s:s+H];Y=YY[s:s+H];x,y=xx,yy
                            samples+=1;nonempty+=bool(s)
        return samples,nonempty

histograms=parts=matches=positives=0
for name, D,l,sigma,M in MODELS:
    t=Tester(D,l,sigma,M);R,nctx=t.detect_radius()
    assert sum(w[0] for w in t.adj.values())==1 and sum(w[1] for w in t.adj.values())==0
    checks,positive=t.cutchecks(R)
    matches+=checks;positives+=positive
    rk=0;im={a:a for a in t.sigma}
    for k in range(1,4):
        rk+=(R+1)*max(map(len,im.values()))
        im={a:t.app(v) for a,v in im.items()}
        mn=min(map(len,im.values()))
        for n in (2*rk+1,2*rk+2,2*rk+3,2*rk+2*mn+1,2*rk+3*mn+2,2*rk+5*mn+1):
            C=max((n-1)//2,n-1-(n-1)//2)//mn+2
            ans,columns=t.stats(k,n,C)
            brute=Counter(t.vals(n).values())
            assert brute==ans,(name,k,n,brute,ans)
            mass=(0,0)
            for u,v in ans.items():mass=t.add(mass,t.scale(u,v))
            assert mass==(1,0)
            histograms+=1;parts+=columns
    print(name,"recognizability radius / certified windows:",R,nctx)
print("Exact histograms / offset segments / finite-tail checks / nonzero trims:",histograms,parts,matches,positives)
