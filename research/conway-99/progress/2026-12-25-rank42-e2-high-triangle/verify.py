from itertools import combinations, product
from fractions import Fraction as Q
pairs=list(combinations(range(3),2))
def gram(ss,pp):
    G=[[0]*8 for _ in range(8)]
    def setv(i,j,x):G[i][j]=G[j][i]=x
    for i,n in enumerate([22]*3+[38]*3+[23,99]):setv(i,i,n)
    for i in range(3):
        setv(i,3+i,11);setv(3+i,6,11);setv(3+i,7,-22)
    setv(6,7,-11)
    for (i,j),t,p in zip(pairs,ss,pp):
        e=4*(p+7)
        d=2*22**2+21*9-7*e
        g=d-2*2*22*11+4*99
        assert g==389-28*p
        setv(i,j,9)
        h=(7*t+9)//2
        setv(i,3+j,h);setv(j,3+i,h)
        hh=Q(g+14*t+9,4);assert hh.denominator==1
        setv(3+i,3+j,int(hh))
    return G
def dot(v,G,w):return sum(a*x*b for a,row in zip(v,G) for x,b in zip(row,w))
def tsum(v,w):return tuple(a+b for a,b in zip(v,w))
q=[tuple(int(j==i) for j in range(8)) for i in range(3)]
T=(0,0,0,1,1,1,0,0); dx=(0,0,0,0,0,0,1,0)
charge=(0,0,0,2,2,2,1,-9); center=(0,0,0,1,1,1,3,1)
lin=lambda v,w:sum(a*b for a,b in zip(v,w))
ncase=[0,0]
for st in product((-1,1),repeat=3):
    ss=st if sum(st)<0 else tuple(-t for t in st)
    assert sum(ss) in (-3,-1)
    for pp in [(14,)*3,(13,14,14),(14,13,14),(14,14,13)]:
        G=gram(ss,pp); D=42-sum(pp)
        for i in range(3):
            if 1 in ss and not any(t==1 and i in e for e,t in zip(pairs,ss)):continue
            B=tuple(q[i][j]-T[j]-int(j==7) for j in range(8));F=tsum(B,dx)
            assert (dot(T,G,T)-14*D,dot(q[i],G,T))==((102,13) if sum(ss)==-3 else (116,20))
            assert lin(B,charge)==3 and lin(B,center)==-4 and dot(B,G,dx)==-22
            assert dot(B,G,B)==65+14*D and lin(F,charge)==4 and dot(F,G,F)==44+14*D
            ncase[D]+=1
            for pnt in product((0,1),repeat=6):
                z,jj=pnt[:3],pnt[3:]
                for s in [-1,1]:
                    vals=[s*b for b in z]+[(b-2*j+s*b)//2 for b,j in zip(z,jj)]+[0,1]
                    assert lin(F,vals)==sum(jj)-(1+s)*sum(z)//2+s*z[i]-1
assert 3*22-6*9==12 and 0<12<22 and 44<46
assert 58+23-2*(7*2+8)==37 and 58+23-2*(7*3+8)<33
print('PASS: all eight signed triangles and all deficit-one placements;',ncase,'native witness checks')
