from math import comb
from collections import defaultdict
from itertools import combinations_with_replacement,combinations
from pathlib import Path
from hashlib import sha256
import subprocess,tempfile,sys,os

if not __debug__:raise RuntimeError('enable assertions')
def C(t):return t*(t-1)//2
mcap=[0,0,0,0,1,0,3,6,8,11,15,19,23,23,23]
plate13={(m,s):p for m,a,ps in [[17,29,[104,93,84,76]],[18,29,[120,111,101,93,83]],[19,30,[126,117,108,99,90]],[20,31,[132,124,114,107,96]],[21,32,[140,132,123,114]],[22,33,[147,138,129,120]],[23,34,[153,146,137,126]]] for s,p in enumerate(ps,a)}
plate13[23,38]=119

def profile(lower):
    # m through lines, k active tips, j paired among them.
    for k in range(6,15):
      for j in range(max(k-7,0),k//2+1):
        d=14-k;w=7-k+j;v=C(d)-w
        for m in range(2,mcap[k]+1):
          if k==12 and j==6 and m>20:continue
          for s in range(max(m,5),min(5*m,C(k)-j-m,84-2*m-v)+1):
            if k>=10 and (k,j,m,s)not in lower:continue
            if k==12 and j==5 and s<m+12:continue
            if (k,j,m) in ((11,5,18),(11,4,19))and s<32:continue
            if k==12 and m==22 and s<35:continue
            if k==12 and m==23 and s!=37:continue
            if s*((k-2)//2)<5*m:continue
            if k<10:
                costs=sorted(((k-2-(a<2*j)-(b<2*j))//2 for a in range(k) for b in range(a)),reverse=True)
                if sum(costs[:s])<5*m:continue
            P=max(lower.get((k,j,m,s),0),max(5*m*t-C(t+1)*s for t in range(6)))
            if k==13:P=max(P,plate13.get((m,s),0))
            if k==12 and (m,s)==(23,37):P=max(P,126)
            if k==12 and (m,s)==(22,35):P=max(P,122)
            if k==11:P=max(P,{(4,18,30):95,(4,19,32):96,(5,18,32):85}.get((j,m,s),0))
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
                u=min(d,I//11)if L>=11 else 0
                if cap>3:u=min(u,(d*cap-O)//(cap-3))
                wmin=-u
                if cap>10:
                    forced=max(0,(O-10*d+cap-11)//(cap-10))
                    wmin+=max(0,forced-(I//4 if L>=4 else 0))
                q=base+1184*wmin-1022*(2*z-m)-1015*(m%2==0)+584*V0+2044*V
                yield m,k,j,s,P,z,q+16505

def initial(old):
    assert sha256((old/'tip.cpp').read_bytes()).hexdigest()=='d58d5851502772ad1561d71cbb5e4e5ec10d81c326ef39eadde2642bf6a2d54d'
    with tempfile.TemporaryDirectory()as d:
        w=Path(d)/'tip'
        subprocess.run([os.environ.get('CXX','g++'),'-O3','-std=c++17',old/'tip.cpp','-o',w],check=True)
        f=subprocess.run([w],check=True,stdout=-1).stdout
    rows={tuple(v[:4]):v[4] for v in (list(map(int,l.split()))for l in f.splitlines())}
    assert len(rows)==2523
    return rows

def check(rows):
    mins=defaultdict(lambda:10**9)
    for m,k,j,s,P,z,c in rows:
        mins[m]=min(mins[m],c)
    costs=[mins[m]for m in range(2,24)]
    assert costs==[14692,8268,19134,12710,12448,17152,11326,21594,12848,7884,18166,12326,9144,17060,11250,6286,2520,4012,8114,5242,0,0]
    print("minimum excess by multiplicity, m=2,...,23",costs)
    # If the extra term is <8860, find every possible set of small m.
    assert min(costs[:-2])*4>=8860
    opts=[]
    for E in range(9,100,2):
        for n in range(4):
            for L in combinations_with_replacement(range(2,22),n):
                budget=1015*(E-9)+sum(mins[m]for m in L)
                if budget>=8860:continue
                count22=E-sum(m%2==0 for m in L);count23=99-count22-len(L)
                if min(count22,count23)<0 or (sum(L)+22*count22+23*count23)%16:continue
                opts.append((E,L,budget))
    print("cheap residues",opts)
    assert opts==[(9,(11,),7884),(9,(18,18,18),7560)]
    def small(t,top):
        return {(k,j,s,z)for m,k,j,s,p,z,c in rows if m==t and c<top}
    assert small(11,8860)=={(9,3,19,26)}
    assert small(18,8860-2*2520)=={(11,5,32,13)}
    # For regular rows, limit the costs by the residual payment.
    for m,k,j,s,p,z,c in rows:
        if m<22 or c>=1300:continue
        G=C(k)-j-s-m
        assert k in (12,13,14)
        if k==13:assert 2*z-G>=9
        if k==12:assert 2*z-G-min(z,12)>=2
        if k!=13:assert c>=260
    assert 2*9+3*2>2*11 and 7884+5*260>=8860
    # On the three unused tips in the m=18 case, the mate edge carries L lines.
    assert [(L,x,y)for L in range(13)for x in range(3)for y in range(3)
            if L+max(x,y)<=11 and L+x+y==13]==[(9,2,2)]
    assert min(18,24-18,11,12)<9 and 10<11
    assert comb(3,2)==3 and 3*2520+5*260==8860

def constants():
    for d in range(2,9):
        assert min(q+max(0,d-2-2*q) for q in range(13))==(d-1)//2
    for d in range(9):
        for cap in range(13):
            for a in range(10*d+1,cap*d+1):
                assert cap>=11
                n=(a-10*d+cap-11)//(cap-10)
                assert (n-1)*cap+(d-n+1)*10<a<=n*cap+(d-n)*10
    assert 2354099+(-16505*99+1015*9+8860)//4==1950099
    K=min(1950099,1951289,1951148,1952298,1950623,1950600,1951005,1961180,1969274,1976894,1950761,1969355,1950063,2047247)
    assert K==1950063 and 649*2399<K-392496<=650*2399
    slack=650*2399+392496-K
    assert slack==1783 and slack//964==1 and slack<392496-388204
    assert 13-slack//292==7 and 13-(slack-964)//292==11
    assert (60*30223+140624-K)//292==13
    print("PASS K>=1950063; T+13N>=650")

if __name__=='__main__':
    old=Path(sys.argv[1]).resolve()if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/"2027-01-01-ordinary-two-way-price-546"
    rows=list(profile(initial(old)))
    check(rows);constants()

