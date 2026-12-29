"""Independent, exact literal 39-site sample cross-check in the standard library."""
from fractions import Fraction as Q
from itertools import permutations
def check(path):
    pp=list(permutations(range(3))); samples=0
    def checkone(u,v,w0,w1):
        N=[[0]*39 for _ in range(39)];edge=lambda i,j:(N[i].__setitem__(j,1),N[j].__setitem__(i,1))
        edge(0,1);edge(0,2);edge(1,2)
        for ax in (0,6):
            for x in range(3):
                for y in range(3):
                    if x!=y:edge(27+ax+x,27+ax+3+y)
        for s,(t,win) in enumerate(((u,3),(v,15))):
            cs=[i for i in range(36)if t>>i&1];assert len(cs)==12
            for j,(i,k)in enumerate(map(lambda h:divmod(h,6),cs)):
                edge(s,win+j);edge(win+j,27+i);edge(win+j,33+k)
        def ids(mask,w,c):
            return [w+i for i,h in enumerate(h for h in range(36)if mask>>h&1)if (h//18)*2+(h%6)//3==c]
        for c,w in enumerate((w0,w1)):
            a=[w//216,w//36%6,w//6%6,w%6]
            U=[ids(u,3,e)for e in (c,3-c)];V=[ids(v,15,e)for e in (c,3-c)]
            for pair,pm in zip([(U[0],U[1]),(V[0],V[1]),(U[0],V[1]),(U[1],V[0])],a):
                for i in range(3):edge(pair[0][i],pair[1][pp[pm][i]])
        assert all(sum(x*y for x,y in zip(N[i],N[j]))<=2-N[i][j]for i in range(39)for j in range(i))
        assert [sum(t)for t in N]==[14,14,2]+[5]*24+[6]*12
        A=[[Q(3*(i==j)-N[i+3][j+3])for j in range(24)]+[Q(N[i+3][27+j])for j in range(12)]for i in range(24)]
        for i in range(24):
            h=A[i][i];A[i]=[x/h for x in A[i]]
            for j in range(24):
                if j!=i and A[j][i]:
                    w=A[j][i];A[j]=[x-w*y for x,y in zip(A[j],A[i])]
        M=[[Q(3*(i==j)-N[27+i][27+j])-sum(N[k+3][27+i]*A[k][24+j]for k in range(24))+Q(3,4) for j in range(12)]for i in range(12)]
        assert all((5040*m).denominator==1 for r in M for m in r) and M==list(map(list,zip(*M)))
        for a in range(4):
            v=[[1]*12,[1]*6+[-1]*6,[1]*3+[-1]*3+[0]*6,[0]*6+[1]*3+[-1]*3][a]
            tgt=[2,1,Q(21,5),Q(21,5)][a]
            assert [sum(x*y for x,y in zip(r,v))for r in M]==[tgt*x for x in v]
    for i,t in enumerate(path.read_text().splitlines()):
        if i not in (0,1,13,137,501,997,1999,3201,4507,6005,7303,8976):continue
        row=list(map(int,t.split()));key,u,v,n=row[:4];w0=row[4:4+n];m=row[4+n];w1=row[5+n:];assert len(w1)==m
        checkone(u,v,w0[n//2],w1[m//2]);samples+=1
    assert samples==12;print('12 independent literal codegree, rational Schur, and invariant-space checks passed.')

