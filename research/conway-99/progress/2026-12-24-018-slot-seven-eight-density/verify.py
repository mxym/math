import itertools as I
P=7
def dm(a):
 a=[r[:] for r in a];d=1
 for i in range(len(a)):
  z=next((j for j in range(i,len(a))if a[j][i]%7),None)
  if z is None:return 0
  if z!=i:a[i],a[z]=a[z],a[i];d=-d
  w=a[i][i]%7;d=d*w%7;t=pow(w,-1,7)
  for j in range(i+1,len(a)):
   if a[j][i]%7:
    v=a[j][i]*t%7
    for k in range(i+1,len(a)):a[j][k]=(a[j][k]-v*a[i][k])%7
 return d%7
def viable(a):
 n=len(a)
 for k in range(n,6,-1):
  for s in I.combinations(range(n),k):
   if dm([[a[i][j] for j in s]for i in s]):return False
 # A symmetric matrix over an odd field has a nonsingular principal minor of
 # order its rank; checking every relevant order avoids the parity pitfall.
 return all(dm([[a[i][j] for j in s]for i in s]) in (0,1,2,4) for s in I.combinations(range(n),6))
def find(n,T,mx):
 E=list(I.combinations(range(n),2));left=[e for e in E if e not in T]
 a=[[4 if i==j else 1 for j in range(n)]for i in range(n)]
 for i,j in T:a[i][j]=a[j][i]=3
 out=[]
 for h in range(mx+1):
  ok=[]
  for u in I.combinations(left,h):
   for i,j in u:a[i][j]=a[j][i]=0
   if viable(a):ok.append(u)
   for i,j in u:a[i][j]=a[j][i]=1
  out.append(ok)
 return out
T7=[(0,1)];R=find(7,T7,2)
assert [len(x) for x in R]==[0,0,0]
print("7: 1+20+190 original tables, zero")
T=[(0,1),(2,3),(4,5)];R=find(8,T,4)
assert list(map(len,R))==[0,0,0,0,24]
L=((0,2),(0,6),(1,3),(3,6));O=set()
def edgemap(P,e):return tuple(sorted(tuple(sorted((P[i],P[j])))for i,j in e))
for p in I.permutations(range(8)):
 if edgemap(p,T)==tuple(T):O.add(edgemap(p,L))
assert set(R[4])==O
print("8: low-angle counts 0,0,0,0,24; one complete orbit")
H=[[18 if i==j else 10 if tuple(sorted((i,j))) in T else 7 if tuple(sorted((i,j)))in L else 8 for j in range(8)]for i in range(8)]
s=(0,1,2,4,5,6);v=(1,-1,1,-1,0,0,0,0)
assert dm([[H[i][j]for j in s]for i in s])==4
assert all(sum(r[i]*v[i] for i in range(8))%7==0 for r in H)
assert sum(H[i][j]*v[i]*v[j] for i in range(8)for j in range(8))==28
print("8: full six-dimensional image and null residue giving actual norm 28")
