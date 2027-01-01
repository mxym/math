from math import comb
from pathlib import Path
from hashlib import sha256
import subprocess,tempfile,sys,os

if not __debug__:raise RuntimeError('enable assertions')
def C(t):return t*(t-1)//2
mcap=[0,0,0,0,1,0,3,6,8,11,15,19,23,23,23]
plate13={(m,s):p for m,a,ps in [[17,29,[104,93,84,76]],[18,29,[120,111,101,93,83]],[19,30,[126,117,108,99,90]],[20,31,[132,124,114,107,96]],[21,32,[140,132,123,114]],[22,33,[147,138,129,120]],[23,34,[153,146,137,126]]] for s,p in enumerate(ps,a)}
plate13[23,38]=121

def profile(lower):
    # m through lines, k active tips, j paired among them.
    for k in range(6,15):
      for j in range(max(k-7,0),k//2+1):
        d=14-k;w=7-k+j;v=C(d)-w
        for m in range(2,mcap[k]+1):
          if k==12 and j==6 and m>20:continue
          if k==11 and (m>18 or j==5 and m>=18):continue
          for s in range(max(m,5),min(5*m,C(k)-j-m,84-2*m-v)+1):
            if k>=10 and (k,j,m,s)not in lower:continue
            if k==12 and j==5 and s<m+12:continue
            if k==12 and m==22 and s<35:continue
            if k==11 and j==4 and ((m==17 and s<29) or (m==18 and s<31)):continue
            if k==12 and m==23 and s!=37:continue
            if s*((k-2)//2)<5*m:continue
            if k<10:
                costs=sorted(((k-2-(a<2*j)-(b<2*j))//2 for a in range(k) for b in range(a)),reverse=True)
                if sum(costs[:s])<5*m:continue
            P=max(lower.get((k,j,m,s),0),max(5*m*t-C(t+1)*s for t in range(6)))
            if k==13:P=max(P,plate13.get((m,s),0))
            if k==12 and (m,s)==(23,37):P=max(P,126)
            if k==12 and (m,s)==(22,35):P=max(P,122)
            G=C(k)-j-m-s;R=84-2*m-s-v;O=max(0,s+2*m-C(k)+j)
            ca=min(m,k-1,12);cb=min(m,24-m,k,12);cap=max(ca,cb)if w else ca
            if O>min(2*m,m+R,ca*(d-2*w)+cb*2*w):continue
            base=19012*k+292*P-13133*m
            H=(1 if k<14 else 4)if 20<=m<=22 and s>=39+(k>=13)else 0
            for z in range((84-s-m)//2+1):
                L=min(12,z,G+2*(d-1)+10*(w>0))if d else 0
                I=min(L*d,4*z,z+2*v+12*w+min(G,v),2*z+v)
                if z>G+min(6*d,2*v+12*w)or 2*z>I+G:continue
                if k==11 and j==5 and z>G+13:continue
                if 3*z>3*G+2*v+12*w+k*d-d+2*w-w*((d-1)//2):continue
                if O>min(I+m-2*z+R,m+R-z+2*v+12*w):continue
                mark=(k==13 and m>=22 and m+O>=34)or(k==12 and m==23)
                V0=(d if mark else -min(d,I//11) if L>=11 else 0)-2*H
                if m==23:V=int(k==13 and O>=11 and 2*z-G>=11)
                else:V=-min(I//11,d,(m+R)//11)if cap>=11 and z>=11 else 0
                V-=2*H
                wt=best(d,cap,O,L,I)
                q=base+wt-730*(2*z-m)-1599*(m%2==0)+876*V0+1460*V
                yield m,k,j,s,P,z,q+16505,wt,V0,V,O,I,cap,L
from functools import lru_cache
w=[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,876,876,876,876,876,600,600,0,1476,1476,1476,1476,1476,1476,1476,0,0,2352,2352,2352,2352,2352,2352,2076,0,0,0,3666,3666,3666,3228,2952,2952,2952,0,0,0,0,3666,3666,3666,3228,2952,2952,2952,0,0,0,0,0]
def W(u,v):
 if u==v:return 0
 return w[C(u)+v]if u>v else -w[C(v)+u]
assert len(w)==78 and max(map(abs,w))==3666
assert all(W(i,j)<=W(i+1,j)for i in range(12)for j in range(13))
@lru_cache(None)
def best(d,cap,O,L,I):
 if d==0:assert O==I==0;return 0
 if O>d*cap or I>d*L:return 10**7
 return min(W(x,y)+best(d-1,cap,O-x,L,I-y)for x in range(max(0,O-(d-1)*cap),min(cap,O)+1)for y in range(max(0,I-(d-1)*L),min(L,I)+1))

def other_rates(p,old):
    assert sha256((old/'tip.cpp').read_bytes()).hexdigest()=='d58d5851502772ad1561d71cbb5e4e5ec10d81c326ef39eadde2642bf6a2d54d'
    rates=(p/'weights.txt').read_bytes()
    rows=[list(map(int,r.split()))for r in rates.splitlines()]
    assert [x[0]for x in rows]==[3,4,9,10]
    assert all(len(x)==88 and max(map(abs,x))<=10**9 for x in rows)
    with tempfile.TemporaryDirectory() as tmp:
        root=Path(tmp)
        for name,source in [('tip',old),('price',p)]:
            subprocess.run([os.environ.get('CXX','g++'),'-std=c++17','-O3',source/(name+'.cpp'),'-o',root/name],check=True)
        data=subprocess.run([root/'tip'],check=True,stdout=-1).stdout
        assert len(data.splitlines())==2523
        out=subprocess.run([root/'price'],input=b'2523\n'+data+b'\n'+rates,check=True,stdout=-1).stdout
    scores=[list(map(int,r.split()))for r in out.splitlines()]
    assert scores==[[3,-178162316],[4,-170355004],[9,-153230860],[10,-140383508]]
    ks=[]
    for (i,q),row in zip(scores,rows):
        j,g,beta,t,pay,theta,lam,chi,nu,eta,*matrix=row
        assert i==j and min(g,t,pay,theta,lam,chi,nu,eta)>=0
        assert i==4 or lam==chi==0
        e=1 if i in (3,4)else i-3
        v=(99-e)*q+(9-e)*t+max(0,17*e-3*e*e)*pay+4*lam-22*chi
        K=2354099-(-v//40000)
        print('rate',i,'K',K,flush=True)
        ks.append(K)
    assert ks==[1951316,1951622,1997838,2031217]
    # Large single family at e=0: at most 12, not 16, have U<5.
    many=2354099-(-(-149354533*99-12*84214017)//40000)
    assert many==1959183
    assert min(ks+[many,1951289,1951148,1952298,1951005,1961180,1969274,1976894,1969355,2047247])>=1950883
    L={tuple(v[:4]):v[4] for v in (list(map(int,l.split()))for l in data.splitlines())}
    assert len(L)==2523
    return L

p=Path(__file__).resolve().parent
old=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else p.parent/'2027-01-01-ordinary-two-way-price-546'
L=other_rates(p,old)
from fractions import Fraction as F
from itertools import combinations_with_replacement
Y=list(profile(L))
M={m:min(c for a,k,j,s,p,z,c,*_ in Y if a==m)for m in range(2,24)}
assert min(M.values())==0 and min(M[m]for m in range(2,22))*3>=6740
T=[]
for E in range(9,100,2):
 for n in range(3):
  for S in combinations_with_replacement(range(2,22),n):
   v=1599*(E-9)+sum(M[a] for a in S)
   num=E-sum(a%2==0 for a in S)
   if v<6740 and min(num,99-num-n)>=0 and (sum(S)+num*22+(99-n-num)*23)%16==0:T.append((E,S,v))
print('threshold',T)
assert T==[(9,(11,),5986),(9,(17,17),5176)]
for m0,lim,k0 in [(11,753,1),(17,1563,2)]:
 R=[x for x in Y if (x[0]in (22,23) and x[6]<=lim) or (x[0]==m0 and x[6]<=lim+M[m0])]
 if m0==11:
    for m,k,j,s,P,z,c,wt,V0,V,O,I,cap,L0 in R:
        if m==11:
            assert k==9 and wt==-5*3666
            assert min(W(o,i)for o in range(9,13)for i in range(13))>=0
        else:
            assert k in (12,13)
            if k==13:assert 2*z-(C(k)-j-s-m)>=9
 def reduced(r):
    m,k,j,s,P,z,c,wt,V0,V,O,I,cap,L0=r
    if m0==11:
       a=-2336*(m==22)+876*(2*z-m)-3212*V-F(5,12)*wt+9374*(k==12 and m>=22)
    else:
       a=-146*(m==22)+146*(2*z-m)-730*V0-1752*V-F(2425,3666)*wt
    return c-wt-876*V0-1460*V-a
 c1=min(reduced(r)for r in R if r[0]==m0)
 c2=min(reduced(r)for r in R if r[0]!=m0)
 b=c1*k0+c2*(99-k0)+(-2336*9+5*9374 if m0==11 else -146*9)
 print(m0,len(R),c1,c2,b)
 assert b>=6740 and c2>=0
assert 4*(1950883-2354099)==-16505*99+1599*9+6740


K=1950883
assert 650*2399-(K-392496)==963
assert 963<964 and 963<4*292 and 963<392496-388204
assert (30223*60-K-292*28+18600*8)//292==10
print('PASS K=1950883; T+13N>=651 if N>0; at 650 N=0, F=26, h=13')
