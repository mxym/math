from itertools import permutations
from collections import Counter

def dot(x,A,y):return sum(v*w*A[i][j]for i,v in enumerate(x)for j,w in enumerate(y))
def add(*xy):return tuple(map(sum,zip(*xy)))
def scale(v,a):return tuple(a*x for x in v)
def test():
 counts=Counter()
 for s in (1,-1):
  n=8;d=[tuple(int(i==j)for j in range(11))for i in range(11)]
  b=[[int(i==j) if j<3 else -1 for i in range(3)]for j in range(4)]
  b+= [[u*s for u in row]for row in b]
  for pm in permutations(range(4)):
   A=[[0]*8 for _ in range(8)]
   for i,j in enumerate(pm):A[i][4+j]=A[4+j][i]=1
   G=[[21*(i==j)+2-7*A[i][j]for j in range(8)]+[7*t for t in b[i]] for i in range(8)]
   G +=[[7*b[i][k]for i in range(8)]+[5+13*(k==j)for j in range(3)] for k in range(3)]
   B=d[8:];S=add(*B)
   Y=add(*d[:3],scale(d[3],-1),scale(S,-1))
   YY=add(*d[4:7],scale(d[7],-1),scale(S,-s))
   if s==1:
    if pm[3]==3:
     assert b[3][0]==b[7][0]==-1;counts['same shore']+=1;continue
    i=pm.index(3);j=pm[3]
    assert i<3 and j<3 and dot(Y,G,YY)==8
    U=add(scale(d[i],2),scale(Y,-1),scale(B[i],-2))
    V=add(scale(d[4+j],2),scale(YY,-1),scale(B[j],-2))
    assert dot(U,G,U)==dot(V,G,V)==72
    p=dot(U,G,V);assert p==4*(-9-(i==j));counts[p//4]+=1
   elif pm[3]!=3:
    assert (-1-0-sum(b[7]))==-4;counts['unit']+=1
   else:
    assert A[3][7]==1 and all(b[3][i]*b[7][i]==-1 for i in range(3))
    # p outside and a common neighbor; the only other mask coordinates are zeros
    cap=(0,0,0,-1,0,0,0,-1,0,0,0)
    assert sum(a*b for a,b in zip(cap,Y))==1;counts['cap parity']+=1
 assert counts=={'same shore':6,-10:6,-9:12,'unit':18,'cap parity':6}
 print('48 signed labelled matches:',dict(counts),'PASS')
if __name__=='__main__':test()
