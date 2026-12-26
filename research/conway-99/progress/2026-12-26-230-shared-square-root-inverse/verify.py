from itertools import combinations as C, product

def states_for(H):
 pairs=list(C(range(4),2));F=set(map(tuple,H));deg=[sum(i in q for q in F) for i in range(4)]
 # Bins: four positive roots, single negatives, double negatives, single zeros, double zeros, blank zeros.
 bs=[1]*4+[20,6,12,6,51];classes=[]
 for i in range(4):classes.append((i,(),'P',1))
 for i in range(4):
  classes.append((4,(i,),'N',2+2*deg[i]));classes.append((6,(i,),'Z',6-2*deg[i]))
 for q in pairs:classes.append((7 if q in F else 5,q,'Z' if q in F else 'N',2))
 classes.append((8,(),'Z',51));classes=[k for k in classes if k[-1]]
 states=[]
 for ci,(idx,S,sign,n) in enumerate(classes):
  if sign=='P':
   i=idx;D=[0]*9;D[4]=2+2*deg[i];D[5]=2*(3-deg[i]);D[6]=6-2*deg[i];D[7]=2*deg[i];states.append((ci,idx,D));continue
  h=len(S);needN=h+(4 if sign=='Z'else 0);wp=[int(i in S)for i in range(4)]
  for n2,z2 in product(range(min(needN,6)+1),range(7)):
   n1=needN-n2;z1=8-h-n1-2*n2-2*z2;z0=14-h-needN-z1-z2
   if min(z1,z0,n1)<0 or z1>12 or z2>6:continue
   D=[*wp,n1,n2,z1,z2,z0]
   if D[idx]>(bs[idx]-1):continue
   states.append((ci,idx,D))
 return bs,classes,states

def verify(H, weights):
 bs, classes, states = states_for(H)
 def col(ix, d):
  z = []
  for i in range(9):
   for j in range(i+1):
    if i != j:
     z.append(int(ix == i)*d[j] - int(ix == j)*d[i])
    z.append(d[i]*d[j] + int(ix == i)*d[j])
  return z
 rhs = []
 for i in range(9):
  for j in range(i+1):
   if i != j:
    rhs.append(0)
   rhs.append(12*bs[i]*int(i == j) + 2*bs[i]*bs[j])
 assert len(rhs) == len(weights)
 def dot(x,y): return sum(a*b for a,b in zip(x,y))
 vals=[(c, dot(col(ix,d), weights)) for c,ix,d in states]
 low=sum(n * min(w for ci,w in vals if ci==c) for c,(_,_,_,n) in enumerate(classes))
 gap=low-dot(rhs, weights)
 assert gap > 0
 print('PASS',H,'classes',len(classes),'states',len(states),'strict integer gap',gap)
 return len(states),gap
H0=(((0,1),(0,2),(0,3)),((0,1),(1,2),(2,3)),((0,1),(0,2),(1,2)))
Y0=[[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[37,0,0,12,0,0,0,0,12,0,0,0,0,0,0,37,0,0,0,0,0,0,0,0,0,-75,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,12,0,12,0,0,31,0,0,0,0,0,6,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-6,0,0],[-27,0,0,0,0,0,0,0,-27,0,0,0,0,0,0,145,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,-7,0,-30,0,0,0,0,0,0,0,0,0,0,0,0,0,0,3,0,0,0,4,0,0,0,-86,67,13,-83,0,-1,0,30,0,0,0,-4,0,0,0,0,0,0,16,1,0,0,-46,0,0]]
if __name__=='__main__':
 assert [verify(h,y)for h,y in zip(H0,Y0)]==[(77,4),(81,36),(81,832)]
