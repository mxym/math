#include "front.inc"
int order4[4];long long tf[12];
U packRows[12],fset[9];
int mate[4][4];
int hit(const Pack&q,int v){int r=0;for(auto m:q.r)r+=int(m>>v&1);return r;}
int take[4];
struct Cell {int sz,ids[28];};
struct R5 {int n; int s[243];};
U FM[243];int nf,cd[243][10],dex[15][15],cost[90],lhs[90],rhs[90];
struct Vec{U v[4];void set(int i){v[i>>6]|=bit(i&63);}int pop()const{return pc(v[0])+pc(v[1])+pc(v[2])+pc(v[3]);}void cut(const Vec&w){for(int i=0;i<4;i++)v[i]&=~w.v[i];}};
Vec inc[90],conf[243],all;
void initFM(){
 for(int i=0;i<90;i++)inc[i]={};nf=0;int c=0;
 for(int a=0;a<15;a++)for(int b=a/3*3+3;b<15;b++){
  dex[a][b]=dex[b][a]=c;lhs[c]=a;rhs[c]=b;c++;
 }
 assert(c==90);all={};
 for(int mask=0;mask<243;mask++){
  U m=0;
  for(int a=0,u=mask;a<5;a++,u/=3)m|=bit(3*a+u%3);
  if(!possible(m))continue;
  int j=0;for(U z=m;z;z&=z-1)for(U p=z&(z-1);p;p&=p-1){int v=dex[low(z)][low(p)];cd[nf][j++]=v;inc[v].set(nf);}
  all.set(nf);FM[nf++]=m;
 }
 for(int i=0;i<nf;i++){conf[i]={};for(int j=0;j<nf;j++)if(pc(FM[i]&FM[j])>=3)conf[i].set(j);}
}
using B=__uint128_t;
inline B one(int t){return B(1)<<t;}
int lowB(B x){if(U(x))return low(U(x));return low(x>>64)+64;}
int num(B x){return pc(U(x))+pc(x>>64);}
long long successful=0,seen66=0;
bool close66(U *M){
  ++seen66;
  B C[34]{},must[66]{},can[66]{};
  int debt[66][34];
  for(int x=0;x<66;x++){
     C[33]|=one(x);
     debt[x][33]=14-pc(M[x]);
     for(int j=0;j<33;j++){
       int d=int((M[x]>>j)&1);
       if(d)C[j]|=one(x);
       debt[x][j]=2-d-pc(G[j]&M[x]);
       if(debt[x][j]<0)return false;
     }
     for(int y=0;y<x;y++){
       int t=pc(M[x]&M[y]);if(t>2)return false;
       if(t<2){can[x]|=one(y);can[y]|=one(x);}
     }
  }
  for(int j=0;j<33;j++){
    assert(num(C[j])+pc(G[j])==14);
    for(int k=0;k<j;k++)assert(num(C[j]&C[k])+pc(G[j]&G[k])+edge(j,k)==2);
  }
  for(;;){
    bool change=false;
    for(int x=0;x<66;x++){
      for(int k=0;k<34;k++){
        int need=debt[x][k],a=num(must[x]&C[k]),b=num(can[x]&C[k]);
        if(need<a||need>b)return false;
        if(a==b)continue;
        B z=can[x]&C[k]&~must[x];
        if(a==need){change=true;can[x]&=~z;for(;z;z&=z-1)can[lowB(z)]&=~one(x);}
        else if(b==need){change=true;must[x]|=z;for(;z;z&=z-1)must[lowB(z)]|=one(x);}
      }
    }
    if(!change)break;
  }
  successful++;
  return true;
}
bool complete66(int k);
bool dfs(int left,Vec vals){
 tf[7]++;
 if(!left){tf[8]++;return complete66(0);}
 int best=999,bi=-1; 
 for(int i=0;i<90;i++)if(cost[i]){
  int cnt=0;
  for(int h=0;h<4;h++)cnt+=pc(inc[i].v[h]&vals.v[h]);
  if(cnt<cost[i])return false;
  if(cnt<best){best=cnt;bi=i;if(cnt==1)break;}
 }
 assert(bi>=0);
 for(int u=0;u<4;u++)for(U z=inc[bi].v[u]&vals.v[u];z;z&=z-1){
  int j=u*64+low(z);vals.v[u]^=bit(low(z));
  Vec now=vals;now.cut(conf[j]);
  fset[left-1]=FM[j];
  for(int v:cd[j])if(!--cost[v])now.cut(inc[v]);
  if(dfs(left-1,now))return true;
  for(int v:cd[j])++cost[v];
 }
 return false;
}
struct Domain {
 int i,n,cls[4],space[4][4][3][3],count;U picked[9];
 struct Cand{int v[4]; U m; };
 vector<Cand> rows[9];
 bool init(int k){
   i=k; n=1; cls[0]=k;
   for(int j=0;j<6;j++)if(dmask[ts[j].e]&(1<<k))cls[n++]=5+j;
   assert(n>=2&&n<=4);
   for(auto &r:rows)r.clear();
   for(int x=0;x<n;x++)for(int y=x+1;y<n;y++){
     int t=0;
     for(int a=0;a<3;a++)for(int b=0;b<3;b++)t+=(space[x][y][a][b]=av[3*cls[x]+a][3*cls[y]+b]);
     assert(t==9);
   }
   for(int j=0;j<(n==2?9:n==3?27:81);j++){
     Cand c{};bool ok=true;int u=j;
     for(int a=0;a<n;a++){
       c.v[a]=u%3; u/=3; c.m|=bit(3*cls[a]+c.v[a]);
       for(int b=0;b<a;b++)if(!space[b][a][c.v[b]][c.v[a]])ok=false;
     }
     if(!ok||!possible(c.m))continue;
     for(U g:packRows)if(pc(g&c.m)>2){ok=false;break;}
     if(ok)rows[c.v[0]*3+c.v[1]].push_back(c);
   }
   return rec(0,0,0);
 }
 bool rec(int left,int curr,int start){
   if(left==9)return complete66(i+1);
   while(curr<9&&!space[0][1][curr/3][curr%3])curr++,start=0;
   assert(curr<9);
   for(int a=start;a<(int)rows[curr].size();a++){
     auto&c=rows[curr][a];bool ok=true;
     for(int j=0;j<left;j++)if(pc(picked[j]&c.m)>2){ok=false;break;}
     if(!ok)continue;
     for(int x=0;x<n;x++)for(int y=x+1;y<n;y++)if(--space[x][y][c.v[x]][c.v[y]]<0)ok=false;
     picked[left]=c.m;
     if(ok&&rec(left+1,curr,a+(n>2)))return true;
     for(int x=0;x<n;x++)for(int y=x+1;y<n;y++)space[x][y][c.v[x]][c.v[y]]++;
   }
   return false;
 }
} d1[5];
bool complete66(int k){
 if(k<5)return d1[k].init(k);
 U M[66];int nrow=0;
 for(U a:packRows)M[nrow++]=a;
 for(U a:fset)M[nrow++]=a;
 for(auto &d:d1)for(auto x:d.picked)M[nrow++]=x;
 assert(nrow==66);
 return close66(M);
}

bool f9(){
 Vec choice=all;
 // balance across all anchor pairs
 for(int i=0;i<15;i++){
  int n=-1;
  for(int j=0;j<15;j+=3)if(i/3!=j/3){
    int k=av[i][j]+av[i][j+1]+av[i][j+2];
    if(n<0)n=k;else if(k!=n)return false;
  }
 }
 tf[5]++;
 for(int j=0;j<90;j++)if(!(cost[j]=av[lhs[j]][rhs[j]]))choice.cut(inc[j]);
 for(int u=0;u<4;u++)for(U z=choice.v[u];z;z&=z-1){
  int j=u*64+low(z);
  for(U y:packRows)if(pc(y&FM[j])>=3){choice.v[u]^=bit(low(z));break;}
 }
 if(choice.pop()<9)return false;
 tf[6]++;
 return dfs(9,choice);
}
bool pack(int t){
 tf[t]++;
 if(t==4)return f9();
 int k=order4[t];int idx=-1;
 for(auto&c:opts2[k]){
  idx++;bool ok=true;
  for(int h=0;h<t;h++){
   int l=order4[h],m=mate[k][l];
   if(m<0)continue;
   for(int v=3*m;v<3*m+3;v++)if(hit(c,v)!=hit(opts2[l][take[l]],v)){ok=false;break;}
  }
  if(!ok)continue;
  for(U a:c.r){
   for(int j=0;j<3*t;j++)if(pc(a&packRows[j])>2){ok=false;break;}
   if(!ok)break;
  }
  if(!ok)continue;
  for(U a:c.r)for(U z=a;z;z&=z-1)for(U p=z&(z-1);p;p&=p-1){
   int i=low(z),j=low(p);ok&=--av[i][j]>=0;av[j][i]--;
  }
  if(ok){
   for(int j=0;j<3;j++)packRows[3*t+j]=c.r[j];
   take[k]=idx;
   if(pack(t+1))return true;
  }
  for(U a:c.r)for(U z=a;z;z&=z-1)for(U p=z&(z-1);p;p&=p-1){
   int i=low(z),j=low(p);av[i][j]++;av[j][i]++;
  }
 }
 return false;
}
int main(int argc,char**argv){
 setup(atoi(argv[1]));string s;int n=0,h=0;
 for(int i=0;i<4;i++)for(int j=0;j<4;j++)mate[i][j]=(dmask[dd[i]]&dmask[dd[j]])?-1:low(31^dmask[dd[i]]^dmask[dd[j]]);
 while(cin>>s){
  parse(s);n++;
  for(int k=0;k<4;k++){build(k);order4[k]=k;}
  sort(order4,order4+4,[](int a,int b){return opts2[a].size()<opts2[b].size();});
  initFM();
  if(pack(0)){
   h++;cout<<s<<" "<<nf;for(auto a:packRows)cout<<" "<<a;for(auto a:fset)cout<<" "<<a;for(auto&d:d1)for(auto x:d.picked)cout<<" "<<x;cout<<endl;
  }
  {
   cerr<<s<<" evaluated "<<seen66<<" hit="<<successful<<" "<<n<<" hits="<<h<<"\t";for(auto k:tf)cerr<<k<<" ";cerr<<endl;
  }
  
 }
}
