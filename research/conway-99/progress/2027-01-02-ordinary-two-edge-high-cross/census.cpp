#include<bits/stdc++.h>
using namespace std;using U=uint32_t;int bc(U x){return __builtin_popcount(x);}int low(U x){return __builtin_ctz(x);}const U ALL=(1u<<28)-1;
struct R{U mask;int h;};
struct Solver{
 U s[2][2]{},G[28]{},known[28]{},pos[4]{};
 int which[28]{};
 vector<U> footprints[2];map<U,array<bitset<1820>,12>> hosts[2];U S[2]{},three[28]{};int cap[2][2]{};int level=0,shortcap=2;bool no230=false;long long after[5]{};
 bool ext(array<vector<R>,28> const& d){
  U A[28],ban[28]{},hi[2]{},bl[2]{},Z[4][2]{};int zx[4][2]{};
 vector<pair<vector<pair<int,int>>,int>> weighted,upper;
 bool k8=false;for(int i=0;i<28;i++)A[i]=d[i][0].mask;
  for(int i=4;i<28;i++){int f=1-which[i];if(d[i][0].h==2)hi[f]|=1u<<i;if(d[i][0].h==0)bl[f]|=1u<<i;}
  int cross=0;for(int i=0;i<16;i++)cross+=bc(A[i]&S[1]);k8=(cross==32);if(cross!=44)abort();U K[4]{},Kall=0;
 for(int e=0;e<4;e++){for(int i=0;i<28;i++){int f=(s[0][0]>>i&1)-(s[0][1]>>i&1),g=(s[1][0]>>i&1)-(s[1][1]>>i&1);
 int c=bc(A[i]&S[0])-3*int(f!=0)+(e&1?f:-f)+bc(A[i]&S[1])-3*int(g!=0)+(e&2?g:-g)-4;if(c%2)abort();if(c==-4)K[e]|=1u<<i;}Kall|=K[e];}
 
 if(k8){
  for(int e=0;e<4;e++){
   for(int i=0;i<28;i++){int f=(s[0][0]>>i&1)-(s[0][1]>>i&1),g=(s[1][0]>>i&1)-(s[1][1]>>i&1);
    int c=bc(A[i]&S[0])-3*int(f!=0)+(e&1?f:-f)-bc(A[i]&S[1])+3*int(g!=0)-(e&2?g:-g);if(c%2||abs(c)>2)abort();if(c)Z[e][c<0]|=1u<<i;}
   for(int sh=0;sh<2;sh++){int n=0;for(U a=Z[e][sh];a;a&=a-1)n+=bc(A[low(a)]&Z[e][sh]);zx[e][sh]=n/2;if(zx[e][sh]>shortcap)return false;}
  }
 }
 U neg[4]{};int E[4]{},wn[4]{};U edgepos[4]{};
 for(int t=0;t<4;t++){
  int x=(s[0][0]>>t&1)?1:-1,y=(s[1][0]>>t&1)?1:-1;
  for(int j=0;j<28;j++){int a=(s[0][0]>>j&1)-(s[0][1]>>j&1),b=(s[1][0]>>j&1)-(s[1][1]>>j&1);if((t==j?3:-int(A[t]>>j&1))-a*x-b*y==-1)neg[t]|=1u<<j;}
  if(bc(neg[t])!=12)abort();
 for(U p=pos[t];p;p&=p-1){int x=bc(A[low(p)]&pos[t]);E[t]+=x;if(x)edgepos[t]|=p&-p;}E[t]/=2;if(E[t]>3)return false;
 for(U q=neg[t];q;q&=q-1){int i=low(q),d=bc(A[i]&pos[t])-2;if(d<0||d>3||bc(A[i]&neg[t])>d)return false;wn[t]+=d*(d-1)/2;if(E[t]==3&&d==0&&(A[i]&pos[t]&~edgepos[t]))return false;}
 if(wn[t]>17-5*E[t])return false;
  // At most one positive edge at any vertex, all caps negative if no226.
  for(U p=pos[t];p;p&=p-1)for(U q=A[low(p)]&p&(p-1);q;q&=q-1){U cap=A[low(p)]&A[low(q)];if(cap&~neg[t])return false;}
  // Negative forest has only paths on at most four sites or isolated claws.
  U left=neg[t];while(left){U cc=left&-left,U0=cc;while(U0){U m=A[low(U0)]&neg[t]&~cc;cc|=m;U0=(U0&(U0-1))|m;}left&=~cc;int e=0,d=0;for(U m=cc;m;m&=m-1){int k=bc(A[low(m)]&cc);e+=k;d=max(d,k);}if(bc(cc)>4||d>3||e!=2*(bc(cc)-1))return false;}
 }
 int req[28][28]{},got[28][28]{},degree[28]{};
  for(int i=0;i<28;i++)for(int j=0;j<=i;j++){int v=i==j?14-bc(A[i]):2-int(A[i]>>j&1)-bc(A[i]&A[j]);if(v<0)return false;req[i][j]=v;if(!v){ban[i]|=1u<<j;ban[j]|=1u<<i;}}
  // High footprint validity + exact host availability, and exterior supply.
  std::map<U,int> available[2];vector<pair<U,int>> V[2];
  for(int f=0;f<2;f++){
    map<U,int> used;for(int j=4;j<28;j++)if(which[j]!=f)used[A[j]&S[f]]++;
    bitset<1820> cand;cand.set();
    for(auto [u,n]:used){auto it=hosts[f].find(u);if(it==hosts[f].end()||n>11)return false;cand&=it->second[n];if(cand.none())return false;}
    for(auto &[u,b]:hosts[f]){int n=used[u];for(int k=11;k>n;k--)if((cand&b[k]).any()){available[f][u]=k-n;break;}}
    for(auto[u,c]:available[f])if(c)V[f].push_back({u,c});
  }
  after[0]++;
  
  vector<pair<U,int>> columns;vector<vector<pair<U,int>>> by(16);
  for(auto[v,c]:V[1])by[v&15].push_back({v,c});
  for(auto[u,c]:V[0])for(auto[v,t]:by[u&15]){
    U z=u|v;bool ok=true;
    for(U a=z;a;a&=a-1)if(ban[low(a)]&z){ok=false;break;}
    if(!ok)continue;
    for(int i=0;i<28;i++)if(bc(A[i]&z)>2-int(z>>i&1)){ok=false;break;}if(!ok)continue;
    for(int f=0;f<2;f++)if(bc(z&S[f])==4&&(z&hi[f]))ok=false;
    if(!ok)continue;
    for(int f=0;f<4;f++){
      // a positive edge cannot have a zero cap; all positive sites are named.
      if(!(z>>f&1))for(U a=z&pos[f];a;a&=a-1)if(A[low(a)]&a&(a-1)){ok=false;break;}
      if(!ok)break;
      if(!(z>>f&1)&&E[f]==3&&bc(z&pos[f])>=2&&(z&edgepos[f])){ok=false;break;}
      // An exterior negative site in receipt f (N(f)) has exactly P-neighbours minus two negative neighbours.
      if(z>>f&1){
        int degp=bc(z&pos[f]),degn=bc(z&neg[f]);
        if(degp<2||degp>5||degn>degp-2||(degp-2)*(degp-3)/2>17-5*E[f]-wn[f]||(E[f]==3&&degp==2&&(z&pos[f]&~edgepos[f]))){ok=false;break;}
      }
    }
    if(!ok)continue;
    if(k8){int d=bc(z&S[0])-bc(z&S[1]);if(abs(d)>2)continue;if(d)for(int e=0;e<4;e++)if(bc(z&Z[e][d<0])>shortcap-zx[e][d<0])ok=false;if(!ok)continue;}
    int k=min(c,t);if(bc(z)>=3)k=min(k,1);
    columns.push_back({z,k});for(U a=z;a;a&=a-1)for(U b=a;b;b&=b-1)got[low(b)][low(a)]+=k;
  }
  for(int i=0;i<28;i++)for(int j=0;j<=i;j++)if(got[i][j]<req[i][j])return false;
  after[1]++;
  
  // Exact iterative bound propagation on all physical pair residuals, and per-height ledgers.
  vector<vector<int>> rows;vector<int> rhs;
  auto put=[&](int n,auto pred){if(n<0){rows.push_back({});rhs.push_back(-1);return;}vector<int> ids;for(int i=0;i<(int)columns.size();i++)if(pred(columns[i].first))ids.push_back(i);rows.push_back(ids);rhs.push_back(n);};
  put(71,[](U z){return true;});
  for(int i=0;i<28;i++)for(int j=0;j<=i;j++){U b=(1u<<i)|(1u<<j);if(req[i][j])put(req[i][j],[b](U z){return (z&b)==b;});}
  for(int f=0;f<2;f++){
    put(8-bc(hi[f]),[&,f](U z){return bc(z&S[f])==4;});put(11-bc(bl[f]),[&,f](U z){return !(z&S[f]);});
    for(int i=0;i<28;i++){
      if((S[f]>>i&1)||(hi[f]>>i&1)){
        U x=1u<<i;int n=(S[f]>>i&1)?2:0;
        put(n-bc(A[i]&hi[f]),[&,f,x](U z){return (z&x)&&bc(z&S[f])==4;});
        if(hi[f]>>i&1)put(4-bc(A[i]&bl[f]),[&,f,x](U z){return (z&x)&&!(z&S[f]);});
      }
    }
  }
  // No positive three-path for no genuine 226: use only matching filter already imposed. 
  vector<int> lb(columns.size()),ub;for(auto[z,k]:columns)ub.push_back(k);
  if(k8)for(int e=0;e<4;e++)for(int sh=0;sh<2;sh++){
   put(11-bc(Z[e][sh]),[&,sh](U z){int d=bc(z&S[0])-bc(z&S[1]);return d&&(d<0)==bool(sh);});
   upper.push_back({{},shortcap-zx[e][sh]});
   for(int j=0;j<(int)columns.size();j++){U z=columns[j].first;int d=bc(z&S[0])-bc(z&S[1]);if(d&&(d<0)==bool(sh)){int c=bc(z&Z[e][sh]);if(c)upper.back().first.push_back({j,c});}}
  }
  vector<int>HH,BB;for(int j=0;j<(int)columns.size();j++){U z=columns[j].first;
 if(bc(z&S[0])==4&&bc(z&S[1])==4)HH.push_back(j);if(!(z&S[0])&&!(z&S[1]))BB.push_back(j);}
 upper.push_back({{},no230?1:2});for(int j:HH)upper.back().first.push_back({j,1});
 for(U a=Kall;a;a&=a-1){U p=a&-a;upper.push_back({{},1});for(int j:HH)if(!(columns[j].first&p))upper.back().first.push_back({j,1});}
 int Bmax=min(11-bc(bl[0]),11-bc(bl[1]));
 for(int j:HH){U z=columns[j].first;bool hit=no230;for(int e=0;e<4;e++)if(bc(K[e]&~z)==1)hit=true;
 if(hit){int R=min(4-bc(z&bl[0]),4-bc(z&bl[1]));if(R<Bmax){upper.push_back({{},Bmax});for(int i:BB)upper.back().first.push_back({i,1});upper.back().first.push_back({j,Bmax-R});}}}
 for(int f=0;f<4;f++){
    int vv=0;for(U q=neg[f];q;q&=q-1)vv+=bc(A[low(q)]&pos[f])-2;
    // sum exterior degrees = prescribed total; exact equation with nonnegative weights.
    int n=10+2*E[f]-vv;if(n<0)return false;
    weighted.push_back({{},n});
    for(int j=0;j<(int)columns.size();j++){U z=columns[j].first;if(z>>f&1){int x=bc(z&pos[f])-2;if(x)weighted.back().first.push_back({j,x});}}
  }
  cout<<"MAT "<<columns.size()<<" "<<rows.size()<<" "<<weighted.size()<<" "<<upper.size()<<"\n";for(auto[z,k]:columns)cout<<z<<" "<<k<<" ";cout<<"\n";for(int r=0;r<(int)rows.size();r++){cout<<rhs[r]<<" "<<rows[r].size();for(int j:rows[r])cout<<" "<<j;cout<<"\n";}for(auto &[v,n]:weighted){cout<<n<<" "<<v.size();for(auto[j,c]:v)cout<<" "<<j<<" "<<c;cout<<"\n";}for(auto &[v,n]:upper){cout<<n<<" "<<v.size();for(auto[j,c]:v)cout<<" "<<j<<" "<<c;cout<<"\n";}cout<<flush;after[2]++;return true;
 }
 bool init(int*a,array<int,4> f,array<int,4> g){int map[2][16],n=4;for(int sh=0;sh<2;sh++){fill_n(map[sh],16,-1);auto P=sh?g:f; // Pin f p,r,s,q ; g p,s,r,q
 for(int j=0;j<4;j++)map[sh][P[j]]=sh?(int[]){0,2,1,3}[j]:j;
 for(int j=0;j<16;j++)if(map[sh][j]<0){map[sh][j]=n;which[n]=sh;n++;}
 for(int i=0;i<16;i++){int p=map[sh][i];s[sh][i>=8]|=1u<<p;for(int j=0;j<16;j++)if(a[i]>>j&1)G[p]|=1u<<map[sh][j];}
 }
 for(int i=0;i<28;i++){which[i]=i<4?-1:i<16?0:1;known[i]=i<4?ALL:s[which[i]][0]|s[which[i]][1];}
 for(int i=0;i<28;i++)for(int j=0;j<i;j++)if(bc(G[i]&G[j])>2-int(G[i]>>j&1))return false;
 for(int f=0;f<2;f++){
  S[f]=s[f][0]|s[f][1];footprints[f].push_back(0);
  for(U p=s[f][0];p;p&=p-1)for(U q=s[f][1];q;q&=q-1)footprints[f].push_back((p&-p)|(q&-q));
  for(U p=s[f][0];p;p&=p-1)for(U q=p&(p-1);q;q&=q-1)for(U r=s[f][1];r;r&=r-1)for(U t=r&(r-1);t;t&=t-1){
    U m=(p&-p)|(q&-q)|(r&-r)|(t&-t);bool ok=true;
    for(U u=m;u;u&=u-1)if(bc(G[low(u)]&m)>1)ok=false;
    if(bc(G[low(p)]&G[low(q)]&S[f])!=1||bc(G[low(r)]&G[low(t)]&S[f])!=1)ok=false;
    if(ok)footprints[f].push_back(m);
  }sort(footprints[f].begin(),footprints[f].end());
 }
 for(int f=0;f<2;f++){
   vector<U>P,N;for(int sg=0;sg<2;sg++){auto &v=sg?N:P;U u=s[f][sg];for(U p=u;p;p&=p-1)for(U q=p&(p-1);q;q&=q-1){int i=low(p),j=low(q);if(bc(G[i]&G[j]&S[f])==1)v.push_back((p&-p)|(q&-q));}}
   if(P.size()!=8||N.size()!=8)abort();int n=0;
   sort(N.begin(),N.end());
   do{
     std::map<U,int> avail;avail[0]=11;for(U p=s[f][0];p;p&=p-1)for(U q=s[f][1];q;q&=q-1)avail[(p&-p)|(q&-q)]=2-int(G[low(p)]>>low(q)&1);
     bool ok=true;
     for(int j=0;j<8&&ok;j++){U h=P[j]|N[j];if(!binary_search(footprints[f].begin(),footprints[f].end(),h)){ok=false;break;}avail[h]=1;for(U p=P[j];p;p&=p-1)for(U q=N[j];q;q&=q-1)if(--avail[(p&-p)|(q&-q)]<0)ok=false;}
     if(!ok)continue;if(n>=1820)abort();for(auto[u,c]:avail)for(int k=0;k<=c;k++)hosts[f][u][k].set(n);n++;
   }while(next_permutation(N.begin(),N.end()));
   if(n!=1820){cerr<<"HOSTFAIL "<<n<<"\n";abort();}
 }
 for(int i=0;i<4;i++){int x=(s[0][0]>>i&1)?1:-1,y=(s[1][0]>>i&1)?1:-1;for(int j=0;j<28;j++){int a=(s[0][0]>>j&1)-(s[0][1]>>j&1),b=(s[1][0]>>j&1)-(s[1][1]>>j&1);if((i==j?3:-int(G[i]>>j&1))-a*x-b*y==1)pos[i]|=1u<<j;}if(bc(pos[i])!=8)return false;}
 return true;}
};
int main(){int a[16],n;for(int&x:a)cin>>x;cin>>n;vector<array<int,4>>p(n);for(auto&q:p)for(auto&x:q)cin>>x;int k,idx=0,last=-1;unique_ptr<Solver> ptr;
 while(cin>>k){if(k!=last){ptr=make_unique<Solver>();if(!ptr->init(a,p[k/n],p[k%n]))abort();last=k;}Solver&S=*ptr;fill_n(S.after,5,0);array<vector<R>,28>d;for(int i=0;i<28;i++){U z;cin>>z;int h=i<4?0:bc(z&S.S[1-S.which[i]])/2;d[i].push_back({z,h});}bool yes=S.ext(d);cout<<idx++<<" "<<k<<" "<<yes<<" "<<S.after[0]<<" "<<S.after[1]<<" "<<S.after[2]<<" "<<S.after[3]<<"\n"<<flush;}
}
