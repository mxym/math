
from itertools import product
T="0LB1LA_1LH1LH_0LF1LA_0RG0LE_1LC1RH_0LE1RH_0RD0RD_1RD1RZ".split('_')
def go(q,h,marks,n):
 s=set(marks);mn=h;mx=h
 for _ in range(n):
  assert q!="Z"
  i=3*(h in s);w,d,q=T[ord(q)-65][i:i+3]
  if w=="1":s.add(h)
  else:s.discard(h)
  h+=1 if d=="R" else -1
  mn=min(mn,h); mx=max(mx,h)
 return q,h,s,mn,mx
def d(h,p,m):return set(range(h-p-m,h-p))
c=[0,0,0,0]
for h,m,a in product([-17,0,24],range(1,38),range(4)):
 tail={h+3,h+28}
 if a&1:tail.add(h+1)
 if a&2:tail.add(h+2)
 guard={h-2-m-8,h-2-m-9}
 s=d(h,2,m)|{h}|tail|guard
 assert go("D",h,s,10)[:3]==("D",h+2,d(h+2,2,m+2)|(tail-{h+1})|guard)
 c[0]+=1

 for p in (4,6):
  x=h-p-m
  far={x-4,x-11}
  inp=d(h,p,m)|{h}|tail|far
  if p==4 and m&1:
   z=go("D",h,inp,6*m+20)
   assert z==("D",h,d(h,4,m+3)|tail|far,x-3,h)
   c[1]+=1
  elif p==4:
   z=go("D",h,inp,6*m+15)
   assert z==("D",h-1,d(h-1,4,m+2)|{h-1}|tail|far,x-3,h)
   c[1]+=1
  else:
   assert go("D",h,inp,13)==("D",h-1,d(h-1,4,m+1)|{h-1}|tail|far,h-7,h)
   if m%2==0:
    z=go("D",h,inp,6*m+39)
    assert z==("D",h-1,d(h-1,4,m+4)|tail|far,x-3,h)
   c[2]+=1

for h,M,s,j in product([-12,0,15],range(1,22,2),range(1,8),range(3)):
 m=M+1;x=h-6-M; g=x-3*s
 t={h+2,h+41}
 if j&1:t.add(h+1)
 if j&2:t.add(h+7)
 f={g-2,g-8};T0=13+sum(6*(m+2*i)+15 for i in range(s-1))
 h4=h-s;m4=m+2*(s-1);end=g+1
 inp=d(h,6,M)|{h,g}|t|f
 assert go("D",h,inp,T0)[:3]==("D",h4,d(h4,4,m4)|{h4,g}|t|f)
 z=go("D",h,inp,T0+m4+8)
 out=d(h4,4,m4)|{h4-1,h4-4,end,g}|t|f
 assert z==("Z",end,out,g,h)
 assert len(out)-len(t)-len(f)==m+2*s+2
 c[3]+=1
print("PASS width2/4/6 and guarded true stops:",c)

for q,n,r,h,s in [
 ('A',6,'D',0,{-2,-1}),('B',5,'D',1,{-1,0}),('C',2,'E',-2,set()),
 ('D',0,'D',0,set()),('E',0,'E',0,set()),('F',1,'E',-1,set()),
 ('G',0,'G',0,set()),('H',1,'D',1,{0})]:
 assert go(q,0,set(),n)[:3]==(r,h,s)
for h in [-5,0,7]:
 right={h-1,h-3,h-8}; left={h+1,h+4,h+7}
 assert go('D',h,right,2)[:3]==('D',h+2,right)
 assert go('E',h,left,3)[:3]==('E',h-3,left|{h})
print('PASS all eight standard blank entries and their two exact sweep recurrences')
