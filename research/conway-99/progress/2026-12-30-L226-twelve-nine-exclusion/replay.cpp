#include <bits/stdc++.h>
using namespace std;using U=unsigned; U B(int i){return 1u<<i;}int cnt(U m){return __builtin_popcount(m);}int pop(U&m){int i=__builtin_ctz(m);m&=m-1;return i;}
U a[20],pos,neg[4],bp[4],leaf=15<<16,corner=15<<12,Sfull=4095;int c[12],m[12],ic[4],o[4][4],ff[6],fids[]={3,5,9,6,10,12};
void e(int i,int j){a[i]|=B(j);a[j]|=B(i);}
int w0(int i){return i>=16?-2:(i>=12?0:((pos>>i&1)?1:-1));}
bool iso(int j,int bit){return j<12 && (m[j]>>bit&1) && (c[j]<0||c[j]==bit);}
int di(int i){return 4+2*w0(i)+cnt(a[i]&pos)-cnt(a[i]&Sfull)/2;}
int qn(int i,int bit){return 4*(1+int(bp[bit]>>i&1)-int(neg[bit]>>i&1))+cnt(a[i]&bp[bit]);}
struct Dat{vector<int>b,eq,h;vector<vector<pair<int,int>>>cols;vector<array<int,3>> tag;int row(int x,int e=1){if(x<0)throw 1;b.push_back(x);eq.push_back(e);return b.size()-1;}};
int Esize=0,b6num=0;
Dat make(){
 Dat X;struct Role{int c,m,req;};vector<Role>roles;
 for(int t=0;t<4;t++){if(ic[t])roles.push_back({t,15^B((t+2)%4),(int)ic[t]});for(int h=0;h<4;h++)if(o[t][h])roles.push_back({t,(int)B(h),o[t][h]});}
 int fr=51;for(int j=0;j<12;j++)if(c[j]<0)fr--;for(int j=0;j<6;j++)if(ff[j]){fr-=ff[j];roles.push_back({-1,fids[j],ff[j]});}if(fr)roles.push_back({-1,0,fr});
 int rr[30];for(int j=0;j<roles.size();j++)rr[j]=X.row(roles[j].req);
 int deg[20],dgI[20],nf[20][4],pn[20][20]{},dr[20],dy[12],tr[20][20][20];memset(tr,-1,sizeof tr);
 U TT=0,YY=0,DD=0;for(int i=0;i<20;i++){int d=cnt(a[i]&Sfull);if(d==6)TT|=B(i);else if(d==4)YY|=B(i);else if(d==2)DD|=B(i);else assert(d==0);}
 int bin[4]{};bin[0]=X.row(27-Esize/4-b6num+Esize-cnt((B(20)-1)^(YY|DD|TT)));bin[1]=X.row(60+Esize/2+3*b6num-Esize-cnt(DD));bin[2]=X.row(12-Esize/4-3*b6num-cnt(YY));bin[3]=X.row(b6num-cnt(TT));assert(X.b[bin[0]]+X.b[bin[1]]+X.b[bin[2]]+X.b[bin[3]]==79);
 for(int i=0;i<20;i++){
  deg[i]=X.row(14-cnt(a[i]));dgI[i]=X.row(di(i)-cnt(a[i]&leaf));dr[i]=X.row(12+6*(i<12)-cnt(a[i]&Sfull)/2-cnt(a[i]&DD)-2*cnt(a[i]&YY)-3*cnt(a[i]&TT));
  if(i<12)dy[i]=X.row(4-cnt(a[i]&Sfull)/2-cnt(a[i]&YY)-2*cnt(a[i]&TT));
  for(int h=0;h<4;h++)nf[i][h]=X.row(qn(i,h)-cnt(a[i]&neg[h]));
  for(int j=0;j<i;j++)pn[i][j]=pn[j][i]=X.row(2-int(a[i]>>j&1)-cnt(a[i]&a[j]));
 }
 for(int i=0;i<20;i++)for(int j=0;j<i;j++)for(int k=0;k<j;k++)tr[i][j][k]=X.row(1-cnt(a[i]&a[j]&a[k]),0);

 int t=cnt(pos);U wing[4]{},wp[4]{};for(int i=0;i<12;i++)if(c[i]>=0){wing[c[i]]|=B(i);if(!m[i])wp[c[i]]|=B(i);}
 assert(t==9);
 int balW[2]={X.row(0),X.row(0)},balF[3]={X.row(0),X.row(0),X.row(0)};
 int zs=X.row(Esize), zr[12],sym[12][12];for(int i=0;i<12;i++){zr[i]=X.row(1,false);for(int j=0;j<i;j++)sym[i][j]=sym[j][i]=X.row(0);}
 // For each possible exact two-neighbor set of a nonisolated word vertex, use one variable with cap one.
 if(Esize)for(int i=0;i<12;i++)for(int h=0;h<12;h++)for(int k=0;k<h;k++){
  if(k==i||h==i)continue;U T=B(h)|B(k);bool ok=true;
  for(int j:{k,h})if((m[j]&m[i])&&(c[i]<0||c[j]<0||((m[i]&m[j])&(B(c[i])|B(c[j])))))ok=false;
  for(int g=0;g<4;g++)if(cnt(T&wing[g])+cnt(a[i]&a[12+g])+int(c[i]==g)>2)ok=false;
  if(!ok)continue;
  vector<pair<int,int>> v{{zs,1},{zr[i],1},{deg[i],2},{dgI[i],1-cnt(T&pos)},{dr[i],3},{dy[i],1},{pn[h][k],1}};
  if(c[i]>=0){int g=12+c[i];v.push_back({dr[g],1});v.push_back({tr[g][h][k],1});}
  for(int j:{h,k}){
   v.push_back({sym[i][j],i<j?1:-1});if(i<j)v.push_back({pn[i][j],1});
   if(c[j]>=0)v.push_back({pn[i][12+c[j]],1});
   for(int g=0;g<4;g++)if(m[j]>>g&1)v.push_back({nf[i][g],1});
  }
  X.h.push_back(1);X.tag.push_back({(int)T,-2,i});X.cols.push_back(v);
 }
 for(U L=0;L<=4095;L++){int sz=cnt(L);if(sz!=0&&sz!=2&&sz!=4&&sz!=6)continue;
  for(int t=0;t<roles.size();t++){auto [r,mask,cap]=roles[t];int w=(r>=0)-cnt(mask),np=cnt(L&pos),d=4+2*w+np-sz/2;
   if(d<0||d>14)continue;
   
   int balance=-1,sgn=0;
   if(w==-2){
    if(r>=0){if(d>min(1,ic[(r+2)%4])||(d>0 && !(L&wp[r])))continue;balance=balW[r%2];sgn=r<2?1:-1;}
    else {int k=min(mask,15^mask),idx=k==3?0:k==5?1:2;int op=0;for(int j=0;j<6;j++)if(fids[j]==(15^mask))op=ff[j];if(d>op)continue;balance=balF[idx];sgn=(mask==k?1:-1);}
   }
   for(int le=0;le<16;le++){if(le&&w!=0)continue;
    if(r>=0&&le){if(cnt(le)!=1)continue;int el=__builtin_ctz(le),er=(el+1)%4;if(el==r||er==r||mask!=B((r+el)%2?el:er))continue;}
    U V=L|(le<<16)|(r<0?0u:B(r+12));if(cnt(V&leaf)>d||cnt(V&~leaf)>14-d)continue;
    if(cnt(V&DD)+2*cnt(V&YY)+3*cnt(V&TT)>12-sz/2)continue;
    bool ok=true;
    for(int i=0;i<20;i++)if(cnt(V&a[i])+int(V>>i&1)>2)ok=false;
    for(int g=0;g<4;g++){int need=4*(1-int(mask>>g&1))+cnt(V&bp[g]);if(cnt(V&neg[g])>need||cnt(V&~neg[g])>14-need)ok=false;if(mask>>g&1){if((r<0||r==g)&&(V&neg[g]))ok=false;for(U x=L;x;){if(iso(pop(x),g))ok=false;}}}
    if(!ok)continue;vector<pair<int,int>> pis{{rr[t],1},{bin[sz/2],1}};int ub=cap;
    for(U it=V;it;){int i=pop(it);pis.push_back({deg[i],1});if(w==-2)pis.push_back({dgI[i],1});if(sz)pis.push_back({dr[i],sz/2});
      if(i<12 && sz>=4)pis.push_back({dy[i],sz/2-1});for(int g=0;g<4;g++)if(mask>>g&1)pis.push_back({nf[i][g],1});
      for(U jt=it;jt;){int j=pop(jt);pis.push_back({pn[j][i],1});for(U kt=jt;kt;){int k=pop(kt);pis.push_back({tr[k][j][i],1});}}}
    for(auto [j,v]:pis){int extra=0;for(int x=0;x<12;x++)if(Esize&&j==dgI[x])extra=1;ub=min(ub,(X.b[j]+extra)/v);}
    
    if(balance>=0&&d)pis.push_back({balance,sgn*d});
    if(ub){X.cols.push_back(pis);X.h.push_back(ub);X.tag.push_back({int(V),r,mask});}
   }
  }
 }
 return X;
}
void init(){fill(a,a+20,0);pos=0;for(int h=0;h<4;h++){neg[h]=leaf|B(12+(h+2)%4);bp[h]=B(12+(h+1)%4)|B(12+(h+3)%4);e(12+h,12+(h+1)%4);e(12+h,16+h);e(12+(h+1)%4,16+h);}
 for(int i=0;i<12;i++){if(c[i]>=0)e(i,12+c[i]);if(!m[i])pos|=B(i);for(int h=0;h<4;h++)if(m[i]>>h&1)neg[h]|=B(i);}
}

int main(int ac,char**av){using L=long long;assert(ac==2);ifstream f(av[1]);int N,G;f>>N>>G;assert(N==456);vector<vector<pair<int,int>>>bank(G);
 for(auto&z:bank){int n;f>>n;for(int i=0;i<n;i++){int k,v;f>>k>>v;z.push_back({k,v});}}
 L ncol=0,gap=LLONG_MAX,maxc=0,side=0;int nd=0,used=0;int p0,k;f>>p0>>k;
 for(int j=0;j<456;j++){for(int i=0;i<12;i++)cin>>c[i]>>m[i];for(int h=0;h<4;h++){cin>>ic[h];for(int&v:o[h])cin>>v;}for(int&x:ff)cin>>x;cin>>Esize>>b6num;assert(cin&&Esize==4*((j/4)%2)&&b6num==j%4);if(p0!=j)continue;
 init();assert(cnt(pos)==9);try{auto X=make();assert(k>=0);vector<L>y(X.b.size());L lhs=0,rhs=0;for(auto [r,v]:bank.at(k)){assert(v&&r>=0 && r<y.size()&&!y[r]&&(X.eq[r]||v<=0));y[r]=v;maxc=max(maxc,abs(L(v)));lhs+=L(v)*X.b[r];}
 for(int h=0;h<X.cols.size();h++){L w=0;for(auto [r,v]:X.cols[h])w+=y[r]*v;rhs+=max(0LL,w)*X.h[h];}
 assert(lhs>rhs);ncol+=X.cols.size();gap=min(gap,lhs-rhs);side=max({side,abs(lhs),rhs});
 }catch(int){assert(k==-1);nd++;}used++;if(used<N){f>>p0>>k;assert(f&&p0>j);}else p0=-1;}
 string extra;assert(used==N&&!(cin>>extra)&&!(f>>extra));cout<<"PASS "<<N<<" domain cells, "<<nd<<" direct, "<<G<<" prices, "<<ncol<<" columns, min integer gap "<<gap<<", max coefficient "<<maxc<<", max side "<<side<<endl;
}
