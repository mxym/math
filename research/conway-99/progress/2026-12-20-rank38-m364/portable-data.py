#!/usr/bin/env python3
"""Portable two-dimensional and ternary fixed-wing input generator for M #364.
Output little-endian binary, either identical to the corresponding grounded
NumPy data generator or a human-readable summary with --info. No graph claim
is inferred from a single surviving word or local star."""
import argparse, array, itertools, math, struct, sys
from fractions import Fraction
from functools import reduce
def pivar(mask):
    rows=[(1,1),(2,3),(0,4),(2,5),(3,5),(0,4)]; used=[0]*6; perm=[]
    for i,xy in enumerate(rows):
        for j in (xy[::-1] if mask>>i&1 else xy):
            perm.append(2*j+used[j]);used[j]+=1
    assert sorted(perm)==list(range(12))
    return perm
def wing(p):
    w=[set()for j in range(36)]
    def add(i,j): w[i].add(j);w[j].add(i)
    for i in range(36):add(i,i^1)
    for i in range(12):add(i,i+12);add(i+12,i+24);add(i+24,p[i])
    assert all(len(x)==3 for x in w)
    return w
def split7(G):
    n=len(G); T=[[x%7 for x in r]for r in G]; I=[];k=0
    for j in range(n):
        s=next((i for i in range(k,n) if T[i][j]),None)
        if s is None:continue
        T[k],T[s]=T[s],T[k]; a=pow(T[k][j],-1,7);T[k]=[(t*a)%7 for t in T[k]]
        for i in range(k+1,n):
            t=T[i][j]
            if t:T[i]=[(x-t*y)%7 for x,y in zip(T[i],T[k])]
        k+=1;I.append(j)
    T=[[G[i][j]%7 for j in I]+[int(i==j)for j in I]for i in I];dt=1
    for j in range(k):
        s=next(i for i in range(j,k)if T[i][j])
        if j!=s:T[j],T[s]=T[s],T[j];dt=-dt
        v=T[j][j];dt=dt*v%7;q=pow(v,-1,7);T[j]=[x*q%7 for x in T[j]]
        for i in range(k):
            if i!=j:
                v=T[i][j]
                if v:T[i]=[(x-v*y)%7 for x,y in zip(T[i],T[j])]
    N=[[0]*n for j in range(n)]
    for z,i in enumerate(I):
        for t,j in enumerate(I):N[i][j]=T[z][t+k]
    ker=None
    if k==35:
        v=next(j for j in range(n)if j not in I);ker=[-sum(N[i][j]*G[j][v] for j in I)%7 for i in range(n)];ker[v]=1
        assert not any(sum(x*y for x,y in zip(r,ker))%7 for r in G) and sum(ker)%7==0
    return I,N,dt%7,ker
def grounded(W):
    n=len(W)-1;H=[[Fraction(3 if i==j else -int(j in W[i]))for j in range(n)]+[Fraction(i==j)for j in range(n)]for i in range(n)]
    tau=Fraction(1)
    for j in range(n):
        a=H[j][j];assert a>0;tau*=a; H[j]=[x/a for x in H[j]]
        for i in range(n):
            if i!=j:
                t=H[i][j]
                if t:H[i]=[x-t*y for x,y in zip(H[i],H[j])]
    H=[r[n:]for r in H];den=math.lcm(*(v.denominator for r in H for v in r));T=[[int(v*den)for v in r]+[0]for r in H]+[[0]*(n+1)]
    assert tau.denominator==1 and int(tau)%den==0
    return int(tau),den,T
def legalwords(W):
    n=len(W);Q=[[0 if i==j else 2-int(j in W[i])-len(W[i]&W[j])-int(i//12==j//12)for j in range(n)]for i in range(n)]
    allbits=(1<<n)-1;allow=[sum(1<<j for j,v in enumerate(r)if v>0)for r in Q]
    inside=[sum(1<<j for j in ({i}|z))for i,z in enumerate(W)]
    P=[]
    for s in (0,12,24):
        ps=[];P.append(ps)
        for i,j in itertools.combinations(range(s,s+12),2):
            if (i^1)==j or not Q[i][j]:continue
            ps.append(((i,j),(1<<i)|(1<<j),allow[i]&allow[j],inside[i]|inside[j],inside[i]&inside[j]))
    words=[]
    for tp,_,pa,p0,p1 in P[0]:
        for tq,bq,qa,q0,q1 in P[1]:
            if bq&~pa or p0&q1 or p1&q0:continue
            good=pa&qa;t0=p0|q0;t1=p1|q1|(p0&q0)
            for tr,br,_,r0,r1 in P[2]:
                if not (br&~good or r0&t1 or r1&t0):words.append(tp+tq+tr)
    return words,Q
def gen(mask,info):
    p=pivar(mask);W=wing(p);G=[[0 if i==j else 4-int(j in W[i])for j in range(36)]for i in range(36)]
    I,N,dt,ker=split7(G);tau,den,T=grounded(W);assert (len(I)==36)==bool(tau%7)
    words,Q=legalwords(W);rows=bytearray();curr=bytearray();hrows=array.array('q');g=36*den
    init=[4*sum(x)%7 for x in zip(*N)];baseT=[-sum(x)for x in zip(*T)]
    pp7={};ppR={}
    for s in (0,12,24):
        for i,j in itertools.combinations(range(s,s+12),2):
            pp7[i,j]=[(a+b)%7 for a,b in zip(N[i],N[j])]
            ppR[i,j]=[6*(a+b)for a,b in zip(T[i],T[j])]
    nj=ns=0
    for z in words:
        groups=z[:2],z[2:4],z[4:];w7=[pp7[i]for i in groups]
        f=[(a-b-c-d)%7 for a,b,c,d in zip(init,*w7)];base=4*sum(f)%7;norm=(-base+sum(f[i]for i in z))%7
        rows.extend(bytes(z+tuple(f)+(base,norm)))
        if ker:curr.append(-sum(ker[i]for i in z)%7)
        v=[a+b+c+d for a,b,c,d in zip(baseT,*(ppR[i]for i in groups))]
        hs=3*den+sum(v);dv=108*den+hs-6*sum(v[i]for i in z);out=[-6*x for x in v]+[hs,dv]
        g=reduce(math.gcd,out,g);hrows.extend(out)
        if 2 in z and 5 in z:nj+=1;ns+=dv>=0
    scale=36*den//g;fmt=1 if dt in (1,2,4) else 3;assert Q[2][5]==1 and sys.byteorder=='little'
    if info:
        print(mask,p,len(words),tau,len(I),dt,scale,nj,ns);return
    fp=sys.stdout.buffer;fp.write(struct.pack('<I',len(words)));fp.write(bytes(int(j in w)for w in W for j in range(36)));fp.write(rows);fp.write(struct.pack('<qi',scale,fmt))
    fp.write(array.array('q',(v//g for v in hrows)).tobytes());fp.write(curr)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('mask',type=int);ap.add_argument('--info',action='store_true');a=ap.parse_args();gen(a.mask,a.info)
