from deck import prep,bits
from collections import Counter
from itertools import combinations
g,*_=prep((43,86,89,101,149,172,178,202))
def rows(M,S,T,bl):
 s=Counter((m,0,0) for m in M+[0]*11)
 for a in range(4):
  for m in bl[5*a:5*a+5]:s[m,0,0]-=1;s[(m,1 if a==0 else -1 if a==1 else 0,1 if a==2 else -1 if a==3 else 0)]+=1
 assert min(s.values())>=0
 C=list((key,n)for key,n in sorted(s.items())if n)
 l=[x[0] for x in C];cnt=[x[1] for x in C];p=[]
 for i,(k,a,b) in enumerate(l):
  for j in range(i,len(l)):
   m,c,d=l[j]
   if i==j and cnt[i]==1:continue
   if k.bit_count()==m.bit_count()==4 or (k&m).bit_count()>=2 or any((g[t]&(k|m))for t in bits(k&m)):continue
   if a*c==1 or b*d==1:continue
   p.append((i,j))
 cons=[[]for _ in l]
 for ix,(i,j)in enumerate(p):cons[i].append((ix,j));cons[j].append((ix,i))
 eq=[];ineq=[]
 po=T&255;ne=S&65280
 for i,(k,a,b)in enumerate(l):
  cv=cnt[i];q=cons[i];eq.append(([(z,1)for z,j in q],cv*(14-k.bit_count())))
  for j in range(16):eq.append(([(z,1)for z,t in q if l[t][0]>>j&1],cv*(2-(k>>j&1)-(k&g[j]).bit_count())))
  for h,x in [(1,a),(2,b)]:eq.append(([(z,l[t][h])for z,t in q if l[t][h]],cv*(-4*x-(k&po).bit_count()+(k&ne).bit_count())))
  for u,v in combinations(range(16),2):
   if g[u]>>v&1:continue
   mask=1<<u|1<<v;l0=[(z,1)for z,j in q if l[j][0]&mask==mask]
   if l0:ineq.append((l0,cv*(1-(k&g[u]&g[v]).bit_count())))
 for h in (1,-1):
  l0=[(z,1)for z,(i,j)in enumerate(p)if l[i][1]*l[j][2]==-1 and l[i][1]==h or l[i][2]*l[j][1]==-1 and l[j][1]==h]
  ineq.append((l0,1))
 bounds=[cnt[i]*cnt[j]if i!=j else cnt[i]*(cnt[i]-1)//2 for i,j in p]
 return eq,ineq,bounds
