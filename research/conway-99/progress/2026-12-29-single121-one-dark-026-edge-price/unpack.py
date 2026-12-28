def read(b):
 j=0
 def v():
  nonlocal j
  u=0;w=0
  while 1:
   x=b[j];j+=1;u+=(x&127)<<w
   if x<128:return u
   w+=7;assert w<64
 out=[]
 for _ in range(v()):
  k=[v()for _ in range(v())];n,g,m,nn=v(),v(),v(),v();d=[]
  for s in range(nn):
   q=v();d.append(-((q+1)//2)if q&1 else q//2)
  z=[d[v()]for _ in range(m)];out.append([k,n,[g,[[i,s]for i,s in enumerate(z)if s]]])
 assert j==len(b);return out
