T=("1RD1RG","0LE0RB","1LA0RB","0LF1RA","1LD1RD","1LF1LC","1LE0RH","1RZ0RG")
def run(s,h,W,n):
 S=set(W);track=[]
 for _ in range(n):
  assert s!="Z"
  z=3*(h in S);w,d,s=T[ord(s)-65][z:z+3]
  if w=="1":S.add(h)
  else:S.discard(h)
  h+=1 if d=="R" else -1
 return s,h,S
def bank(h,p,M):
 return set(range(h-p-M,h-p))
def F(p,m):
 if p==0:return m+1,4
 a=1;b=(p+1)*(2*m+2)+4
 for _ in range(m+1):
  a,t=F(p-2,a);b+=t
 return a,b
cnt=0
for h in (-11,0,21):
 for p in range(0,46,2):
  for n in range(13):
   M=2*n+1;x=h-p-M;W=bank(h,p,M);S={h+1,h+3,h+6,h+7}
   if p==0:
    assert run("G",h,W|S,4)==("G",h+2,bank(h+2,0,M+2)|S-{h+1})
   else:
    y=h-2-2*n;v=(p+1)*(M+1)+2
    P={y+2*j+1 for j in range(n+1)}|{h,h+1}
    assert run("G",h,W|S,v)==("G",y,{x-2,x-1,x}|P|S)
    assert y-(x+1)==p-2
    assert "".join("1" if z in P else "0" for z in range(y,h+2))=="01"*(n+1)+"11"
   cnt+=1
for p in (0,2,4,6):
 for n in range(7):
  a,t=F(p,n);W=bank(0,p,2*n+1);S={1,2,4,6}
  assert run("G",0,W|S,t)==("G",2,bank(2,p,2*a+1)|S-{1})
  assert run("G",0,W|S,t+2)==("Z",4,bank(2,p,2*a+1)|{3,4,6})
  cnt+=2
print("PASS complete eight-state two-bit hierarchy and true receipt",cnt)

# Literal native checkpoints and complete invariant batch return.
assert run("A",0,set(),7)==("G",1,{-2,-1,0})
def ordered(h,m):
 l=m+1;y=h-2*m
 return y,bank(y,0,3)|{y+2*j+1 for j in range(l)}
for h in (-6,0,17):
 for m in range(1,101):
  y,W=ordered(h,m)
  assert run("G",h,bank(h,0,2*m+1),16+6*m)==("G",y,W)
  p=y+2*(m+1);M=3+2*(m+1)
  assert run("G",y,W,4*(m+1))==("G",p,bank(p,0,M))
assert run("A",0,set(),29)==("G",-1,{-4,-3,-2,0,2})
h,t,l=-1,29,2
for _ in range(11):
 W=bank(h,0,3)|{h+2*j+1 for j in range(l)}
 assert run("A",0,set(),t)==("G",h,W)
 t+=10*l+22;h-=2;l+=2
print("PASS native width-zero batches")
