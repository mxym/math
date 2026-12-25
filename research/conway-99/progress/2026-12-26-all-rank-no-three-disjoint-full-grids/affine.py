from itertools import permutations,product
from functools import lru_cache
from pathlib import Path
D=[1,3,4,5];V=range(9);I=tuple(V)
def add(x,y,k=1):return ((x//3+k*(y//3))%3)*3+(x%3+k*(y%3))%3
def row(x,d):return [x//3,x%3,(x//3-x%3)%3,(x//3+x%3)%3][d]
def direct(x,y):return next(i for i in range(4)if row(x,i)==row(y,i))
O=[(a,b)for a in range(4)for b in range(4)if a!=b and (b==1 if a==0 else (a,b)!=(1,0))]
M=[tuple(add(add(c,a,x//3),b,x%3)for x in V)for a in range(1,9)for b in range(1,9)if direct(0,a)!=direct(0,b)for c in V]
ID=M.index(I);Mi={p:i for i,p in enumerate(M)}
comp=[[Mi[tuple(p[y]for y in q)]for q in M]for p in M];inv=[Mi[tuple(p.index(x)for x in V)]for p in M]
dirf=[[direct(m[0],m[v])for v in D]for m in M]
sel={s:[i for i,m in enumerate(M)if tuple(dirf[i][k]for k in s)==(0,1)]for s in O}
