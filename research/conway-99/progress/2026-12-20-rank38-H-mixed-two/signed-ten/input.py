from anchor_verify import read
from itertools import combinations
from collections import Counter
L,R=read('pair-11.txt')
def edge(i,j):
 return int(i!=j and (i<3 and j<3 or i<3<=j and i==((j-3)%18)//6 or j<3<=i and j==((i-3)%18)//6 or min(i,j)>=3 and (i-3)//18==(j-3)//18 and (L if i<21 else R)[4][(i-3)%18][(j-3)%18]))
for l in open('fields.txt'):
 z=l.split()
 if z[:1]!=['VECTOR']or z[1] not in ('0','29'):continue
 cid,a,b,t,c=map(int,z[1:-1]);s=list(map(int,z[-1].split(',')));f=[(3*s[i]-sum(s[j]*edge(i,j)for j in range(39))+c)//7 for i in range(39)]
 assert sum(s)-9*c==7*t==7
 w0=sum(s[i]*(3*s[i]-sum(s[j]*edge(i,j)for j in range(39)))for i in range(39))
 assert 7*w0+2*sum(s)**2-22*c*sum(s)+99*c*c==49*27
 assert all((3*s[i]-sum(s[j]*edge(i,j)for j in range(39))+c)%7==0 for i in range(39))
 assert (f.count(1),f.count(-1),f.count(0))==(3,14,22)
 assert sum(edge(i,j)for i in range(39)for j in range(i)if f[i]==f[j]==1)==1
 d=[-2*t-4*f[i]-sum(edge(i,j)*f[j]for j in range(39))for i in range(39)]
 good=set(map(int,open('good-%03d.txt'%cid)));cols=[[],[]];n=0
 def tvec(S,ax):
  return [(k,tuple(t),tuple(sum(x//6==i for x in t)for i in range(3)),sum(ax//7**i%7*sum(w[q]for q in t)for i,w in enumerate(S[1]))%7) for k,t in enumerate(S[3])]
 rr=tvec(R,b)
 for i,x,sh,h in tvec(L,a):
  for j,y,sk,v in rr:
   if (h+v)%7 or any(l+r!=2 for l,r in zip(sh,sk)):continue
   w=tuple(x)+tuple(y+18 for y in y);val=c-sum(s[3+q]for q in w);assert val%7==0 and abs(val)<=7
   if n in good and val:cols[int(val<0)].append((n, sum(1<<q for q in w)))
   n+=1
 with open('sign5-%d.txt'%cid,'w')as o:
  print(*d[3:],file=o)
  for u in range(36):print(*[(L,R)[u//18][2][u%18][v%18] if u//18==v//18 else 2-int(u%18//6==v%18//6)for v in range(36)],file=o)
  for v in cols:
   print(len(v),file=o)
   for n,m in v:print(n,m,file=o)
 with open('sign5-field-%d.txt'%cid,'w')as o:
  print(*f,file=o)
  for i in range(39):print(*(edge(i,j) for j in range(39)),file=o)
 print(cid,list(map(len,cols)),sum(max(x,0)for x in d))
