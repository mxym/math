from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import ceil

# h,z,u1,u2,u3 abstract Gram, in the center convention.
base=[[Q(42),0,0,0,0],[0,Q(31,2),Q(-7,2),Q(-7,2),Q(-7,2)]]
for i in range(3):
    base.append([0,Q(-7,2)]+[21*(i==j)-Q(7,2) for j in range(3)])
def vec(*v):return tuple(Q(i) for i in v)
def add(*vs):return tuple(sum(x) for x in zip(*vs))
def scale(v,c):return tuple(x*c for x in v)
def neg(v):return scale(v,-1)
def sub(a,b):return add(a,neg(b))
def dot(a,b):return sum(a[i]*base[i][j]*b[j] for i,j in product(range(5),repeat=2))
def sq(v):return dot(v,v)
h,z,*u=[tuple(Q(i==j) for i in range(5)) for j in range(5)]
hh=scale(h,Q(1,2));x=add(z,hh);y=sub(z,hh)
T=[add(e,hh) for e in u];U=[sub(e,hh) for e in u]
c=[neg(add(z,e)) for e in u];w=add(z,*u);p=[x,y,w];six=p+c
assert add(*six)==(0,)*5 and all(sq(t)==26 for t in six)
assert all(sq(sub(i,j))==42 for row in (p,c) for i,j in combinations(row,2))
assert all(sq(add(a,b))==28 for a,b in product(p,c))
G=[neg(add(*[q for j,q in enumerate(u) if i!=j])) for i in range(3)]
assert [neg(add(y,b)) for b in c]==T and [neg(add(x,b)) for b in c]==U
assert [neg(add(w,b)) for b in c]==G
arr={(i,j):neg(add(p[i],c[j])) for i,j in product(range(3),repeat=2)}
for ((i,j),a),((k,l),b) in combinations(arr.items(),2):
    assert dot(a,b)==(7 if i==k or j==l else -14)
    assert (i!=k and j!=l)==((i+j)%3==(k+l)%3 or (i-j)%3==(k-l)%3)
for i,j in combinations(range(3),2):
    g=neg(add(u[i],u[j]))
    assert add(neg(z),scale(g,Q(1,2)))==scale(add(c[i],c[j]),Q(1,2))

# An arbitrary choosing of two roots among twelve in each block; verify
# every local root possibility separately, no assumption of simultaneous feasibility.
for kind in ('X','Y','W','I0','I1','I2','T0','T1','T2','U0','U1','U2','D01','D02','D12'):
    group=kind[0] in 'XYWI'
    for chosen in ((0,1) if group else (0,)):
        if kind=='X': hr,a,nt=1,chosen,[0]*3
        elif kind=='Y': hr,a,nt=-1,chosen-1,[-1]*3
        elif kind[0]=='T':
            i=int(kind[1]);hr,a,nt=1,0,[int(k==i) for k in range(3)]
        elif kind[0]=='U':
            i=int(kind[1]);hr,a,nt=-1,-1,[-int(k!=i) for k in range(3)]
        else:
            hits=[] if kind=='W' else list(map(int,kind[1:]))
            hr=0;nt=[-int(k in hits) for k in range(3)]
            a=chosen-1 if kind=='W' else -chosen if kind[0]=='I' else 0
        yr=a-hr
        cr=[-1-yr-t for t in nt]
        wr=a+1+sum(nt)-2*hr
        vals=[a,yr,wr,*cr]
        assert min(vals)>=-1 and max(vals)<=1 and sum(vals)==-2
        if group and chosen:
            ix=['X','Y','W','I0','I1','I2'].index(kind)
            assert [k for k,e in enumerate(vals) if e==1]==[ix]
        else:assert 1 not in vals

assert 57-(3*18-3*3)==12 and 18-2*3==12 and 21-3*3==12
assert 6*12+6*3+3*3==99
ds=[i for i in range(7,13) if i!=8]
assert [(d,62-2*d) for d in ds if (62-2*d)%14==0]==[(10,42)]
assert ceil((3696-851)/3)==949
assert 42*84**2-29*(108*84+1120)==784
assert 42*(2*84+1)>29*108 and 108*29//42==74

# Enumerate all three possible six-cycle matching holonomies at the 18 core sites.
def rank(A):
    t=[list(map(Q,r)) for r in A];i=0
    for j in range(len(t[0])):
        k=next((k for k in range(i,len(t)) if t[k][j]),None)
        if k is None:continue
        t[i],t[k]=t[k],t[i]; piv=t[i][j];t[i]=[e/piv for e in t[i]]
        for r in range(i+1,len(t)):
            c=t[r][j]
            if c:t[r]=[a-c*b for a,b in zip(t[r],t[i])]
        i+=1
    return i
for P in permutations(range(3)):
    A=[[0]*18 for _ in range(18)]
    for k in range(6):
        for i,j in combinations(range(3*k,3*k+3),2):A[i][j]=A[j][i]=1
    for i,j in product(range(3),repeat=2):
        if i!=j:
            for k in range(3):
                a=3*i+k;b=9+3*j+(P[k] if (i,j)==(2,1) else k)
                A[a][b]=A[b][a]=1
    K=[[27*(i==j)+1-9*A[i][j] for j in range(18)] for i in range(18)]
    assert rank(K)==16

# Closed-walk translations are twice the transported midpoint offset.
for length in range(1,9):
    gs=range(1,length+1)
    for start in (2,19,-3):
        v=start
        for g in gs:v=g-v
        assert v==(-1)**length*start+sum((-1)**(length-i)*i for i in gs)
print("PASS: k=3 hexad, six real 2-of-12 blocks, nonliteral-prism invoice identities, radius bound 83, odd component 0/2 and corrected 949-axis floor")

