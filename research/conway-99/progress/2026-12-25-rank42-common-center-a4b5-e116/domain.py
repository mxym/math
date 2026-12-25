from itertools import combinations_with_replacement,product
ns=[4,5,7,7,6,6,1,14,49];q=[1,-1,1,0,-1,0,0,0,0];w=[1,-1,0,1,0,-1,0,0,0];K=list(combinations_with_replacement(range(6),2))
def makeE(z):
 da,db,t,u,v,w,c,p,ex,ey,ez,e=z;E=[[0]*9 for _ in ns]
 def put(i,j,v):E[i][j]=E[j][i]=v
 for i,vv in enumerate((2*da,2*db,2*(2-t+da),2*(2-u+da),2*(2-v+db),2*(2-w+db),0,14)):put(i,i,vv)
 for i,j,vv in [(0,1,c),(0,2,t-2*da),(0,3,u-2*da),(0,4,16+t-c),(0,5,16+u-c),(1,2,20+v-c),(1,3,20+w-c),(1,4,v-2*db),(1,5,w-2*db),(2,3,p-t-u+2*da),(4,5,p-4-v-w+2*db),(2,4,12-t-v+c),(3,5,12-u-w+c),(2,5,ex),(3,4,ey),(6,7,14)]:put(i,j,vv)
 for i in range(6):put(i,6,0);put(i,7,2*ns[i]);put(i,8,14*ns[i]-sum(E[i][:8]))
 for i in range(6,9):put(i,8,14*ns[i]-sum(E[i][:8]))
 return E
def domain():
 rows=[]
 for da,db in product(range(3),repeat=2):
  for t,u,v,ww,c in product(range(2*da,3+da),range(2*da,3+da),range(2*db,3+db),range(2*db,3+db),range(21)):
   p,rem=divmod(56-c-da-db+2*(t+u+v+ww),4);ex=p+c-20-u-v;ey=p+c-20-t-ww;ez=4-t-ww+da+db+ex
   if rem or min(ex,ey,ez)<0 or ez>4 or ex>min(7-2*(2-t+da),6-2*(2-ww+db))or ey>min(7-2*(2-u+da),6-2*(2-v+db)):continue
   if p-u not in range(7,15) or p-t not in range(7,15)or p-4-v not in range(6,13)or p-4-ww not in range(6,13):continue
   z=(da,db,t,u,v,ww,c,p,ex,ey,ez,116);E=makeE(z)
   if min(map(min,E))<0:continue
   assert all(sum(r)==14*n for r,n in zip(E,ns)) and sum(sum(r[:6])for r in E[:6])==232
   rows.append(z)
 return rows
def emit(rows,path):
 with open(path,'w')as f:
  print(len(rows),file=f)
  for z in rows:
   E=makeE(z);sects=[(0,),(1,),(0,2),(0,3),(6,)];F=[[u*n for u,n in zip(row,ns)]for row in (q,w)]
   for S in sects:F.append([3*n*(j in S)-sum(E[i][j]for i in S)for j,n in enumerate(ns)])
   ch=[0,0]+[sum(ns[j]for j in S)for S in sects];G=[[0]*7 for j in range(7)];G[0][0]=G[1][1]=22;G[0][1]=G[1][0]=9
   for i in range(7):
    for j,S in enumerate(sects,2):G[j][i]=G[i][j]=7*sum(F[i][k]for k in S)+2*ch[i]*ch[j]
   print(*z,*(v for row in G for v in row),*(v for row in F for v in row),file=f)
def profiles():
 sec=[];prof=[]
 def hh(t):return [(i,i+4)for i in range(2)]if t==1 else[(i+4,i)for i in range(2)]if t==-1 else[(1,1),(2,2)]
 for k,n in enumerate(ns):
  if k==6:sec.append(k);prof.append([0]*7+[14,0]);continue
  for (qp,qn),(wp,wn) in product(hh(q[k]),hh(w[k])):
   for a,b in product(range(min(qp,wp)+1),range(min(qn,wn)+1)):
    m=[a,b,qp-a,wp-a,qn-b,wn-b,int(k==7),[2,2,2,2,2,2,14,1,2][k]];m.append(14-sum(m))
    if min(m)<0 or any(v>ns[j]-(k==j)for j,v in enumerate(m)):continue
    if q[k]>w[k] and m[2]+m[5]>1 or q[k]<w[k] and m[3]+m[4]>1:continue
    sec.append(k);prof.append(m)
 return sec,prof
if __name__=='__main__':
 r=domain();print(len(r));emit(r,'full.in');se,p=profiles()
 with open('profile45.def','w')as f:
  print(len(p),file=f)
  for k,v in zip(se,p):print(k,*v,file=f)
