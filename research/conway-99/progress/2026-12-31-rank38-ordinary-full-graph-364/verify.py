"""Integer replay: the 23-block full-label graph and the joint population table."""
from itertools import product
from math import comb
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError('assertions must be on')


def profiles(A,B,C):
    # Degree, occurrences, peripheral uses and incident weights 2, 4, 5.
    types=[]
    for d in range(4,12):
        for u in range(max(0,8-d),12-d):
            for a,b,c in product(range(A+1),range(B+1),range(C+1)):
                if d<a+b+c or (d<5 and b) or (d<6 and c):continue
                q=3*d-a+b+2*c+u
                if q%3:continue
                r=q//3
                if r<u or 3*r-2*u>comb(d,2)-max(0,d-6):continue
                if d==4:assert r==u==6 and a==b==c==0
                types.append((d,r,u,a,b,c))
    # Nondecreasing order of type indices; remaining totals and upper budgets.
    def rec(i,m,D,R,U,a,b,c,hi,lo,arrows,x):
        if min(D,R,U,a,b,c,hi,lo,arrows)<0 or a>A*m or c>C*m or b>B*m:return
        if not m:
            if D==R==U==a==b==c==0:yield x
            return
        for k in range(i,len(types)):
            d,r,u,j,z,w=types[k]
            if d*m>D:break
            if j>a or w>c or z>b:continue
            yield from rec(k,m-1,D-d,R-r,U-u,a-j,b-z,c-w,
                           hi-int(d+u==11),lo-max(0,10-d-u),
                           arrows-max(0,d+2*u-12),x+[types[k]])
    yield from rec(0,12,74,92,46,A*2,B*2,C*2,2,2,23,[])


def local_graph():
    # All edge weight counts with 115 incidences and at most 124 pairs.
    cases=[]
    for s in range(38):
        if 345-6*s>124:continue
        for i,a,b,c in product(range(38),repeat=4):
            if 3*i+a+c+345-6*s>124:continue
            t=s-i-a-b-c
            if t>=0 and i+2*a+3*t+4*b+5*c==115:
                assert s==37 and i==0
                cases.append((a,b,c))
    assert cases==[(0,2,1),(0,4,0),(1,5,0)]
    data=[]
    for triple in [(0,4,0),(0,2,1),(1,5,0)]:
        rows=list(profiles(*triple))
        data.append(str(len(rows)))
        data.extend(' '.join(str(n) for t in row for n in t) for row in rows)
    with TemporaryDirectory() as td:
        exe=Path(td)/'full'
        run(['c++','-std=c++17','-O3',Path(__file__).with_name('full.cpp'),'-o',exe],check=True)
        out=run([exe],input='\n'.join(data)+'\n',text=True,stdout=-1,check=True).stdout
    print(out,end='')
    assert [list(map(int,l.split())) for l in out.splitlines()]==[
        [150,63,2712,0,0],[122,45,437,0,0],[5198,1862,84766,315,0]]
    print('PASS: m=23 and k=12 imply P>=125')


local_graph()

# The positive-star DP and Fano support conditions from station-saturation-360.
caps=(0,0,0,0,1,0,3,6,8,11,15,19,23,23,23)
def local(holes):
    price={}
    for k,mx in enumerate(caps):
        for m in range(1,mx+1):
            for j in range(max(0,k-7),k//2+1):
                s=min(comb(k,2)-j-m,84-2*m-comb(14-k,2)+(7-k+j),84-2*m-holes)
                if s<0:continue
                P=max(5*m*i-comb(i+1,2)*s for i in range(6))
                if (m,k)==(23,12):P=max(P,125)
                cost=19012*k+292*P-13133*m
                key=(m,k%2)
                if key not in price or cost<price[key]:price[key]=cost
    return price

def star_bound():
    price=local(0)
    assert min(price.values())==-37415
    assert min(local(2).values())==-36247
    two=-36247*69-37415*28
    assert two==-3548663
    # k sums to an even number. A zero star costs zero and has k=0.
    dp={(0,0,0):0}
    costs=[(m,b,int(m%2==0),p) for (m,b),p in price.items()]
    for n in range(1,100):
        nx={}
        for (r,u,h),val in dp.items():
            for m,b,e,p in costs:
                key=((r+m)%16,min(9,u+e),h^b)
                t=val+p
                if key not in nx or t<nx[key]:nx[key]=t
        dp=nx
        if n==98:one=min(dp[0,8,0],dp[0,9,0])
    none=dp[0,9,0]
    print('star lower bounds, zero-count 0,1,>=2:',none,one,two)
    assert (none,one)==(-3567932,-3572744)
    return min(none,one,two)

C=1049215+900172+292*1386+star_bound()//4
assert C==1460913

def witness(n,t,f):
    p=comb(f,2)
    tau=sum(i//10 for i in range(f))
    if t<tau:return
    lo=max(0,p-(2399*t+18600*f+30223*n-C)//292)
    hi=min(p,(42*f+t-2*p)//2,(65745*t-12296*f*f+352251*f)//40302)
    for h in range(lo,hi+1):
        for a in range(max(0,2*p+2*h-42*f,p-h-16*f),min(t,p-h)+1):
            s=2*(a-f*(f-43)-2*h)
            assert s>=0
            if 0<s<12:continue
            for d in range(min(h,(t-a)//2,t-tau)+1):
                R=2*f*(36-f)+18*a+72*d-36*h
                if R<0 or (s==0 and R%49):continue
                yield (f,h,a,d,s,R)

def possible(n,t):
    return [f for f in range(48) if next(witness(n,t,f),None) is not None]

expected=[364,352,341,329,317,305,293,281,269,258,246,234,222,210,198,186,175,163,
          153,142,132,122,112,102,92,82,73,64,54,45,39,33,28,24,21,18,14,10,
          8,6,5,3,1,0]
for n,t in enumerate(expected):
    assert possible(n,t) and (not t or not possible(n,t-1)),(n,t,possible(n,t),possible(n,t-1))
assert [min(t+k*n for n,t in enumerate(expected)) for k in (9,10,11,12)]==[306,332,350,364]
assert 9*44>=364
print('First T in this relaxation:',expected)
print('PASS: T+12N>=364; T+11N>=350; T+10N>=332; T+9N>=306; T=0 forces N>=43')
