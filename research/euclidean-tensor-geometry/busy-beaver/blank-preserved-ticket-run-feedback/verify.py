"""Exact whole-tape checks for the blank tape tail-feedback machine."""

T=("1RC1RB","1LF0RB","0RG1RH","1LC0RD","1LH1LA","0LH1RZ","0RH1LF","1LE1RD")
def run(q,h,S,n):
    S=set(S)
    for _ in range(n):
        assert q!="Z"
        w,d,q=T[ord(q)-65][3*(h in S):3*(h in S)+3]
        if w=="1": S.add(h)
        else: S.discard(h)
        h+=1 if d=="R" else -1
    return q,h,S
count=0
for h in (-17,0,21):
 for p in range(2,25):
  for m in range(1,8):
   for a in (0,1,7):
    for r in (0,1,2,4,9):
     x=h-p-m;v=h+r
     t={v+3,v+8,v+9}
     S=set(range(x-a-1,x-1))|set(range(x,h-p))|set(range(h,v+1))|t
     if p==2:
      y=v+1;n=8*m+r+5
      M=set(range(x-a-1,x+3))|{y}|t
     elif p%2==0:
      y=h-m;n=(2*p+3)*m+2
      M=set(range(x-a-1,x+2))|set(range(y,v+1))|t
     else:
      y=h-1;n=2*p+3
      M=S|{y}
     assert run("G",h,S,n)==("G",y,M)
     count+=1
for p in range(4,100,2):
 for r in (0,1):
  h=0;k=p//2;v=r
  S=set(range(-p-4,-p))|set(range(0,v+1))
  w=3*k+1+r;z=w%2;u=v+1-z
  n=6*k*k+24*k+7+r+z*(2*w+3)
  p2=w-z
  assert run("G",0,S,n)==("G",u,set(range(u-p2-4,u-p2))|set(range(u,v+2)))
  count+=1
P=[(2,2,{0}),(14,4,{-1,0,1,4}),(43,5,{-2,-1,0,1,5}),(52,4,{-2,-1,0,1,4,5}),(90,6,{-3,-2,-1,0,6}),(103,5,{-3,-2,-1,0,5,6})]
for t,h,S in P: assert run("A",0,set(),t)==("G",h,S)
t,h,S=P[-1];w=5;f=6
for _ in range(10):
    p,r=w-w%2,w%2
    assert S==set(range(h-p-4,h-p))|set(range(h,f+1))
    k=p//2;W=3*k+1+r;z=W%2
    N=6*k*k+24*k+7+r+z*(2*W+3)
    _,H,M=run("G",h,S,N)
    f+=1
    assert (H,M)==(f-z,set(range(f-W-4,f-W))|set(range(f-z,f+1)))
    t,h,S,w=t+N,H,M,W
print(f"PASS: {count} exact local/full-round checks; ten native rounds reach time {t}, width {w}.")
