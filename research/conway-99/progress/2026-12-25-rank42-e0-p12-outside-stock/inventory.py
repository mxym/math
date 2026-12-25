from itertools import combinations
pc=int.bit_count
m=1435920608;A=[0]*9;k=35
for i in range(9):
 for j in range(i):
  if m>>k&1:A[i]|=1<<j;A[j]|=1<<i
  k-=1
def cap(i,j):return 2-(A[i]>>j&1)-pc(A[i]&A[j])
F=[t for t in range(512)if all(pc(t&a)+(t>>i&1)<=2 for i,a in enumerate(A)) and all(not(t>>i&t>>j&1)or cap(i,j)>0 for i,j in combinations(range(9),2))]
assert len(F)==48
pair=list(combinations(range(9),2));pairs0=[k for k,(i,j) in enumerate(pair)if cap(i,j)>0];st=[cap(i,j)for i,j in pair];H=sorted((t for t in F if pc(t)>=3),key=pc,reverse=True);subs=[[k for k,(i,j) in enumerate(pair) if t>>i&t>>j&1]for t in H];deg=[14-pc(a)for a in A];fid={x:i for i,x in enumerate(F)};all0=[]
def gen(h,nn):
 if h<len(H):
  for k in range(1+min(st[x]for x in subs[h])):
   for x in subs[h]:st[x]-=k
   gen(h+1,nn+[k])
   for x in subs[h]:st[x]+=k
 else:
  e=dict(zip(H,nn));d=deg.copy()
  for k in pairs0:
   i,j=pair[k];e[1<<i|1<<j]=st[k]
  for t,k in e.items():
   for i in range(9):
    if t>>i&1:d[i]-=k
  if min(d)<0:return
  for i,k in enumerate(d):e[1<<i]=k
  e[0]=90-sum(e.values())
  if e[0]>=0:all0.append([e[t]for t in F])
gen(0,[])
assert len(all0)==416;V=[v for v in all0 if not any(x and pc(t>>4)>2 for t,x in zip(F,v))]
assert len(V)==384
assert all(min(v[F.index(t)]for v in all0)==max(v[F.index(t)]for v in all0)==1 for t in (130,258))
with open('eco90.in','w')as f:
 print(len(F),len(V),file=f);print(*F,file=f)
 for v in V:print(*v,file=f)
