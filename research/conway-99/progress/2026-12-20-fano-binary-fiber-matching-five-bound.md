# At most five same-fiber adjacencies per shore in the binary-defective Fano core

Research progress, 2026-12-20. Zhang, Yongxian.

**Theorem (conditional on one norm-14 field and rank_F2(T)=14, no Seidel-rank or symmetry assumption).** The two distinguished Y0 sites in a signed fiber are adjacent in at most five of the seven positive fibers. The same bound holds for the seven negative fibers. This does not eliminate all binary-rank-14 Fano fields.

Definitions: in the binary-defective branch, Z breaks into eight Z1 and seven Z0 sites; the fourteen Y0 carry all the triples entirely in Z0. They form the unique simple 2-(7,3,2) design on seven sites. On these fourteen sites the true adjacency M is a perfect matching, and each signed fiber contains two, so the positive fibers define another perfect matching Pm. These facts and the explicit enumeration giving the single 120-labelled triple design appear in the [binary-defective core note](2026-12-20-fano-binary-triple-defect.md).

If all seven pairs of Pm are adjacent, M=Pm. Their endpoints already share their positive neighbor, so by λ=1 they cannot share any Z0 contact. Each triple has a unique disjoint partner, hence M=Pm is the fixed disjoint-block matching. An adjacent pair in one positive fiber cannot use the same negative label either (would have two common signed neighbors); neither of its negative labels may be adjacent to its positive label p, since then the edge from p to the endpoint already has that signed common neighbor in addition to the other Y0 mate. Thus the seven positive fibers each select two distinct labels among p's three Fano nonneighbors. Each negative label occurs exactly twice. These selected cells form a 2-factor of the cubic bipartite Heawood incidence graph; the omitted Fano incidences are a perfect matching. All 24 such perfect matchings are in one orbit of the 168 simultaneously label-preserving Fano automorphisms (explicit GL(3,2) generator below). This is relabeling of the seven fixed labels only, not an assumption that the hypothetical graph admits any automorphism. Fix the representative (2,1,4,3,5,7,6) for positive labels 1…7. The seven disjoint-block pairs are distinguishable by their unused Z0; choose a bijection to seven positive labels (7!) and independently swap the two eligible negative labels on each pair (2^7). All 645120 resulting labelled configurations are covered. Across every pair of distinct Y0 sites, reject if true adjacency + their shared Z0 + their shared positive and negative labels exceeds two. Exactly 100002 remain. Using only this necessary filter rather than all constraints is conservative.

**Why the secondary Gram has rank at most three modulo three.** From the exact Fano-Y residual integer Gram L =147π with rank16, the primitive lattice Λ of integral −4 fields supported on Y has 13 order-three elementary divisors and only three 3-adically unimodular directions. Indeed L≡−TᵀT mod3; a nonconstant ternary left-null assigns three colors, with every triple monochromatic or with all three colors. Any pair of different colors forces the third color to occur. At a point in one class, the two other classes occur equally often through it, by their pair incidences and the one-of-each rule. Thus the three classes each have size five. But the within-class pairs would require 2·C(5,2)/3 monochromatic blocks, not an integer, thus im T=1⊥, rank(TᵀT)=13, and primitivity identifies the nonzero Smith factors of L with those of 147 times inverse Gram of Λ. Now use the seven by fourteen Z0 incidence T0. Every coefficient vector c in ker(T0 mod3) gives Lc≡0 on **all** 70 sites, not just the 14 observed ones. Therefore Lc/3 is an actual *integral* residual eigenfield. For two such coefficient vectors its Gram is 49 cᵀL d/3. This mod3 form must have rank≤3. Direct division by 3 is valid after integer lifting, and changing a lift by 3 changes the bilinear result by zero mod3. On these fourteen Y0, the kernel dimension is eight. Since both lifted T0 c and T0 d are multiples of 3, the computation simplifies to H(c,d)=−cᵀM d+(Σc)(Σd)−(Sc)ᵀB₀(Sd) in F3, with S the signed incidence and B₀ the signed bipartite adjacency.

The complete rank histogram over the 100002 physically admitted labellings is 4:294, 5:3822, 6:34398, 7:61488. There are no candidates of rank≤3. Thus seven adjacent fibers are impossible. Two perfect matchings sharing six of their seven pairs would also share the last pair, hence six is automatically impossible. Exchanging the original signs proves the same bound on the other shore.

**Independent replay.** The first implementation builds the 8-dimensional ternary kernel with forward pivots and evaluates the simplified H. A second uses reverse pivots, builds the complete integer L from the original ternary triples, labels and matching, checks the exact division (XᵀLX)/3, then separately batch-reduces it mod3. The second uses NumPy only, first uses standard C++. Both give exactly the counts above. The enumeration in this note does not decide the five-adjacency case. Reproduce with g++ -std=c++17 -O3 fano35-mate-reduction.cpp -o fano35-mate-reduction; ./fano35-mate-reduction and python3 fano35-independent.py.

```text
base 645120 physical 100002 rank histogram 0 0 0 0 294 3822 34398 61488 0 rank3disc 0 0 pass 0
labellings 645120 physically possible 100002 ranks [0, 0, 0, 0, 294, 3822, 34398, 61488, 0] minimum 4 rank trace 7215b3c6067044a6cd65486d45d72146de2a427f80cef9a32156444e525fb148
abb8c67d6ed4eb88df9d9813427a7da190fca1f991b0359579eeed24599dbbe8  fano35-mate-reduction.cpp
0714cf836d2b904aad275c50fb56a3833325138335cb2801bf7376840ab1e0a3  fano35-independent.py

```

```python
import itertools
I=list(range(1,8));B=lambda a,b:(a&b).bit_count()%2
M=[v for v in itertools.permutations(I)if not any(B(p,n)for p,n in zip(I,v))];acts=[]
for tris in itertools.permutations(I,3):
 ps={i:(tris[0]if i&1 else 0)^(tris[1]if i&2 else 0)^(tris[2]if i&4 else 0)for i in I}
 if len(set(ps.values()))!=7 or 0 in ps.values():continue
 ns={n:next(c for c in I if all(B(p,n)==B(ps[p],c)for p in I))for n in I}
 acts.append((ps,ns))
def act(x,a):
 ps,ns=a;r=[0]*7
 for p in I:r[ps[p]-1]=ns[x[p-1]]
 return tuple(r)
U=set(M);print(len(M),len(acts))
while U:
 x=min(U);o={act(x,a)for a in acts};print(x,len(o));U-=o

```

```cpp
#include <bits/stdc++.h>
using namespace std;int md(int a){return(a%3+3)%3;}
int rg(int a[14][14],int m,int n,int*idx=nullptr){int r=0;for(int j=0;j<n;j++){int i=r;while(i<m&&!a[i][j])i++;if(i==m)continue;if(idx)idx[r]=j;for(int t=0;t<n;t++)swap(a[r][t],a[i][t]);int v=a[r][j];for(int t=j;t<n;t++)a[r][t]=a[r][t]*v%3;for(int k=0;k<m;k++)if(k!=r&&a[k][j]){int v=3-a[k][j];for(int t=j;t<n;t++)a[k][t]=(a[k][t]+v*a[r][t])%3;}r++;}return r;}
int main(){
 const int T[14][3]={{0,1,2},{0,1,3},{0,2,5},{0,3,4},{0,4,6},{0,5,6},{1,2,4},{1,3,6},{1,4,5},{1,5,6},{2,3,5},{2,3,6},{2,4,6},{3,4,5}};
 const int miss[7]={2,1,4,3,5,7,6};int tg[14]{},pairY[7][2]{},U[14][14]{},id[14]{},X[14][8]{},mate[14]{};
 for(int i=0;i<14;i++)for(int t:T[i]){tg[i]|=1<<t;U[t][i]=1;}for(int i=0;i<14;i++)for(int j=0;j<i;j++)if(!(tg[i]&tg[j])){int c=__builtin_ctz(127^(tg[i]|tg[j]));pairY[c][0]=j;pairY[c][1]=i;mate[i]=j;mate[j]=i;}
 int rr=rg(U,7,14,id);assert(rr==6);int n=0;for(int j=0;j<14;j++)if(find(id,id+rr,j)==id+rr){X[j][n]=1;for(int q=0;q<rr;q++)X[id[q]][n]=md(-U[q][j]);n++;}assert(n==8);
 int A[8][8]{},sum[8]{};for(int i=0;i<14;i++)for(int a=0;a<8;a++)sum[a]+=X[i][a];for(int a=0;a<8;a++)for(int b=0;b<8;b++){int v=sum[a]*sum[b];for(int i=0;i<14;i++)v-=X[i][a]*X[mate[i]][b];A[a][b]=md(v);}
 int L[7][2]{};for(int i=0;i<7;i++){int k=0;for(int v=1;v<=7;v++)if(!(__builtin_popcount((i+1)&v)%2)&&v!=miss[i])L[i][k++]=v;assert(k==2);}
 long long base=0,physical=0,hist[9]{},disc[3]{},survive=0;int P[7]={1,2,3,4,5,6,7};
 do{int oldp[14],Q[8][8]{};for(int g=0;g<7;g++)for(int t:pairY[g]){oldp[t]=P[g];for(int n=1;n<=7;n++)if(__builtin_popcount(P[g]&n)%2)for(int i=0;i<8;i++)Q[n][i]+=X[t][i];}for(int n=1;n<=7;n++)for(int i=0;i<8;i++)Q[n][i]%=3;
 for(int flip=0;flip<128;flip++){base++;int neg[14];for(int g=0;g<7;g++)for(int k=0;k<2;k++)neg[pairY[g][k]]=L[P[g]-1][k^((flip>>g)&1)];
 bool ok=1;for(int i=0;i<14&&ok;i++)for(int j=0;j<i;j++)if(__builtin_popcount(tg[i]&tg[j])+int(oldp[i]==oldp[j])+int(neg[i]==neg[j])+int(mate[i]==j)>2){ok=0;break;}if(!ok)continue;physical++;
 int V[14][14]{},save[14][14],ix[14];
 for(int a=0;a<8;a++)for(int b=a;b<8;b++){int v=A[a][b];for(int i=0;i<14;i++)v-=X[i][a]*Q[neg[i]][b]+Q[neg[i]][a]*X[i][b];V[b][a]=V[a][b]=md(v);}memcpy(save,V,sizeof(V));int r=rg(V,8,8,ix);hist[r]++;int d=1;
 if(r==3){int a=ix[0],b=ix[1],c=ix[2];int v=save[a][a]*(save[b][b]*save[c][c]-save[b][c]*save[c][b])-save[a][b]*(save[b][a]*save[c][c]-save[b][c]*save[c][a])+save[a][c]*(save[b][a]*save[c][b]-save[b][b]*save[c][a]);d=md(v);assert(d);disc[d]++;}
 if(r<3||(r==3&&d==1)){survive++;if(survive<=5){cout<<"candidate "<<r<<" "<<d<<" flip "<<flip<<" p";for(int p:P)cout<<" "<<p;cout<<endl;}}
 }}while(next_permutation(P,P+7));
 cout<<"base "<<base<<" physical "<<physical<<" rank histogram";for(auto x:hist)cout<<" "<<x;cout<<" rank3disc "<<disc[1]<<" "<<disc[2]<<" pass "<<survive<<endl;
}

```

```python
import itertools,collections,hashlib
import numpy as np
trip=list(itertools.combinations(range(7),3));rows=[t for i,t in enumerate(trip)if 2908840579>>i&1];Z=np.array([[x in t for t in rows]for x in range(7)],dtype=np.int64);size=len(rows);assert size==14
pairs=[next((i,j)for i,j in itertools.combinations(range(14),2)if len(set(rows[i])|set(rows[j]))==6 and a not in rows[i] and a not in rows[j])for a in range(7)]
a=np.array([j for j,k in pairs]);b=np.array([k for j,k in pairs]);F=np.array([[(i&j).bit_count()%2 for j in range(8)]for i in range(8)])
m=(2,1,4,3,5,7,6);Nl=np.array([[0,0]]+[[n for n in range(1,8)if F[i,n]==0 and n!=m[i-1]]for i in range(1,8)])
M=np.zeros((14,14),dtype=np.int64); M[a,b]=M[b,a]=1;T=Z.T@Z
A=Z.copy()%3;piv=[];r=0
for j in reversed(range(14)):
 h=np.flatnonzero(A[r:,j])
 if not len(h):continue
 u=r+h[-1];A[[r,u]]=A[[u,r]];A[r]=A[r]*A[r,j]%3
 for i in range(7):
  if i!=r:A[i]=(A[i]-A[i,j]*A[r])%3
 piv.append(j);r+=1
J=[j for j in range(14)if j not in piv];X=np.zeros((14,len(J)),dtype=np.int64)
for k,j in enumerate(J):X[j,k]=1;X[piv,k]=-A[:r,j]
assert r==6 and not (Z@X%3).any()
B=63*np.eye(14,dtype=np.int64)-21*M+12-7*T
flip=(np.arange(128)[:,None]>>np.arange(7))&1
def ranks(G):
 G=G.copy()%3;batch=len(G);r=np.zeros(batch,dtype=np.int64)
 for j in range(8):
  W=(np.arange(8)[None,:]>=r[:,None])&(G[:,:,j]!=0);h=np.flatnonzero(W.any(axis=1));p=W[h].argmax(axis=1);rr=r[h]
  tmp=G[h,p].copy();G[h,p]=G[h,rr];G[h,rr]=tmp
  row=G[h,rr]*G[h,rr,j,None]%3;G[h,rr]=row
  elim=G[h,:,j].copy();elim[np.arange(len(h)),rr]=0
  G[h]=(G[h]-elim[:,:,None]*row[:,None,:])%3
  r[h]+=1
 return r
Zs=[];H=np.zeros(9,dtype=np.int64);ctot=0;cd=0;digest=hashlib.sha256()
for vals in itertools.permutations(range(1,8)):
 g=np.array(vals);p=np.zeros(14,dtype=np.int64);p[a]=p[b]=g
 n=np.zeros((128,14),dtype=np.int64);n[:,a]=Nl[g,flip];n[:,b]=Nl[g,1-flip]
 ddp=(p[None,:]==p[:,None]).astype(np.int64);ddn=(n[:,None,:]==n[:,:,None]).astype(np.int64)
 total=M+T+ddp+ddn;lo,hi=np.triu_indices(14,1)
 good=(total[:,lo,hi]<=2).all(axis=1);ctot+=128;cd+=int(good.sum());n=n[good];ddn=ddn[good]
 if len(n):
  XY=F[p[None,:,None],n[:,None,:]];G=B-9*(ddp+ddn)-3*(XY+XY.transpose(0,2,1))
  R=X.T@G@X;assert not (R%3).any();Zs.extend(R//3%3)
 if len(Zs)>8000:
  lab=ranks(np.array(Zs));H+=np.bincount(lab,minlength=9);digest.update(lab.astype(np.uint8).tobytes());Zs=[]
if Zs:
 lab=ranks(np.array(Zs));H+=np.bincount(lab,minlength=9);digest.update(lab.astype(np.uint8).tobytes())
print("labellings",ctot,"physically possible",cd,"ranks",H.tolist(),"minimum",int(np.flatnonzero(H)[0]),"rank trace",digest.hexdigest())
assert ctot==645120 and cd==100002 and H.tolist()==[0,0,0,0,294,3822,34398,61488,0]

```
