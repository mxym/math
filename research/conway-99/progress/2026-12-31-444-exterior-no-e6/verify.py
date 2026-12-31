from fractions import Fraction as F
from itertools import product

def main():
    n=6; G=[[2*int(i==j) for j in range(n)] for i in range(n)]
    for i,j in ((0,1),(1,2),(2,3),(3,4),(2,5)):G[i][j]=G[j][i]=-1
    roots={tuple(int(i==j) for i in range(n)) for j in range(n)}
    todo=list(roots)
    while todo:
        c=todo.pop()
        for i in range(n):
            u=list(c);u[i]-=sum(G[i][j]*a for j,a in enumerate(c));u=tuple(u)
            if u not in roots:roots.add(u);todo.append(u)
    assert len(roots)==72
    assert all(sum(c[i]*G[i][j]*c[j] for i in range(n) for j in range(n))==2 for c in roots)
    W=[t for t in product((-1,0,1),repeat=n) if all(abs(sum(a*b for a,b in zip(t,c)))<=1 for c in roots)]
    assert len(W)==55 and (0,)*n in W
    L=[t for t in W if next((v for v in t if v),0)==1]
    assert len(L)==27 and {tuple(-x for x in t) for t in L}|set(L)|{(0,)*n}==set(W)
    a=[[F(x) for x in r]+[F(i==j) for j in range(n)] for i,r in enumerate(G)]
    for i in range(n):
        s=a[i][i];assert s>0;a[i]=[x/s for x in a[i]]
        for j in range(n):
            if i!=j:
                s=a[j][i];a[j]=[u-s*v for u,v in zip(a[j],a[i])]
    H=[[3*x for x in l[n:]] for l in a]
    assert all(x.denominator==1 for row in H for x in row)
    H=[[int(v) for v in row] for row in H]
    def prod(u,v):return sum(u[i]*H[i][j]*v[j] for i in range(n)for j in range(n))
    for x in L:
        assert prod(x,x)==4
        assert sorted(abs(prod(x,y)) for y in L if y!=x)==[1]*16+[2]*10
    assert 6*12*3//4==54 and 9*12*F(4,3)==144
    assert -4-5*2>-16 and -2*4-4*2==-16
    for m in (4,5):
        big=(m+1)//2;nopp=30-5*m
        need=16 if m==4 else 4*big
        assert (m-big)==2 and need>nopp
    assert 30-5*6==0 and -3*4-3>-16
    # Largest number of unoriented simply-laced roots in rank d without an exceptional component.
    cap=[0]
    for d in range(1,9):
        cap.append(max(cap[d-k]+max(k*(k+1)//2,k*(k-1) if k>=4 else 0) for k in range(1,d+1)))
    assert cap==[0,1,3,6,12,20,30,42,56]
    print('PASS 72 roots, 729 coordinate signatures -> 55 weights / 27 nonzero lines; 16+10 distinct-line inner products; multiplicities 4,5,6 excluded; coherent caps 42/56.')
if __name__=='__main__':main()

