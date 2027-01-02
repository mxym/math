import itertools as it,numpy as np
from collections import Counter
C=list(it.combinations(range(8,16),2))
# index a=0,1 two phases. quadrilateral ordered u_a,shared0,u_{a+2},shared1.
# indices 0..3 (+),4..7 (-), edges private 8..15 in same order cyclic. 16..19 are t_i.
def edge(K,i,j):K[i,j]=K[j,i]=1
def u(i):return (i%2)*4+2*(i//2)
def anchors(P):
 K=np.zeros((20,20),int)
 M=np.zeros((20,4),int)
 for a in [0,1]:
  for i in range(4):
   p=4*a+i;q=4*a+(i+1)%4;o=p+8
   edge(K,p,q);edge(K,p,o);edge(K,q,o)
  for i in [a,a+2]:
   for j in range(8):
    if K[u(i),j] or K[u(i),8+j]:
     if K[u(i),j]:M[j,i]=1
     if K[u(i),j+8]:M[j+8,i]=1
 for i,j in enumerate(P):edge(K,8+i,12+j)
 for i in range(4):
  edge(K,16+i,16+(i+1)%4);edge(K,16+i,u(i));edge(K,16+i,u((i-1)%4))
 return K,M
def cores():
 for P in it.permutations(range(4)):
  K,M=anchors(P); opts=[[()] for i in range(4)]
  for j in range(4):
   a=(j+1)%4;b=(j+2)%4
   ends=[]
   for i in range(4):
    x,y=8+i,12+P[i]
    if (M[x,a] and M[y,b]) or (M[y,a] and M[x,b]):ends.append((x,y))
   opts[j]+=list(it.product([e[0] for e in ends],[e[1] for e in ends]))
  for items in it.product(*opts):
   T=K.copy()
   for i,item in enumerate(items):
    for j in item:edge(T,16+i,j)
   B=12*np.eye(20,dtype=int)+2-T-T@T
   if np.min(B)<0:continue
   l=-np.ones((20,4),int)
   for i in range(4):
    l[16+i,i]=1;l[16+(i+2)%4,i]=-int(bool(items[(i+2)%4]));l[u(i),i]=l[u(i),(i+1)%4]=0
   for j in range(16):
    if j in [u(i) for i in range(4)]:continue
    for i in range(4):
     if M[j,i]:l[j,i]=l[j,(i+1)%4]=0
    if j>=8:
     i=np.nonzero(M[j])[0][0]
     for k in [(i+1)%4,(i-1)%4]:
      v=next(x for x in(k,(k+1)%4) if x not in (i,(i+1)%4))
      l[j,v]=-(T@M)[j,k]-T[j,16+k]-T[j,16+(k+1)%4]
   ref=3*M-T@M
   for i in range(4):
    for j in [u(i),u(i),16+i,16+(i+1)%4]:
     ref[j,i]+=3;ref[:,i]-=T[:,j]
   assert np.array_equal(ref,l+np.roll(l,-1,axis=1))
   yield P,items,T,l,M
def patterns(P):
 # beta roots: external sees at most one per square. private eight: zero or two.
 masks=[]
 for p,n in it.product(range(-1,4),repeat=2):
  for oo in [()]+C:
   if 2*((p>=0)-(n>=0))+sum(1 if x<12 else -1 for x in oo):continue
   for t in range(16):
    h=[0]*20
    if p>=0:h[p]=1
    if n>=0:h[n+4]=1
    for j in oo:h[j]=1
    for j in range(4):h[16+j]=int(bool(t>>j&1))
    masks.append(h)
 return np.asarray(masks)
pats=patterns(None)
def sys(K,l,M):
 B=12*np.eye(20,dtype=int)+2-K-K@K
 h=pats[np.max(pats@K+pats,axis=1)<=2]
 for i in range(20):
  for j in range(i):
   if B[i,j]==0:h=h[~((h[:,i]+h[:,j])==2)]
 S=-(h@M)-2*h[:,[u(i) for i in range(4)]]-h[:,16:20]-h[:,[17,18,19,16]]
 arrays=[]
 for z in it.product(range(-1,1),repeat=4):
  p=np.array(z)
  mask=(S==(p+np.roll(p,-1))).all(axis=1)&np.all((h[:,16:]+p)<=0,axis=1)
  if np.any(mask):arrays.append(np.c_[h[mask],np.tile(p,(sum(mask),1))])
 if not arrays:return None
 V=np.concatenate(arrays)
 T=np.c_[K,l];AA=[np.ones(len(V),int)];bb=[79]
 def put(a,b):AA.append(a);bb.append(b)
 for i in range(24):
  put(V[:,i],(14 if i<20 else -44)-sum(T[:,i]))
  for j in range(i):
   if j<20:
    target=B[i,j] if i<20 else -4*l[j,i-20]-8-K[j]@l[:,i-20]
   elif (i-j)%4==2:continue
   else:target=18-T[:,i]@T[:,j]
   put(V[:,i]*V[:,j],target)
 return np.array(AA),np.array(bb),V

def main():
 import base64,zlib,pathlib
 buf=zlib.decompress(base64.b64decode(pathlib.Path(__file__).with_name('prices.b64').read_bytes()))
 assert len(buf)==94*299+456
 prices=np.frombuffer(buf[:94*299],dtype='i1').astype(np.int64).reshape(94,299)
 ids=buf[94*299:];assert set(ids)==set(range(94)) and abs(prices).max()==32
 count=total=0;worst=1000
 for P,items,K,l,M in cores():
  A,B,V=sys(K,l,M)
  assert A.shape==(299,len(V)) and abs(A).max()<=1 and abs(B).max()<=99
  v=prices[ids[count]]
  assert min(v@A)>=0 and v@B<0
  worst=min(worst,-int(v@B));total+=len(V);count+=1
 print('cores',count,'prices',len(prices),'outside columns',total,'least contradiction',worst)
 assert (count,total)==(456,113320) and worst>=1
if __name__=='__main__':main()
