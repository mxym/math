#include <bits/stdc++.h>
using namespace std;static_assert(sizeof(unsigned long)>=8);using L=uint64_t;int pc(L x){return __builtin_popcountll(x);}L bit(int i){return 1UL<<i;}L E[36],bk[35],ybit=1UL<<21,vbit=1UL<<34;
double U[36][36],Y[36],base[36],inv[36][36];int W[36][36];L hp[2];struct F{L m;double pr[36];};vector<F> fs;long cnt[8];vector<L> subs[36][10][4];bool strict=false;int opt;
bool fits(L m){for(L p=m;p;p&=p-1)if(bk[__builtin_ctzll(p)]&m)return false;for(int i=0;i<35;i++)if(pc(E[i]&m)+((m>>i)&1)>2)return false;return true;}
bool pre(L m){for(L p=m;p;p&=p-1)if(bk[__builtin_ctzll(p)]&m)return false;return true;}
void invinit(){memset(U,0,sizeof U);for(int j=0;j<36;j++)for(int i=0;i<=j;i++){double h=W[i][j]+(i==j?1e-7:0.);for(int k=0;k<i;k++)h-=U[k][i]*U[k][j];if(i==j){if(h<0){cerr<<"bad base"<<endl;exit(2);}U[i][j]=sqrt(h);}else U[i][j]=h/U[i][i];}
 for(int j=0;j<36;j++){double b=j==35?-8:1;for(int k=0;k<j;k++)b-=U[k][j]*base[k];base[j]=b/U[j][j];for(int x=0;x<35;x++){double v=j==x?-9:0;for(int i=x;i<j;i++)v-=U[i][j]*inv[x][i];inv[x][j]=v/U[j][j];}}}
long certsingle=0,certcombo=0,fallback=0;
bool certificate(const F*const col[],const int partner[],const double yc[],int n){
 double u[40]{},temp[36]{};for(int j=0;j<n;j++){u[36+j]=yc[j];for(int k=0;k<36;k++)temp[k]+=yc[j]*col[j]->pr[k];}
 for(int i=35;i>=0;i--){double v=temp[i];for(int j=i+1;j<36;j++)v+=U[i][j]*u[j];u[i]=-v/U[i][i];}double ma=1;for(int j=0;j<36+n;j++)ma=max(ma,abs(u[j]));
 for(long long sc:{100LL,10000LL,1000000LL,100000000LL,10000000000LL}){long long c[40];for(int j=0;j<36+n;j++)c[j]=llround(u[j]/ma*sc);__int128 q=0;
 for(int i=0;i<36;i++)if(c[i]){long long r=c[i]*W[i][i];for(int j=0;j<i;j++)r+=2*c[j]*W[i][j];q+=(__int128)r*c[i];}
 for(int j=0;j<n;j++)if(c[36+j]){long long v=28*c[36+j];for(int k=0;k<36;k++)v+=2*c[k]*(k==35?-8:1-9*int(col[j]->m>>k&1));for(int k=0;k<j;k++)v+=2*c[36+k]*(1-9*(partner[j]==k));q+=(__int128)v*c[36+j];}
 if(q<0){if(n==1)certsingle++;else certcombo++;return true;}}fallback++;return false;}
void make(L m){if(!fits(m)||pc(m&hp[0])>1||pc(m&hp[1])>1)return;cnt[0]++;F v;v.m=m;copy(base,base+36,v.pr);for(L l=m;l;l&=l-1){int i=__builtin_ctzll(l);for(int k=i;k<36;k++)v.pr[k]+=inv[i][k];}double q=inner_product(v.pr,v.pr+36,v.pr,0.);if(q>=28.000001){const F* cc[]={&v};int pp[]={-1};double yy[]={1};if(certificate(cc,pp,yy,1))return;}fs.push_back(v);cnt[1]++;}
bool checkset(){int z=0;for(auto F:fs)z+=bool(F.m&ybit);if(z<2)return false;z=0;for(auto F:fs)z+=bool(F.m&vbit);if(z<2)return false;int n=fs.size();
 for(int a=0;a<n;a++)for(int b=0;b<a;b++){L ab=fs[a].m&fs[b].m;if(pc(ab)>1)continue;
 for(int c=0;c<b;c++){auto A=fs[a].m,B=fs[b].m,C=fs[c].m;if(ab&C||pc(A&C)>1||pc(B&C)>1)continue;
 for(int d=0;d<c;d++){L D=fs[d].m,cm[4]={A,B,C,D};if(((ab|(A&C)|(B&C))&D)||pc(A&D)>1||pc(B&D)>1||pc(C&D)>1)continue;
 int sy=0,sv=0;for(auto f:cm){sy+=bool(f&ybit);sv+=bool(f&vbit);}if(sy!=2||sv!=2)continue;cnt[2]++;
 const F* cols[]={&fs[a],&fs[b],&fs[c],&fs[d]};double G[4][4];for(int i=0;i<4;i++)for(int j=0;j<=i;j++){auto &p=cols[i]->pr,&q=cols[j]->pr;G[i][j]=G[j][i]=1+27*(i==j)-inner_product(p,p+36,q,0.);}
 static const int edges[10][4]={{-1,-1,-1,-1},{1,0,-1,-1},{2,-1,0,-1},{3,-1,-1,0},{-1,2,1,-1},{-1,3,-1,1},{-1,-1,3,2},{1,0,3,2},{2,3,0,1},{3,2,1,0}};
 for(auto&pa:edges){bool bad=false;for(int i=0;i<4&&!bad;i++)if(pa[i]>=0){int j=pa[i];if(cm[i]&cm[j]||cm[i]&(hp[0]|hp[1])||!(ybit&(cm[i]|cm[j]))||!(vbit&(cm[i]|cm[j])))bad=true;
 for(L l=cm[j];l&&!bad;l&=l-1){int v=__builtin_ctzll(l);if(pc(E[v]&cm[i])+int(cm[i]>>v&1)>=2)bad=true;}}
 if(bad)continue;cnt[3]++;double r[4][4]{};bool good=true;
 for(int i=0;i<4&&good;i++)for(int j=0;j<=i;j++){double h=G[i][j]-9*(pa[i]==j)+(i==j?1e-6:0.);
 for(int k=0;k<j;k++)h-=r[i][k]*r[j][k];if(i==j){if(h<=0){double yy[4]{};yy[i]=1;for(int k=i-1;k>=0;k--){double x=0;for(int l=k+1;l<=i;l++)x+=r[l][k]*yy[l];yy[k]=-x/r[k][k];}if(certificate(cols,pa,yy,i+1))good=false;else {cnt[4]++;return true;}break;}r[i][j]=sqrt(h);}else r[i][j]=h/r[j][j];}if(good){cnt[4]++;return true;}
 }}}}return false;}
int main(int ac,char**av){opt=atoi(av[2]);ifstream f(av[1]);for(auto [s,n]:vector<pair<int,int>>{{0,3},{3,6},{9,8},{17,5},{22,8},{30,5}})for(int i=0;i<1<<n;i++)if(pc(i)<=3)subs[s][n][pc(i)].push_back(L(i)<<s);
 string line;int num=0,good=0;while(getline(f,line)){stringstream ss(line);string word;ss>>word;int z;for(int i=0;i<6;i++)ss>>z;for(int i=0;i<35;i++)ss>>E[i];E[35]=0;
 for(int i=0;i<36;i++)for(int j=0;j<36;j++)W[i][j]=27*(i==j)+1-9*int((E[i]>>j)&1);invinit();for(int i=0;i<35;i++){bk[i]=0;for(int j=0;j<35;j++)if(i!=j&&pc(E[i]&E[j])+int(E[i]>>j&1)>=2)bk[i]|=bit(j);}L Q=7|(((1UL<<8)-1)<<9),P=7|(((1UL<<8)-1)<<22),B=504;hp[0]=hp[1]=0;
 for(int i=0;i<35;i++){int q=int(Q>>i&1)-(i>=3&&i<9||i>=17&&i<22),w=int(P>>i&1)-(i>=3&&i<9||i>=30&&i<35),h=4*q+5*w+3*int(B>>i&1)-3*int(Q>>i&1)-3*int(P>>i&1)-pc(B&E[i])+pc(Q&E[i])+pc(P&E[i])-2;if(h==1)hp[0]|=bit(i);if(h+q-w==1)hp[1]|=bit(i);}
 fs.clear();for(int b=0;b<=2;b++)for(int y=0;y<=2;y++){int v=3-y-b,k=b+y,l=b+v;if(v<0||v>2||max(k,l)>2||min(k,l)<1)continue;
 for(auto bb:subs[3][6][b])for(auto yy:subs[17][5][y])for(auto vv:subs[30][5][v]){L neg=bb|yy|vv;if(opt&&pc(neg&(ybit|vbit))!=1||!pre(neg))continue;
 for(int a=0;a<=min(k,l);a++)for(auto aa:subs[0][3][a])if(pre(neg|aa))for(auto xx:subs[9][8][k-a])if(pre(neg|aa|xx))for(auto uu:subs[22][8][l-a])make(neg|aa|xx|uu);}}
 if(checkset()){cout<<line<<endl;good++;}num++;}
 cerr<<"integer negatives: "<<certsingle<<" "<<certcombo<<" proposals conservatively retained "<<fallback<<endl;cerr<<"rows "<<num<<" pass "<<good<<" stages ";for(auto z:cnt)cerr<<z<<" ";cerr<<endl;}
