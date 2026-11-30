from itertools import product
T="1LB1LA_1LH1LC_1LF1LC_0RG0LE_1LC1RH_0LA1LA_0RE0RD_1RD0LG".split('_')
O="1LB1LA_1LH1LC_1LF1LC_0RG0LE_1LC1RH_0LA1LA_1RE0RD_1RD1RZ".split('_')
def go(T,q,h,S,t):
 S=set(S);L=h;R=h
 for _ in range(t):
  assert q!='Z'
  b=3*(h in S);w,d,q=T[ord(q)-65][b:b+3]
  if w=='1':S.add(h)
  else:S.discard(h)
  h+=1 if d=='R' else -1;L=min(L,h);R=max(R,h)
 return q,h,S,L,R
def den(h,p,m):return set(range(h-p-m,h-p))
def U(M):
 k=(M+1)//2 if M%2 else M//2+1
 return M+20+10*k*k+22*k
N=0
for h,M,i in product([-13,0,8],range(1,33),range(4)):
 tail={h+6,h+45}
 if i&1:tail.add(h+1)
 if i&2:tail.add(h+2)
 x=h-4-M;k=M//2+1 if M%2==0 else (M+1)//2
 L=x-5-3*k
 far={L-1,L-3,L-8}
 if M%2:
  exp=("D",h-1,den(h-1,4,(5*M+11)//2)|{h-1}|tail|far,L,h)
 else:
  exp=("D",h-1,den(h,4,8+5*(M//2))|tail|far,L,h)
 assert go(T,"D",h,den(h,4,M)|{h}|tail|far,U(M)+(M%2==0))==exp
 # On the old G0=1RE halter, exact p6 collapses to p2 on the first call.
 inp=den(h,6,M)|{h}|tail|{h-6-M-3}
 exp=("D",h-1,den(h-1,2,M+3)|{h-1}|tail|{h-6-M-3},h-6,h)
 assert go(O,"D",h,inp,15)==exp
 # Resumable port: a 011 rail advances a blank D by 3 using no old data.
 rr={h+2,h+3,h+6,h+11,h-4,h-9}
 assert go(T,"D",h,rr,5)==("D",h+3,rr-{h+2,h+3},h,h+3)
 N+=1
for M in [1,2,3,4,5,6,8,9,10,11,13,15,21]:
 y=3*M+11;r=(y&-y).bit_length()-1
 m=M;t=0
 for i in range(r):
  t+=U(m);m=(5*m+11)//2
 Tt={1,5,8,42};nval=8+5*m//2
 res=go(T,"D",0,den(0,4,M)|{0}|Tt,t+U(m)+1)
 assert res[:3]==("D",-r-1,den(-r,4,nval)|Tt)
print("PASS",N,"return/collapse/rail triples; 13 complete cleaned returns")

N=0
for h,M,i in product([-21,0,16],range(2,25,2),range(4)):
 word={h+1,h+2,h+4,h+5,h+8,h+10,h+11}
 tail={h+20,h+51}
 if i&1:tail.add(h+12)
 if i&2:tail.add(h+13)
 M4=M+16;n4=48+5*(M//2)
 d=h+11
 lo=d-4-n4
 far={lo-1,lo-4,lo-9}
 inp=den(h,6,M)|{h}|word|tail|far
 # Four prepare stages and one genuine returning width-four child.
 a=go(T,"D",h,inp,4*M+50)[:3]
 assert a==("D",h+2,den(h,1,M+8)|{h+4,h+5,h+8,h+10,h+11}|tail|far)
 b=go(T,*a,5)[:3]
 assert b==("D",h+5,den(h,1,M+8)|{h+8,h+10,h+11}|tail|far)
 c=go(T,*b,16)[:3]
 assert c==("D",h+7,den(h,1,M+8)|den(h+7,2,3)|{h+7,h+8,h+10,h+11}|tail|far)
 d0=go(T,*c,32)[:3]
 assert d0==("D",h+9,den(h+9,2,M4)|{h+10,h+11}|tail|far)
 w4=go(T,*d0,2)[:3]
 assert w4==("D",d,den(d,4,M4)|{d}|tail|far)
 ret=go(T,*w4,U(M4)+1)
 assert ret==("D",h+10,den(d,4,n4)|tail|far,lo,d)
 assert go(T,"D",h,inp,4*M+106+U(M4))[:3]==ret[:3]
 N+=1
print("PASS",N,"six-to-four fully returning compositions")

# Odd masses use the same word. Repeated width-four batches shift the final port.
for M in (1,3,5,7,9,11,13,15,17,19,21,25):
 word={1,2,4,5,8,10,11}
 right={12,15,41}
 v=M+16
 y=3*v+11
 r=(y&-y).bit_length()-1
 steps=0
 for _ in range(r):
  steps+=U(v)
  v=(5*v+11)//2
 steps+=U(v)+1
 b=8+5*(v//2)
 lo=11-r-4-b
 far={lo-1,lo-3}
 s=den(0,6,M)|{0}|word|right|far
 lead=go(T,"D",0,s,4*M+105)
 assert lead[:3]==("D",11,den(11,4,M+16)|{11}|right|far)
 z=go(T,"D",0,s,4*M+105+steps)
 assert z[:3]==("D",10-r,den(11-r,4,b)|right|far)
print("PASS 12 odd-mass compositions including full repeated width-four returns")
