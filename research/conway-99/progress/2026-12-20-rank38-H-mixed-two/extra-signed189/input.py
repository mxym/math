import ast,sys
from collections import Counter
from pathlib import Path
from anchor_verify import read
L,R=read('pair-11.txt')
def edge(i,j):
 return int(i!=j and (i<3 and j<3 or i<3<=j and i==(j-3)%18//6 or j<3<=i and j==(i-3)%18//6 or min(i,j)>=3 and (i-3)//18==(j-3)//18 and (L,R)[(i-3)//18][4][(i-3)%18][(j-3)%18]))
def tvec(S,ax):
 return [(i,t,tuple(sum(x//6==j for x in t)for j in range(3)),sum(ax//7**j%7*sum(w[x]for x in t)for j,w in enumerate(S[1]))%7)for i,t in enumerate(S[3])]
for l in open('field.txt'):
 cid,a,b,sc,s,c,sm,dd=ast.literal_eval(l);cids=list(map(int,sys.argv[1:]))or [14,74,189,13,120]
 if cid not in cids:continue
 t=(sum(s)-9*c)//7
 f=[(3*s[i]+c-sum(s[j]*edge(i,j)for j in range(39)))//7 for i in range(39)]
 assert all((3*s[i]+c-sum(s[j]*edge(i,j)for j in range(39)))%7==0 for i in range(39))and sum(s)-9*c==7*t
 D=[-2*t-4*f[i]-sum(f[j]*edge(i,j)for j in range(39))for i in range(39)];assert dd==D
 G=12*sum(x*x for x in s)+2*sum(s)**2-sum(s[i]*s[j]*edge(i,j)for i in range(39)for j in range(39))-sum(sum(s[j]*edge(i,j)for j in range(39))**2 for i in range(39))
 en=(G-2*c*10*sum(s[3:])+60*c*c)//49;assert (G-2*c*10*sum(s[3:])+60*c*c)%49==0
 good=Path('good-%03d.txt'%cid);gset=None;cols={};idx=0;ys=tvec(R,b)
 for k,x,sh,h in tvec(L,a):
  for j,y,sk,u in ys:
   if (h+u)%7 or any(v+w!=2 for v,w in zip(sh,sk)):continue
   z=tuple(x)+tuple(18+w for w in y);val=c-sum(s[3+i]for i in z);assert val%7==0;val//=7
   if gset is None or idx in gset:cols.setdefault(val,[]).append((idx,sum(1<<i for i in z)))
   idx+=1
 print(cid,'energy',en,'sumabs old differences',sum(map(abs,dd)),'raw signs',sorted((v,len(w))for v,w in cols.items()),flush=True)
 assert cid==189 and t==1 and en==10 and sorted(cols)==[-1,0,1] and Counter(f)=={0:18,1:6,-1:13,-2:2} and (60*c-10*sum(s[3:]))//7==0
 with open('sp10-%d.txt'%cid,'w')as o:
  print(*D[3:],file=o)
  for u in range(36):print(*[(L,R)[u//18][2][u%18][v%18]if u//18==v//18 else 2-int(u%18//6==v%18//6)for v in range(36)],file=o)
  for vv in [1,-1]:
   print(len(cols[vv]),file=o)
   for idx,w in cols[vv]:print(idx,w,file=o)
 with open('sp10-field-%d.txt'%cid,'w')as o:
  print(*f,file=o)
  for i in range(39):print(*(edge(i,j)for j in range(39)),file=o)
