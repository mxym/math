#include <bits/stdc++.h>
using namespace std;using U=unsigned; U B(int i){return 1u<<i;}int cnt(U m){return __builtin_popcount(m);}int pop(U&m){int i=__builtin_ctz(m);m&=m-1;return i;}
U a[18],pos,neg[4],bp[4],leaf=15<<14,corner=15<<10,Sfull=1023;int c[10],m[10],ic[4],o[4][4],ff[6],fids[]={3,5,9,6,10,12};
void e(int i,int j){a[i]|=B(j);a[j]|=B(i);}
int w0(int i){return i>=14?-2:(i>=10?0:((pos>>i&1)?1:-1));}
bool iso(int j,int bit){return j<10 && (m[j]>>bit&1) && (c[j]<0||c[j]==bit);}
int di(int i){return 4+2*w0(i)+cnt(a[i]&pos)-cnt(a[i]&Sfull)/2;}
int qn(int i,int bit){return 4*(1+int(bp[bit]>>i&1)-int(neg[bit]>>i&1))+cnt(a[i]&bp[bit]);}
struct Dat{vector<int>b,eq,h;vector<vector<pair<int,int>>>cols;vector<array<int,3>> tag;int row(int x,int e=1){if(x<0)throw 1;b.push_back(x);eq.push_back(e);return b.size()-1;}};
int Esize=0;
Dat make(){
 Dat X;struct Role{int c,m,req;};vector<Role>roles;
 for(int t=0;t<4;t++){if(ic[t])roles.push_back({t,15^B((t+2)%4),(int)ic[t]});for(int h=0;h<4;h++)if(o[t][h])roles.push_back({t,(int)B(h),o[t][h]});}
 int fr=51;for(int j=0;j<10;j++)if(c[j]<0)fr--;for(int j=0;j<6;j++)if(ff[j]){fr-=ff[j];roles.push_back({-1,fids[j],ff[j]});}if(fr)roles.push_back({-1,0,fr});
 int rr[30];for(int j=0;j<roles.size();j++)rr[j]=X.row(roles[j].req);
 int deg[18],dgI[18],nf[18][4],pn[18][18]{},dr[18],dy[10],tr[18][18][18];memset(tr,-1,sizeof tr);
 U YY=0,DD=0;for(int i=0;i<18;i++){int d=cnt(a[i]&Sfull);if(d==4)YY|=B(i);else if(d==2)DD|=B(i);else assert(d==0);}
 int bin[3]{};bin[0]=X.row(34-Esize/4+Esize-cnt((B(18)-1)^((YY|DD))));bin[1]=X.row(60+Esize/2-Esize-cnt(DD));bin[2]=X.row(5-Esize/4-cnt(YY));assert(X.b[bin[0]]+X.b[bin[1]]+X.b[bin[2]]==81);
 for(int i=0;i<18;i++){
  deg[i]=X.row(14-cnt(a[i]));dgI[i]=X.row(di(i)-cnt(a[i]&leaf));dr[i]=X.row(10+6*(i<10)-cnt(a[i]&Sfull)/2-cnt(a[i]&DD)-2*cnt(a[i]&YY));
  if(i<10)dy[i]=X.row(2-cnt(a[i]&Sfull)/2-cnt(a[i]&YY));
  for(int h=0;h<4;h++)nf[i][h]=X.row(qn(i,h)-cnt(a[i]&neg[h]));
  for(int j=0;j<i;j++)pn[i][j]=pn[j][i]=X.row(2-int(a[i]>>j&1)-cnt(a[i]&a[j]));
 }
 for(int i=0;i<18;i++)for(int j=0;j<i;j++)for(int k=0;k<j;k++)tr[i][j][k]=X.row(1-cnt(a[i]&a[j]&a[k]),0);

 int t=cnt(pos);U wing[4]{},wp[4]{};for(int i=0;i<10;i++)if(c[i]>=0){wing[c[i]]|=B(i);if(!m[i])wp[c[i]]|=B(i);}
 int cen=X.row(t==6?3:(t==5?1:0),0),miss[10];for(int i=0;i<10;i++)miss[i]=X.row(1,0);
 int balW[2]={X.row(0),X.row(0)},balF[3]={X.row(0),X.row(0),X.row(0)};
 int zs=X.row(Esize), zr[10],sym[10][10];for(int i=0;i<10;i++){zr[i]=X.row(1,(t==6&&Esize==8&&!(!m[i])));for(int j=0;j<i;j++)sym[i][j]=sym[j][i]=X.row(0);}
 // For each possible exact two-neighbor set of a nonisolated word vertex, use one variable with cap one.
 if(Esize)for(int i=0;i<10;i++)for(int h=0;h<10;h++)for(int k=0;k<h;k++){
  if(k==i||h==i)continue;U T=B(h)|B(k);bool ok=true;
  for(int j:{k,h})if((m[j]&m[i])&&(c[i]<0||c[j]<0||((m[i]&m[j])&(B(c[i])|B(c[j])))))ok=false;
  for(int g=0;g<4;g++)if(cnt(T&wing[g])+cnt(a[i]&a[10+g])+int(c[i]==g)>2)ok=false;
  if(!ok)continue;
  vector<pair<int,int>> v{{zs,1},{zr[i],1},{deg[i],2},{dgI[i],1-cnt(T&pos)},{dr[i],3},{dy[i],1},{pn[h][k],1}};
  if(c[i]>=0){int g=10+c[i];v.push_back({dr[g],1});v.push_back({tr[g][h][k],1});}
  for(int j:{h,k}){
   v.push_back({sym[i][j],i<j?1:-1});if(i<j)v.push_back({pn[i][j],1});
   if(c[j]>=0)v.push_back({pn[i][10+c[j]],1});
   for(int g=0;g<4;g++)if(m[j]>>g&1)v.push_back({nf[i][g],1});
  }
  X.h.push_back(1);X.tag.push_back({(int)T,-2,i});X.cols.push_back(v);
 }
 for(U L=0;L<=1023;L++){int sz=cnt(L);if(sz!=0&&sz!=2&&sz!=4)continue;
  for(int t=0;t<roles.size();t++){auto [r,mask,cap]=roles[t];int w=(r>=0)-cnt(mask),np=cnt(L&pos),d=4+2*w+np-sz/2;
   if(d<0||d>14)continue;
   if(Esize==8 && t==6 && ((sz==4 && w!=-2)||(sz==0 && w==-2)))continue;
   int balance=-1,sgn=0;
   if(w==-2){
    if(r>=0){if(d>min(1,ic[(r+2)%4])||(d>0 && !(L&wp[r])))continue;balance=balW[r%2];sgn=r<2?1:-1;}
    else {int k=min(mask,15^mask),idx=k==3?0:k==5?1:2;int op=0;for(int j=0;j<6;j++)if(fids[j]==(15^mask))op=ff[j];if(d>op)continue;balance=balF[idx];sgn=(mask==k?1:-1);}
   }
   for(int le=0;le<16;le++){if(le&&w!=0)continue;
    if(r>=0&&le){if(cnt(le)!=1)continue;int el=__builtin_ctz(le),er=(el+1)%4;if(el==r||er==r||mask!=B((r+el)%2?el:er))continue;}
    U V=L|(le<<14)|(r<0?0u:B(r+10));if(cnt(V&leaf)>d||cnt(V&~leaf)>14-d)continue;
    if(cnt(V&DD)+2*cnt(V&YY)>10-sz/2)continue;
    bool ok=true;
    for(int i=0;i<18;i++)if(cnt(V&a[i])+int(V>>i&1)>2)ok=false;
    for(int g=0;g<4;g++){int need=4*(1-int(mask>>g&1))+cnt(V&bp[g]);if(cnt(V&neg[g])>need||cnt(V&~neg[g])>14-need)ok=false;if(mask>>g&1){if((r<0||r==g)&&(V&neg[g]))ok=false;for(U x=L;x;){if(iso(pop(x),g))ok=false;}}}
    if(!ok)continue;vector<pair<int,int>> pis{{rr[t],1},{bin[sz/2],1}};int ub=cap;
    for(U it=V;it;){int i=pop(it);pis.push_back({deg[i],1});if(w==-2)pis.push_back({dgI[i],1});if(sz)pis.push_back({dr[i],sz/2});
      if(i<10 && sz==4)pis.push_back({dy[i],1});for(int g=0;g<4;g++)if(mask>>g&1)pis.push_back({nf[i][g],1});
      for(U jt=it;jt;){int j=pop(jt);pis.push_back({pn[j][i],1});for(U kt=jt;kt;){int k=pop(kt);pis.push_back({tr[k][j][i],1});}}}
    for(auto [j,v]:pis){int extra=0;for(int x=0;x<10;x++)if(Esize&&j==dgI[x])extra=1;ub=min(ub,(X.b[j]+extra)/v);}
    if(w==-2 && d==2){pis.push_back({cen,1});if(t==6)for(int j=0;j<10;j++)if((pos>>j&1)&&!(L>>j&1))pis.push_back({miss[j],1});}
    if(balance>=0&&d)pis.push_back({balance,sgn*d});
    if(ub){X.cols.push_back(pis);X.h.push_back(ub);X.tag.push_back({int(V),r,mask});}
   }
  }
 }
 return X;
}
void init(){fill(a,a+18,0);pos=0;for(int h=0;h<4;h++){neg[h]=leaf|B(10+(h+2)%4);bp[h]=B(10+(h+1)%4)|B(10+(h+3)%4);e(10+h,10+(h+1)%4);e(10+h,14+h);e(10+(h+1)%4,14+h);}
 for(int i=0;i<10;i++){if(c[i]>=0)e(i,10+c[i]);if(!m[i])pos|=B(i);for(int h=0;h<4;h++)if(m[i]>>h&1)neg[h]|=B(i);}
}
struct SU{
 int off=0;Dat &D;using F=array<int,25>;vector<F> features,lo,hi;vector<int> rid,mask,iso,h;vector<U> V;vector<pair<int,int>>roles;vector<int>caps;
 F fmax;
 SU(Dat &x):D(x){
  while(off<(int)x.h.size() && x.tag[off][1]<-1)off++;
  map<pair<int,int>,int>R;for(int k=off;k<x.h.size();k++){int r=x.tag[k][1],s=x.tag[k][2];R[{r,s}]=0;}
  for(auto &z:R){z.second=roles.size();roles.push_back(z.first);auto [r,s]=z.first;int n=0;
   if(r<0){if(!s){n=51;for(int i=0;i<10;i++)n-=(c[i]<0);for(auto v:ff)n-=v;}else{for(int i=0;i<6;i++)if(fids[i]==s)n=ff[i];}}
   else n=cnt(s)==3?ic[r]:o[r][__builtin_ctz(s)];caps.push_back(n);
  }
  fmax.fill(1);fmax[2]=2;
  for(int k=off;k<x.h.size();k++){
   auto [v,r,s]=x.tag[k];assert(r>=-1);V.push_back(v);rid.push_back(R.at({r,s}));mask.push_back(s);iso.push_back(r<0?s:s&B(r));h.push_back(x.h[k]);
   F f{},q{};int w=(r>=0)-cnt(s),tau=cnt(v&1023)/2;
   f[0]=1;f[1]=w==-2;f[2]=tau;q[0]=14-cnt(v);q[1]=4+2*w+cnt(v&pos)-tau-cnt(v&leaf);q[2]=10-tau;
   for(int g=0;g<4;g++){f[3+g]=(s>>g)&1;q[3+g]=4*(1-f[3+g])+cnt(v&bp[g])-cnt(v&neg[g]);}
   for(int i=0;i<18;i++){f[7+i]=v>>i&1;q[7+i]=2-f[7+i]-cnt(v&a[i]);q[2]-=f[7+i]*(cnt(a[i]&1023)/2);}
   F l=q;if(Esize){l[2]=max(0,l[2]-min(2*tau,Esize));for(int i=0;i<10;i++)l[7+i]=max(0,l[7+i]-min(2,2*tau-f[7+i]));}
   features.push_back(f);lo.push_back(l);hi.push_back(q);for(auto k:l)assert(k>=0);
  }
 }
 bool consume(int j,const F&f){for(int p=0;p<25;p++)if(f[p]>hi[j][p]||fmax[p]-f[p]>hi[j][0]*fmax[p]-lo[j][p])return false;return true;}
 long long eliminate(int j,int code,const vector<pair<int,int>>& y){
  assert(h.at(j)>0);int M=h.size();vector<int>possible(caps.size(),0);vector<int>eligible;F mx{};
  for(int k=0;k<M;k++){
   int cap=h[k]-(k==j);if(cap<=0)continue;int g=cnt(V[j]&V[k]);if(g>2)continue;possible[rid[k]]+=cap;
   if(g>1||(iso[j]&mask[k])||(iso[k]&mask[j])||!consume(j,features[k])||!consume(k,features[j]))continue;
   eligible.push_back(k);for(int t=0;t<25;t++)mx[t]+=cap*features[k][t];
  }
  if(code==-2){bool ok=false;for(int r=0;r<roles.size();r++)ok|=possible[r]<caps[r]-(r==rid[j]);assert(ok);h[j]=0;return 0;}
  if(code==-3){bool ok=false;for(int u=0;u<25;u++)ok|=mx[u]<lo[j][u];assert(ok);h[j]=0;return 0;}
  assert(code==0||code==1);vector<int>rhs,eq,cidx,sgn;
  if(code==1){
   vector<long long>z(25+roles.size());long long L=0,U=0;
   for(auto [r,v]:y){assert(r>=0&&r<(int)z.size()&&!z[r]);z[r]=v;if(r<25)L+=(long long)v*(v>0?lo[j][r]:hi[j][r]);else{assert(v<=0);L+=(long long)v*(caps[r-25]-(rid[j]==r-25));}}
   for(int k:eligible){long long v=z[25+rid[k]];for(int p=0;p<25;p++)v+=z[p]*features[k][p];U+=(h[k]-(k==j))*max(0LL,v);}assert(L>U);h[j]=0;return L-U;
  }

  auto add=[&](int i,int v,int b,bool e){rhs.push_back(b);eq.push_back(e);cidx.push_back(i);sgn.push_back(v);};
  for(int i=0;i<25;i++)if(lo[j][i]==hi[j][i])add(i,1,hi[j][i],true);
  for(int i=0;i<25;i++)if(lo[j][i]!=hi[j][i])add(i,1,hi[j][i],false);
  for(int i=0;i<25;i++)if(lo[j][i]!=hi[j][i])add(i,-1,-lo[j][i],false);
  for(int r=0;r<roles.size();r++)add(r+25,1,caps[r]-(r==rid[j]),false);
  vector<long long>p(25+roles.size(),0);long long L=0,upper=0;
  for(auto [r,w]:y){assert(r>=0&&r<rhs.size()&&(eq[r]||w<=0));p[cidx[r]]+=(long long)w*sgn[r];L+=(long long)w*rhs[r];}
  for(int k:eligible){long long v=p[25+rid[k]];for(int u=0;u<25;u++)v+=p[u]*features[k][u];upper+=(h[k]-(k==j))*max(0LL,v);}
  assert(L>upper);h[j]=0;return L-upper;
 }
};


int main(int ac,char**av){using LL=long long;assert(ac==2);ifstream pf(av[1]);int N,ng;pf>>N>>ng;assert(N==430);vector<vector<pair<int,int>>>prices(ng);
 for(auto &v:prices){int n;pf>>n;for(int i=0;i<n;i++){int u,w;pf>>u>>w;v.push_back({u,w});}}
 LL minGap=LLONG_MAX,ncols=0,work=0;int primary=0,extended=0,direct=0,conditional=0,cheap=0;
 for(int z=0;z<N;z++){int jparent,mode,kidx;pf>>jparent>>mode>>kidx;assert(pf);
  assert(jparent==z);for(int i=0;i<10;i++)cin>>c[i]>>m[i];for(int i=0;i<4;i++){cin>>ic[i];for(int&x:o[i])cin>>x;}for(int&x:ff)cin>>x;cin>>Esize;assert(Esize==4&&!cin.fail());init();assert(cnt(pos)==6);
  try{auto X=make();ncols+=X.cols.size();vector<pair<int,int>>final;
   if(mode==0){primary++;final=prices.at(kidx);}
   else{assert(mode==1&&kidx>0);extended++;SU su(X);vector<vector<pair<int,int>>> bank;
    for(int t=0;t<kidx;t++){int j,kind,n;pf>>j>>kind>>n;vector<pair<int,int>> yy;
     if(kind==2){assert(n>=0&&n<bank.size());yy=bank[n];kind=1;}else for(int h=0;h<n;h++){int q,v;pf>>q>>v;yy.push_back({q,v});}
     if(j<0){assert(j==-1&&t+1==kidx&&kind==0);final=yy;continue;}assert(t+1<kidx);
     if(kind==3){bank.push_back(yy);kind=1;}LL g=su.eliminate(j,kind,yy);work+=su.h.size();if(g){minGap=min(minGap,g);conditional++;}else cheap++;
    }
    for(int j=su.off;j<X.h.size();j++)X.h[j]=su.h[j-su.off];
   }
   vector<LL>y(X.b.size());LL L=0,R=0;for(auto[r,w]:final){assert(r>=0&&r<X.b.size()&&!y[r]&&(X.eq[r]||w<=0));y[r]=w;L+=y[r]*X.b[r];}for(int j=0;j<X.cols.size();j++){LL v=0;for(auto[r,p]:X.cols[j])v+=p*y[r];R+=max(0LL,v)*X.h[j];}assert(L>R);minGap=min(minGap,L-R);
  }catch(int){assert(mode==-1);direct++;}
 }
 string tail;assert(!(pf>>tail));assert(!(cin>>tail));
 cout<<"PASS "<<N<<" four-edge domains, "<<primary<<" primary, "<<direct<<" direct, "<<extended<<" extended, "<<ng<<" primary prices; "<<conditional<<" conditional prices + "<<cheap<<" direct deletions; "<<ncols<<" aggregate columns; "<<work<<" candidate partners examined, min strict gap "<<minGap<<endl;
}
