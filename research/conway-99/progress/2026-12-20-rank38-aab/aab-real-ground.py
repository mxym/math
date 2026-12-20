import numpy as np, itertools as I
from fractions import Fraction
from math import gcd,lcm
def wing(kind):
 W=np.zeros((12,12),dtype=int)
 def E(a,b):W[a,b]=W[b,a]=1
 m=[[1,0,3,2],[2,3,0,1],[1,0,3,2]];ret=[0,2,1,3]if kind=='A'else[0,3,2,1]
 for s in range(3):
  for i in range(4): E(4*s+i,4*s+m[s][i])
 for i in range(4):E(i,4+i);E(4+i,8+i);E(8+i,ret[i])
 return W
W=np.zeros((36,36),dtype=int)
for i,k in enumerate('AAB'):W[12*i:12*i+12,12*i:12*i+12]=wing(k)
def rational_pinv(H):
 H0=H;k=np.array(H,dtype=object);P=[]
 for i in range(len(k)):
  a=k[i,i]
  if not a:
   assert not any(k[i]);continue
  P.append(i);s=Fraction(1,a)
  k-=s*np.outer(k[:,i],k[i,:])
 a=np.array(H[np.ix_(P,P)],dtype='int64');b=[[Fraction(int(x))for x in r]+[Fraction(i==j)for j in range(len(a))]for i,r in enumerate(a)]
 for i in range(len(a)):
  t=b[i][i];b[i]=[v/t for v in b[i]]
  for j in range(len(a)):
   if i!=j:
    t=b[j][i];b[j]=[a-t*c for a,c in zip(b[j],b[i])]
 E=[r[len(a):]for r in b];den=lcm(*(v.denominator for r in E for v in r));T=np.zeros(H.shape,dtype=np.int64);T[np.ix_(P,P)]=[[int(x*den)for x in r]for r in E];return den,T,P
H=27*np.eye(36,dtype=np.int64)-9*W+np.ones((36,36),np.int64);den,T,P=rational_pinv(H)
def pairs(i):
 V=wing('A'if i<2 else'B');q=2-V-(V@V)-np.kron(np.eye(3,dtype=int),np.ones((4,4),int));return [(12*i+a,12*i+b)for a,b in I.combinations(range(12),2)if q[a,b]>0]
C=np.array([p+q+r for p,q,r in I.product(*(pairs(i) for i in range(3)))if sorted((k%12)//4 for k in p+q+r)==[0,0,1,1,2,2]],dtype=int)
Z=np.ones((len(C),36),dtype=np.int64);Z[np.arange(len(C))[:,None],C]=-8
P0=Z@T; b=den-P0.sum(1);cs=9*P0;dg=28*den-(P0*Z).sum(1)
print('sets',len(C),len(P),den,'gcd',np.gcd.reduce(dg,initial=9*den),'range',dg.min()/(9*den),dg.max()/(9*den),'rej',sum(dg<0),'stats',np.percentile(dg,[0,10,20,40,60,80,90,100])/(9*den))

if __name__=="__main__" and len(__import__('sys').argv)>1:
 import sys,re,json
 text=open(sys.argv[1],encoding="utf8").read();m=re.search(r'const TT=(\[\[.*?\]\]),den=(\d+),u=36;',text,re.S);assert m
 assert den==int(m[2]) and np.array_equal(T,np.array(json.loads(m[1]),dtype=np.int64));print("embedded matrix and denominator agree exactly")
