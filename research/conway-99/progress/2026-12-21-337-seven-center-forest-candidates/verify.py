from itertools import combinations, permutations, product
P=list(combinations(range(7),2))
PC=[bin(i).count('1')for i in range(128)]
SG=[(7-2*PC[q],tuple(1-2*((q>>i)&1)for i in range(7)))for q in range(128)]
def lower(a):return 14 if a==0 else 21 if abs(a)==1 else 11*abs(a)
def coord(a,t,x):
    if x*x+x>t-11*a or x*x-x>t+11*a:return False
    for s in (-1,1):
        c=a+s;v=t+23+2*s*(7*x+2*a)
        if v<lower(c) and (c,v)!=(0,0):return False
    if (a==0 and t==24 or abs(a)==3 and t==35) and abs(x)>1:return False
    return True
def masks(h):
    A=[0]*7
    while h:
        j=(h&-h).bit_length()-1;h^=1<<j
        x,y=P[j];A[x]|=1<<y;A[y]|=1<<x
    return A
def e(A,s):
    return sum(PC[A[i]&s]for i in range(7)if (s>>i)&1)//2
def canon(A,d,b):
    keys=sorted(set(zip(d,b)))
    buckets=[[i for i in range(7)if (d[i],b[i])==k]for k in keys]
    order=[i for buck in buckets for i in buck]
    h=min(sum(((A[q[i]]>>q[j])&1)<<k for k,(i,j)in enumerate(P))
        for p in product(*(permutations(buck) for buck in buckets))
        for q in [sum(p,())])
    return h,tuple(b[i]for i in order)
def enumerate_cores():
    counts=[0]*5;ans={}
    for h in range(1<<21):
        A=masks(h);d=[PC[a]for a in A]
        if any(x>y for x,y in zip(d,d[1:])):continue
        counts[0]+=1
        if any(PC[A[i]&A[j]]>2-((A[i]>>j)&1)for i,j in P):continue
        counts[1]+=1
        z=sum((d[i]&1)<<i for i in range(7));nz=127^z;zz=PC[z]
        E=sum(d)//2
        signedE=[E-2*sum(PC[A[i]&(127^q)]for i in range(7)if (q>>i)&1)for q in range(128)]
        for pp in range(128):
            p=PC[pp]
            if p>2 or pp&z or p==2 and e(A,pp):continue
            counts[2]+=1;nnz=nz^pp;n=PC[nnz]
            if 35>4*n+2+7*zz+1+10*p:continue
            b=[1 if (pp>>i)&1 else -1 if (nnz>>i)&1 else 0 for i in range(7)]
            cap=sum((10 if x==1 else (6 if x==0 else 2)+PC[A[i]&pp])-PC[A[i]&nnz]
                    for i,x in enumerate(b))
            if p==0:cap+=n+zz+3
            elif p==1:cap+=n+zz
            if cap<35-n:continue
            counts[3]+=1;fl=0
            for q,(m,s)in enumerate(SG):
                ch=(3-m)//2;K=signedE[q]+p-n-2*(PC[q&pp]-PC[q&nnz])
                u=184+2*m*m-12*m-14*K
                if u%4:break
                t=u//4
                if t<lower(ch) and (ch,t)!=(0,0):break
                f=[(b[i]-3*s[i]+d[i]-2*PC[A[i]&q])//2 for i in range(7)]
                if sum(x*x for x in f)+abs(-11*ch-sum(f))>t:break
                if any(not coord(ch,t,x)for x in f):break
                if (ch,t)==(0,24):
                    fl+=1
                    if any(e(A,sum(1<<i for i in I))>=3
                           for x in (-1,1)for I in combinations([i for i in range(7)if f[i]==x],4)):break
            else:
                counts[4]+=1
                a,c=canon(A,d,b);ans[a,c]=fl
    return counts,[(a,c,q)for (a,c),q in sorted(ans.items())]
def outer(h,b):
    A=masks(h);d=[PC[u]for u in A]
    C={(i,j):2-((A[i]>>j)&1)-PC[A[i]&A[j]]for i,j in P}
    w0=[b.count(x)for x in (-1,0,1)]
    pp=sum((x==1)<<i for i,x in enumerate(b));nn=sum((x==-1)<<i for i,x in enumerate(b));zz=127^(pp|nn)
    formulas=[]
    for q,(m,s)in enumerate(SG):
        ch=(3-m)//2
        K=e(A,127)-2*sum(PC[A[i]&(127^q)]for i in range(7)if (q>>i)&1)+sum(s[i]*b[i]for i in range(7))
        t=(184+2*m*m-12*m-14*K)//4
        a=[(b[i]-3*s[i]+d[i]-2*PC[A[i]&q])//2 for i in range(7)]
        triples={x:[I for I in combinations([i for i in range(7)if a[i]==x],3)]for x in (-1,1)}
        formulas.append((q,ch,t,triples))
    def allowed(M,c):
        if (PC[M]-c)%2:return False
        if any(PC[A[i]&M]+((M>>i)&1)>2 for i in range(7)):return False
        if any((M>>i)&1 and (M>>j)&1 and not C[i,j]for i,j in P):return False
        n,z,p=PC[M&nn],PC[M&zz],PC[M&pp]
        if c==1 and (p or n>10 or z>4):return False
        if c==-1 and n>2+p+2-w0[2]:return False
        if c==0 and (n>6+p+2-w0[2] or z>8-2*p):return False
        for q,ch,t,trips in formulas:
            x=(c+PC[M]-2*PC[M&q])//2
            if not coord(ch,t,x):return False
            if (ch,t)==(0,24) and x and any(e(A,sum(1<<i for i in I))+sum((M>>i)&1 for i in I)>=3 for I in trips[x]):return False
        return True
    cols=[]
    for M in range(128):
        u=[(M>>i)&1 for i in range(7)]
        for c in (-1,0,1):
            if allowed(M,c):
                cols.append([int(c==j)for j in (-1,0,1)]+u+[c*x for x in u]+[u[i]*u[j]for i,j in P])
    rhs=[a-b for a,b in zip((35,62,2),w0)]+[14-x for x in d]+[-4*b[i]-6-sum(b[j]for j in range(7)if (A[i]>>j)&1)for i in range(7)]+[C[i,j]for i,j in P]
    return cols,rhs
w=[-1,0,3,-1,-1,1,1,-1,-1,1,-2,-2,0,0,-2,-2,0,2,0,0,2,2,0,0,0,2,2,0,-2,0,0,-2,0,0,-2,2,0,0]
cols,rhs=outer(1458176,[-1,-1,0,0,0,-1,0])
dot=lambda a,b:sum(i*j for i,j in zip(a,b))
assert len(cols)==117 and min(dot(w,c)for c in cols)==0 and dot(w,rhs)==-4
print('Exterior core 11 certificate:',len(cols),0,-4,flush=True)
counts,cores=enumerate_cores()
print(counts,cores,flush=True)
assert counts==[16758,5329,52460,23083,176] and len(cores)==12