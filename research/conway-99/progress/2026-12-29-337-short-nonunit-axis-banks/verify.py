from fractions import Fraction as F
from math import comb,ceil,floor
from itertools import product
from functools import cache

def fit(t,e,s,es,cross,h1,h2,g2):
    # Evaluations Gram on sum(simple) and marked sum. h1,h2 are constant evaluations.
    gs=F(27*s-18*es+s*s,63); v=F(cross,63); gg=F(g2,63)
    if gs<=0:
        assert gs<0 or h1; return None
    det=gs*gg-v*v
    if det<0:return None
    if det==0:
        if h1*gg!=h2*v:return None
        gain=h1*h1/gs
    else:gain=(gg*h1*h1-2*v*h1*h2+gs*h2*h2)/det
    rank=ceil(F((28*t)**2, (783+t)*t+126*e))
    return gain,45-rank

def profiles(r,ty):
    ps=set();raw=0
    if ty=='one':
        s=2*r-4
        for a in range(1 if r==15 else 2):
            for ep in range(comb(r-3,2)+1):
                es=4*r-8+4*(ep+a)
                p=fit(r-2,ep+a,s,es,s-9*(8+2*a),1-F(s,6),F(1,3),28)
                if p:
                    v,D=p;R=26-F(r,2)-v
                    if R>0:ps.add((R,D));raw+=1
    else:
        g=int(ty=='adj');s=2*r-8
        for a,b in product(range(2 if g else 3),repeat=2):
            if (g and r==15 and (a or b)) or (not g and (a+b>2 or (r<=16 and a+b))):continue
            for ep in range(comb(r-4,2)+1):
                em=ep+2*(a-b)
                if em<0 or em>comb(r-4,2):continue
                if not g and r<=16 and min(ep,em)<1: continue
                es=4*r-32+4*g+2*(ep+em);et=es+16-3*g+2*(a+b)
                p=fit(s+2,et,s,es,2*s-9*(16-4*g+2*(a+b)),-F(s,6),F(2,3),58-18*g)
                if p:
                    v,D=p;R=26-F(r,2)-v
                    if R>0:ps.add((R,D));raw+=1
    # Enlarging to a greater R and greater D can use same augmented coordinate, since the dimension already includes one constant.
    return raw,sorted(v for v in ps if not any(v!=w and w[0]>=v[0] and w[1]>=v[1] for w in ps))

def bill(R,D,r,d):
    s=R-d;l=R-(41-r);best=10**10
    if s<0:best=min(best,floor(1+R/(-s)))
    c0=R*R/D+l*s
    if -(l+s)>=0 and c0>0:best=min(best,floor((R-l)*(R-s)/c0))
    # For integral t, the adjacent-integer factors can also certify nonpositivity.
    for gap in [0,1]:
        for off in range(-110,1):
            a=F(off,2) if gap==0 else R+off
            A=2*a+gap;B=a*(a+gap)
            c0=-(A+s)*R*R/D-B*s
            c1=3*R*R/(D+2)+A*s+B
            if A+s<=0 and c0>0 and c1>=0:
                best=min(best,floor((R-a)*(R-a-gap)*(R-s)/c0))
    return best
def turan(m,k):
    a,b=divmod(m,k);return k*comb(a,2)+b*a
def clique(r,d):
    sq={1,2,4};R=(5-4*r)%7; disc=((2*r)%7 in sq)
    # All minimal-distance clique members have the Gram d I+(R-d)J mod 7.
    # Reject a nonsquare determinant if taking 5 independent vectors in a space of square discriminant (and conversely).
    for k in range(2,9):
        eig=(d+(R-d)*k)%7;rank=k-(eig==0)
        if rank>5 or (k==5 and rank==5 and ((pow(d,k-1,7)*eig%7 in sq)!=disc)):return k-1
    raise AssertionError
EXPECTED={
 (15,'one'):[(275,275)],(15,'non'):[(173,173)],(15,'adj'):[(153,153)],
 (16,'one'):[(172,172),(76,76)],(16,'non'):[(107,107),(47,47)],(16,'adj'):[(107,107),(47,47)],
 (17,'one'):[(116,116),(41,41),(15,13)],(17,'non'):[(82,82),(33,33),(14,12)],(17,'adj'):[(74,74),(29,29),(13,11)]}
def run():
    for r in (15,16,17):
        for ty in ['one','non','adj']:
            raw,p=profiles(r,ty)
            out=[]
            for d in range(15,r+1):
                k=clique(r,d); bounds=[];qbounds=[]
                for R,D in p:
                    B=bill(R,D,r,d);assert B<1000
                    bounds.append(B)
                    # Every subset of m also has all transverse radii >=d.
                    bad=next((m-1 for m in range(2,B+1) if 2*turan(m,k)+d*m*(m-1)>R*m*m),B)
                    qbounds.append(min(B,bad))
                out.append((max(bounds),max(qbounds)))
            print(r,ty,raw,len(p),out,flush=True)
            if EXPECTED:assert out==EXPECTED[r,ty]
if __name__=='__main__':run();print('PASS')
