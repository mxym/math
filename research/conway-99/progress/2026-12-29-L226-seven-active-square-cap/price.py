from itertools import product,combinations
from functools import cache
import numpy as np

# anchor p=0,z=1,a=2,w_i=3+i,q_i=15+i
def init(l,r):
    global L,R,A,E,CO
    L,R=l,r
    A=np.zeros((27,27),dtype=np.int16)
    E=[(0,1),(0,2),(1,2)]
    for i in range(12):
        E.extend(((0,3+i),(1,15+i),(3+i,15+i)))
        if i<l(i):E.append((3+i,3+l(i)))
        if i<r(i):E.append((15+i,15+r(i)))
    for u,v in E:A[u,v]=A[v,u]=1
    CO=np.array([(*v,1,k) for v in product((-1,0,1),repeat=6) for k in (-1,1)],dtype=np.int16)
def b(i,X):
    return np.array([1,0,-1]+[-int(not (X>>j&1))for j in range(12)]+[1 if j==i else -int(j==R(i) or (X>>j&1)) for j in range(12)],dtype=np.int16)
@cache
def board(i,j):
    six=[0,1,3+i,3+j,15+i,15+j]
    D=3*np.eye(27,dtype=np.int16)[six]-A[six]
    gram=np.full((8,8),2,dtype=np.int16);gram[:6,:6]-=7*A[np.ix_(six,six)]; np.fill_diagonal(gram[:6,:6],23)
    gram[6:,6:]=np.array([[26,0],[0,26]])
    return six,D,gram
@cache
def prices(i,j,X,Y):
    six,D,gg=board(i,j);u=b(i,X);v=b(j,Y);G=gg.copy()
    for k,w in enumerate((u,v),6):
        G[:6,k]=G[k,:6]=7*w[six]+4
    adj=int(R(i)==j); aa=int(bool((Y>>i&1) or adj)); bb=int(bool((X>>j&1) or adj))
    G[6,7]=G[7,6]=4+(X&Y).bit_count()-aa-bb # add true far-negative intersection later
    q=CO[:,:6].sum(axis=1)+2*CO[:,6:].sum(axis=1)
    V=(CO@np.vstack([D,u,v]))*np.where(q<0,-1,1).astype(np.int16)[:,None];q=np.abs(q)
    mass=(V*(V+1)).sum(axis=1)+11*q
    norms=((CO@G)*CO).sum(axis=1)
    bad=V.max(axis=1)>1;bad|=V.min(axis=1)<-1
    for a,bb in E:bad |= V[:,a]*V[:,bb]>0
    allow=[]
    for ff in range(17):
        h=norms+2*ff*CO[:,-1];reject=h<mass
        reject|= (q==0)&(((h>0)&(h<14))|(h==16)|(h==24)|(h==26))
        reject|= (q==0)&((h==14)|(h==18)|(h==20)|(h==22))&bad
        reject|= (q==1)&(h<=21)
        reject|= (q==2)&((h==24)|(h==28)|(h==30))
        allow.append(not reject.any())
    return np.array(allow,dtype=bool)
