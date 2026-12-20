# Conway 99: at most four within-fiber mate-pairs on either shore, conditional on a norm-14 signed field and binary triple-incidence rank fourteen

Research progress, 2026-12-20. Zhang, Yongxian.

Preliminary computational result; independent alternative replay in preparation. Not a proof that a Conway graph or even its entire binary-rank-14 norm-14 branch is impossible. No conditions on the global Seidel rank. This strengthens the ≤5 result in the preceding note ([proof and replay](2026-12-20-fano-binary-fiber-matching-five-bound.md)). Not yet a priority claim.

Let δ pair the 14 blocks of the simple canonical 2-(7,3,2) by disjointness; M is their own adjacency, a perfect matching; π pairs sites sharing a fixed shore's signed label. If exactly five π edges belong to M, they are disjoint triples by the local λ=1 (their common signed label is already the unique common neighbor). Hence all five belong to δ. Aut(T0) acts sharply 2-transitively on the seven δ pairs (labeled by the missing point). Normalize the other two to 0,1; π and M on the four exceptional sites are distinct perfect matchings. Normalize their two π labeling values to 1,2 by GL3(F2), with the dual action on the opposite shore; try every bijection on the five remaining aligned groups. Exhaust opposite labels, each twice, using only old common-neighbor limits. The code below tests the same secondary ternary Gram as in the preceding note. Of 1,884,584 candidates, ranks 0..8 have frequencies (0,0,0,56,2952,74240,606672,1200664,0); among the 56 rank-three, determinant is square in 40. A literal 8-by-2 group product of simultaneous Fano relabelings and Z0 design relabelings preserving the distinguished two exceptional group labels (followed by filtering for normalized assignments) maps the 40 into exactly five explicit octuples. Orbit representatives are 0,1,10,11,32.

Define W=P∪N∪Z0∪Y0; the other old vertices are Z1, an independent 8-set with no W−Z1 adjacency. For each core, define its 43×43 negative eigenspace Gram D=27I−9A+J. An actual extension must supply precisely two Y2 sites on a fixed Z1 edge, say {s,t}; call them u,v. Each new site has five W neighbors: one positive a, one negative b, one z∈Z0 and two distinct Y0 endpoints i,j. Its old 7-point neighborhood uses those five and both s,t. Test common-neighbor bounds before accepting it. The two sites u,v are nonadjacent and their W-neighbor sets are disjoint, since they already have common neighbors s,t. If desired, their difference can also be filtered by the saturated ternary Gram: choose d_z with T0 d_z=e_z−e_0 mod3, X columns basis of ker(T0 mod3), and G=Xᵀ L00 X/3 mod3. Then Xᵀ(L_0u−L_0v−L00(d_z−d_t))/3 is the cross vector of the old radical and a new T-kernel word (e_u−e_v−d_z+d_t), and the new diagonal is its L-Gram norm divided by three. The resulting bordered secondary ternary form has rank ≤3, so the cross vector annihilates rad(G) and its norm is exactly its Schur prediction from a nonsingular three-coordinate principal block. This is a necessary filter; no significance attached to labels meeting it. If the secondary form attains rank three, its regular determinant is a square in F3. In the [3-local residual Gram calculation](2026-12-20-fano-rank16-residual-lattice.md), the rank-13 3-modular block has square unit discriminant, while det(Λ)/3^13 is a power of 7 and hence also square modulo 3. Therefore the remaining rank-three unimodular block is square as well.

For each of the five cores rank(D)=41. Choose 41 indices J giving C=D[J,J] invertible; export integers M,h with C^{−1}=M/h, h>0. Check D[:,J] M x_J = h x for each W footprint, where x=1−9·1_neighbors including the fixed Z1 edge. The scaled Schur diagonal of a new point i is n_i=28h−x_iᵀMx_i; require n_i≥0. For distinct new sites i,j on same Z1 edge the scaled off-diagonal is b_ij=h−x_iᵀMx_j. Require n_i n_j≥b_ij² for the anchor u,v. Changing the Z1 overlap from 2 to o contributes 3h(2−o) to this off-diagonal: by S8 invariance, on the sum-zero differences of Z1 the full old Gram is 27I. Adjacency contributes −9h. These facts can alternatively be checked by constructing each incidence vector literally with two different Z1 points before multiplication.

For a third footprint k its edge intersects {s,t} at o=0 or1; there are respectively 30 or 24 other vertices of those classes. It cannot be adjacent to both u,v (a third common neighbor). Try the remaining three choices and retain only physical pair bounds. The 41+3 principal determinant equals det(C)·F/h³, with F the integer 3×3 determinant of the scaled Schur complement. Always F≥0 and F·sf(det(C)h) an integer square, including zero: all full-rank 44-coordinate minors of D are in rational square class 1 (see published 4a008ff7; they have the square class of the 44-dimensional −4 eigenspace); D is positive semidefinite, globally rank44. Equivalently test F divisible by q=sf(det(C)h) and F/q a nonnegative square. Two different third sites cannot use the same W footprint: those five old common neighbors alone exceed μ. Consequently at least 54 distinct residual footprints must survive, with at least 24 suitable for meeting edge {s,t} and at least 30 for disjoint edges. Finally every still-positive H_ij left after the two anchor footprints must be realized by at least one surviving third footprint having Y0 endpoints i,j. All 20,742 anchors fail one of these necessary conditions. Interchanging signed shores gives both bounds; combined with earlier k≥6 exclusion, k≤4.

Reproduction in one clean directory (Python with numpy,sympy; a C++17 compiler). Run g++ -O3 -std=c++17 fano35-mate-five.cpp -o m5; ./m5 >fano35-mate-five.txt; python fano35-five-orbits.py; OPENBLAS_NUM_THREADS=1 python fano35-five-export.py; g++ -O3 -std=c++17 fano35-five-third.cpp -o third; for id in 0 1 10 11 32; do ./third fano35-five-core${id}.dat; done. All input data and programs are below; no private external files required.

### fano35-mate-five.cpp

```
#include <bits/stdc++.h>
using namespace std;int md(int a){return(a%3+3)%3;}
int rg(int a[14][14],int m,int n,int*idx=nullptr){int r=0;for(int j=0;j<n;j++){int i=r;while(i<m&&!a[i][j])i++;if(i==m)continue;if(idx)idx[r]=j;for(int t=0;t<n;t++)swap(a[r][t],a[i][t]);int v=a[r][j];for(int t=j;t<n;t++)a[r][t]=a[r][t]*v%3;for(int k=0;k<m;k++)if(k!=r&&a[k][j]){int v=3-a[k][j];for(int t=j;t<n;t++)a[k][t]=(a[k][t]+v*a[r][t])%3;}r++;}return r;}
int main(){
 const int T[14][3]={{0,1,2},{0,1,3},{0,2,5},{0,3,4},{0,4,6},{0,5,6},{1,2,4},{1,3,6},{1,4,5},{1,5,6},{2,3,5},{2,3,6},{2,4,6},{3,4,5}};
 const int miss[7]={2,1,4,3,5,7,6};int tg[14]{},pairY[7][2]{},U[14][14]{},id[14]{},X[14][8]{},mate[14]{};
 for(int i=0;i<14;i++)for(int t:T[i]){tg[i]|=1<<t;U[t][i]=1;}for(int i=0;i<14;i++)for(int j=0;j<i;j++)if(!(tg[i]&tg[j])){int c=__builtin_ctz(127^(tg[i]|tg[j]));pairY[c][0]=j;pairY[c][1]=i;mate[i]=j;mate[j]=i;}
 int rr=rg(U,7,14,id);assert(rr==6);int n=0;for(int j=0;j<14;j++)if(find(id,id+rr,j)==id+rr){X[j][n]=1;for(int q=0;q<rr;q++)X[id[q]][n]=md(-U[q][j]);n++;}assert(n==8);

 int oldp[14]{},neg[14]{},nct[8]{},trueMate[14],xpair[7][2],code[4],classP[7],Q[8][8],A[8][8];long long base=0,phys=0,pass=0,allH[9]{},discs[3]{},stepno=0;
 int exceptional[4]={pairY[0][0],pairY[0][1],pairY[1][0],pairY[1][1]};const int pat[3][2][2]={{{0,1},{2,3}},{{0,2},{1,3}},{{0,3},{1,2}}};
 auto f=[](int p,int n){return __builtin_popcount(p&n)%2;};
 for(int pt=0;pt<3;pt++)for(int mt=0;mt<3;mt++)if(pt!=mt){
  for(int i=0;i<14;i++)trueMate[i]=mate[i];
  for(int g=0;g<7;g++)for(int k=0;k<2;k++)xpair[g][k]=g<2?exceptional[pat[pt][g][k]]:pairY[g][k];
  for(int g=0;g<2;g++){int u=exceptional[pat[mt][g][0]],v=exceptional[pat[mt][g][1]];trueMate[u]=v;trueMate[v]=u;}
  // label-free capacity: no M edge can share two Z neighbors; no P pair can share two.
  bool allow=1;for(int i=0;i<14;i++)if(__builtin_popcount(tg[i]&tg[trueMate[i]])>1)allow=0;
  for(int g=0;g<7;g++)if(__builtin_popcount(tg[xpair[g][0]]&tg[xpair[g][1]])>1)allow=0;
  if(!allow){cout<<"geometry impossible "<<pt<<" "<<mt<<endl;continue;}
  int sum[8]{};for(int i=0;i<14;i++)for(int a=0;a<8;a++)sum[a]+=X[i][a];for(int a=0;a<8;a++)for(int b=0;b<8;b++){int v=sum[a]*sum[b];for(int i=0;i<14;i++)v-=X[i][a]*X[trueMate[i]][b];A[a][b]=md(v);}
  int P[7]={1,2,3,4,5,6,7};
  do{memset(Q,0,sizeof(Q));for(int g=0;g<7;g++)for(int t:xpair[g]){oldp[t]=P[g];for(int nn=1;nn<=7;nn++)if(f(P[g],nn))for(int a=0;a<8;a++)Q[nn][a]+=X[t][a];}for(int i=1;i<8;i++)for(int a=0;a<8;a++)Q[i][a]%=3;
  int forbidden[14]{};for(int i=0;i<14;i++)for(int j=0;j<i;j++)if(__builtin_popcount(tg[i]&tg[j])+int(trueMate[i]==j)+int(oldp[i]==oldp[j])>=2){forbidden[i]|=1<<j;forbidden[j]|=1<<i;}
  int occupied[8]{};auto set=[&](int v,int nn){if(nct[nn]==2||(forbidden[v]&occupied[nn]))return false;
   if(trueMate[v]>=0&&oldp[trueMate[v]]==oldp[v]&&f(oldp[v],nn))return false;
   if(f(oldp[v],nn)){for(int g=0;g<7;g++)if(P[g]==oldp[v]&&((occupied[nn]>>xpair[g][0]&1)||(occupied[nn]>>xpair[g][1]&1)))return false;}
   if((occupied[nn]>>trueMate[v]&1)&&(f(oldp[v],nn)||f(oldp[trueMate[v]],nn)))return false;
   neg[v]=nn;nct[nn]++;occupied[nn]|=1<<v;return true;};
  auto unset=[&](int v){nct[neg[v]]--;occupied[neg[v]]^=1<<v;neg[v]=0;};
  int order[14];for(int g=0;g<5;g++){order[2*g]=xpair[g+2][0];order[2*g+1]=xpair[g+2][1];}for(int g=0;g<2;g++){order[10+2*g]=xpair[g][0];order[11+2*g]=xpair[g][1];}
  auto walk=[&](auto&&self,int k)->void{
   if(k<14){int v=order[k];for(int nn=1;nn<=7;nn++)if(set(v,nn)){self(self,k+1);unset(v);}return;}phys++;
   int V[14][14]{},save[14][14],ix[14];for(int a=0;a<8;a++)for(int b=a;b<8;b++){int v=A[a][b];for(int i=0;i<14;i++)v-=X[i][a]*Q[neg[i]][b]+Q[neg[i]][a]*X[i][b];V[b][a]=V[a][b]=md(v);}memcpy(save,V,sizeof(V));int r=rg(V,8,8,ix);allH[r]++;int d=1;
   if(r==3){int a=ix[0],b=ix[1],c=ix[2];d=md(save[a][a]*(save[b][b]*save[c][c]-save[b][c]*save[c][b])-save[a][b]*(save[b][a]*save[c][c]-save[b][c]*save[c][a])+save[a][c]*(save[b][a]*save[c][b]-save[b][b]*save[c][a]));assert(d);discs[d]++;}
   if(r<3||(r==3&&d==1)){pass++;cout<<"PASS "<<pt<<" "<<mt<<" "<<r<<" "<<d<<" p";for(int i:oldp)cout<<" "<<i;cout<<" n";for(int i:neg)cout<<" "<<i;cout<<endl;}
  };walk(walk,0);
  }while(next_permutation(P+2,P+7));
  cout<<"geometry finished "<<pt<<" "<<mt<<" cumulative physical "<<phys<<" pass "<<pass<<endl;
 }
 cout<<"FINAL 5-aligned physical "<<phys<<" ranks";for(auto v:allH)cout<<" "<<v;cout<<" disc3 "<<discs[1]<<" "<<discs[2]<<" pass "<<pass<<endl;
}
```

### fano35-five-orbits.py

```
import numpy as np,itertools,sys,hashlib,collections
from pathlib import Path
D=Path(__file__).resolve().parent
tr0=list(itertools.combinations(range(7),3));tt=[t for i,t in enumerate(tr0)if (2908840579>>i)&1];Z=np.array([[int(k in t)for t in tt]for k in range(7)],dtype=np.int64)
pairs=[next((i,j)for i,j in itertools.combinations(range(14),2)if len(set(tt[i])|set(tt[j]))==6 and s not in tt[i]and s not in tt[j])for s in range(7)]
F=np.array([[(i&j).bit_count()%2 for j in range(8)]for i in range(8)],np.int64);ptn=[[(0,1),(2,3)],[(0,2),(1,3)],[(0,3),(1,2)]]
def rowred(M):
 A=M.copy()%3;r=0;I=[]
 for j in range(A.shape[1]):
  v=np.flatnonzero(A[r:,j])
  if not len(v):continue
  k=r+v[0];A[[k,r]]=A[[r,k]];A[r]=A[r]*A[r,j]%3
  for i in range(len(A)):
   if i!=r:A[i]=(A[i]-A[i,j]*A[r])%3
  r+=1;I.append(j)
 return A,I
def null(M):
 A,I=rowred(M);J=[j for j in range(A.shape[1])if j not in I];X=np.zeros((A.shape[1],len(J)),dtype=np.int64);X[J,np.arange(len(J))]=1;X[I]=-A[:len(I),J];return X
X=null(Z)
d=np.zeros((7,14),np.int64)
for j in range(7):
 t=np.zeros(7,dtype=np.int64);t[j]+=1;t[0]-=1;A,I=rowred(np.c_[Z,t]);d[j,I]=A[:len(I),-1];assert not ((Z@d[j]-t)%3).any()
lines=[l for l in (D/"fano35-mate-five.txt").read_text().splitlines()if l.startswith("PASS")]
def tupledata(l):
 w=l.split();g=int(w[2]);p=tuple(map(int,w[6:20]));n=tuple(map(int,w[21:35]));ex=sum((list(k)for k in pairs[:2]),[]);ma=[(ex[a],ex[b])for a,b in ptn[g]]+pairs[2:];return (p,n,tuple(sorted(tuple(sorted(pair))for pair in ma)))
data=[tupledata(l)for l in lines];lookup={t:i for i,t in enumerate(data)};ids=set(range(40));clusters=[]
def ds(p):return [sum((p[i]if j&(1<<i)else 0 for i in []),0)for j in []]
G=[]
for a,b,c in itertools.permutations(range(1,8),3):
 v=tuple((a if j&1 else 0)^(b if j&2 else 0)^(c if j&4 else 0)for j in range(8))
 if len(set(v))!=8:continue
 if set(v[1:3])!={1,2}:continue
 n=[next(i for i in range(8)if all(F[v[j],i]==F[j,k]for j in range(8))) for k in range(8)]
 G.append((v,n))
H=[]
for q in itertools.permutations(range(7)):
 w=[tuple(sorted(q[k]for k in t))for t in tt]
 if set(w)!=set(tt) or set(q[:2])!={0,1}:continue
 H.append([tt.index(t)for t in w])
while ids:
 i=min(ids);p,n,ma=data[i];orb=set()
 for w in H:
  for v,u in G:
   pp=[0]*14;nn=pp.copy()
   for j in range(14):pp[w[j]]=v[p[j]];nn[w[j]]=u[n[j]]
   mm=tuple(sorted(tuple(sorted((w[a],w[b])))for a,b in ma));key=(tuple(pp),tuple(nn),mm)
   if key in lookup:orb.add(lookup[key])
 assert i in orb and orb<=ids;ids-=orb;clusters.append(sorted(orb))
print("group",len(G),len(H),"orbits",clusters)
```

### fano35-five-export.py

```
import numpy as np,itertools,sys,hashlib,collections
from pathlib import Path
D=Path(__file__).resolve().parent
tr0=list(itertools.combinations(range(7),3));tt=[t for i,t in enumerate(tr0)if (2908840579>>i)&1];Z=np.array([[int(k in t)for t in tt]for k in range(7)],dtype=np.int64)
pairs=[next((i,j)for i,j in itertools.combinations(range(14),2)if len(set(tt[i])|set(tt[j]))==6 and s not in tt[i]and s not in tt[j])for s in range(7)]
F=np.array([[(i&j).bit_count()%2 for j in range(8)]for i in range(8)],np.int64);ptn=[[(0,1),(2,3)],[(0,2),(1,3)],[(0,3),(1,2)]]
def rowred(M):
 A=M.copy()%3;r=0;I=[]
 for j in range(A.shape[1]):
  v=np.flatnonzero(A[r:,j])
  if not len(v):continue
  k=r+v[0];A[[k,r]]=A[[r,k]];A[r]=A[r]*A[r,j]%3
  for i in range(len(A)):
   if i!=r:A[i]=(A[i]-A[i,j]*A[r])%3
  r+=1;I.append(j)
 return A,I
def null(M):
 A,I=rowred(M);J=[j for j in range(A.shape[1])if j not in I];X=np.zeros((A.shape[1],len(J)),dtype=np.int64);X[J,np.arange(len(J))]=1;X[I]=-A[:len(I),J];return X
X=null(Z)
d=np.zeros((7,14),np.int64)
for j in range(7):
 t=np.zeros(7,dtype=np.int64);t[j]+=1;t[0]-=1;A,I=rowred(np.c_[Z,t]);d[j,I]=A[:len(I),-1];assert not ((Z@d[j]-t)%3).any()
def solve(num,l):
 w=l.split();g=int(w[2]);p=np.array(list(map(int,w[6:20])));n=np.array(list(map(int,w[21:35])));assert len(n)==14
 ma=list(pairs);exception=sum((list(k)for k in pairs[:2]),[]);ma[:2]=[(exception[a],exception[b])for a,b in ptn[g]];M=np.zeros((14,14),np.int64)
 E=[0]*43
 def add(i,j):E[i]|=1<<j;E[j]|=1<<i
 for a,b in ma:add(29+a,29+b);M[a,b]=M[b,a]=1
 for i in range(1,8):
  for j in range(1,8):
   if F[i,j]:add(i-1,6+j)
 for y in range(14):
  add(p[y]-1,29+y);add(n[y]+6,29+y)
  for k in tt[y]:add(14+k,29+y)
 Q=np.array([[14-E[i].bit_count() if i==j else 2-((E[i]>>j)&1)-(E[i]&E[j]).bit_count()for j in range(43)]for i in range(43)])
 assert Q.min()>=0
 L=63*np.eye(14,dtype=np.int64)-21*M+12-7*Z.T@Z-9*((p[:,None]==p[None,:]).astype(int)+(n[:,None]==n[None,:]).astype(int))-3*(F[p[:,None],n]+F[n[:,None],p])
 old=X.T@L@X;assert not(old%3).any();G=(old//3)%3;U,ii=rowred(G);assert len(ii)==3
 KG=null(G);R,_=rowred(np.c_[G[np.ix_(ii,ii)],np.eye(3,dtype=np.int64)]);inv=R[:,3:];bans=[sum(1<<j for j in range(43)if i!=j and Q[i,j]<=0)for i in range(43)]
 rows=[];dx=[];gx=[];cells=[]
 for i,j in itertools.combinations(range(14),2):
  if Q[29+i,29+j]<=0:continue
  cells.append((i,j))
  for a,b,c in itertools.product(range(1,8),range(1,8),range(7)):
   inds=(a-1,b+6,c+14,21,22,29+i,29+j);m=sum(1<<k for k in inds)
   if any(bans[k]&m for k in inds) or any((e&m).bit_count()+((m>>k)&1)>2 for k,e in enumerate(E)):continue
   col=12-7*Z[c]-9*((p==a).astype(int)+(n==b).astype(int))-3*(F[p,b]+F[n,a]);col[[i,j]]-=21
   h=X.T@(col-L@d[c]);assert not(h%3).any();hx=(h//3)%3
   rows.append((a,b,c,i,j,int(m&~((1<<21)|(1<<22)))));dx.append(col);gx.append(hx)
 by=collections.defaultdict(list);gs=np.array(gx);lf=np.array(dx);idx={};twin=[];pre=0;sig=0
 for u,z in enumerate(rows):
  key=tuple((gs[u]@KG%3).tolist());by[key].append(u)
 for group in by.values():
  for i,j in itertools.combinations(group,2):
   a,b,c,x,y,m=rows[i];q,t,e,u,v,mm=rows[j]
   if m&mm:continue
   pre+=1;h=d[c]-d[e];luv=-2-3*(F[a,t]+F[q,b]);diag=72-6*(F[a,b]+F[q,t])
   numerator=diag-2*luv-2*h@(lf[i]-lf[j])+h@L@h;assert numerator%3==0
   vct=(gs[i]-gs[j])[ii]%3
   if (numerator//3 - vct@inv@vct)%3:continue
   twin.append((i,j));idx[rows[i][3:5]]=1;idx[rows[j][3:5]]=1
 missing=[c for c in cells if c not in idx]
 print("core",num,"rows",len(rows),"fingerprints",len(by),"same-signature disjoint pairs",pre,"valid twins",len(twin),"missing",len(missing),missing[:3],flush=True)
 if num in [0,1,10,11,32]:
  import math,functools,sympy as sp
  from sympy.polys.matrices import DomainMatrix
  V43=27*sp.eye(43)-9*sp.Matrix([[(e>>j)&1 for j in range(43)]for e in E])+sp.ones(43)
  J=V43.rref()[1];C=V43.extract(J,J);dm,hh=DomainMatrix.from_Matrix(C).inv_den();hh=int(hh);mat=dm.to_Matrix()
  g=math.gcd(hh,functools.reduce(math.gcd,map(int,mat)));hh//=g;M=np.array(mat.tolist(),dtype=object)//g;assert hh>0
  det=int(C.det(method="domain-ge"));sqf=math.prod(p for p,e in sp.factorint(det*hh).items()if e%2)
  mask=[int(t[5])|(1<<21)|(1<<22) for t in rows]
  rr=np.array([[1-9*(m>>j&1)for j in J]for m in mask],dtype=np.int64);M=np.array(M,dtype=np.int64)
  # exact norm bound so unnecessary signatures may be removed without floating arithmetic
  Vfull=np.array(V43.extract(range(43),J),np.int64);rfull=np.array([[1-9*(m>>j&1)for j in range(43)]for m in mask],dtype=np.int64)
  assert not (Vfull@M@rr.T-hh*rfull.T).any()
  rrM=rr@M;nr=28*hh-(rrM*rr).sum(axis=1);idx=[i for i,k in enumerate(nr)if k>=0];ii={i:j for j,i in enumerate(idx)}
  good=[(i,j)for i,j in twin if i in ii and j in ii and int(nr[i])*int(nr[j])>=int(hh-rrM[i]@rr[j])**2]
  cap=int(max(np.abs(rrM).max(),np.abs(M).max()));assert 41*cap*8<2**63
  print("EXACT PRE",num,len(J),hh,det,sqf,len(idx),len(good),file=sys.stderr,flush=True)
  with open(D/f"fano35-five-core{num}.dat","w")as f:
   print( len(J),hh,sqf,len(idx),len(good),file=f);print(*J,file=f);print(*E,file=f)
   for face in M:print(*face,file=f)
   for i in idx:print(*rows[i],file=f)
   for i,j in good:print(ii[i],ii[j],file=f)
 return not missing
lines=[l for l in (D/"fano35-mate-five.txt").read_text().splitlines()if l.startswith("PASS")];passids=[i for i,l in enumerate(lines)if i in [0,1,10,11,32] and solve(i,l)];print("WHOLE all-core IDs with no simple missing cell",passids,flush=True)
```

### fano35-five-third.cpp

```
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <array>
#include <algorithm>
#include <cmath>
#include <cassert>
#include <numeric>
#include <cstdint>
#include <set>
using namespace std; using Z=long long; using U=unsigned long long;using T=__int128_t;
static int pc(U x){return __builtin_popcountll(x);}
static bool sq(T x,int q){if(x<0||x%q)return false;x/=q;if((0x0202021202030213ULL>>(int(x&63))&1)==0){int z=(int)(x%64);bool yes=false;for(int i=0;i<32;i++)if(i*i%64==z)yes=true;if(!yes)return false;}auto v=(unsigned long long)sqrtl((long double)x);while(T(v)*v>x)--v;while(T(v+1)*(v+1)<=x)++v;return T(v)*v==x;}
int main(int ac,char**av){assert(ac==2);FILE*f=fopen(av[1],"r");int d,q,n,t;Z h;assert(f);fscanf(f,"%d%lld%d%d%d",&d,&h,&q,&n,&t);assert(d==41 && n<6000);int J[43];U E[43];for(int i=0;i<d;i++)fscanf(f,"%d",J+i);for(auto &x:E)fscanf(f,"%llu",&x);Z M[43][43];for(int i=0;i<d;i++)for(int j=0;j<d;j++)fscanf(f,"%lld",&M[i][j]);vector<U> m(n);vector<vector<int>> xx(n,vector<int>(d));vector<vector<Z>> v(n,vector<Z>(d));vector<pair<int,int>>gate(n);
for(int i=0;i<n;i++){int a,b,c,u,w;fscanf(f,"%d%d%d%d%d%llu",&a,&b,&c,&u,&w,&m[i]);gate[i]={u,w};U mm=m[i]|(3ULL<<21);for(int j=0;j<d;j++)xx[i][j]=1-9*((mm>>J[j])&1);for(int j=0;j<d;j++)for(int k=0;k<d;k++)v[i][j]+=xx[i][k]*M[k][j];}
vector<pair<int,int>> twins(t);for(auto& [u,w]:twins)fscanf(f,"%d%d",&u,&w);fclose(f);
vector<Z> b(n*n); vector<Z> diag(n);for(int i=0;i<n;i++)for(int j=0;j<=i;j++){Z s=h;for(int k=0;k<d;k++)s-=v[i][k]*xx[j][k];b[i*n+j]=b[j*n+i]=s;if(i==j)diag[i]=s+27*h;}
long long passed=0,counts[4]={},maxcount=0,maxgroup[2]={},sumrows=0;int hist[4]={},id=0;for(auto [i,j]:twins){
Z x=diag[i],y=diag[j],z=b[i*n+j];T delta=T(x)*y-T(z)*z;assert(delta>=0);bool any[14][14]={};int count=0,options[2]={};for(int k=0;k<n;k++){if(k==i||k==j)continue;bool yes=false;int ui=pc(m[k]&m[i]),uj=pc(m[k]&m[j]);if(ui>2||uj>2)continue;for(int ov=0;ov<=1;ov++){if(ui+ov>2||uj+ov>2)continue;bool valid=false;for(int adj=0;adj<3;adj++){bool ai=adj==1,aj=adj==2;if(ui+ov+ai>2||uj+ov+aj>2)continue;Z e=b[i*n+k]+(2-ov)*3*h-9*h*ai, f=b[j*n+k]+(2-ov)*3*h-9*h*aj;
if(T(x)*diag[k]<T(e)*e||T(y)*diag[k]<T(f)*f)continue;
T r=delta*diag[k]-T(y)*e*e+T(2)*z*e*f-T(x)*f*f;
if(sq(r,q)){valid=true;break;}
}if(valid){++options[ov];yes=true;}}
if(yes){++count;any[gate[k].first][gate[k].second]=true;}}
sumrows+=count;maxcount=max(maxcount,(long long)count);for(int o=0;o<2;o++)maxgroup[o]=max(maxgroup[o],(long long)options[o]);if(count>=54&&options[0]>=30&&options[1]>=24){
bool miss=false;for(int u=0;u<14;u++)for(int w=u+1;w<14;w++){int rem=2-((E[u+29]>>(w+29))&1)-pc(E[u+29]&E[w+29])-(gate[i]==make_pair(u,w))-(gate[j]==make_pair(u,w));if(rem>0&&!any[u][w])miss=true;}
if(!miss){if(passed<5)printf("surviving anchor #%d = %d,%d, third rows %d split %d,%d\n",id,i,j,count,options[0],options[1]);++passed;}else hist[3]++;}else if(count<54)hist[0]++;else if(options[1]<24)hist[1]++;else hist[2]++;id++;}
printf("anchors %d, kills <54 total %d, <24 touching %d, <30 disjoint %d, absent forced H %d, unresolved %lld; total eligible third footprints %lld max %lld, touching max %lld disjoint max %lld\n",t,hist[0],hist[1],hist[2],hist[3],passed,sumrows,maxcount,maxgroup[1],maxgroup[0]);}
```

### fano35-five-export.txt

```
core 0 rows 4799 fingerprints 81 same-signature disjoint pairs 66681 valid twins 22067 missing 0 []
EXACT PRE 0 41 404737452 1570014993642955217672899130916725740847606063399088 1 2329 3013
core 1 rows 4612 fingerprints 81 same-signature disjoint pairs 61520 valid twins 20273 missing 0 []
EXACT PRE 1 41 190154790 737628479741053181300341889118411732103484589284760 1 1702 1632
core 10 rows 4938 fingerprints 81 same-signature disjoint pairs 71275 valid twins 23458 missing 0 []
EXACT PRE 10 41 673970598 2614395922358350782280024818799387845533637656585112 1 2952 4883
core 11 rows 4966 fingerprints 81 same-signature disjoint pairs 71646 valid twins 23722 missing 0 []
EXACT PRE 11 41 501378066 3403562939689326224578131151120134857812793601800382 7 3178 5880
core 32 rows 5033 fingerprints 81 same-signature disjoint pairs 73317 valid twins 24021 missing 0 []
EXACT PRE 32 41 3299117472 3199397455828625965863312733226492509434536622232992 1 3125 5334
WHOLE all-core IDs with no simple missing cell [0, 1, 10, 11, 32]
```

### fano35-five-third.txt

```
CORE 0
anchors 3013, kills <54 total 3003, <24 touching 3, <30 disjoint 0, absent forced H 7, unresolved 0; total eligible third footprints 9929 max 143, touching max 61 disjoint max 85
CORE 1
anchors 1632, kills <54 total 1629, <24 touching 0, <30 disjoint 0, absent forced H 3, unresolved 0; total eligible third footprints 6542 max 108, touching max 45 disjoint max 63
CORE 10
anchors 4883, kills <54 total 4879, <24 touching 1, <30 disjoint 1, absent forced H 2, unresolved 0; total eligible third footprints 11885 max 80, touching max 43 disjoint max 48
CORE 11
anchors 5880, kills <54 total 5879, <24 touching 0, <30 disjoint 0, absent forced H 1, unresolved 0; total eligible third footprints 12416 max 67, touching max 29 disjoint max 38
CORE 32
anchors 5334, kills <54 total 5322, <24 touching 4, <30 disjoint 0, absent forced H 8, unresolved 0; total eligible third footprints 17083 max 159, touching max 66 disjoint max 93
```

### fano35-five-orbits.txt

```
group 8 2 orbits [[0, 2, 5, 7, 8, 14, 21, 27], [1, 3, 4, 6, 9, 15, 20, 26], [10, 12, 17, 18, 23, 24, 29, 31], [11, 13, 16, 19, 22, 25, 28, 30], [32, 33, 34, 35, 36, 37, 38, 39]]
```
