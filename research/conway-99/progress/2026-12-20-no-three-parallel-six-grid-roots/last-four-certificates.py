"""Standard-library final four all-rank-four completion obstructions; fixed physical orientation A->B->C."""
import base64,zlib
from itertools import product
DATA=["eNq1UkEOwCAIa/n/oweCrhp34LBEjYS21ioMIIkYscAo9WiOSdZG8AFRfDUF791Z+vDuxjUsriJTZ3MlyJe+zMw6zahIan7pXA/96YIHS12FprqyXhotz600TnEJuYJV8c5Har3gA1TlAcM=","eNq1UUEOwCAIK/z/0VMYs10kmYclRsVSbAFmhrnm5nFUDPi4RGABInOelDuH4gAXhSuMlRUWl79TFqmYLFHl2AprXbiiLBj2FvybwSPN/J75ayKFd2K4b8L1dqZt69SjlK1YPH6e4FHrLlTlAcM=","eNqVUdESwzAIQv//o9eoIOnDbrvLpYlCBIqIwFlny/rE7ECenfU8BYRBGsBLAbqVGGKtBjzdi1v1oQRbzuLDyVqfNWJhLZX3F2XHkbUlN9vWaFAC/FlZ83ykWQavWRgxGwXVCpmTMfYvNL5OGu0BsgmL/zeDcoE7PcEUcsBZo/kLstUqIk+JaYryV84fVOUBww==","eNrtj8EOACAIQqH//+hUpNata1uzAy58IkgiKp/UEqXQmlCHYVF/2cHG8GD0SPllOOAyGB60A34Zg5uZQKydjucA2v4PfPrACVTlAcM="]
W=[[[12,2,-1],[13,1,1]],[[13,10,1],[14,9,-1]],[[13,6,-1],[14,8,1]],[[3,12,-1],[4,7,-1],[5,5,-1],[6,5,-1],[6,6,-1],[8,14,-1],[13,5,-1],[13,6,-1],[13,13,-1]]]
def forms(block,b,t):
 # Source hue-pair differences, columns over one fixed central physical hue:
 # place the pair's two endpoints in the source prisms in both possible orders.
 choices=[]
 for a in range(5):
  dest=[i for i in range(3) for j in range(block[3*a+i][3*b+t])]
  assert len(dest)==2
  u,v=dest
  opt={tuple(int(i==u)-int(i==v) for i in range(3)),tuple(int(i==v)-int(i==u) for i in range(3))}
  choices.append(sorted(opt))
 poss=[]
 for cc in product(*choices):
  if any(sum(r[i] for r in cc) for i in range(3)):continue
  poss.append(sum((list(d) for d in cc),[]))
 return poss
def verify(s,weights):
 raw=zlib.decompress(base64.b64decode(s));assert len(raw)==675 and set(raw)<={0,1,2}
 X,Y,Z= [[row[k:k+15] for k in range(0,225,15)] for row in [raw[i:i+225] for i in (0,225,450)]]
 # X=N_AB, Y=N_AC, Z=N_BC, in that order; each has 15 rows/cols.
 Zt=list(zip(*Z));target=sum(c*(8-2*Y[i][j]-sum(X[i][h]*Z[h][j] for h in range(15))) for i,j,c in weights)
 available=0
 for b,t in product(range(5),range(3)):
  U=forms(X,b,t);V=forms(Zt,b,t);assert U and V
  available+=max(sum(c*u[i]*v[j] for i,j,c in weights) for u,v in product(U,V))
 return target,available
if __name__=='__main__':
 for i,(d,w) in enumerate(zip(DATA,W)):
  T,B=verify(d,w);assert T>B
  print(i+1,T,B)
