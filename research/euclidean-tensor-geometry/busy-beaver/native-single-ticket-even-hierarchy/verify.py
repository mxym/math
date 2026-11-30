T=("1RG1RB","0LE0RB","1LB0LD","1RA0RG","0LF1RH","1LF1LA","1LC0RD","1RG1RZ")
def run(s,h,W,n):
 W=set(W);lo=hi=h
 for _ in range(n):
  assert s!="Z"
  lo,hi=min(lo,h),max(hi,h)
  i=3*(h in W);w,d,s=T[ord(s)-65][i:i+3]
  if w=="1":W.add(h)
  else:W.discard(h)
  h+=1 if d=="R" else -1
 return s,h,W,lo,hi
def F(p,m):
 if p==2:return m+1,7
 k,n=1,(2*p-1)*m+4
 for _ in range(m+1):
  k,a=F(p-2,k);n+=a
 return k,n
cnt=0
for h in (-15,0,31):
 for p in range(2,49,2):
  for m in range(1,15):
   x=h-p-m;t={h+1,h+2,h+6,h+8}
   W=set(range(x,h-p))|t
   if p==2:
    assert run("G",h,W,7)[:3]==("G",h+1,W|{h-2})
   else:
    y=h-m-2
    q,j,S,l,u=run("G",h,W,(2*p-1)*m+2)
    assert (q,j,S)==("G",y,{x-1,h-1,h}|t)
    assert l==x-1 and u==h
   cnt+=1
for h in (-11,0,12):
 for p in (2,4,6,8):
  for m in range(1,6):
   x=h-p-m;t={h+1,h+4,h+7}
   W=set(range(x,h-p))|t;k,n=F(p,m)
   assert run("G",h,W,n)[:3]==("G",h+1,set(range(h-p-k+1,h-p+1))|t)
   W=set(range(x,h-p))|{h+1}
   M=set(range(h-p-k+1,h-p+1))|{h+4}
   assert run("G",h,W,n+6)[:3]==("G",h+3,M)
   cnt+=2
assert run("A",0,set(),11)[:3]==("G",3,{-1,0,4})
h,p,m,t,S=3,2,2,11,{-1,0,4}
out=[]
for _ in range(3):
 k,n=F(p,m);M=set(range(h-p-k+1,h-p+1))|{h+4}
 out.append((t+n+6,h+3,p+2,k))
 assert run("G",h,S,n+6)[:3]==("G",h+3,M)
 h,p,m,t,S=h+3,p+2,k,t+n+6,M
assert run("A",0,set(),t)[:3]==("G",h,S)
print("PASS",cnt,out)
