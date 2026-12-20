# Arbitrary marked centre variant, chart and receipts

Research progress, 2026-12-20. Zhang, Yongxian. Strengthens the quantifier in the [initial 46-point note](2026-12-20-rank-local-46.md). For **every** p∈P and every n∈N not adjacent to p (and, by swapping P,N, both orderings), choose either of the two old Yp contacts at n as 0 subject to the local fiber/mate marking, and remove any one of the four singleton rows from its negative star as in the preceding note. Every resulting 46-site principal block has F7 rank ≥37. Equivalently any asserted norm-14 configuration in any SRG(99,14,1,2) must satisfy this local condition, without symmetry or global-rank hypotheses. This is not the full graph's nonexistence, and is not a claim about general arbitrary 46-sets.

Proof of stronger marking: label the prescribed p=1, n=2 (possible for any nonincident pair by GL(3,2) on the Fano incidence model). The group of dual actions on negative labels preserving p consists of the 24 linear maps f(e1)=a∈{1,3,5,7}, f(e2)=b, f(e4)=c with distinct nonzero b,c∈{2,4,6}. Restrict b=2 to fix n and never transport the second centre to another negative label; this subgroup has order 8. Position permutations are recovered from fiber label and mate label, singletons from their label. All 800427 cubic diagrams on the labeled positions give exactly 100258 such marked orbits. All label pairs and 2 orientations of the double-pair matching are retained. Swapping the two positions of a double fiber without preserving mates is not an additional symmetry assumption. The fourfold statement is invariant under induced relabeling of singleton q values, since all four triples were tested. Necessity of every Gram/cap/pair condition and why both class signs cover arbitrary local rank≤36 are proved in companion note. No graph automorphism assumed.

The two runs regenerate all data. For nonsquare ambient Q: 13863 rank35, 48717 admissible rank36, 37678 rejected; 213264345 lifts, 7491063 feasible four-row cores, zero cores with any singleton-label triangle. For square Q: 13863 rank35, 37678 admissible rank36, 48717 rejected; 175890747 lifts, 4864378 cores, zero triangles. In fact each support graph had at most two edges. 86 contiguous half-open chunks per determinant sign cover [0,100258); range disjointness and union checked. SHA-256 of self-contained verifier 7a7f518e25fc4d2eafaa83d56b4ea9128efeb9fac8488cdffd7960d70f838b10. Compile g++ -std=c++17 -O3 marked-partners.cpp -o marked-partners. Single-pass reproduction: ./marked-partners 0 100258 1200 0; ./marked-partners 0 100258 1200 1 (same totals, different slice boundaries). To reproduce the given journals byte-exact, for starts 0,25728,51456,77184 run with end start+25728; clamped to 100258. Last field before hist labels 'square' means rejected determinant class; in square-Q run that rejected class is nonsquare. This is a computational necessary bound, with no historical priority or global resolution claim.

### Complete self-contained source (both discriminant classes)
```cpp
#include <bits/stdc++.h>
using namespace std;using u64=uint64_t;using u32=uint32_t;
inline int md(int x){int t=x%7;return t<0?t+7:t;} const int inv7[7]={0,1,4,5,2,3,6};
constexpr int yy[10]={2,2,4,4,6,6,1,3,5,7},mate[10]={5,2,1,4,3,0,-1,-1,-1,-1};
constexpr int nn=8; // N label 2 (7+2-1)
inline u64 bit(int i){return 1ULL<<i;} inline u32 b32(int i){return 1U<<i;} inline int pc(u64 a){return __builtin_popcountll(a);}
vector<pair<int,int>> edges;int ei[10][10],deg_[10];unordered_set<u64> been;vector<u64> reps;vector<array<int,39>> maps_;int lab=0;
void alld(int v,u64 m){
 if(v==10){lab++;if(been.count(m))return;u64 mn=m;for(auto&s:maps_){u64 w=0;for(u64 k=m;k;k&=k-1)w|=bit(s[__builtin_ctzll(k)]);been.insert(w);mn=min(mn,w);}reps.push_back(mn);return;}
 auto sub=[&](auto &&self,int g,int d,u64 cur)->void{if(!d){alld(v+1,cur);return;}for(int j=g;j<=10-d;j++)if(ei[v][j]>=0&&deg_[j]<3){deg_[j]++;self(self,j+1,d-1,cur|bit(ei[v][j]));deg_[j]--;}};sub(sub,v+1,3-deg_[v],m);
}
void catalog(){
 memset(ei,-1,sizeof(ei));for(int i=0;i<10;i++)for(int j=i+1;j<10;j++)if(yy[i]!=yy[j]&&mate[i]!=j){ei[i][j]=ei[j][i]=edges.size();edges.emplace_back(i,j);}
 for(int a:{1,3,5,7})for(int b:{2,4,6})for(int c:{2,4,6})if(c!=b&&b==2){
 int f[8];for(int i=0;i<8;i++)f[i]=((i&1)?a:0)^((i&2)?b:0)^((i&4)?c:0);
 int perm[10];for(int i=0;i<10;i++){int j=0;for(;j<10;j++)if(yy[j]==f[yy[i]]&&(i>=6||yy[mate[j]]==f[yy[mate[i]]]))break;assert(j<10);perm[i]=j;}
 array<int,39> u; for(int i=0;i<39;i++)u[i]=ei[perm[edges[i].first]][perm[edges[i].second]];maps_.push_back(u);}
 assert(edges.size()==39&&maps_.size()==8);alld(0,0);sort(reps.begin(),reps.end());assert(lab==800427);cerr<<"Marked catalogue size "<<reps.size()<<"\n";
}
struct Vec{u64 mask,ones,twos,ban;int a[4],len,proj[39],beta,norm,key;u32 compact;};
struct Row{u64 full,sat;u32 mask;int a[7],proj[39],beta,h;};
struct S{long long d=0,r35=0,r36=0,sq=0,rows=0,ij=0,matched=0,leaf=0,dfs=0,live=0;array<int,10> mm{};array<long long,9> cnt{},domains{},arc{};long long walks[4]{},paths[6]{};unsigned long long wd[16]{},pd[65]{};};
int signclass=0;struct Solver{
 u64 adj[39]{},bad[39]{};int g[39][39]{},M[39][39]{},R[39][39]{},bas[39],dep[4],r=0,k=0,delta=0;array<vector<Row>,6> v;vector<int> by[8][3];int aMap[8]={-1,-1,0,1,2,3,4,5}; u32 one=0,two=0;S &s;bool found=0;int depth=0,domainPairMask=0;bool hasAny45=false;u64 desc;Solver(S&st,u64 m):s(st),desc(m){}
 void add(int i,int j){adj[i]|=bit(j);adj[j]|=bit(i);}
 void init(){
 for(int i=1;i<8;i++)for(int j=1;j<8;j++)if(pc(i&j)&1)add(i-1,6+j);
 for(int y=0;y<10;y++){add(0,29+y);add(6+yy[y],29+y);if(mate[y]>y)add(29+y,29+mate[y]);}
 int z=14;for(int n=0;n<39;n++)if(desc&bit(n)){add(z,29+edges[n].first);add(z,29+edges[n].second);z++;}assert(z==29);
 for(int i=0;i<39;i++)for(int j=0;j<39;j++){g[i][j]=i==j?0:4-((adj[i]>>j)&1);if(i!=j&&pc(adj[i]&adj[j])+((adj[i]>>j)&1)>=2)bad[i]|=bit(j);}
 }
 bool rref(){
 memcpy(M,g,sizeof(g));for(int col=0;col<39;col++){int p=r;while(p<39&&!M[p][col])p++;if(p==39)continue;for(int j=0;j<39;j++)swap(M[p][j],M[r][j]);int inv=inv7[M[r][col]];for(int j=col;j<39;j++)M[r][j]=M[r][j]*inv%7;for(int i=r+1;i<39;i++)if(M[i][col]){int f=7-M[i][col];for(int j=col;j<39;j++)M[i][j]=(M[i][j]+f*M[r][j])%7;}bas[r++]=col;}assert(r==35||r==36);bool used[39]{};for(int i=0;i<r;i++)used[bas[i]]=1;for(int i=0;i<39;i++)if(!used[i])dep[k++]=i;
 int aug[39][78]={};for(int i=0;i<r;i++){for(int j=0;j<r;j++)aug[i][j]=g[bas[i]][bas[j]];aug[i][r+i]=1;}
 int det=1;for(int c=0;c<r;c++){int p=c;while(p<r&&!aug[p][c])p++;assert(p<r);if(p!=c){for(int j=0;j<2*r;j++)swap(aug[p][j],aug[c][j]);det=7-det;}int pivot=aug[c][c];det=det*pivot%7;for(int j=c;j<2*r;j++)aug[c][j]=aug[c][j]*inv7[pivot]%7;for(int i=0;i<r;i++)if(i!=c&&aug[i][c]){int f=7-aug[i][c];for(int j=c;j<2*r;j++)aug[i][j]=(aug[i][j]+f*aug[c][j])%7;}}
 if(r==36&&((det==1||det==2||det==4)!=bool(signclass))){s.sq++;return false;}if(r==35)s.r35++;else s.r36++;delta=r==35?((signclass?1:3)*inv7[det])%7:0;
 for(int i=0;i<r;i++)for(int j=0;j<r;j++)R[bas[i]][bas[j]]=aug[i][r+j];return true;
 }
 int cidx(int i){return i<7?i:i>=29?i-7:i>=14?i-7:-1;}
 bool mk(Vec&v,std::initializer_list<int> a,int base){
 v={};v.len=a.size();int t=0;for(int i:a){v.a[t++]=i;if(v.ban&bit(i))return false;u64 cl=adj[i]|bit(i);if(v.twos&cl)return false;v.twos|=v.ones&cl;v.ones|=cl;v.ban|=bad[i];v.mask|=bit(i);int c=cidx(i);if(c>=0)v.compact|=b32(c);}
 for(int j=0;j<39;j++){int p=0;if(base)for(int i=0;i<r;i++)p+=4*R[j][bas[i]];for(int i:a)p-=R[j][i];v.proj[j]=md(p);v.beta+=base*v.proj[j];}
 v.norm=v.beta;for(int i:a)v.norm-=v.proj[i];v.norm=md(v.norm);v.beta=md(v.beta);for(int j=0;j<k;j++){int x=base-((v.mask>>dep[j])&1U);for(int i=0;i<r;i++)x-=v.proj[bas[i]]*g[bas[i]][dep[j]];v.key=7*v.key+md(base?x:-x);}return true;
 }
 void candidates(){
 vector<Vec> tr[2401];for(int a=14;a<29;a++)for(int b=a+1;b<29;b++)for(int c=b+1;c<29;c++){Vec z;if(mk(z,{a,b,c},0))tr[z.key].push_back(z);}
 for(int q:{2,3,4,5,6,7})for(int x=0;x<10;x++)for(int y=x+1;y<10;y++){Vec h;if(!mk(h,{q-1,nn,x+29,y+29},4))continue;
 for(auto &t:tr[h.key]){if((h.ban&t.mask)||(h.twos&t.ones)||(t.twos&h.ones))continue;int mix=0;for(int i=0;i<3;i++)mix-=h.proj[t.a[i]];
 int n=md(h.norm+t.norm+2*mix);for(int j=0;j<(delta?7:1);j++)if((n+delta*j*j)%7==0){Row w{};w.full=t.mask|h.mask;w.sat=h.twos|t.twos|(h.ones&t.ones);w.mask=t.compact|h.compact;for(int i=0;i<4;i++)w.a[i]=h.a[i];for(int i=0;i<3;i++)w.a[4+i]=t.a[i];int sum=0;for(int i=0;i<39;i++){w.proj[i]=(h.proj[i]+t.proj[i])%7;sum+=w.proj[i];}w.beta=md(4*sum);w.h=j;s.rows++;int jx=((w.mask>>22)&3);auto&v_q=v[aMap[q]];if(jx!=3)by[q][jx].push_back(v_q.size());v_q.push_back(w);}}}
 }
 bool compat(const Row &a,const Row &b,bool edge=false){if(edge&&((a.full&b.sat)||(b.full&a.sat)))return false;u32 m=a.mask&b.mask;if(edge?m!=0:(m&(m-1))!=0)return false;int dot=b.beta+delta*a.h*b.h;for(int i:a.a)dot-=b.proj[i];return md(dot)==(edge?3:4);}
 bool charge(u32 &a,u32 &b,const Row &x){if(x.mask&~(a|b))return false;a=(a&~x.mask)|(b&x.mask);b&=~x.mask;return true;}
 Row &at(int q,int i){return v[aMap[q]][i];}
 void singleton(int k,u32 a,u32 b,const Row **prior){s.dfs++;s.cnt[k]++;depth=max(k,depth);if(k==8){s.leaf++;if(!a&&!b){s.live++;found=true;}return;}
 const int labels[4]={2,3,6,7};int q=labels[k-4];for(int i:by[q][0]){auto &u=at(q,i);u32 o=a,t=b;if(!charge(o,t,u))continue;bool ok=1;for(int j=0;j<k;j++)if(!compat(*prior[j],u)){ok=0;break;}if(ok){prior[k]=&u;singleton(k+1,o,t,prior);}}
 }
 void loose(u32 a,u32 b,const Row **core){
 int label[4]={2,3,6,7};vector<const Row*> pools[4];
 int mask=0;for(int x=0;x<4;x++)for(int t:by[label[x]][0]){
 auto&w=at(label[x],t);if(w.mask&~(a|b))continue;
 bool ok=1;for(int j=0;j<4;j++)if(!compat(*core[j],w)){ok=0;break;}
 if(ok){mask|=(1<<x);pools[x].push_back(&w);}
 }
 s.wd[mask]++;if(mask==15)hasAny45=true;
 int pairMask=0,ix=0;for(int x=0;x<4;x++)for(int y=x+1;y<4;y++,ix++){
 bool ok=0;for(auto u:pools[x]){for(auto v:pools[y]){if(!(a&u->mask&v->mask)&&compat(*u,*v)){ok=1;break;}}if(ok)break;}
 if(ok)pairMask|=(1<<ix);}
 s.pd[pairMask]++;domainPairMask|=pairMask;
 }
 void search(){
 auto quota=[&](int i,int d){if(d==1)one|=b32(i);else if(d==2)two|=b32(i);else assert(d==0);};for(int q=2;q<=7;q++)quota(q-1,q==4||q==5?2:1);for(int z=14;z<29;z++)quota(cidx(z),2-pc(adj[z]&(bit(29)|bit(30))));for(int x=0;x<10;x++)quota(cidx(x+29),2-pc(adj[x+29]&(bit(nn)|bit(29)|bit(30))));
 const Row* chosen[8];for(int q:{4,5}){int other=9-q;for(int i:by[q][1]){auto&I=at(q,i);u32 oi=one,ti=two;if(!charge(oi,ti,I))continue;for(int j:by[other][2]){auto&J=at(other,j);u32 a=oi,b=ti;if(!charge(a,b,J))continue;s.ij++;if(!compat(I,J))continue;
 vector<int> us,vs;for(int k:by[4][0]){auto&u=at(4,k);if(!(u.mask&~(a|b))&&compat(I,u)&&compat(J,u))us.push_back(k);}if(us.empty())continue;
 for(int k:by[5][0]){auto&u=at(5,k);if(!(u.mask&~(a|b))&&compat(I,u)&&compat(J,u))vs.push_back(k);}
 for(int k:us){auto&u=at(4,k);u32 au=a,bu=b;charge(au,bu,u);for(int l:vs){auto&v=at(5,l);u32 a2=au,b2=bu;if(!charge(a2,b2,v))continue;s.matched++;if(!compat(u,v,true))continue;chosen[0]=&I;chosen[1]=&J;chosen[2]=&u;chosen[3]=&v;loose(a2,b2,chosen);}}
 }}}
 }
 void run(){s.d++;init();if(!rref())return;int m=0;for(int n=0;n<39;n++)if(edges[n].second<6&&((desc>>n)&1))m++;s.mm[m]++;candidates();search();s.domains[0]++;if(hasAny45)s.domains[1]++;if(domainPairMask==63)s.domains[2]++;if(found)cerr<<"LIVE "<<desc<<"\n";}
};
void pr(int lo,int hi,S s){cout<<lo<<" "<<hi<<" diagrams "<<s.d<<" r35 "<<s.r35<<" r36 "<<s.r36<<" square "<<s.sq<<" lifts "<<s.rows<<" ij "<<s.ij<<" uv "<<s.matched<<" dfs "<<s.dfs<<" leaf "<<s.leaf<<" live "<<s.live<<" hist";for(int i=3;i<=9;i++)cout<<" "<<s.mm[i];cout<<" wa";for(int i=0;i<16;i++)cout<<" "<<s.wd[i];cout<<" pa";for(int i=0;i<65;i++)cout<<" "<<s.pd[i];cout<<" depthNodes";for(int i=4;i<=8;i++)cout<<" "<<s.cnt[i];cout<<" maxDepthDiagrams";for(int i=0;i<=8;i++)cout<<" "<<s.domains[i];cout<<endl;}
int main(int argc,char**argv){catalog();int lo=argc>1?atoi(argv[1]):0, hi=argc>2?atoi(argv[2]):33508;hi=min<int>(hi,reps.size());signclass=argc>4?atoi(argv[4]):0;int step=argc>3?atoi(argv[3]):1200;for(int x=lo;x<hi;x+=step){S s;for(int i=x;i<min(hi,x+step);i++){Solver ss(s,reps[i]);ss.run();}pr(x,min(hi,x+step),s);}}
```
