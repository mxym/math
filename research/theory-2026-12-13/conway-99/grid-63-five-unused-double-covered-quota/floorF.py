from pathlib import Path
from hashlib import sha256
if not __debug__:raise RuntimeError("enable assertions")
from physical5 import idx,N,C,rhs,ub,eq,domain,json,Counter,NN
assert N[57][0]=='p' and N[57][1]==((2,(3,3)),)*2+((3,(2,3,3)),)*4
assert NN[57]=={((2,3,3),)*4} and N[57][3:]==(1,8,0)
idx['nf']=len(idx);C[57][idx['nf']]=1
u=len(idx);idx['capF']=u;ub.append(u)
C[57][u]=4
for j,n in enumerate(N):
    if n[0]!='g':continue
    if not n[1]:continue
    vals=[]
    for d,X,H in n[1]:
        vals.append(min(X.count(3),int(d==3)+H.count(3)))
    assert len(set(vals))==1
    if vals[0]:C[j][u]=-vals[0]
tests=[(('n',4),-1,0,None,-6),('nf',-1,0,12,-3),('nf',1,0,12,4),('nf',1,0,None,6),('nf',-1,1,None,-1),('nf',1,1,None,5)]
