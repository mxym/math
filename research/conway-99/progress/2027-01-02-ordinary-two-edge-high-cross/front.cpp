#include<bits/stdc++.h>
using namespace std;using U=uint32_t;int bc(U x){return __builtin_popcount(x);}int low(U x){return __builtin_ctz(x);}const U ALL=(1u<<28)-1;
struct R{U mask;int h;};
struct Solver{
 U s[2][2]{},G[28]{},known[28]{},pos[4]{};array<vector<R>,28>D;
 int which[28]{},rc[28]{};
 vector<U> footprints[2];map<U,array<bitset<1820>,12>> hosts[2];U S[2]{},three[28]{};int cap[2][2]{};int level=0;long long after[5]{};
 bool ext(array<vector<R>,28> const& d){
  U A[28],ban[28]{},hi[2]{},bl[2]{};for(int i=0;i<28;i++)A[i]=d[i][0].mask;
  for(int i=4;i<28;i++){int f=1-which[i];if(d[i][0].h==2)hi[f]|=1u<<i;if(d[i][0].h==0)bl[f]|=1u<<i;}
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
  if(level==1)return true;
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
    if(!ok)continue;int k=min(c,t);if(bc(z)>=3)k=min(k,1);
    columns.push_back({z,k});for(U a=z;a;a&=a-1)for(U b=a;b;b&=b-1)got[low(b)][low(a)]+=k;
  }
  for(int i=0;i<28;i++)for(int j=0;j<=i;j++)if(got[i][j]<req[i][j])return false;
  after[1]++;
  if(level==2)return true;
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
  bool change=true;while(change){change=false;for(int r=0;r<(int)rows.size();r++){int lo=0,hi=0;for(int j:rows[r]){lo+=lb[j];hi+=ub[j];}int n=rhs[r];if(lo>n||hi<n)return false;for(int j:rows[r]){int a=max(lb[j],n-hi+ub[j]),b=min(ub[j],n-lo+lb[j]);if(a>b)return false;if(a!=lb[j]||b!=ub[j]){change=true;lb[j]=a;ub[j]=b;}}}}
  after[2]++;
  return true;
 }
long long nodes=0,sol=0,cut=0,kbare=0;
 bool checkpair(int i,R a,int j,R b){return bool(a.mask>>j&1)==bool(b.mask>>i&1)&&bc(a.mask&b.mask)<=2-int(a.mask>>j&1)&&(!(a.mask>>j&1)|| (which[i]!=which[j]||a.h!=2||b.h!=2));}
 bool ac(array<vector<R>,28>&d){bool hit=true;while(hit){hit=false;
  for(int i=0;i<28;i++){auto &di=d[i]; for(int n=0;n<(int)di.size();){R a=di[n];bool ok=true;
 for(int j=0;j<28;j++)if(j!=i){bool possible=false;for(R b:d[j])if(checkpair(i,a,j,b)){possible=true;break;}if(!possible){ok=false;break;}}
 if(ok)n++;else{hit=true;di[n]=di.back();di.pop_back();}}
 if(di.empty())return false;}
  // degree in four 127 positive cuts must <=1. pos[0..3] already computed only for nonpin points, fixed by known pin row/fields.
  for(U p:pos)for(U q=p;q;q&=q-1){int i=low(q);auto &v=d[i];auto end=remove_if(v.begin(),v.end(),[&](R x){return bc(x.mask&p)>1;});if(end!=v.end()){hit=true;v.erase(end,v.end());}if(v.empty())return false;}
  for(int sh=0;sh<2;sh++){int high=0,blind=0;for(int i=4;i<28;i++)if(which[i]!=sh){bool a=true,b=true;for(auto r:d[i]){a&=r.h==2;b&=r.h==0;}high+=a;blind+=b;}if(high>8||blind>11)return false;}
 }return true;}
 void dfs(array<vector<R>,28>d){if(++nodes>200000){cut++;return;}if(!ac(d))return;
 int b=-1;for(int i=0;i<28;i++)if(d[i].size()>1&&(b<0||d[i].size()<d[b].size()))b=i;
 if(b<0){sol++;int cross=0;for(int i=0;i<16;i++)cross+=bc(d[i][0].mask&S[1]);if(cross!=44)return;kbare++;if(level&&!ext(d))return;cout<<"BOARD";for(auto&v:d)cout<<" "<<v[0].mask;cout<<"\n";return;}
 for(R r:d[b]){auto e=d;e[b]={r};dfs(move(e));if(cut)return;}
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
 for(int i=0;i<28;i++){if(i<4){D[i].push_back({G[i],0});continue;}int sh=1-which[i];vector<U>P{0},N{0};for(int sg=0;sg<2;sg++){auto& v=sg?N:P;U m=s[sh][sg];for(U a=m;a;a&=a-1){U x=a&-a;v.push_back(x);for(U b=a&(a-1);b;b&=b-1)v.push_back(x|(b&-b));}}
 for(U p:P)for(U q:N)if(bc(p)==bc(q)&&!(((p|q)^G[i])&(known[i]|15)&(s[sh][0]|s[sh][1]))){
 U r=p|q|G[i];if(bc(r)>14)continue;bool ok=true;for(int j=0;j<28;j++)if(i!=j&&bc(r&G[j])>2-int(r>>j&1)){ok=false;break;}if(ok)D[i].push_back({r,bc(p)});}
 if(D[i].empty())return false;}
 return true;}
};
int main(){int a[16],n;for(int&x:a)cin>>x;cin>>n;vector<array<int,4>>p(n);for(auto&q:p)for(auto&x:q)cin>>x;int k;long long ns=0,nb=0,nt=0;while(cin>>k){Solver S;S.level=3;if(S.init(a,p[k/n],p[k%n]))S.dfs(S.D);ns+=S.nodes;nb+=S.sol;nt+=S.cut;cout<<"END "<<k<<" "<<S.nodes<<" "<<S.sol<<" "<<S.cut<<" "<<S.kbare<<" "<<S.after[0]<<" "<<S.after[1]<<" "<<S.after[2]<<"\n"<<flush;if(S.cut)abort();}}
