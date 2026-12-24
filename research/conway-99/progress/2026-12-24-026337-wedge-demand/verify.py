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


coeff=list(map(Q, """10450837379341879613201/11881397705889402231668820
26883431697283161025/37718722875839372164028
161318125382178622/1857381991312195785
91246748503461183425/152552974219775013808
3665540078457063950/18202343514859518693
38748677461062197772169/240270934396145646747600
2565707297697985766/1358383844392501395
27662427367173625000/18202343514859518693
1340024744884397357175/318974400641347756144
21596486527276493950949/6698462413468302879024
13410072894227002104709/910117175742975934650
88461177938783713/1485905593049756628
2545613570689553/2971811186099513256""".split()))
keys=[(0,'A'),(1,'B'),(2,'A'),(2,'C'),(2,'I'),(3,'B'),(3,'D'),(4,'A'),(4,'I'),(6,'I')]
# Upper absolute dot sets: Fano-Fano, Fano-016, 016-016. Omitting 5 in FD
# is optional in this bound; including it only loosens an already dominated cell.
types=[(7,7,(1,2,4)),(7,8,(0,1,2,3,4,5,6)),(8,8,(0,1,2,3,4,5,6,8))]
def tau(r):
 w={7:5,8:4};T=0
 for s,t,ds in types:
  d=s+t-r
  if abs(d) in ds:T=max(T,(2+d)*w[s]*w[t]*(1+int(d==0)))
 return T
def main():
 verify_psd();assert all(x>0 for x in coeff)
 n=0
 for a in range(20):
  over=Q(134317792098981323,371476398262439157) if a==17 else 0
  cells=[2+a%7]
  if a%7==5 and a!=19:cells.append(0)
  if a%7==2:cells.append(1)
  r=26-a;w={7:5,8:4}.get(r,0)
  f=int(r in (10,12,13,15,16))-8*int(r==7)
  g=tau(r)-2*(2*39+1)*w-Q((2*293+1)*w*r,26)+(2*r+2)*w*w
  for cell in cells:
   P=coeff[0]+sum(c*harmonic(a,l)*K[name][cell] for c,(l,name) in zip(coeff[1:11],keys))
   assert P+coeff[11]*f+coeff[12]*g<=int(r<=17)+over,(r,cell)
   n+=1
 diagonal=sum(coeff[:11])+20*coeff[11]+(2*39*40+Q(293*294,26))*coeff[12]
 assert diagonal==Q(33005474091518964097,990603728699837752)
 M=69080
 val=(coeff[0]*M*M-diagonal*M)/2
 assert ceil(val)==947916 and coeff[0]*2*M>diagonal
 print('physical angular/finite cells',n,'constant',coeff[0],'diagonal',diagonal)
 print('exact at',M,val,'ceil',ceil(val))
 print('PASS')
if __name__=='__main__':main()