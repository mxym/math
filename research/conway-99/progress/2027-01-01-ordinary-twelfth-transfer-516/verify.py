"""Charge exceptional transfers; compare the empty and no-empty cases separately."""
from math import comb
if not __debug__:raise RuntimeError('enable assertions')
CAP=(0,0,0,0,1,0,3,6,8,11,15,19,23,23,23)

def verify(g,empty,a,beta,c,t):
    assert 0 < c <= a and 2*c >= a+beta and 0<=t<=a
    vals=[None]*24; vals[0]=0
    for k in range(4,15):
        r=14-k
        for j in range(max(k-7,0),k//2+1):
            p=7-k+j
            B=comb(r,2)-p
            for m in range(1,CAP[k]+1):
                if m==1 and (k,j)!=(4,0):continue
                if k==12 and j==6 and m>20:continue
                top=min(5*m,comb(k,2)-j-m,84-2*m-B)
                for s in range(max(m,5),top+1):
                    P=max(5*m*i-comb(i+1,2)*s for i in range(6))
                    if (m,k)==(23,12):P=max(P,125)
                    C=19012*k+292*P-13133*m
                    U=84-2*m-s
                    R=U-B
                    A=s+2*m-comb(k,2)+j
                    for b in range(r+1 if empty else 1):
                        d=r-b
                        w=min(p,d//2)
                        v=comb(d,2)-w
                        high=min(d,(m+R)//12) if m>=12 and (k==13 or (k,j)==(12,6)) else 0
                        for z in range((U+m)//2+1):
                            I=min(4*z,d*z,12*d,z+g*v+12*w,2*z+min(B,comb(d,2)))
                            L=min(2*m,m+R,I+m-2*z+R,m+R-z+(g-1)*v+12*w)
                            if L<max(2 if m==1 else 0,A):continue
                            pi=min(m,R,L-A) if empty else 0
                            O=max(2 if m==1 else 0,A+pi)
                            O0=min(O,b*k)
                            q=100*C+a*(O-O0-I)+c*O0+beta*(2*z-m)+(beta-2*c)*pi
                            q+=t*(max(0,I-11*d)-high)
                            if vals[m] is None or q<vals[m]:vals[m]=q
    assert None not in vals
    return vals

def menu(V,empty):
    # In the empty case preassign a single zero station.
    D={(empty,0):0}
    out={}
    choices=([0] if empty else [])+list(range(2,24))
    for n in reversed(range(100-empty)):
        key=(9,(-n)%16)
        if key in D:out[n]=D[key]+n*V[1]
        nxt={}
        for (e,x),s in D.items():
            for m in choices:
                key=min(9,e+(m%2==0)),(x+m)%16
                val=s+V[m]
                if key not in nxt or val<nxt[key]:nxt[key]=val
        D=nxt
    return out

def solve(g,empty,prices):
    vectors=[menu(verify(g,empty,*price),empty)for price in prices]
    assert all(p.keys()==vectors[0].keys()for p in vectors)
    result,n=min((max(p[j]for p in vectors),j)for j in vectors[0])
    print(g,empty,result,n,2354099+(result+399)//400,flush=True)
    return result

def check(g,a,beta,t,positive,expected):
    rows=[(a+d,beta+3*d//4,a+d,t+d//4)for d in (-16000,0,16000,20000)]
    values=solve(g,0,rows),solve(g,1,[positive])
    assert values==expected
    return 2354099+(min(values)+399)//400
strict=check(3,105118,35039,70080,(102978,33434,81982,69545),
             (-261349822,-261865908))
general=check(4,107435,36776,70659,(105459,35294,77415,70165),
              (-275407169,-274824471))
assert (general,strict)==(1665582,1699435)
def cost(f):
    h=min(comb(f,2),5*f//2) if f<32 else (46 if f==32 else 8)
    return 292*(comb(f,2)-h)-18600*f
worst=min(cost(f) for f in range(34))
assert worst==-463800
assert strict+worst>2399*515
assert general+worst+13*2399-30223>2399*501
print('PASS: T>=516 in the absence of 018, T+13N>=502 in general.')
