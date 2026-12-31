from itertools import combinations
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def mm(A,B):return [[dot(r,c)for c in zip(*B)]for r in A]
def signs(x):return 1 if x>=0 else -1
def psd(R):
 prev=1
 while R:
  if any(row[i]<0 or (not row[i] and any(row))for i,row in enumerate(R)):return False
  k=next((i for i in range(len(R)) if R[i][i]),None)
  if k is None:return True
  if k:
   R[0],R[k]=R[k],R[0]
   for row in R:row[0],row[k]=row[k],row[0]
  d=R[0][0]
  # Singular PSD blocks may survive. Bareiss exact divisibility holds at each positive pivot.
  R=[[(a*d-row[0]*b)//prev for a,b in zip(row[1:],R[0][1:])]for row in R[1:]];prev=d
 return True
def solve(H,root):
 N=14;ux=range(N);n=len(H);J=range(n)
 A=[[int(((i<7)!=(j<7)) and ((((i%7+1)&(j%7+1)).bit_count()%2)==1))for j in ux]for i in ux]
 edges=[(i,j)for i in range(7)for j in range(7,14)if A[i][j]]
 squares=[(i,j,k,l)for i,j in combinations(range(7),2)for k,l in combinations(range(7,14),2)if all(A[u][v]for u in(i,j)for v in(k,l))]
 S=[];W=[]
 for x in edges+squares:
  for u in range(7):
   for v in range(7,14):
    if u in x or v in x or A[u][v] or any(A[u][t]or A[v][t]for t in x):continue
    S.append(sum(1<<t for t in x));W.append(1<<u|1<<v)
 assert len(edges)==28 and len(squares)==21 and len(S)==105
 K0=[[27*(i==j)+1-9*A[i][j]for j in ux]for i in ux]
 K1=[[396*(i==j)-18+99*A[i][j]+693*(1 if (i<7)==(j<7) else -1)for j in ux]for i in ux]
 I0=[[(19+105*(i==j) if (i<7)==(j<7)else 9+35*A[i][j])for j in ux]for i in ux]
 I1=[[(10649 if i==j else -1111 if (i<7)==(j<7)else 2189-2940*A[i][j])for j in ux]for i in ux]
 for s,B,C in [(35*63,K0,I0),(5880*693,K1,I1)]:assert mm(B,C)==[[s*(i==j)for j in ux]for i in ux]
 Y=[[[]for z in S]for k in range(3)]
 for j,(s,w)in enumerate(zip(S,W)):
  for i in ux:
   u=(s>>i)&1;v=(w>>i)&1
   Y[0][j].append(u*(1 if i<7 else -1));Y[1][j].append(-4+9*u+18*v);Y[2][j].append(198*u-18-66*v)
 Z={}
 for p,q in ((0,0),(0,1),(1,0),(1,1),(2,2)):Z[p,q]=mm(mm(Y[p],I1 if p==2 else I0),list(zip(*Y[q])))
 H2=[[14 if i==j else 2*H[i][j]*signs(H[root][i])*signs(H[root][j])for j in J]for i in J]
 H63=[[70 if i==j else 16 if abs(H[i][j])==2 else -2 for j in J]for i in J]
 G=[[[35*t for t in row]for row in H2],[[35*63*t for t in row]for row in H63],[[5880*77*(693*abs(H2[i][j])-1372-11*H63[i][j])for j in J]for i in J]]
 def compatible(tags):
  for p0 in [(0,1),(2,)]:
   levels=[(p,v,x)for p in p0 for v,x in tags]
   R=[[(G[p][i][j]if p==q else 0)-Z[p,q][x][y]for q,j,y in levels]for p,i,x in levels]
   if not psd(R):return False
  return True
 inds=[i for i in J if i!=root];D={i:[x for x,s in enumerate(S)if s.bit_count()==2*abs(H[root][i])]for i in inds}
 first=min(inds,key=lambda i:len(D[i]));assert len(D[first])==21;D[first]=D[first][:1]
 nodes=0
 def dfs(tags,inds,D,B):
  nonlocal nodes;nodes+=1
  if not inds:return True
  pos=min(range(len(inds)),key=lambda j:len(D[inds[j]]))
  inds=inds[:];inds[0],inds[pos]=inds[pos],inds[0];i=inds[0];rest=inds[1:]
  for x in D[i]:
   M=S[x];sites=[t for t in ux if M>>t&1]
   if any(len(B[t])>=3 or (len(B[t])==2 and sum(abs(H[v][w])==2 for v,w in combinations([root,i]+B[t],2))>1)for t in sites):continue
   if not compatible(tags+[(i,x)]):continue
   Q={j:[v for v in D[j]if (S[v]&M).bit_count()<=int(H2[i][j]>0)]for j in rest}
   if any(not v for v in Q.values()):continue
   if dfs(tags+[(i,x)],rest,Q,[b+[i]if M>>t&1 else b for t,b in enumerate(B)]):return True
  return False
 return dfs([],inds,D,[[]for t in ux]),nodes
