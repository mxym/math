"""Exact incident-list prices on the three necessary occupation lists at 650."""
from collections import Counter
from pathlib import Path
from hashlib import sha256
from math import comb
from fractions import Fraction
import argparse,sys,runpy
if not __debug__:raise RuntimeError('enable assertions')
root=Path(__file__).resolve().parent
ap=argparse.ArgumentParser()
ap.add_argument('--mixed',type=Path,default=root.parent/'2027-01-01-ordinary-mixed-651')
ap.add_argument('--tips',type=Path,default=root.parent/'2027-01-01-ordinary-two-way-price-546')
args=ap.parse_args()
mixed=args.mixed.resolve()
for name,hh in [
    ('verify.py','a07b80f581fc687bb4ab341af5767dd9d51b0729ee84fc651972ca4167a6cca6'),
    ('price.cpp','bab3c0fdc9abe208834fb25da12fa49714b89eec62d4e088a144a3d198edc133'),
    ('weights.txt','133168fc49f4f3f155d5e4d1018bd86d92930ad5cda31d5092228c53210c3c96')]:
    assert sha256((mixed/name).read_bytes()).hexdigest()==hh
sys.argv=[str(mixed/'verify.py'),str(args.tips.resolve())]
mixed_data=runpy.run_path(sys.argv[0])
C=mixed_data['C']
W=mixed_data['W']
def adjusted(r):
    m,k,j,s,P,z,c,*other=r
    if (k,j,m,s) in [(12,5,22,35),(12,5,23,37)]:
        assert P==(122 if m==22 else 126)
        P+=1;c+=292
    return m,k,j,s,P,z,c,*other
Y=[adjusted(row) for row in mixed_data['Y']]
M={m:min(r[6] for r in Y if r[0]==m)for m in range(2,24)}
assert M==mixed_data['M']
# Nondecreasing order of (old price, outgoing, incoming). Repetition allowed.
def options(r,limit):
 m,k,j,s,P,z,c,wt,V0,V,O,I,cap,L0=r
 G=C(k)-j-m-s; d=14-k; w=7-k+j; v=C(d)-w;R=84-2*m-s-v
 maxo=min(2*m,m+R,I+m-2*z+R,m+R-z+2*v+12*w)
 mini=max(0,2*z-G)
 end=limit+M[m]-c+wt
 if not d:
    if O==0 and mini==0:yield ()
    return
 # Each slot is (outgoing,incoming) at this site.
 S=sorted((W(a,b),a,b)for a in range(max(0,O-(d-1)*cap),min(cap,maxo)+1)for b in range(max(0,mini-(d-1)*L0),min(L0,I)+1))
 mark=min(m,k-1,12);mate=min(m,k,24-m,12)
 def gen(q,p,x,y,avail,lo,hi):
    if q==0:
     if x>=O and y>=mini and x-y<=m-2*z+R:yield ()
     return
    for i in range(p,len(S)):
     co,a,b=S[i]
     if q*co>avail:break
     if x+a>maxo or x+a+(q-1)*cap<O or y+b>I or y+b+(q-1)*L0<mini:continue
     u=lo-(a>mark);v=hi-(a>mate)
     if min(u,v)<0:continue
     for opt in gen(q-1,i,x+a,y+b,avail-co,u,v):yield((a,b),)+opt
 yield from gen(d,0,0,0,end,2*w,d-2*w)

def check(index,E,short,counts,mults):
    assert len(mults)==88
    delta,arrow,triangle,heavy,dbl=mults[:5]
    assert max(arrow,triangle,heavy,dbl)<=0
    fee=dict(zip((11,17,19,22,23),mults[5:10]))
    def cost(a,b):
        if a==b:return 0
        return (1 if a>b else -1)*mults[10+C(max(a,b))+min(a,b)]
    limit=10595-1599*(E-9)-sum(M[t]for t in short)
    assert limit>=0 and sum(counts.values())==99 and sum(m*n for m,n in counts.items())==2256
    assert sum(n for m,n in counts.items()if not m%2)==E
    rows=[x for x in Y if x[0] in counts and x[6]<=limit+M[x[0]]]
    nr=Counter();least=10**9
    for r in rows:
        m,k,j,s,P,z,c,wt,V0,V,O,I,cap,L=r
        H=(1 if k<14 else 4)if 20<=m<=22 and s>=39+(k>=13)else 0
        if m>=22:
            assert k>=12
            if k<14:assert O-(13-k)*cap>=4
        if m==17:assert k==11 and j==5 and O>=14
        base=19012*k+292*P-13133*m-730*(2*z-m)-1599*(m%2==0)+16505
        assert base==c-wt-876*V0-1460*V
        for pairs in options(r,limit):
            both=int(m>=22 and len(pairs)==2 and all(i<=3 for o,i in pairs))
            if both and len(short)==1:continue
            nr[m]+=1
            hh=sum(1 if m+o>=34 else -int(i>=11) for o,i in pairs)-2*H
            rhs=fee[m]+delta*(2*z-m)+arrow*V0+triangle*V+heavy*hh+dbl*both
            rhs+=sum(cost(o,i)for o,i in pairs)
            assert 4*base>=rhs,(r,pairs,4*base,rhs)
            least=min(least,4*base-rhs)
    bound=4*1599*(E-9)+sum(fee[m]*n for m,n in counts.items())+dbl*(len(short)>1)
    assert set(counts)==set(nr)
    print('list',index,'profiles',len(rows),'decorations',dict(nr),'min slack',least,'lower',Fraction(bound,4),flush=True)
    assert bound>4*10592
    return bound,len(rows),sum(nr.values())
prices=[list(map(int,t.split()))for t in (root/'prices.txt').read_text().splitlines()]
assert len(prices)==3
for j,(E,q,n,t)in enumerate([(9,(11,),9,89),(9,(17,17),9,88),(11,(17,19),11,86)]):
    b,l,z=check(j+1,E,q,Counter(q)+Counter({22:n,23:t}),prices[j])
    assert (b,l,z)==[(58984,57,184722),(48942,60,7946),(44792,16,126)][j]
print('PASS: joint 650 impossible; T+13N>=651 on all palettes')
