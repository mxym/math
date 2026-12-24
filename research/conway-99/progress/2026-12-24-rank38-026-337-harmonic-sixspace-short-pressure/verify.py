"""Exact physical norm-26 projective short-pair certificate. No oracle or LP."""
from fractions import Fraction as Q
from itertools import product
from math import ceil

# Finite relation indices: 0=same, 1=opposite, 2+d=otherwise with dot=d mod 7.
K={
 'A': [1,1,Q(3,175),-Q(1,42),-Q(1,300),Q(3,175),Q(3,175),-Q(1,300),-Q(1,42)],
 'B': [1,-1,0,-Q(1,24),Q(1,48),0,0,-Q(1,48),Q(1,24)],
 'C': [1,1,-Q(1,25),0,Q(1,50),0,0,Q(1,50),0],
 'D': [1,-1,0,0,-Q(1,50),0,0,Q(1,50),0],
 'I': [1]*9,
}
def dot(x,y): return sum(a*b for a,b in zip(x,y))%7
def rel(x,y):
 if x==y:return 0
 if all((a+b)%7==0 for a,b in zip(x,y)):return 1
 return 2+dot(x,y)
def verify_psd():
 F=[v for v in product(range(7),repeat=6) if dot(v,v)==5]
 assert len(F)==16856
 x=F[0]
 rx=[rel(x,u) for u in F]
 counts=[rx.count(i) for i in range(9)]
 assert counts==[1,1,2450,2352,2400,2450,2450,2400,2352]
 Ps=[]
 for k in range(9):
  y=F[rx.index(k)];T=[[0]*9 for i in range(9)]
  for a,z in zip(rx,F):T[a][rel(y,z)]+=1
  assert [sum(v) for v in T]==counts
  Ps.append(T)
 for name,v in K.items():
  sq=[sum(T[i][j]*v[i]*v[j] for i in range(9) for j in range(9)) for T in Ps]
  assert sq[0]>0 and all(sq[k]==sq[0]*v[k] for k in range(9))
  assert all(v[rel(x,tuple(-a%7 for a in F[rx.index(k)]))]==v[1]*v[k] for k in range(9))
  print(name,'kernel square multiplier',sq[0])

def harmonic(a,l):
 if l==0:return Q(1)
 x=Q(a,26);p,q=Q(1),x
 for k in range(2,l+1):
  p,q=q,((2*k+40)*x*q-(k-1)*p)/(k+41)
 return q

constant=Q(1324766675095,3449937615788517)
terms=[
 (0,'A',Q(8922070091125,5421330539096241)),
 (1,'B',Q(862771390000,26743702447973)),
 (2,'A',Q(492079011125,1566179557734)),
 (2,'C',Q(561477488000,3488309014953)),
 (2,'I',Q(1430791667903,20929854089718)),
 (3,'B',Q(32337498876800,26743702447973)),
 (3,'D',Q(582848281600,3488309014953)),
 (4,'A',Q(23799399333125,7641057842278)),
 (4,'I',Q(90771067177375,68769520580502)),
 (6,'I',Q(61930622383396,10464927044859)),
]
def P(a,c):
 return constant+sum(w*harmonic(a,k)*K[name][c] for k,name,w in terms)
def main():
 verify_psd()
 n=0
 for a in range(20):
  cs=[2+a%7]
  if a%7==5 and a!=19:cs.append(0)
  if a%7==2:cs.append(1)
  for c in cs:
   assert P(a,c)<=int(a>=9), (a,c,P(a,c))
   extra=(4*(a==19)+3*(a==18)+2*(a==17)+(a==16)+int(a==16 and c==1)+int(a==12 and c==0))
   assert 5*P(a,c)<=int(a>=9)+extra
   n+=1
 assert all(w>0 and K[name][1]==(-1)**k for k,name,w in terms)
 d=P(26,0)
 assert d==Q(876105082400,71189979897)
 M=69080
 bound=(constant*M*M-d*M)/2
 assert ceil(bound)==491158
 print('off-diagonal relation cells',n,'coefficient',constant,'diagonal',d)
 print('at M=69080',bound,'rounded',ceil(bound))
 print('PASS')
if __name__=='__main__':main()
