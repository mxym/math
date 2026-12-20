# Rank-free exclusion with all 64 private-star cross adjacencies free

Research progress, 2026-12-20. Zhang, Yongxian.

Scope: the two specific 47-site Fano scaffolds already encoded in the 33279/33287 notes, preserving both signed centers' cubic Z-edge assignments, including the entire bijection of their 15 Z edge labels. The second center's internal triangle/mate ordering and the original signed-label incidences are fixed. **No global Seidel rank is assumed.** Erase *all* edges and nonedges between the first star's eight private unsigned neighbors (global IDs 31…38) and the other's (39…46). There are 64 unknown binary decisions. The two centers are nonadjacent. Any private p-neighbor is nonadjacent to n. None of its signed neighbors is a signed neighbor of n, so exactly two of its neighbors lie among n's ten unsigned neighbors; residual demands after the two shared unsigned sites are row sums (1,2,2,1,2,2,2,2). Likewise the eight column sums are (1,1,2,2,2,2,2,2). Independently counting labelled row subsets against column margins gives 14,283,900 possibilities *for each* scaffold before graph common-neighbor capacities.

In both completions test every vertex pair's internal common-neighbor count plus adjacency ≤2, using monotone pruning in the independent searches below. Number left: respectively 299 / 196. For each surviving binary matrix form the 16 by 16 Gram on local Ys 0…8 and 10…16 via L_ij=63δ−21K+12−7t−9d−3b. If the full graph exists, L must be PSD and this saturated 16 by 16 minor is either zero or belongs to rational square class 21 by the [residual lattice calculation](2026-12-20-fano-rank16-residual-lattice.md). A C++ checker excluded each possibility by a wrong Legendre sign under at least one good prime. The independent pure Python checker instead computes *all 495 actual integer determinants* by Bareiss: #33279 among 299 there are 87 negative and 212 positive whose product with 21 is not a square; #33287 among 196 there are 55 negative and 141 positive of wrong square class. No zero determinant, no ambiguous remainder. Thus every one of the 14,283,900 completions of either *fixed relational scaffold* fails. This does not yet cover relabeling the nine Z sites not incident to the shared Y sites, relabeling the six special Z sites, changing either cubic, or the existence question.

Inputs: exact 47 by 47 matrices in the [33279 leaf](2026-12-20-rank38-33279-certified-leaf.md) and the [33287 leaf](2026-12-20-rank38-m7-33287-closed.md); both programs intentionally erase the old 8 by 8 block before enumerating. For the C++ source compile c++ -std=c++17 -O3 rankfree-pair.cpp -o rankfree-pair; then ./rankfree-pair matrix47-first.txt and ./rankfree-pair matrix47-33287.txt. Independently python3 rankfree-pair-independent.py <same-file>. Python recomputes all affected pair capacities after each whole row, not the C++ incremental per-edge test, and it uses exact square roots rather than modular character rejection.

```text
degrees [1, 2, 2, 1, 2, 2, 2, 2] [1, 1, 2, 2, 2, 2, 2, 2] all margin matrices 14283900
pair-feasible, negative det, positive wrong-square, unresolved [299, 87, 212, 0] trace 9321059a5b6bae712fe2ac39d0d9651ea6e4749fd8e6acbbc201c33a64e5c988 survivors []
degrees [1, 2, 2, 1, 2, 2, 2, 2] [1, 1, 2, 2, 2, 2, 2, 2] all margin matrices 14283900
pair-feasible, negative det, positive wrong-square, unresolved [196, 55, 141, 0] trace 88f528761b0ec6b7c041bf10eee8eacb84a217ddec578a06086c2c6a38eb4e5a survivors []
original rejected prime/det 11 9
complete capacities, pass all tested primes 299 0 visited 1 3 11 55 435 1233 1302 1982 299
reject 5 2 71
reject 5 3 60
reject 11 1 15
reject 11 3 19
reject 11 4 20
reject 11 5 14
reject 11 9 18
reject 13 1 4
reject 13 3 6
reject 13 4 2
reject 13 9 7
reject 13 10 3
reject 13 12 10
reject 17 3 1
reject 17 5 3
reject 17 6 5
reject 17 7 1
reject 17 10 3
reject 17 11 1
reject 17 12 1
reject 17 14 5
reject 19 4 4
reject 19 5 1
reject 19 6 2
reject 19 7 2
reject 19 17 3
reject 23 1 1
reject 23 2 1
reject 23 8 2
reject 23 12 1
reject 23 13 1
reject 29 1 1
reject 29 13 2
reject 29 22 1
reject 29 23 1
reject 29 28 1
reject 31 7 1
reject 37 32 1
reject 41 13 1
reject 41 17 1
reject 43 5 1
reject 53 17 1
original rejected prime/det 19 16
complete capacities, pass all tested primes 196 0 visited 1 3 8 48 470 1002 422 580 196
reject 5 2 49
reject 5 3 38
reject 11 1 10
reject 11 3 12
reject 11 4 5
reject 11 5 8
reject 11 9 10
reject 13 1 3
reject 13 3 3
reject 13 4 3
reject 13 9 4
reject 13 10 6
reject 13 12 2
reject 17 3 2
reject 17 5 5
reject 17 6 3
reject 17 7 8
reject 17 10 3
reject 17 11 1
reject 17 12 1
reject 17 14 1
reject 19 4 1
reject 19 5 1
reject 19 6 1
reject 19 7 1
reject 19 9 1
reject 19 11 2
reject 19 16 2
reject 19 17 1
reject 23 1 1
reject 23 2 1
reject 23 6 1
reject 23 9 1
reject 29 7 1
reject 29 16 1
reject 31 18 1
reject 37 5 1
reject 41 35 1
9317704ddbd44826b6380d4c2e6c2397bfab03ad786c50e165bf53f90d2e9df9  rankfree-pair.cpp
526be65552c2f9a765b22772713902983a1c0fe72ef2a93c8cd1ff2a60ce54a9  rankfree-pair-independent.py

```

```cpp
#include <bits/stdc++.h>
using namespace std;
using U=uint64_t; using ll=long long;
U E[47],orig[47],fixadj[47];int dd[8],rr[8],ord[8],G0[18][18];ll visited[9]{},sols=0,pass=0;map<pair<int,int>,ll>out;
int pc(U x){return __builtin_popcountll(x);}U bit(int i){return U(1)<<i;}
bool can(int i,int j){
 if(E[i]&bit(j))return false;
 if(pc(E[i]&E[j])>1)return false;
 for(U z=E[i];z;z&=z-1){int t=__builtin_ctzll(z);if(pc(E[j]&E[t])+((E[j]>>t)&1)>=2)return false;}
 for(U z=E[j];z;z&=z-1){int t=__builtin_ctzll(z);if(pc(E[i]&E[t])+((E[i]>>t)&1)>=2)return false;}
 return true;
}
struct P{int p,inv[203]{},ch[203]{};P(int a):p(a){for(int i=1;i<p;i++){ch[i]=-1;for(int j=1;j<p;j++)if(i*j%p==1)inv[i]=j;}for(int i=1;i<p;i++)ch[i*i%p]=1;}};
vector<P> primes={5,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97};
void leaf(){
 sols++;bool isMatch=true;for(int i=0;i<47;i++)isMatch&=E[i]==orig[i];
 int G[18][18];for(int i=0;i<18;i++)for(int j=0;j<18;j++)G[i][j]=G0[i][j]-21*((E[i+29]>>(j+29))&1);
 // Drop one point in each complete star, selecting a 16 by 16 principal block.
 const int I[16]={0,1,2,3,4,5,6,7,8,10,11,12,13,14,15,16};
 for(auto& F:primes){
 int p=F.p,d=1,A[16][16];for(int i=0;i<16;i++)for(int j=0;j<16;j++){int r=G[I[i]][I[j]]%p;A[i][j]=r<0?r+p:r;}
 for(int i=0;i<16;i++){int k=i;while(k<16&&!A[k][i])k++;if(k==16){d=0;break;}if(k!=i){for(int t=i;t<16;t++)swap(A[k][t],A[i][t]);d=p-d;}
 int v=A[i][i];d=d*v%p;for(int x=i+1;x<16;x++)if(A[x][i]){int f=F.inv[v]*A[x][i]%p;for(int j=i+1;j<16;j++){int r=(A[x][j]-f*A[i][j])%p;A[x][j]=r<0?r+p:r;}}}
 if(d&&F.ch[21*d%p]<0){out[{p,d}]++;if(isMatch)cout<<"original rejected prime/det "<<p<<" "<<d<<endl;return;}
 }
 pass++;cout<<"REMAINDER "<<sols;for(int i=31;i<39;i++)cout<<" "<<((E[i]>>39)&255);cout<<endl;
}
void go(int k){
 visited[k]++;if(k==8){for(int j=0;j<8;j++)if(rr[j])return;leaf();return;}
 int i=ord[k],x=31+i,available=0;for(int j=0;j<8;j++)if(rr[j]>0&&can(x,39+j))available|=1<<j;
 for(int b=available;b;b=(b-1)&available)if(__builtin_popcount((unsigned)b)==dd[i]){
  U saved=E[x];bool ok=1;int placed=0;
  for(int w=b;w;w&=w-1){int j=__builtin_ctz(w);if(!can(x,39+j)){ok=0;break;}E[x]|=bit(39+j);E[39+j]|=bit(x);rr[j]--;placed|=1<<j;}
  if(ok){for(int j=0;j<8;j++)if(rr[j]>7-k)ok=0;if(ok)go(k+1);}
  E[x]=saved;for(int w=placed;w;w&=w-1){int j=__builtin_ctz(w);E[39+j]^=bit(x);rr[j]++;}
 }
}
int main(int argc,char**argv){
 if(argc<2)return 2;ifstream f(argv[1]);string s;int n=0;while(getline(f,s))if(s.size()==47&&s.find_first_not_of("01")==string::npos){for(int j=0;j<47;j++)if(s[j]=='1')E[n]|=bit(j);n++;}
 assert(n==47);memcpy(orig,E,sizeof(E));auto zb=[](int x){return (E[x]>>14)&32767;};int pl[18],nl[18];
 for(int i=0;i<18;i++){pl[i]=__builtin_ctzll(E[29+i]&127)+1;nl[i]=__builtin_ctzll(E[29+i]>>7&127)+1;}
 for(int i=0;i<18;i++)for(int j=0;j<18;j++)
  G0[i][j]=63*int(i==j)+12-7*pc(zb(29+i)&zb(29+j))-9*(int(pl[i]==pl[j])+int(nl[i]==nl[j]))-3*((pc(pl[i]&nl[j])%2)+(pc(pl[j]&nl[i])%2));
 for(int i=31;i<39;i++)for(int j=39;j<47;j++){E[i]&=~bit(j);E[j]&=~bit(i);}memcpy(fixadj,E,sizeof(E));
 for(int i=0;i<8;i++){int x=31+i,y=39+i;dd[i]=2-pc(E[x]&(bit(29)|bit(30)));rr[i]=2-pc(E[y]&(bit(29)|bit(30)));assert(dd[i]>=1&&rr[i]>=1);ord[i]=i;}
 stable_sort(ord,ord+8,[&](int a,int b){if(dd[a]!=dd[b])return dd[a]<dd[b];int za=0,zb=0;for(int j=39;j<47;j++){za+=can(31+a,j);zb+=can(31+b,j);}return za<zb;});
 go(0);cout<<"complete capacities, pass all tested primes "<<sols<<" "<<pass<<" visited";for(auto v:visited)cout<<" "<<v;cout<<endl;
 for(auto [key,v]:out)cout<<"reject "<<key.first<<" "<<key.second<<" "<<v<<"\n";
}

```

```python
"""Independent whole-row enumeration and exact Bareiss determinants, standard library only."""
from itertools import combinations
from functools import lru_cache
from math import isqrt
import sys,hashlib
rows=[r.strip()for r in open(sys.argv[1])if len(r.strip())==47 and set(r.strip())<={'0','1'}]
assert len(rows)==47
E=[sum(1<<j for j,b in enumerate(r) if b=='1')for r in rows]
for i in range(31,39):
 for j in range(39,47): E[i]&=~(1<<j);E[j]&=~(1<<i)
A=[2-(E[i]&((1<<29)|(1<<30))).bit_count()for i in range(31,39)]
B=[2-(E[i]&((1<<29)|(1<<30))).bit_count()for i in range(39,47)]
un=[sum(1<<j for j in v)for i in range(1,3)for v in combinations(range(8),i)]
@lru_cache(None)
def margin(r,c):
 if r==8:return int(not any(c))
 return sum(margin(r+1,tuple(sorted(v-int(j in t)for j,v in enumerate(c))))for t in combinations([j for j,v in enumerate(c)if v],A[r]))
def det(A):
 a=[r[:]for r in A];prev=1;sgn=1;m=len(a)
 for k in range(m-1):
  t=next((i for i in range(k,m) if a[i][k]),None)
  if t is None:return 0
  if k!=t:a[k],a[t]=a[t],a[k];sgn=-sgn
  d=a[k][k]
  for i in range(k+1,m):
   z=a[i][k]
   for j in range(k+1,m):
    v=a[i][j]*d-z*a[k][j];assert v%prev==0;a[i][j]=v//prev
  prev=d
 return sgn*a[-1][-1]
I=tuple(range(9))+tuple(range(10,17));p=[(E[y]&127).bit_length()for y in range(29,47)];n=[((E[y]>>7)&127).bit_length()for y in range(29,47)]
z=[E[y]>>14&32767 for y in range(29,47)];K=lambda t,w:(t&w).bit_count()%2
G=[[63*(i==j)+12-7*(z[i]&z[j]).bit_count()-9*((p[i]==p[j])+(n[i]==n[j]))-3*(K(p[i],n[j])+K(p[j],n[i]))for j in I]for i in I]
hist=[0]*4;out=[];digest=hashlib.sha256()
def walk(row,caps,adj,current):
 if row==8:
  if any(caps):return
  D=det([[G[i][j]-21*((adj[y+29]>>(t+29))&1)for j,t in enumerate(I)]for i,y in enumerate(I)])
  hist[0]+=1;hist[1]+=D<0;hist[2]+=D>0 and isqrt(21*D)**2!=21*D
  if D==0 or (D>0 and isqrt(21*D)**2==21*D):hist[3]+=1;out.append((current,D))
  digest.update((str(current)+' '+str(D)+'\n').encode());return
 u=31+row
 for t in combinations([j for j,cap in enumerate(caps)if cap],A[row]):
  c=[v-(j in t)for j,v in enumerate(caps)]
  if max(c)>7-row:continue
  new=adj[:];affected=set([u])
  for j in t:
   w=39+j;new[u]|=1<<w;new[w]|=1<<u;affected.add(w)
  # Only pairs with an endpoint whose neighborhood has changed can violate now.
  if any((new[i]&new[j]).bit_count()+((new[i]>>j)&1)>2 for i in affected for j in range(47) if i!=j):continue
  walk(row+1,c,new,current+[sum(1<<j for j in t)])
assert all((E[i]&E[j]).bit_count()+((E[i]>>j)&1)<=2 for i,j in combinations(range(47),2))
print('degrees',A,B,'all margin matrices',margin(0,tuple(sorted(B))),flush=True)
walk(0,B,E,[]);print('pair-feasible, negative det, positive wrong-square, unresolved',hist,'trace',digest.hexdigest(),'survivors',out[:5])
assert hist[0]==hist[1]+hist[2] and not out

```
