#!/usr/bin/env python3
from itertools import product
from fractions import Fraction as F
from math import comb,ceil
def dot(a,b):return sum(s*t for s,t in zip(a,b))%7
def rel(a,b):
 if a==b:return 4
 c=dot(a,b);return min(c,7-c)
P=[v for v in product(range(7),repeat=6) if dot(v,v)==4 and next(x for x in v if x)<=3]
X=(2,0,0,0,0,0);z=[rel(X,v)for v in P];assert len(P)==8428
Y=[P[z.index(i)]for i in range(5)]
K=[[0,0,1,-1,48],[36,36,-50,-7,2100],[2,-2,0,1,50]]
for weights in K:
 conv=[sum(weights[ix]*weights[rel(y,v)]for ix,v in zip(z,P))for y in Y]
 c=F(conv[4],weights[4]);assert c>0 and all(c*v==w for v,w in zip(weights,conv))
 print('PASS finite kernel weights and positive convolution multiplier',weights,c)
# Two exact conic majorants; position order physical (0,4,1,2 different projective classes).
kernels=[[F(q,w[4])for q in w[:4]]for w in K]
for lam,mu,k,alpha,gamma in [(112,F(250,3),2,F(10,3),F(28,3)),(112,F(3500,43),1,F(60,43),16)]:
 assert [alpha-lam*kernels[0][i]-mu*kernels[k][i]+gamma*(i==1)for i in range(4)]==[0,16,1,4]
 assert 256+lam+mu-alpha==448 and 8+2*(lam+mu-alpha)==392
# Direct verification of Gegenbauer nonnegative expansion for the quartic and the sextic.
def gegen(k,f):
 pol=[[F(1)],[F(0),F(1)]]
 for j in range(2,len(f)):
  u=[F(0)]+[(2*j+k-4)*v for v in pol[-1]]
  for i,v in enumerate(pol[-2]):u[i]-=(j-1)*v
  pol.append([v/F(j+k-3)for v in u])
 rem=list(f);cs=[]
 for j in range(len(f)-1,-1,-1):
  c=rem[j]/pol[j][-1];cs.insert(0,c)
  for i,v in enumerate(pol[j]):rem[i]-=c*v
 assert not any(rem) and cs[0]>0 and all(c>=0 for c in cs)
 return sum(f)/cs[0]
for k in range(2,11):
 assert gegen(k,[0,0,F(1,64),0,-F(5,16),0,1])==F(45,64)/(F(15,k*(k+2)*(k+4))-F(15,16*k*(k+2))+F(1,64*k))
 if k<10:assert gegen(k,[0,0,-F(1,4),0,1])==F(3*k*(k+2),10-k)
def Lcap(D):
 def ff(q,d,lam,p):
  c=F(256,q)-4;return (c*(2*d*D-d*d)-252*D-lam*(D-d)-p)/24
 return min(ff(33,418,3500,F(1008880,363)),ff(34,429,3250,F(314982,2057)))

def sph(k):
 if k<=1:return k
 if k>10:return 10**6
 f=F(15,k*(k+2)*(k+4))-F(15,16*k*(k+2))+F(1,64*k)
 v=int(F(45,64)/f)
 if k<10:v=min(v,3*k*(k+2)//(10-k))
 return v
def u(D,z):
 L=Lcap(D);C=D+2*z;b0=max(0,(F(2850,19608)*D*D-49*C)/2)
 P0=328*D+5*comb(D,2)+27*L+147*z-5*b0
 return min(P0,448*D+392*z+F(10,3)*D*D+F(56,3)*L,
 448*D+392*z+F(60,43)*D*D+32*L)

ranks=[];es=[];modes=[]
for n in range(9):
 lo=max(346+8*n,ceil(F(172478239+3718523*(n-5),446184)));st=[]
 for d in range(lo,433):
  for e in range(44):
   z=comb(e+1,2);Q=u(d,z)
   for k in range(44-e):
    if 196*e+F((16*d-14*e)**2,44-k-e)<=Q:st.append((k,e,z,sph(k)+z,d))
 k=max(w[0]for w in st);e=max(w[1]for w in st);no7=max(w[3]for w in st)
 active={x[4]for x in st if x[0]==k}
 if n==8:assert active=={412,413,414} and all(x[1]==0 for x in st if x[0]==6)
 if n==7:assert max(active)==407 and all(x[1]==0 for x in st if x[0]==7)
 print('N,Dmin,rank lower,k upper,e upper,maximum no-seven (only reported when k<=10):',n,lo,44-k,k,e,no7 if k<=10 else '-')
 ranks.append(44-k);es.append(e);modes.append(no7)
assert ranks==[31,32,33,33,34,35,36,37,38] and es==[17,16,15,14,13,12,11,9,8] and modes[4:]==[262,179,120,63,36]
print('PASS: N4..8 necessarily clean true 028s with an actual ordinary seven:',[303-comb(n,2)-modes[n]for n in range(4,9)])
