from itertools import product
from functools import cache
from math import comb
def phi(s,n):
    j,r=divmod(s,n)
    return n*j*j+(2*j+1)*r
@cache
def key(a):
    out=[]
    for p,q in product(range(a+1),repeat=2):
        for r in range(2*a+1):
            e=p+q+r-2*a
            if 0<=e<=a:
                out.append((p,q,r,e,p*p+q*q+phi(r,2)))
    return out
@cache
def cost(A,B,D):
    m=A+B+D; ans=None
    for p,q,r,e,v in key(A):
        for P,Q,R,E,V in key(B):
            h=(2*m*m+(A+D)**2+(B+D)**2+v+V
               +phi(3*m-D-p-P,10)+phi(3*m-D-q-Q,10)
               +phi(2*m-r-R,16)+phi(2*(A+D)+E,8)+phi(2*(B+D)+e,8)
               +phi(5*m-3*D-e-E,35))
            if ans is None or h<ans:ans=h
    return ans
def base(m):return 14*m+4*m*m
tab={}
for m in range(4,10):
    tab[m]=[cost(m-d,0,d) for d in range(m+1)]
    print(m,tab[m])
assert tab[5][0]>base(5)+6 and tab[7][3]>base(7) and tab[7][4]==base(7)-2
assert [d for d in range(8) if tab[7][d]<=base(7)]==[4]
assert min(tab[8])>base(8) and min(tab[9])>base(9)+6
ten=[];eleven=[]
for m in (10,11):
    for A in range(5):
        for B in range(A,5):
            D=m-A-B
            if m==10:
                if any(x>7 or x==7 and D!=4 for x in (A+D,B+D)):continue
                ten.append((A,B,D))
            else:
                if max(A+D,B+D)>8:continue
                eleven.append(((A,B,D),cost(A,B,D)))
assert ten==[(3,3,4),(4,4,2)]
assert eleven==[((3,3,5),646),((3,4,4),644),((4,4,3),642)]
print('ten',ten,'eleven',eleven)
# independent six-station algebra, in the order d_p,d_q,d_a,d_b,1_C,1
G=((23,2,-5,-5,3,-11),(2,23,-5,-5,3,-11),(-5,-5,23,2,-4,-11),(-5,-5,2,23,-4,-11),(3,3,-4,-4,22,22),(-11,-11,-11,-11,22,99))
def g(v,w):return sum(x*y*G[i][j] for i,x in enumerate(v)for j,y in enumerate(w))
def dot(v,w):return sum(x*y for x,y in zip(v,w))
def norm(m,a,b,ts,sign,v):
    return 18*m+2*ts + g(v,v) +14*sign*(m*(v[0]+v[1])-a*v[2]-b*v[3])
q=(1,1,1,1,-2,-9)
sw=(-3,-3,0,1,2,-1)
assert dot(q,sw)==0 and norm(8,4,8,4*28+3,1,sw)==24
src=(-2,-2,0,-1,1,-1)
dbl=(1,1,-1,-1,-1,0)
for v,s,b in [(src,1,0),(dbl,-1,4)]:
    assert dot(q,v)==2 and dot(G[4],v)==-8
    for e in (0,1):assert norm(4,4,b,24-e,s,v)==30-2*e
assert 118>16*7 and 3*18+2*3*3>9*7 and 2*18+2*3>4*7
print('PASS cap partitions, both quartet inverses, neutral-24 exclusion')
