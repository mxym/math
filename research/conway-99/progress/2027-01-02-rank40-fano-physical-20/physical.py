"""Pure integer terminal tests. The price is for every balanced station pattern."""
def negative(a):
 a=[q[:]for q in a];den=1;n=len(a)
 for i in range(n):
  u=a[i][i];v=[a[j][i]for j in range(i+1,n)]
  if u<0 or(not u and any(v)):return True
  if not u:continue
  for j in range(i+1,n):
   for h in range(i+1,j+1):
    z=a[j][h]*u-v[j-i-1]*v[h-i-1];assert z%den==0;a[j][h]=z//den
  den=u
 return False
def canonical(m):
 n=len(m);res=None
 for root in range(n):
  s=[1 if v>0 else -1 for v in m[root]];a=[[m[i][j]*s[i]*s[j]for j in range(n)]for i in range(n)]
  key=[(int(i==root),)for i in range(n)]
  for _ in range(5):
   uid={x:i for i,x in enumerate(sorted(set(key)))};t=[uid[x]for x in key]
   key=[(t[i],tuple(sorted(zip(t,v))))for i,v in enumerate(a)]
   if len(set(key))==len(set(t)):break
  ix=sorted(range(n),key=key.__getitem__);h=tuple(a[i][j]for p,i in enumerate(ix)for j in ix[:p])
  if res is None or h<res:res=h
 return ''.join(chr(k+69)for k in res)
def verifyprice(key,price):
 n=21;c0=price[0];v=price[1:];assert len(v)==n*(n+1)//2
 m=[[14 if i==j else 0 for j in range(n)]for i in range(n)];j0=0
 for i in range(n):
  for j in range(i):m[i][j]=m[j][i]=ord(key[j0])-69;j0+=1
 assert j0==len(key) and set(k for i,row in enumerate(m)for j,k in enumerate(row)if i!=j)<={1,-1,2,-2,4,-4}
 t=[[v[max(i,j)*(max(i,j)+1)//2+min(i,j)]for j in range(n)]for i in range(n)]
 total=99*c0+sum(t[i][j]*abs(m[i][j])for i in range(n)for j in range(i+1))
 assert total<0
 count=0
 def rec(ix,sgn,q,c):
  nonlocal count
  assert c>=0;count+=1
  while q:
   i=q.pop();si=1 if not ix or m[ix[0]][i]>0 else -1
   r=[j for j in q if not ix or (1 if m[i][j]*m[ix[0]][j]>0 else -1)==si]
   rec(ix+[i],sgn+[si],r,c+t[i][i]+sum(t[i][j]for j in ix))
 rec([],[],list(range(n)),c0)
 return -total,count
