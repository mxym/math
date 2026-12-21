from itertools import combinations
from collections import Counter
def code(E):
 return tuple(sorted(E))
def mats(E):
 a=[[int((i,j)in E)for j in range(6)]for i in range(6)]
 k=[[2-a[i][j]-a[(i-1)%6][j]-a[(i+1)%6][j]-a[i][(j-1)%6]-a[i][(j+1)%6]for j in range(6)] for i in range(6)]
 rs=[2+sum((1 if j%2==0 else -1)*a[i][j] for j in range(6))for i in range(6)]
 cs=[2+sum((1 if i%2==0 else -1)*a[i][j] for i in range(6))for j in range(6)]
 return a,k,rs,cs
def labeltables(k,rs,cs):
 L=[];c=[0]*6;pos=[0]*6
 def rec(i,tab,plus):
  if i==6:
   if plus==4:L.append(tuple(tab))
   return
  for j,l in combinations(range(6),2):
   if min(k[i][j],k[i][l])<1 or max(c[j],c[l])>=2:continue
   pp=(j%2==0)+(l%2==0)
   if pp>rs[i] or 2-pp>4-rs[i]:continue
   if i%2==0:
    if max(pos[j]-cs[j],pos[l]-cs[l])>=0:continue
   else:
    if max(c[j]-pos[j]+cs[j]-4,c[l]-pos[l]+cs[l]-4)>=0:continue
   for t in (j,l):c[t]+=1;pos[t]+=(i%2==0)
   rec(i+1,tab+[(1<<j)|(1<<l)],plus+(pp if i%2==0 else 0))
   for t in (j,l):c[t]-=1;pos[t]-=(i%2==0)
 rec(0,[],0);return L
def go():
 cells=[[(i,j)for i in range(6)for j in range(6)if 2*(i%2)+j%2==t]for t in range(4)]
 ds=[[(r+step*i)%6 for i in range(6)]for r in range(6)for step in (1,-1)]
 seen=set();out=[];nraw=nkeep=0
 for s in combinations(cells[0],3):
  for t in combinations(cells[3],3):
   for x in cells[1]:
    for y in cells[2]:
     E=code(s+t+(x,y));nraw+=1
     if E in seen:nkeep+=1;continue
     a,k,rs,cs=mats(E)
     if min(map(min,k))<0:continue
     # Same-cycle pairs also have signed-cycle common-neighbor capacity.
     stale=False
     for A in (a,list(zip(*a))):
      for i,j in combinations(range(6),2):
       d=min(j-i,6-j+i);known=sum(A[i][t]*A[j][t]for t in range(6))
       if known+(d==2)>2-(d==1):stale=True;break
     if stale:continue
     if any(rs[i]>sum(k[i][::2]) or 4-rs[i]>sum(k[i][1::2])or cs[i]>sum(k[j][i]for j in range(0,6,2))or 4-cs[i]>sum(k[j][i]for j in range(1,6,2))for i in range(6)):continue
     nkeep+=1
     for p in ds:
      for q in ds:
       if (p[0]-q[0])%2:continue
       seen.add(code((p[i],q[j])for i,j in E));seen.add(code((q[j],p[i])for i,j in E))
     L=labeltables(k,rs,cs)
     sig=lambda tab:tuple((r&21).bit_count()for r in tab)+tuple(sum((tab[i]>>j)&1 for i in range(0,6,2))for j in range(6))
     keyed={}
     for tab in L:keyed.setdefault(sig(tab),[]).append(tab)
     cnt=0
     for tab in L:
      need=tuple(v-w for v,w in zip(rs+cs,sig(tab)))
      for u in keyed.get(need,()):
       if all(((row>>j)&1)+((u[i]>>j)&1)<=k[i][j] for i,row in enumerate(tab)for j in range(6)):cnt+=1
     out.append((len(L),cnt))
 assert nraw==571536 and nkeep==324 and sorted(out)==[(180,0),(202,0),(276,0),(453,0)]
 print(nraw,nkeep,sorted(out))
if __name__=='__main__':go()
