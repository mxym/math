"""A rational nullspace elimination test for the half-bound rounding."""
from fractions import Fraction as F
from itertools import product
from random import Random

def dependencies(cols):
    rows=[list(map(F,row)) for row in zip(*cols)]
    pivot=[]
    for j in range(len(cols)):
        i=next((i for i in range(len(pivot),len(rows)) if rows[i][j]),None)
        if i is None:continue
        k=len(pivot);rows[k],rows[i]=rows[i],rows[k]
        t=rows[k][j];rows[k]=[x/t for x in rows[k]]
        for i in range(len(rows)):
            if i!=k:
                t=rows[i][j];rows[i]=[a-t*b for a,b in zip(rows[i],rows[k])]
        pivot.append(j)
    if len(pivot)==len(cols):return None
    j=next(i for i in range(len(cols)) if i not in pivot)
    h=[F(0)]*len(cols);h[j]=1
    for i,p in enumerate(pivot):h[p]=-rows[i][j]
    return h

def test():
    R=Random(19131);rel=loss=cl=0
    for _ in range(225):
        # Signed prototypes (1,-1,1,...,1); use adjacent minimal positive
        # representatives for the nonnegative-output cases and a singleton
        # on the negative coordinate for the negative-output cases.
        k=R.randrange(3,7);s=R.randrange(2,12)
        r=k-2
        qs=[];cols=[];info=[]
        for j in range(s):
            w=F(R.randrange(1,20),R.randrange(1,10));qs.append(w)
            b=R.randrange(-2,8)
            vv=[0]*k
            if b<0:
                vv[1]=-b;S=[tuple(vv)]
            elif b==0:
                S=[tuple(vv)]
            else:
                coord=[i for i in range(k) if i!=1]
                i0=R.choice(coord);vv[i0]=b-1
                S=[tuple(x+int(idx==i) for idx,x in enumerate(vv)) for i in R.sample(coord,R.randrange(1,len(coord)+1))]
            ww=[R.randrange(1,10) for v in S];ss=sum(ww)
            for p,v in zip(ww,S):
                cols.append(tuple(int(i==j) for i in range(s))+tuple(w*x for x in v))
                info.append((j,v,F(p,ss)))
        target=[sum(u[i]*p for u,(_,v,p) in zip(cols,info)) for i in range(s+k)]
        cur=[x[2] for x in info]
        while True:
            inds=[i for i,val in enumerate(cur) if val>0]
            h=dependencies([cols[i] for i in inds])
            if h is None:break
            a=min(cur[i]/(-v) for i,v in zip(inds,h) if v<0)
            for i,v in zip(inds,h):cur[i]+=a*v
            rel+=1
        assert [sum(u[i]*p for u,p in zip(cols,cur)) for i in range(s+k)]==target
        cnt=[sum(1 for (jj,v,p),z in zip(info,cur) if j==jj and z>0) for j in range(s)]
        assert sum(p-1 for p in cnt)<=r
        load=[F(0)]*k
        for j in range(s):
            j0=max((i for i,(jj,v,p) in enumerate(info) if jj==j),key=lambda i:cur[i])
            v=info[j0][1]
            for i,z in enumerate(v):load[i]+=qs[j]*z
        delta=[a-b for a,b in zip(load,target[s:])]
        for i,dv in enumerate(delta):
            assert dv<=F(r,2)*max(qs)*(i!=1)
        loss+=any(q>0 for q in delta)
        cl+=sum(t>1 for t in cnt)
    assert (rel,loss,cl)==EXPECTED,(rel,loss,cl)
    print("global rounding panels / exact dependency eliminations / positive excess / fractional labels:",
          225,rel,loss,cl)

EXPECTED=(776,200,375)
if __name__=="__main__":
    test()
