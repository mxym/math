"""Exact SRG projector and conditional-tree verifier, standard library only."""
from itertools import combinations
def projector(a,second=False):
    f,g,v,dg=(-2,11,44,42) if second else (1,-9,27,28)
    n=len(a); K=[[f+g*(rr>>j&1)+v*(i==j)for j in range(n)]for i,rr in enumerate(a)]
    W=[z[:]for z in K];ix=[];prev=1
    for j in range(n):
        i=len(ix);h=next((h for h in range(i,n)if W[h][j]),-1)
        if h<0:continue
        W[i],W[h]=W[h],W[i];p=W[i][j]
        for k in range(i+1,n):
            row=W[k];t=row[j];row[j]=0
            for b in range(j+1,n):
                qq,r=divmod(row[b]*p-t*W[i][b],prev);assert not r;row[b]=qq
        prev=p;ix.append(j)
    l=len(ix);A=[[K[i][j]for j in ix]+[int(i==j)for j in ix]for i in ix];den=1
    for j in range(l):
        p=A[j][j];assert p>0  # all these actual tested principal pivots are positive
        for i in range(l):
            if i==j:continue
            q=A[i][j]
            for k in range(2*l):
                if k!=j:
                    x,r=divmod(p*A[i][k]-q*A[j][k],den);assert r==0;A[i][k]=x
            A[i][j]=0
        den=p
    assert all(A[i][j]==den*int(i==j)for i in range(l)for j in range(l));V=[x[l:]for x in A]
    rs=list(map(sum,V));iv={j:i for i,j in enumerate(ix)}
    def proj(m):
        pt=[iv[j]for j in ix if m>>j&1];z=[f*s+g*sum(row[j]for j in pt)for s,row in zip(rs,V)];c=f*sum(z);return dg*den-(c+g*sum(z[j]for j in pt)),c,z,pt
    def valid(x,y,edge):
        lx,c,z,_=x;ly,_,_,pt=y;e=(f+g*edge)*den-c-g*sum(z[j]for j in pt);return e*e<=lx*ly
    return proj,valid
def treecheck(a,masks,tree):
    P,ok=projector(a);Q,ok2=projector(a,True);V={m:(P(m),Q(m))for m in masks};C=[m for m in masks if min(V[m][0][0],V[m][1][0])>=0]
    W=lambda m,s:(m>>(3+12*s))&4095
    required={(s,W(m,s))for s in (0,1)for m in masks};assert len(required)==120
    can2={(i,j)for i in range(39)for j in range(i)if not a[i]>>j&1 and not(a[i]&a[j])}
    def pair(x,y):
        if W(x,0)==W(y,0)or W(x,1)==W(y,1):return False
        t=x&y;c=t.bit_count()
        if c>2:return False
        if c==2 and (t.bit_length()-1,(t&-t).bit_length()-1)not in can2:return False
        return any(ok(V[x][0],V[y][0],b)and ok2(V[x][1],V[y][1],b)for b in range(1+(c<2)))
    pp=[(i,j)for i in range(39)for j in range(i)if 2-(a[i]>>j&1)-(a[i]&a[j]).bit_count()>0];ix={x:40+i for i,x in enumerate(pp)}
    need=[60]+[14-t.bit_count()for t in a]+[2-(a[i]>>j&1)-(a[i]&a[j]).bit_count()for i,j in pp]
    def entries(m):
        pts=[i for i in range(39)if m>>i&1];return [0]+[i+1 for i in pts]+[ix[j,i]for i,j in combinations(pts,2)]
    cols={m:entries(m)for m in C};stats={}
    def check(t,left,allowed,used):
        typ=t[0];stats[typ]=stats.get(typ,0)+1
        if typ=='branch':
            key=tuple(t[1]);assert key in required and key not in used
            children={int(m):sub for m,sub in t[2]};assert len(children)==len(t[2]);assert children.keys()=={m for m in allowed if W(m,key[0])==key[1]}
            for m,nxt in children.items():
                rem=left[:]
                for j in cols[m]:rem[j]-=1
                check(nxt,rem,[y for y in allowed if pair(m,y)],used|{(0,W(m,0)),(1,W(m,1))})
        elif typ=='price':
            y=[0]*len(need);ds=dict(t[1]);assert len(ds)==len(t[1])
            for k,v in ds.items():assert type(k)is int and 0<=k<len(y) and type(v)is int;y[k]=v
            assert sum(x*y for x,y in zip(left,y))<0 and all(sum(y[j]for j in cols[m])>=0 for m in allowed)
        elif typ=='empty':
            key=tuple(t[1]);assert key in required and key not in used and all(W(y,key[0])!=key[1]for y in allowed)
        elif typ=='row':
            j=t[1];assert 0<=j<len(need) and sum(j in cols[m]for m in allowed)<left[j]
        else:
            assert typ=='over' and 0<=t[1]<len(need)and left[t[1]]<0
    check(tree,need,C,set());return stats
