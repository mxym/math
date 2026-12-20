# Two signed-Fano double-star diagrams: all nine-factorial free Z correspondences excluded

Research progress, 2026-12-20. Zhang, Yongxian.

This rank-free local obstruction is conditional on either of the two particular labeled signed-Fano paired diagrams supplied as 47×47 adjacency matrices below. It does not exclude every diagram with the same unmarked cubic shape, all norm-14 fields, or the Conway graph. It improves the earlier fixed-correspondence 64-bit search ([earlier fixed-gluing proof](../2026-12-20-rankfree-fano-all-cross-edges.md)) by allowing all nine remaining Z positions to be independently identified on the second side. No restriction on global matrix rank mod seven. This is separate from the binary-rank-14 matching bound.

The 47 vertices are (P7,N7,Z15,18Y). Two ten-point signed stars overlap at vertices 29,30. Hold the (labeled) two signed base stars, internal cubic diagrams, signed labels, and the Z incidences of the first star fixed. The six Z positions touching either overlap vertex have their identifications fixed pointwise. Relabel the other nine Z positions arbitrarily on the private eight vertices of the other star (9! bijections). Delete the 8×8 adjacency array between the two private octets; all 64 bits are free subject to their necessary row/column sums 2 minus their contacts with the two overlap sites. DFS adds edges one by one while checking the global pair cap common_old(x,y)+A_xy≤2. For row/column totals completeness this monotone check only discards impossible graphs. It gives exactly 25,916,050 locally feasible 47-point matrices over all 362,880 identifications for diagram #33279, 19,653,916 for #33287. These are labeled incidences, not non-isomorphic graphs.

For each leaf use the full 16-dimensional principal block of the residual Fano projection L (determinant zero or square class 21; see the [discriminant test](../2026-12-20-fano-projector-early-discriminants.md)). Reject a nonzero nonsquare of 21 times that determinant modulo any of the listed primes. 1,387 /1,178 respectively survive. The next check uses D=27I−9A+J over p=1000003. Rank>44 itself contradicts the global negative projection; rank<44 would be reported unresolved. At rank44 select its independent principal block C and project each physically possible new exterior vertex w=(q,n,three Z, up to four Y-circle contacts), requiring 28=xᵀC⁻¹x modulo p, with x=1−9 adjacency on C. For each unused mandatory signed q,n cell the number of contacts with the two complete stars is forced by μ−B(p,n) and μ−B(q,n*) since the star's signed vertex and the new vertex are non-neighbors. If any compulsory cell is empty the leaf is impossible. Every leaf passing the 16-square-class check is rejected by this final saturation test, none unresolved, with no assumption that the original 47-vertex input itself extended (it did not). The (3!)² choices that also allow changes in the six shared Z correspondences are outside this theorem.

Reproduction: g++ -O3 -std=c++17 rankfree-glue.cpp -o rankfree-glue; for m in matrix47-first.txt matrix47-33287.txt; do ./rankfree-glue "$m" 0 362880; done. Optional: run all split ranges with the included driver, or simply use the same command on each of the complete 360-permutation ranges. For each input 1008 consecutive [a,a+360) chunks cover [0,362880). The aggregator verifies SHA-256 of every raw output and completeness, summing completed logs. The 1,008 recorded shard digests per input are in [the 33279 manifest](sha256-33279.txt) and [the 33287 manifest](sha256-33287.txt). They are checksums for reproducibility, not standalone proofs. Checksum of manifest rows (filename + space + chunk hex + newline) is 9ee40cd1b3242d32b1c45b31b2f45d6bcf11f8be218cc1ad8d6b938472058e25 / e3efc5c9579dbf6877f9eb9714b5303d7b06125b2a00874fccff929156e7609a.

### rankfree-glue.cpp

```
#include <bits/stdc++.h>
using namespace std;
using U=uint64_t; using ll=long long;
U E[47],orig[47],fixadj[47];long long gid=0,closedIn48=0,unresolvedCount=0;bool next48();int dd[8],rr[8],ord[8],G0[18][18];ll visited[9]{},sols=0,pass=0;map<pair<int,int>,ll>out;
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
 if(d&&F.ch[21*d%p]<0){out[{p,d}]++;return;}
 }
 pass++;if(!next48()){closedIn48++;return;}unresolvedCount++;cout<<"REMAINDER "<<gid<<" "<<sols;for(int i=31;i<39;i++)cout<<" "<<((E[i]>>39)&255);cout<<endl;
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
int ga[15]{};
void setup(){
 int n=47;


 assert(n==47);auto zb=[](int x){return (E[x]>>14)&32767;};int pl[18],nl[18];
 for(int i=0;i<18;i++){pl[i]=__builtin_ctzll(E[29+i]&127)+1;nl[i]=__builtin_ctzll(E[29+i]>>7&127)+1;}
 for(int i=0;i<18;i++)for(int j=0;j<18;j++)
  G0[i][j]=63*int(i==j)+12-7*pc(zb(29+i)&zb(29+j))-9*(int(pl[i]==pl[j])+int(nl[i]==nl[j]))-3*((pc(pl[i]&nl[j])%2)+(pc(pl[j]&nl[i])%2));
 for(int i=31;i<39;i++)for(int j=39;j<47;j++){E[i]&=~bit(j);E[j]&=~bit(i);}memcpy(fixadj,E,sizeof(E));
 for(int i=0;i<8;i++){int x=31+i,y=39+i;dd[i]=2-pc(E[x]&(bit(29)|bit(30)));rr[i]=2-pc(E[y]&(bit(29)|bit(30)));assert(dd[i]>=1&&rr[i]>=1);ord[i]=i;}
 stable_sort(ord,ord+8,[&](int a,int b){if(dd[a]!=dd[b])return dd[a]<dd[b];int za=0,zb=0;for(int j=39;j<47;j++){za+=can(31+a,j);zb+=can(31+b,j);}return za<zb;});
 go(0);
}
 bool next48(){
  constexpr int pp=1000003,nv=47;auto mod=[&](ll v){v%=pp;return int(v<0?v+pp:v);};auto inv=[&](int a){ll x=1,y=a;int k=pp-2;while(k){if(k&1)x=x*y%pp;y=y*y%pp;k>>=1;}return int(x);};

  int G[nv][nv],X[nv][nv],ii[nv],r=0;U bans[nv]{};
  for(int i=0;i<nv;i++)for(int j=0;j<nv;j++){int a=(E[i]>>j)&1;G[i][j]=X[i][j]=mod(27*(i==j)+1-9*a);if(i!=j&&pc(E[i]&E[j])+a>=2)bans[i]|=bit(j);}
  for(int j=0;j<nv;j++){int u=r;while(u<nv&&!X[u][j])u++;if(u==nv)continue;for(int l=0;l<nv;l++)swap(X[u][l],X[r][l]);int di=inv(X[r][j]);for(int l=j;l<nv;l++)X[r][l]=(ll)X[r][l]*di%pp;for(int t=r+1;t<nv;t++)if(X[t][j]){int m=X[t][j];for(int l=j;l<nv;l++)X[t][l]=mod(X[t][l]-(ll)m*X[r][l]);}ii[r++]=j;}
  auto show=[](const char*,int,int,int,int,int){};
  if(r>44){show("rank-too-high",0,0,0,0,0);return false;}if(r<44){show("rank-lower-review",0,0,-1,0,0);return true;}
  int aug[44][88]{};int det=1,V[nv][nv]{},sum[nv]{};ll tot=0;for(int i=0;i<44;i++){for(int j=0;j<44;j++)aug[i][j]=G[ii[i]][ii[j]];aug[i][44+i]=1;}
  for(int j=0;j<44;j++){int u=j;while(u<44&&!aug[u][j])u++;assert(u<44);if(u!=j){for(int l=0;l<88;l++)swap(aug[u][l],aug[j][l]);det=pp-det;}int m=aug[j][j];det=(ll)det*m%pp;int di=inv(m);for(int l=j;l<88;l++)aug[j][l]=(ll)aug[j][l]*di%pp;
   for(int t=0;t<44;t++)if(t!=j&&aug[t][j]){m=aug[t][j];for(int l=j;l<88;l++)aug[t][l]=mod(aug[t][l]-(ll)m*aug[j][l]);}}
  for(int i=0;i<44;i++)for(int j=0;j<44;j++){int m=aug[i][44+j];V[ii[i]][ii[j]]=m;sum[ii[i]]+=m;tot+=m;}
  vector<U>opts[3][3];U yp=0,yn=0;for(int i=29;i<47;i++){if((E[0]>>i)&1)yp|=bit(i);if((E[8]>>i)&1)yn|=bit(i);}
  for(unsigned z=0;z<1U<<18;z++){if(pc(z)>4)continue;U t=U(z)<<29;int i=pc(t&yp),j=pc(t&yn);if(i>=1&&i<=2&&j>=1&&j<=2)opts[i][j].push_back(t);}
  for(int q=1;q<=6;q++)for(int n=7;n<14;n++)if(n!=8){int np=2-((E[0]>>n)&1),nnn=2-((E[8]>>q)&1);int pre=0,valid=0;
   for(auto ypicks:opts[np][nnn]){U head=bit(q)|bit(n)|ypicks;for(int z1=14;z1<29;z1++)for(int z2=z1+1;z2<29;z2++)for(int z3=z2+1;z3<29;z3++){U m=head|bit(z1)|bit(z2)|bit(z3),once=0,twice=0;int cc[9],sz=0;bool ok=1;
    for(U t=m;t;t&=t-1){int a=__builtin_ctzll(t);U h=E[a]|bit(a);if((bans[a]&m)||(twice&h)){ok=false;break;}cc[sz++]=a;twice|=once&h;once|=h;}if(!ok)continue;pre++;ll val=28-tot;for(int i=0;i<sz;i++){val+=18LL*sum[cc[i]];for(int j=0;j<sz;j++)val-=81LL*V[cc[i]][cc[j]];}valid+=mod(val)==0;}}
   if(!valid){show("empty-next-cell",q+1,n-6,0,pre,det);return false;}
  }show("all-cells-pass-review",0,0,-1,0,det);return true;
 }

int main(int argc,char**argv){
 if(argc<2)return 2;ifstream f(argv[1]);string s;int n=0;while(getline(f,s))if(s.size()==47&&s.find_first_not_of("01")==string::npos){for(int j=0;j<47;j++)if(s[j]=='1')orig[n]|=bit(j);n++;}assert(n==47);
 vector<int>z;for(int j=14;j<29;j++)if(!(orig[j]&(bit(29)|bit(30))))z.push_back(j);assert(z.size()==9);vector<int>img=z;
 int lo=argc>2?atoi(argv[2]):0,hi=argc>3?atoi(argv[3]):362880;long long fixedBad=0,used=0;
 cout<<"fixed 6 shared-star edge correspondences, free positions:";for(int j:z)cout<<" "<<j;cout<<" range "<<lo<<" "<<hi<<endl;
 do{if(gid>=hi)break;if(gid>=lo){used++;memcpy(E,orig,sizeof(E));for(int l=0;l<9;l++)for(int t=39;t<47;t++){int j=img[l],u=z[l];E[j]&=~bit(t);E[t]&=~bit(j);if(orig[u]&bit(t)){E[j]|=bit(t);E[t]|=bit(j);}}
 for(int i=31;i<39;i++)for(int j=39;j<47;j++){E[i]&=~bit(j);E[j]&=~bit(i);}
 bool ok=1;for(int i=0;i<47&&ok;i++)for(int j=0;j<i;j++)if(pc(E[i]&E[j])+int((E[i]>>j)&1)>2){ok=false;break;}
 if(ok)setup();else fixedBad++;
 if(used%1000==0)cout<<"at perm "<<gid<<" used "<<used<<" fixed-impossible "<<fixedBad<<" pairOK "<<sols<<" passed local primes "<<pass<<" then48 rejected "<<closedIn48<<" unresolved "<<unresolvedCount<<endl;
 }gid++;}while(next_permutation(img.begin(),img.end()));
 cout<<"DONE range "<<lo<<" "<<hi<<" used "<<used<<" fixed-impossible "<<fixedBad<<" pairOK "<<sols<<" passed local primes "<<pass<<" then48 rejected "<<closedIn48<<" unresolved "<<unresolvedCount<<" visited";for(auto v:visited)cout<<" "<<v;cout<<endl;
 for(auto [key,v]:out)cout<<"reject "<<key.first<<" "<<key.second<<" "<<v<<"\n";
}
```

### rankfree-glue-jobs.py

```
import sys,pathlib,datetime,subprocess,hashlib,time
d=pathlib.Path(__file__).resolve().parent;out=d/"rankfree_glue_jobs";out.mkdir(exist_ok=True)
for lo in range(0,362880,360):
 for name,f in [(33279,"matrix47-first.txt"),(33287,"matrix47-33287.txt")]:
  t=out/f"{name}-{lo:06}-{min(lo+360,362880):06}.txt";ok=t.with_suffix(".ok");fail=t.with_suffix(".incomplete")
  if ok.exists()or fail.exists():continue
  h=t.open("w");cmd=[str(d/"rankfree-glue"),str(d/f),str(lo),str(min(lo+360,362880))]
  try:r=subprocess.run(cmd,stdout=h,stderr=subprocess.STDOUT,timeout=3600)
  except subprocess.TimeoutExpired:h.write("timeout, incomplete\n");h.close();fail.write_text("timeout\n");continue
  h.close();s=t.read_text()
  if r.returncode==0 and "DONE range" in s:ok.write_text(hashlib.sha256(t.read_bytes()).hexdigest()+"\n")
  else:fail.write_text("incomplete return "+str(r.returncode)+"\n")
```

### rankfree-glue-aggregate.py

```
from pathlib import Path
import hashlib,re,collections,sys
D=Path(__file__).resolve().parent
for scope in ["rankfree_glue_jobs","rankfree_outer_glue"]:
 U=D/scope
 for p in [33279,33287]:
  if scope=="rankfree_glue_jobs":groups={0:sorted(U.glob(str(p)+"-*.ok"))}
  else:
   groups=collections.defaultdict(list)
   for f in sorted(U.glob("*-"+str(p)+"-*.ok")):groups[int(f.name[:2])].append(f)
  for o,files in groups.items():
   if len(files)!=(1008 if o==0 else 252):continue
   mat=[];ids=[];vis=[0]*9
   for f in files:
    doc=f.with_suffix(".txt").read_bytes();assert hashlib.sha256(doc).hexdigest()==f.read_text().strip()
    line=next(l for l in doc.decode().splitlines()if l.startswith("DONE range")); v=list(map(int,re.findall(r"\d+",line)));lo,hi,used,impossible,pairOK,modpass,tag48,nextno,unresolved,*cnt=v;assert tag48==48 and len(cnt)==9 and hi-lo==used
    ids.append((lo,hi));mat.append((used,impossible,pairOK,modpass,nextno,unresolved));vis=[a+b for a,b in zip(vis,cnt)]
   assert ids[0][0]==0 and ids[-1][1]==362880 and all(x[1]==y[0]for x,y in zip(ids,ids[1:]))
   digest=hashlib.sha256("".join(f.name+" "+f.read_text().strip()+"\n"for f in files).encode()).hexdigest()
   print(scope,"scaffold",p,"outer",o,"chunks",len(files),"perms fixedfail pairOK modpass rejected48 unresolved",*(sum(x)for x in zip(*mat)),"perDepth",*vis,"receiptsha",digest)
```

### matrix47-first.txt

```
00000001010101000000000000000111111111100000000
00000000110011000000000000000000000000000001000
00000001100110000000000000000000000000000000100
00000000001111000000000000000000000000010100000
00000001011010000000000000000000000000001010000
00000000111100000000000000000000000000000000010
00000001101001000000000000000000000000000000001
10101010000000000000000000000000000100000000000
01100110000000000000000000000110000000011111111
11001100000000000000000000000000000010000000000
00011110000000000000000000000001100000000000000
10110100000000000000000000000000000001000000000
01111000000000000000000000000000011000000000000
11010010000000000000000000000000000000100000000
00000000000000000000000000000101000000000001000
00000000000000000000000000000100100000000000001
00000000000000000000000000000100000000101000000
00000000000000000000000000000010010000000100000
00000000000000000000000000000010001000000010000
00000000000000000000000000000010000000100000010
00000000000000000000000000000001010000011000000
00000000000000000000000000000001001000000100100
00000000000000000000000000000000101000010000010
00000000000000000000000000000000100001000011000
00000000000000000000000000000000010010000001100
00000000000000000000000000000000000110000100001
00000000000000000000000000000000000101010010000
00000000000000000000000000000000000100100000011
00000000000000000000000000000000000011001000100
10000000100000111000000000000000001000010000000
10000000100000000111000000000001000000001000000
10000000001000100000110000000010000000000001000
10000000001000010000001100000000010000000000110
10000000000010000100100010000000100000000010001
10000000000010000010011000000100000000000100000
10000001000000000000000001110000000000001001000
10000000010000000000000011001000000000000100010
10000000000100000000000100101000000000010000001
10000000000001001001000000010000000000000010100
00010000100000000000101000100100000001000000000
00001000100000001000100000001010000100000000000
00010000100000000100010001000000001010000010000
00001000100000000010000100100000010000100100000
01000000100000100000000110000001000100000000000
00100000100000000000010010001000100000100000000
00000100100000000001001000010000100010000000000
00000010100000010000000001010000010001000000000
```

### matrix47-33287.txt

```
00000001010101000000000000000111111111100000000
00000000110011000000000000000000000000000001000
00000001100110000000000000000000000000000000100
00000000001111000000000000000000000000010100000
00000001011010000000000000000000000000001010000
00000000111100000000000000000000000000000000010
00000001101001000000000000000000000000000000001
10101010000000000000000000000000000100000000000
01100110000000000000000000000110000000011111111
11001100000000000000000000000000000010000000000
00011110000000000000000000000001100000000000000
10110100000000000000000000000000000001000000000
01111000000000000000000000000000011000000000000
11010010000000000000000000000000000000100000000
00000000000000000000000000000101000000000010000
00000000000000000000000000000100100000000100000
00000000000000000000000000000100010000000000010
00000000000000000000000000000010001000000000010
00000000000000000000000000000010000001000001000
00000000000000000000000000000010000000100000100
00000000000000000000000000000001010000000001100
00000000000000000000000000000001001000010000100
00000000000000000000000000000000101000001001000
00000000000000000000000000000000100000110010000
00000000000000000000000000000000010010000100001
00000000000000000000000000000000000110000010001
00000000000000000000000000000000000101001000001
00000000000000000000000000000000000100110000010
00000000000000000000000000000000000011001100000
10000000100000111000000000000000001000010000000
10000000100000000111000000000001000000001000000
10000000001000100000110000000010000000000010000
10000000001000010000001100000000010000001000100
10000000000010001000100010000000100000000100010
10000000000010000100011000000100000000000000001
10000001000000000000000001110000000000000100100
10000000010000000000000011001000000000010001000
10000000000100000010000000101000000000000010010
10000000000001000001000100010000000000000001001
00010000100000000000010100010100000010000000000
00001000100000000000001000101010100000000000000
00010000100000010000000010001000010100000010000
00001000100000100000000101000001000001000100000
01000000100000000010101000000000000010100000000
00100000100000000001110000000000100100000000000
00000100100000001100000000010000010001000000000
00000010100000000000000011100000001000100000000
```

### rankfree-glue-aggregate.txt

```
rankfree_glue_jobs scaffold 33279 outer 0 chunks 1008 perms fixedfail pairOK modpass rejected48 unresolved 362880 95424 25916050 1387 1387 0 perDepth 267456 608184 1813224 6641876 22170249 69487487 161070209 159019846 25916050 receiptsha 9ee40cd1b3242d32b1c45b31b2f45d6bcf11f8be218cc1ad8d6b938472058e25
rankfree_glue_jobs scaffold 33287 outer 0 chunks 1008 perms fixedfail pairOK modpass rejected48 unresolved 362880 111596 19653916 1178 1178 0 perDepth 251284 477528 1207392 5036608 15197096 40488328 88161470 93469273 19653916 receiptsha e3efc5c9579dbf6877f9eb9714b5303d7b06125b2a00874fccff929156e7609a
```
