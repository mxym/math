from fractions import Fraction as Q
from itertools import product,combinations
from math import lcm
from pathlib import Path
from functools import lru_cache
import json,sys
def inverse(A):
    n=len(A);B=[[Q(v)for v in row]+[Q(i==j)for j in range(n)]for i,row in enumerate(A)]
    for j in range(n):
        i=next((i for i in range(j,n)if B[i][j]),None)
        if i is None:return None
        B[i],B[j]=B[j],B[i];z=B[j][j];B[j]=[v/z for v in B[j]]
        for i in range(n):
            if i!=j and B[i][j]:
                z=B[i][j];B[i]=[a-z*b for a,b in zip(B[i],B[j])]
    return [r[n:] for r in B]
class Projection:
    def __init__(self,M):
        n=len(M);ix=[]
        for i in range(n):
            test=ix+[i];J=inverse([[M[a][b]for b in test]for a in test])
            if J is not None:ix=test
        J=inverse([[M[a][b]for b in ix]for a in ix]);den=lcm(*(x.denominator for row in J for x in row))
        self.den=den;self.ix=ix;self.X=[[int(den*x)for x in row]for row in J]
        self.extra=[(i,[M[i][j]for j in ix])for i in range(n)if i not in ix]
    def val(self,w):
        v=[w[j]for j in self.ix];b=[sum(x*y for x,y in zip(r,v))for r in self.X]
        if any(sum(x*y for x,y in zip(a,b))!=self.den*w[i]for i,a in self.extra):return None
        return sum(x*y for x,y in zip(b,v))
def verify_chart(ch,om,eps,price,hi=None,spectrum=None):
    n=9;I=range(n);J=range(4);F=[[14*(i==j)for i in I]for j in I];it=iter(ch)
    for i in I:
        for j in range(i):F[i][j]=F[j][i]=2+2*int(next(it))
    H=[(i,j)for i,j in combinations(I,2)if F[i][j]==4]
    K=[[35 if i==j else(-1 if F[i][j]==2 else -10)for j in I]for i in I]
    pay=[[int(i!=om[j])for j in J]for i in I]
    Y=[[23 if i==j else (9 if eps[i]==eps[j] else 5) for j in J]for i in J]
    M=[r+[7*v for v in t]for r,t in zip(F,pay)]+[[7*pay[k][i]for k in I]+r for i,r in enumerate(Y)]
    M=[[9*v-(11*eps[i-n]*eps[j-n]if min(i,j)>=n else 0)for j,v in enumerate(row)]for i,row in enumerate(M)]
    pf,pk,pm=Projection(F),Projection(K),Projection(M)
    if spectrum is not None:
        assert om==[0,1,3,4] and eps==[1]*4 and ch=="000000000000101001100010010110010101" and hi is None
        T=list(spectrum);pvec=[7*pay[i][0] for i in I]
        def times(proj,t):
            assert len(proj.ix)==n
            return [Q(sum(x*y for x,y in zip(row,t)),proj.den)for row in proj.X]
        def dot(a,b):return sum(x*y for x,y in zip(a,b))
        us=times(pf,pvec);ut=times(pk,T)
        rr=Q(196,9)-dot(us,pvec)-Q(7,18)*dot(ut,T)
        assert rr>=0
    # Allocate the signed equality and nonnegative upper-price coordinates in the discovery-independent row order.
    seq=iter(range(1000));target=0;price={int(x):int(y)for x,y in price}
    def w(val,nonnegative=False):
        nonlocal target
        i=next(seq);s=price.get(i,0);target+=s*val
        if nonnegative:assert s>=0
        return s
    w0=w(99);sf=[(w(0),w(14),w(15))for i in I];ys=[(w(-11*e),w(23))for e in eps];ff={}
    for i,j in combinations(I,2):
        t=F[i][j];ff[i,j]=[w(t),w(0)]+([w(2),w(2),w(2),w(0),w(0)]if t==2 else [])
    yy={(i,j):w(Y[i][j])for i,j in combinations(J,2)}
    fy={(i,j):(w(7*pay[i][j]),w(3*eps[j])) for i in I for j in J}
    hh=None
    if hi is not None:
        hh=([w(2),w(30),w(9)],{(i,sg):w(0)for i in I for sg in (1,-1)})
    specrows=[w((v-14)//9)for v in T] if spectrum is not None else None
    up={(i,j):w(3 if eps[j]>0 else 5,True)-w(-2 if eps[j]>0 else -4,True)for i in I for j in J if pay[i][j]}
    end=next(seq);assert all(0<=i<end for i in price) and target<0
    patterns=[y for y in product((0,1,-1),repeat=4) if all(eps[i]!=eps[j] or y[i]*y[j]>=0 for i,j in yy)]
    ysbase={y:sum(y[i]*a+y[i]**2*b for i,(a,b)in enumerate(ys))+sum(y[i]*y[j]*c for (i,j),c in yy.items())for y in patterns}
    @lru_cache(None)
    def possible(x):
        ans=[]
        for y in patterns:
            if any(x[i]*y[j]<0 for i in I for j in J if pay[i][j]):continue
            v=pm.val([9*t for t in x]+[9*t+e for t,e in zip(y,eps)])
            if v is not None and v<=4*pm.den:ans.append(y)
        return ans
    minv=None;ct=0;nf=0
    for a in product(range(3),repeat=n):
        s=tuple(int(v==1)for v in a);z=tuple(int(v==2)for v in a)
        if any((z[i] and (s[j]or z[j]))or(z[j]and(s[i]or z[i]))for i,j in H):continue
        tv=[-4+9*x+18*y for x,y in zip(s,z)];f=pf.val(s);k=pk.val(tv)
        if f is None or k is None or 126*f*pk.den+k*pf.den>56*pf.den*pk.den:continue
        nf+=1
        for sg in ([1,-1]if any(s)else [1]):
            x=tuple(sg*t for t in s);cost=w0+sum(X*a+S*b+Z*c for (a,b,c),X,S,Z in zip(sf,x,s,z))
            for (i,j),v in ff.items():
                cost+=v[0]*s[i]*s[j]+v[1]*x[i]*s[j]
                if len(v)>2:cost+=v[2]*z[i]*s[j]+v[3]*s[i]*z[j]+v[4]*z[i]*z[j]+v[5]*z[i]*x[j]+v[6]*x[i]*z[j]
            lin=[sum(fy[i,j][0]*x[i]+fy[i,j][1]*(z[i]-3*s[i])for i in I)for j in J]
            pos=[sum(up.get((i,j),0)for i in I if x[i]>0)for j in J]
            if spectrum is not None:
                rx=Q(4,9)-Q(f,pf.den)-Q(k,126*pk.den);pred=dot(us,x)+dot(ut,tv)/18-Q(1,9)
                allowed=[v for v in (-1,0,1)if (v-pred)**2<=rx*rr and not(v==1 and any(T[i]==-13 and z[i] and pay[i][0] for i in I))]
                spcost=dot(s,specrows)
            for y in possible(x):
                if spectrum is not None and y[0] not in allowed:continue
                c=cost+ysbase[y]+sum(v*l+(u if v>0 else 0)for l,u,v in zip(lin,pos,y))
                if spectrum is not None:c+=y[0]*spcost
                if hi is None:vals=[c]
                else:
                    yp=y[hi]*eps[hi]
                    rr=[0] if yp>0 else([2,3]if yp<0 else[0,1,2])
                    vals=[c+hh[0][0]*(yp<0 and h==3)+hh[0][1]*(yp==0 and h==1)+hh[0][2]*(yp==0 and h==2)+sum(v*(h*(x[i]==sg)-(yp>0)*(4*(x[i]==-sg)+(1-s[i]-z[i])))for (i,sg),v in hh[1].items())for h in rr]
                cc=min(vals);assert cc>=0,(ch,om,eps,a,x,y,cc);ct+=len(vals)
                if minv is None or cc<minv:minv=cc
    assert ct and minv is not None
    return nf,ct,target,minv

def spectra():
    # The first aligned Y on the last board misses Fano 0.
    ch="000000000000101001100010010110010101";n=9;I=range(n)
    f=[[14*(i==j)for i in I]for j in I];it=iter(ch)
    for i in I:
        for j in range(i):f[i][j]=f[j][i]=2+2*int(next(it))
    k=[[35 if i==j else(-1 if f[i][j]==2 else -10)for j in I]for i in I]
    pf,pk=Projection(f),Projection(k);v=[0]+[7]*8;df=pf.val(v)
    ret=[]
    for t in product((-40,-22,-4,14,32),*[(5,-13)]*8):
        dk=pk.val(t)
        if dk is not None and Q(df,pf.den)+Q(7*dk,18*pk.den)<=Q(196,9):ret.append(list(t))
    assert len(ret)==60
    return ret
if __name__=="__main__":
    base=Path(__file__).resolve().parent
    b=json.loads((base/"boards.json").read_text());cases=b["mothers"];charts=b["charts"]
    src=json.loads((base/"prices-0.json").read_text())
    for h in [1,2,3]:src.update(json.loads((base/f"prices-{h}.json").read_text()))
    assert set(map(int,src))==set(range(34))-{1}
    if sys.argv[1]=="base":
        ids=list(map(int,sys.argv[2:]))or sorted(map(int,src))
        for v in ids:
            k,om,eps=cases[v];print(v,verify_chart(charts[k],om,eps,src[str(v)]),flush=True)
    elif sys.argv[1]=="final":
        ts=spectra();k,om,eps=cases[1];px={}
        for p in base.glob("fix-*.json"):px.update(json.loads(p.read_text()))
        assert set(map(int,px))==set(range(60))
        ids=list(map(int,sys.argv[2:]))or list(range(60))
        for j in ids:
            print(j,verify_chart(charts[k],om,eps,px[str(j)],spectrum=ts[j]),flush=True)
    else:raise SystemExit("use base or final")
