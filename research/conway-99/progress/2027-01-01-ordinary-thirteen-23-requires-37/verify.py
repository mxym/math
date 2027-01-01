from math import comb
def types(s,e):
 L=lambda c:comb(c,2)-max(0,c-6)
 for c in range(3,13-e):
  for b in range(13-e-c):
   g=12-e-b-c
   for a in range(max(1,b),24):
    if not e and a<3:continue
    if min(L(c)+2*b,L(c+b),(5-e)*c+e+b)<3*a or 3*a-b<c:continue
    if e and a<=4 and s-c<{1:36,2:34,3:32,4:31}[a]:continue
    R=s-c-2*a-b
    if any(3*i+j-comb(i+j,2)>R for i in range(e+g+1) for j in range(b+1)):continue
    yield a,c,g
for s in range(32,37):
 Q=list(types(s,0));P=list(types(s,1))
 if s==32:
  u=max(a-c for a,c,g in Q);v=max(a-c for a,c,g in P)
  assert (u,v)==(3,2) and u+12*v<92-64
  print('s<=32 max excess',u+12*v,'needed at least',28)
  continue
 # Largest possible total gap degree at exact (sum a,sum c), independently choosing rows.
 M={}
 for a,c,g in Q:M[a,c]=max(M.get((a,c),-1),g)
 v=max(a-c for a,c,g in P);P=set(P)
 for t in range(1,13):
  C={}
  for (i,j),h in M.items():
   for a,c,g in P:
    k=i+a,j+c
    if k[0]>92 or k[1]>2*s or k[0]-k[1]+(12-t)*v<92-2*s:continue
    C[k]=max(C.get(k,-1),h+g)
  M=C
 best=M.get((92,2*s),-1)
 print('s',s,'maximum gaps',best,'required',98-2*s)
 assert best<98-2*s
print('PASS thirteen tips, 23 lines require 37 or 38 full pairs')
