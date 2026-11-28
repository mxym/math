"""Exact zero-error rates from marked terminal rules. Run normally with Python 3.9+."""
from fractions import Fraction
from itertools import combinations
from math import prod, comb
from pathlib import Path
import hashlib,json,sys
HERE=Path(__file__).resolve().parent
BASES={"shannon_c7_parity_sidebooks.json":"932c2cf2558eef6eaa4e6aedbbb84b42aea1f6ac99c3ad790809b7c373d2ec98",
       "shannon_c7_isolated_tang_certificate.json":"eebbea7ec476edee899e684fbedffa362022483b8d94173981470a669623417a"}
FIVE={"B":["ABH","AHD","AHN","BBB","BVA","DBV","DVD","DVN","HDD","HDN","HND","NAH","NDV","NHD","VAB","VDA","VNA"],"N":["AHD","AHN","DNV","DVD","DVN","NHA","NHD","NNN"],"A":["AAH","ABB","AVA","DDH","NAN","NBA"],"D":["ADV","ANV","DAV","DBB","DHA","NBD","NDN"],"H":["HNN","HVV","NHN","NNH"],"V":["NNV","NVN","VNN","VVV"],"O":[]}
ABC="BNADOHV"
FAR=set("BO BH BV NA ND NO NH NV AD AH DV".split());FAR|={v[::-1] for v in FAR}
def check(c,m):
    if not c:raise ValueError(m)
def separated(x,y):return any(a+b in FAR for a,b in zip(x,y))
def het(l,r,n,sh,sv):
    a,t,s,o,h,v=r;A,T,S,O,H,V=l;j,no,nh,nv=n;jh,qh=sh;jv,qv=sv
    return ((A-T)*(a-t)+T*s+S*t,T*o+O*t,j*o+jh*h+jv*v,no*o+qh*h+qv*v,
            nh*o+(jv-qv)*v,nv*o+(jh-qh)*h)
def rule(R,rows):
    for l,ws in R.items():
        check(len(ws)==len(set(ws)) and all(len(w)==3 and set(w)<=set(ABC)for w in ws),"words")
        check(all(separated(x,y)for x,y in combinations(ws,2)),"within "+l)
        for k,vv in R.items():
            if l+k in FAR:check(all(separated(x,y)for x in ws for y in vv),"cross "+l+k)
    J=set(R["B"])&set(R["N"])
    others=set(w for ws in R.values()for w in ws)-J
    check(all(separated(x,y)for x in J for y in others),"peeled boxes versus all residual boxes")
    wt=lambda w:prod(row[ABC.index(a)]for row,a in zip(rows,w))
    mass={l:sum(wt(w)for w in ws if w not in J)for l,ws in R.items()}
    b,n,a,d,h,v=[mass[k]for k in "BNADHV"]
    check(h==v and mass["O"]==0,"equal endpoint sizes")
    one=max(sum(mass[a]for a in choice)for size in range(7)for choice in combinations("BNADHV",size)
            if all(a+b in FAR for a,b in combinations(choice,2)))
    return (sum(map(wt,J)),b,n+a+d,h,one)
def profiles(c,first):
    two={k:list(v)for k,v in first["S3b"].items()};two["N"]=["DVN"if x=="DHN"else x for x in two["N"]]
    check(sorted(set(FIVE["N"])&set(FIVE["B"]))==["AHD","AHN","DVD","DVN","NHD"],"five boxes")
    g=(365,8,365,320,26,19);books={k:tuple(map(int,v))for k,v in c["books"].items()}
    L,N=c["patterns"]["P15X"][:2];old=[list(map(int,r))for r in c["child_rows"]];out=[]
    for k in (3,4,5,6):
        l=books[str(k)];a,t,s,o,h,v=het(L,g,N,l,l);row=[a-t,o,v,h,t,t,t]
        for r in (two,FIVE):out.append((k+28,*rule(r,[row,*old[1:]])))
        if k==6:
            sg=(*g[:4],g[5],g[4]);a,t,s,o,h,v=het(L,sg,N,l,l)
            check([a-t,o,v,h,t,t,t]==old[0],"recover the frozen final 35-dimensional child")
            check(rule(FIVE,old)==out[-1][1:],"same aggregate with the frozen orientation")
        oldN=het(L,g,N,l,l)[2:];own=(L[2],L[2]-L[3]);L=het(L,g,L[2:],own,own);N=oldN
    return out
def dynamic(ps,K):
    d,j,b,x,h,p=map(list,zip(*ps));m=len(d)
    Q=[[b[i]*b[t]+x[i]*h[t]+h[i]*x[t]for t in range(m)]for i in range(m)]
    A=[1];last=[None]*(max(d)+1);last[0]=list(p);w=len(last)
    for k in range(1,K+1):
        old=last[(k-1)%w];a=365*A[-1];z=[365*v for v in old]
        if k>=2:
            old=last[(k-2)%w];a=max(a,133289*A[-2]);z=[max(c,133289*v)for c,v in zip(z,old)]
        for t in range(m):
            k0=k-d[t]
            if k0<0:continue
            pre=last[k0%w];A0=A[k0];a=max(a,j[t]*A0+pre[t])
            z=[max(z[i],j[t]*pre[i]+Q[i][t]*A0)for i in range(m)]
        A.append(a);last[k%w]=z
    return A
def outer(n,A):
    # m starts at two to the power n; every division is exact.
    u=1<<n;result=0
    for k in range(n+1):
        result+=u*A[k]
        if k<n:
            numerator=u*(n-k);denominator=2*(k+1)
            check(numerator%denominator==0,"binomial coefficient update");u=numerator//denominator
    return result
def emit(c,f):
    ps=profiles(c,f)
    check([v[0]for v in ps]==[31,31,32,32,33,33,34,34],"eight widths")
    j,b,x,h,p=ps[-1][1:];Q=b*b+2*x*h
    def sign(a):
        t=Fraction(a)**5-2;t=t**34-j
        check(t>0,"radical sign")
        return Q*t.denominator**2-t.numerator**2
    check(sign("3.258839715107569")>0>sign("3.258839715107570"),"asymptotic root")
    check(c["patterns"]["P10"][0][0]==133289,"two-unit fallback code")
    # A pair of residual alphabets admits seven explicitly separated box words.
    K=["BB","HN","HA","VD","DH","NV","AV"]
    check(all(separated(u,v)for u,v in combinations(K,2)),"residual pair rule")
    expected={68:(3258839459486971,175,"4dfecf0c9d2463b1d7f3db419cb32cdf373449d415906e3ee07a647dbdb23583"),
              136:(3258839473667788,349,"2ebed051f0613cb54269303be5b44d2a5c0a5786a47416f8a9aa965eb13411b5"),
              2182:(3258839644410027,5598,"58897796c6961281ef2c23aadbf877f84b7b07a9520017b601f9ad1ad91e11bc")}
    A=dynamic(ps,max(expected))
    for n,(lo,digits,digest) in expected.items():
        N=outer(n,A);d=5*n
        check(N*10**(15*d)>lo**d and N*10**(15*d)<(lo+1)**d,"finite root")
        s=str(N).encode();check((len(s),hashlib.sha256(s).hexdigest())==(digits,digest),"integer witness")
        print("PASS",d,"coordinates;",digits,"digits; floor(rate * 10^15) =",lo)
    print("PASS: asymptotic Theta(C7) > 3.258839715107569")
if __name__=="__main__":
    if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)
    data=[]
    for name,want in BASES.items():
        raw=(HERE/name).read_bytes();check(hashlib.sha256(raw).hexdigest()==want,"frozen input "+name);data.append(json.loads(raw))
    emit(*data)
