
from itertools import product
T="1LB1LA_1LH1LC_1LF1LC_0RG0LE_1LC1RH_0LA1LA_0RE0RD_1RD0LG".split('_')
def go(q,h,W,n):
 W=set(W)
 for _ in range(n):
  i=3*(h in W);w,d,q=T[ord(q)-65][i:i+3]
  if w=="1":W.add(h)
  else:W.discard(h)
  h+=1 if d=="R" else -1
 return q,h,W
def bank(h,p,m):return set(range(h-p-m,h-p))
def U(m):
 k=(m+1)//2 if m%2 else m//2+1
 return m+20+10*k*k+22*k
count=0
for h,M,z in product([-22,0,18],range(1,33),range(4)):
 tail={h+18,h+36}
 if z&1:tail.add(h+6)
 if z&2:tail.add(h+11)
 m=M+16;tail_left=h-4-M-100
 s=bank(h,6,M)|{h,h+2,h+4,h+5}|tail|{tail_left}
 a=go("D",h,s,15)
 assert a==("D",h-1,bank(h-1,2,M+3)|{h-1,h+2,h+4,h+5}|tail|{tail_left})
 b=go(*a,4*(M+3)+18)
 assert b==("D",h-1,bank(h,1,M+8)|{h+2,h+4,h+5}|tail|{tail_left})
 c=go(*b,4*M+48)
 assert c==("D",h+1,bank(h+1,2,M+11)|{h+1,h+2,h+4,h+5}|tail|{tail_left})
 d=go(*c,4*(M+11)+20)
 assert d==("D",h+3,bank(h+3,2,M+16)|{h+4,h+5}|tail|{tail_left})
 e=go(*d,2)
 assert e==("D",h+5,bank(h+5,4,m)|{h+5}|tail|{tail_left})
 assert go("D",h,s,12*M+159)==e
 count+=1
for M in (1,2,3,4,5,6,7,8,9,10,12,13,14,16,18,21):
 h=0;m=M+16;Tt={6,9,80}
 r=((3*m+11)&-(3*m+11)).bit_length()-1
 cost=0
 for _ in range(r):
  cost+=U(m);m=(5*m+11)//2
 cost+=U(m)+1
 A=8+5*m//2
 b=bank(h+5-r,4,A)
 e=go("D",h,bank(h,6,M)|{h,h+2,h+4,h+5}|Tt|{min(b)-1,min(b)-5},12*M+159+cost)
 assert e==("D",h+4-r,b|Tt|{min(b)-1,min(b)-5})
assert go("D",0,{-8,-7,0,2,4,5},1442)==("D",4,set(range(-52,1)))
print("PASS",count,"parameterized five-cell wrappers; 16 complete returns")
