def matrix(n,m,L,C,co):
 A=[[0]*m for _ in range(n)]
 for l,c,w in zip(L,C,co):A[l][c]+=w
 return A
def palcheck():
 F=[];all14=(1<<14)-1
 for i in range(1<<14):
  if (i&127).bit_count()==(i>>7).bit_count()==4 and sum(i>>y&1 for x in range(7) if i>>x&1 for y in G[x])==7:F.append(i)
 assert len(F)==28
 F=F+[x^all14 for x in F];SF=set(F); L=set()
 for r,s,t in I.product(F,repeat=3):
  a=r^s;b=r^t
  if a&b or (r^a^b) not in SF:continue
  v=tuple((2 if a>>i&1 else 3 if b>>i&1 else 1)*(1 if r>>i&1 else -1) for i in range(14))
  if all(sum((1 if i<7 else -1)*(1 if x>0 else -1) for i,x in enumerate(v) if abs(x)==j)==0 for j in (1,2,3)):L.add(v)
 assert len(L)==10248
 assert G==[[j for j in range(14) if (i<7)!=(j<7) and ((1+i%7)&(1+j%7)).bit_count()%2] for i in range(14)]
 P=[]
 for x,y,z in I.product(range(1,8),repeat=3):
  if x==y or z in (x,y,x^y):continue
  a=[0,x,y,x^y,z,x^z,y^z,x^y^z]
  dual=[0]+[next(b for b in range(1,8) if all(((a[j]&b).bit_count()-(j&t).bit_count())%2==0 for j in (1,2,4))) for t in range(1,8)]
  p=[a[i+1]-1 if i<7 else 6+dual[i-6] for i in range(14)]
  P.extend((p,[(i+7)%14 for i in p]))
 assert len(P)==336
 owner=set()
 for r in R:
  T=set()
  for p in P:
   for m in range(8):
    for sw in (0,1):
     h=tuple((5-abs(r[i]) if sw and abs(r[i])!=1 else abs(r[i]))*(1 if r[i]>0 else -1)*(-1 if m>>(abs(r[i])-1)&1 else 1) for i in p)
     T.add(h)
  assert owner.isdisjoint(T);owner|=T
 assert owner==L
 print('56 Fano masks, 10248 oriented assignments, 16 complete orbits')
def check(m,lo,hi,rec):
 n=len(lo);col=[0]*len(m[0]);v=0
 for j,w in rec:
  assert 0<=j<2*n and w>0
  sign=1 if j<n else -1;j%=n;v+=w*(hi[j] if sign>0 else -lo[j])
  for i,a in enumerate(m[j]):col[i]+=sign*w*a
 assert min(col)>=0 and v<0
 return v
import itertools as I


from collections import Counter
G=[[7,9,11,13],[8,9,12,13],[7,8,11,12],[10,11,12,13],[7,9,10,12],[8,9,10,11],[7,8,10,13],[0,2,4,6],[1,2,5,6],[0,1,4,5],[3,4,5,6],[0,2,3,5],[1,2,3,4],[0,1,3,6]]
R=[[1,1,1,1,-1,-1,-1,1,1,1,1,-1,-1,-1],[3,1,3,1,-3,-1,-3,1,1,1,3,-3,-1,-1],[1,1,3,1,-3,-1,-1,1,1,3,1,-3,-1,-1],[3,1,3,1,-1,-3,-3,1,3,1,3,-3,-3,-1],[3,1,3,3,-3,-3,-3,1,3,3,3,-3,-3,-3],[3,3,3,3,-3,-3,-3,3,3,3,3,-3,-3,-3],[1,3,1,3,-1,-3,-1,3,3,3,1,-1,-3,-3],[3,3,1,3,-1,-3,-3,3,3,1,3,-1,-3,-3],[1,3,1,3,-3,-1,-1,3,1,3,1,-1,-1,-3],[1,3,1,1,-1,-1,-1,3,1,1,1,-1,-1,-1],[2,1,2,3,-2,-3,-2,1,3,3,2,-2,-3,-3],[2,3,2,3,-2,-3,-2,3,3,3,2,-2,-3,-3],[2,3,2,1,-2,-1,-2,3,1,1,2,-2,-1,-1],[3,3,2,3,-2,-3,-3,3,3,2,3,-2,-3,-3],[2,3,2,3,-3,-2,-2,3,2,3,2,-2,-2,-3],[2,3,2,2,-2,-2,-2,3,2,2,2,-2,-2,-2]]
def make(v,d,nd):
 FF=[[1 if i<7 else -1]+[int(abs(x)==j)*(1 if x>0 else -1) for j in [1,2,3]] for i,x in enumerate(v)]
 X=[[0]*4,[0,2,0,0],[0,-2,0,0]]+[[0]+[a*(k==r)+b*(k==s) for k in range(3)] for r,s in I.combinations(range(3),2) for a,b in I.product([-1,1],repeat=2)]
 size=lambda i,j:1 if j in G[i] else 2
 cells=[(i,j,size(i,j)) for i in range(7) for j in range(7,14)]+[(-1,-1,15)]
 def adj(x,y):return any(a*b<0 for a,b in zip(x,y)) or (not any(y)) or (not any(x))
 def prod(x):return [(x[i]*x[j]) for i,j in I.combinations_with_replacement([1,2,3],2)]
 Y=[];opt=[]
 for b,(i,j,n) in enumerate(cells):
  O=[]
  for t,x in enumerate(X):
   if i>=0 and not (adj(FF[i],x) and adj(FF[j],x)):continue
   O.append(len(Y));Y.append((b,t))
  opt.append(O)
 m=len(Y);L=[];C=[];B=[];V=[];tag=[];idx={}
 def put(j,k,n,lo,hi):
  if not n:return
  if k not in idx:
   idx[k]=len(idx);B.append(lo);V.append(hi)
  L.append(idx[k]);C.append(j);tag.append(n)
 target=(26,0,0,20,0,20)
 for s,(b,t) in enumerate(Y):
  i,j,n=cells[b];x=X[t];put(s,('cap',b),1,n,n)
  if i>=0:
   for u in (i,j):
    for h in (1,2,3):
     val=-4*FF[u][h]-sum(FF[l][h] for l in G[u])
     put(s,('eig',u,h),x[h],val,val)
  for h in (1,2,3):
   val=-sum(a[h] for a in FF);put(s,('sum',h),x[h],val,val)
  for h,z in enumerate(prod(x)):
   val=target[h]-sum(prod(a)[h] for a in FF);put(s,('quad',h),z,val,val)
  for sign in (-1,1):put(s,('double',sign),int(x[1]==2*sign),0 if nd==1 else 1,1)
  put(s,('total double',),int(abs(x[1])==2),nd,nd)
 # Need rows that could be identically zero but have impossible rhs
 for u in range(14):
  for h in (1,2,3):
   if ('eig',u,h) not in idx and -4*FF[u][h]-sum(FF[l][h] for l in G[u])!=0:return None
 M=matrix(len(idx),m,L,C,tag)
 return FF,X,cells,Y,opt,M,B,V,idx
def near(z,d,nd,cell,sg):
 F,X,cells,Y,opt,_,_,_,_=make(R[z],d,nd);u,w,n=cells[cell];N={u,w}-{ -1}
 # q oriented +2 for sign-normalized g
 F=[[v[0],sg*v[1],v[2],v[3]] for v in F];q=[0,2,0,0]
 adj=lambda x,y:any(a*b<0 for a,b in zip(x,y)) or (not any(y)) or (not any(x))
 if not all(adj(F[s],q) for s in N):return
 H=[-int(s in N)-a[1] for s,a in enumerate(F)]
 if any(H[s]==-1 and H[t]==-1 for s in range(14) for t in G[s]):return
 Pairs=[(s,t) for s in range(14) for t in G[s] if s<t and H[s]==H[t]==1]
 if len(Pairs)>1:return
 opts=[];A=[];B=[];C=[];lower=[];upper=[];keys={}
 # full rows include all 50 outside bins, fixed chosen q is one of the tokens
 for b,(i,j,n) in enumerate(cells):
  T=[i,j] if i>=0 else []
  for x in X:
   for t in [0,1,2]: # 0 not neighbor, 1 neighbor, 2 the actual q
    if t==2:
     if b!=cell or x!=q:continue
    else:
     if abs(x[1])==2:continue # q is only double
     if t==1 and ((not N and i<0) or not adj(q,x)):continue
    h=3*(t==2)-int(t==1)-x[1]
    if abs(h)>1 or any(not adj(F[s],x) or (h==H[s]==-1) for s in T):continue
    if h==1 and sum(H[s]==1 for s in T)>1:continue
    opts.append((b,tuple(x),t,h))
 def add(key,lo,hi,coef):
  row=[coef(*o) for o in opts]
  keys[key]=len(lower);lower.append(lo);upper.append(hi)
  for j,v in enumerate(row):
   if v:A.append(len(lower)-1);B.append(j);C.append(v)
 for s,(_,_,n) in enumerate(cells):add(('n',s),n,n,lambda b,x,t,h:s==b)
 add('q',1,1,lambda b,x,t,h:int(t==2))
 for s in range(14):
  def sees(b):return s in cells[b][:2]
  for l in (1,2,3):
   v=-4*F[s][l]-sum(F[t][l] for t in G[s])
   add(('fn',s,l),v,v,lambda b,x,t,h:x[l] if sees(b) else 0)
  cap=2-int(s in N)-len(N.intersection(G[s]))
  add(('cs',s),cap,cap,lambda b,x,t,h:int(sees(b) and t==1))
  if H[s] in (-1,1):
   off=sum(H[m]==1 for m in G[s]);l=2 if H[s]==-1 else 0;r=2 if H[s]==-1 else 1
   add(('hn',s),max(0,l-off),r-off,lambda b,x,t,h:int(h==1 and sees(b)))
 for l in (1,2,3):
  v=-sum(w[l] for w in F);add(('sum',l),v,v,lambda b,x,t,h:x[l])
  v=-4*q[l]-sum(F[t][l] for t in N);add(('qn',l),v,v,lambda b,x,t,h:x[l] if t==1 else 0)
 for l,k in I.combinations_with_replacement([1,2,3],2):
  tar=([0,26,20,20][l] if l==k else 0)-sum(w[l]*w[k] for w in F)
  add(('quad',l,k),tar,tar,lambda b,x,t,h:x[l]*x[k])
 add('qdeg',14-len(N),14-len(N),lambda b,x,t,h:int(t==1))
 add('qblind',3 if N else 0,3 if N else 0,lambda b,x,t,h:int(t==1 and cells[b][0]<0))
 # Actual 121 has one positive-positive edge total.
 already=len(Pairs)
 add('hpositive',0,1-already,lambda b,x,t,h:sum(H[s]==1 for s in cells[b][:2] if s>=0) if h==1 else 0)
 m=matrix(len(keys),len(opts),A,B,C)
 return opts,m,lower,upper,F,X,cells,H,N
def main():
 palcheck();d1={'(4, 1)': [(2, 1), (9, 1), (51, 1), (61, 1), (175, 1), (188, 1), (198, 1)], '(4, 2)': [(9, 1), (12, 1), (20, 1), (24, 1), (175, 1), (188, 1), (198, 1)], '(5, 2)': [(2, 2), (9, 1), (32, 2), (42, 2), (52, 2), (110, 1)], '(6, 1)': [(4, 2), (9, 1), (12, 2), (15, 2), (110, 1)], '(7, 1)': [(4, 2), (9, 1), (17, 2), (21, 2), (24, 2), (28, 2), (110, 1)], '(7, 2)': [(4, 2), (9, 1), (17, 2), (21, 2), (24, 2), (28, 2), (110, 1)], '(10, 2)': [(1, 2), (2, 2), (7, 1), (9, 1), (16, 1), (40, 4), (42, 4), (48, 4), (50, 4), (52, 2), (53, 2), (63, 2), (73, 2), (93, 2), (109, 2), (137, 8), (166, 2), (178, 2), (187, 2), (188, 2), (198, 2)], '(11, 2)': [(4, 2), (9, 1), (12, 2), (15, 2), (110, 1)], '(13, 2)': [(4, 2), (9, 1), (17, 2), (21, 2), (24, 2), (28, 2), (110, 1)], '(14, 2)': [(4, 2), (9, 1), (17, 2), (20, 2), (42, 2), (45, 2), (110, 1)], '(15, 2)': [(1, 1), (7, 1), (48, 1), (58, 1), (143, 1), (146, 1), (149, 1)]};d2={'(3, 7, -1)': [(71, 2), (109, 2), (112, 4), (117, 1), (122, 1), (124, 4), (176, 4), (177, 2), (185, 2), (224, 2), (228, 2), (246, 1)], '(3, 9, -1)': [(71, 2), (109, 2), (112, 4), (117, 1), (122, 1), (124, 4), (176, 4), (177, 2), (185, 2), (224, 2), (228, 2), (246, 1)], '(3, 21, -1)': [(9, 2), (57, 1), (64, 1), (71, 2), (81, 1), (83, 1), (109, 2), (112, 4), (117, 1), (122, 1), (124, 4), (176, 8), (177, 2), (181, 1), (186, 2), (192, 1), (215, 1), (217, 1), (224, 2), (228, 2), (246, 1)], '(3, 23, -1)': [(71, 2), (109, 2), (112, 4), (117, 1), (122, 1), (124, 4), (176, 4), (177, 2), (186, 2), (224, 2), (228, 2), (246, 1)], '(3, 49, -1)': [(114, 4), (119, 1), (124, 1), (179, 2), (188, 2), (197, 2), (228, 2), (232, 2), (236, 2), (250, 1)], '(10, 7, -1)': [(52, 2), (60, 2), (79, 2), (96, 2), (116, 1), (118, 1), (190, 2), (198, 2), (214, 2), (235, 1)], '(10, 49, -1)': [(74, 1), (98, 1), (110, 2), (188, 1), (190, 1), (196, 1), (217, 1), (218, 1), (221, 1)], '(12, 22, -1)': [(112, 2), (117, 1), (176, 2), (231, 2), (236, 2), (237, 1)], '(12, 23, -1)': [(112, 2), (117, 1), (176, 2), (231, 2), (236, 2), (237, 1)], '(12, 40, 1)': [(112, 2), (117, 1), (176, 2), (214, 2), (219, 2), (237, 1)], '(12, 41, 1)': [(112, 2), (117, 1), (176, 2), (214, 2), (219, 2), (237, 1)], '(12, 49, -1)': [(74, 4), (114, 4), (119, 1), (122, 1), (178, 4), (179, 2), (187, 2), (196, 2), (200, 4), (205, 2), (246, 4), (252, 1)], '(12, 49, 1)': [(65, 4), (114, 4), (119, 1), (122, 1), (178, 4), (179, 2), (187, 2), (191, 4), (196, 2), (205, 2), (246, 4), (252, 1)]}
 left=[];ctr=[]
 for z,r in enumerate(R):
  for nd in (1,2):
   d=sum(abs(x)==1 for x in r)//2+nd
   if d not in (2,3,4):continue
   FF,X,c,Y,opt,M,B,V,idx=make(r,d,nd)
   key=str((z,nd))
   if key in d1:ctr.append(check(M,B,V,d1[key]))
   else:left.append((z,d,nd))
 assert left==[(3,4,1),(10,2,1),(12,4,1)] and len(ctr)==11
 print('first levels: 14 physical types, 11 exact negative prices, remaining',left)
 saved=[];bad=0
 for z,d,nd in left:
  c=Counter()
  for b in range(50):
   for sg in (-1,1):
    q=near(z,d,nd,b,sg)
    if q is None:c['invalid']+=1;continue
    opts,M,B,V,*_=q;k=str((z,b,sg))
    if k in d2:check(M,B,V,d2[k]);bad+=1;c['negative']+=1
    else:
     assert (z,b,sg)==(10,49,1);u=[0]*len(opts)
     for j,w in [(1, 1), (3, 2), (8, 1), (9, 2), (17, 1), (19, 1), (20, 1), (21, 1), (24, 2), (35, 1), (37, 1), (39, 2), (42, 2), (47, 1), (49, 1), (53, 1), (54, 1), (57, 2), (63, 1), (64, 1), (67, 1), (69, 1), (72, 2), (75, 2), (81, 1), (82, 1), (85, 1), (86, 1), (92, 1), (95, 1), (98, 1), (100, 1), (103, 1), (105, 2), (110, 1), (112, 1), (113, 2), (122, 1), (123, 1), (124, 1), (126, 2), (129, 1), (132, 1), (133, 1), (136, 1), (139, 2), (149, 1), (150, 1), (155, 1), (156, 1), (159, 2), (162, 1), (167, 1), (168, 1), (171, 2), (174, 1), (177, 10), (178, 1), (181, 1), (182, 1), (185, 1), (186, 1)]:u[j]=w
     assert all(lo<=sum(a*b for a,b in zip(row,u))<=hi for row,lo,hi in zip(M,B,V))
     c['genuine local positive control']+=1;saved.append((z,b,sg))
  print('second level',z,dict(c))
 assert bad==13 and saved==[(10,49,1)]
 print('PASS: all three/four-double K4-minus-edge components excluded; only one two-double label open.')
if __name__=='__main__':main()
