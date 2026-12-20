#include <bits/stdc++.h>
#include <gmpxx.h>
using namespace std;using Z=long;using U=uint64_t;using I=__int128_t;using Big=mpz_class;using Mat=vector<vector<int>>;
int md(int x){x%=3;return x<0?x+3:x;}int pc(U x){return __builtin_popcountll(x);}int bit(int a,int b){return __builtin_parity(a&b);}
int rank3(Mat a){int m=a.size(),n=m?a[0].size():0,r=0;for(int j=0;j<n;j++){int i=r;while(i<m&&!md(a[i][j]))i++;if(i==m)continue;swap(a[i],a[r]);int v=md(a[r][j]);for(int k=j;k<n;k++)a[r][k]=md(a[r][k]*v);for(int h=r+1;h<m;h++){int w=md(a[h][j]);if(w)for(int k=j;k<n;k++)a[h][k]=md(a[h][k]-w*a[r][k]);}r++;}return r;}
Mat kern(Mat a,int n){int m=a.size(),r=0;vector<int>iv,jv;for(int j=0;j<n;j++){int i=r;while(i<m&&!md(a[i][j]))i++;if(i==m){jv.push_back(j);continue;}swap(a[r],a[i]);int v=md(a[r][j]);for(int k=0;k<n;k++)a[r][k]=md(v*a[r][k]);for(int t=0;t<m;t++)if(t!=r){v=md(a[t][j]);if(v)for(int k=0;k<n;k++)a[t][k]=md(a[t][k]-v*a[r][k]);}iv.push_back(j);r++;}Mat x(jv.size(),vector<int>(n));for(int k=0;k<(int)jv.size();k++){x[k][jv[k]]=1;for(int i=0;i<r;i++)x[k][iv[i]]=md(-a[i][jv[k]]);}return x;}
struct Sig{int r=0,disc=1;Mat v;int d[8]{};};Sig diag3(Mat H){int n=H.size();Sig z;z.v=Mat(n,vector<int>(n));for(int i=0;i<n;i++){z.v[i][i]=1;for(int j=0;j<n;j++)H[i][j]=md(H[i][j]);}
 for(int k=0;k<n;k++){int t=k;while(t<n&&!H[t][t])t++;if(t==n){int a=-1,b=-1;for(int i=k;i<n&&a<0;i++)for(int j=i+1;j<n;j++)if(H[i][j]){a=i;b=j;break;}if(a<0)break;for(int j=0;j<n;j++)H[a][j]=md(H[a][j]+H[b][j]);for(int i=0;i<n;i++)H[i][a]=md(H[i][a]+H[i][b]);for(int j=0;j<n;j++)z.v[a][j]=md(z.v[a][j]+z.v[b][j]);t=a;assert(H[t][t]);}
 if(t!=k){swap(H[t],H[k]);swap(z.v[t],z.v[k]);for(int i=0;i<n;i++)swap(H[i][t],H[i][k]);}int a=H[k][k];z.d[k]=a;z.disc=md(z.disc*a);z.r++;
 for(int i=k+1;i<n;i++){int v=md(-H[i][k]*a);if(v){for(int j=0;j<n;j++){H[i][j]=md(H[i][j]+v*H[k][j]);z.v[i][j]=md(z.v[i][j]+v*z.v[k][j]);}for(int j=0;j<n;j++)H[j][i]=md(H[j][i]+v*H[j][k]);}}}return z;}
struct Foot{int p,n,z,i,j;U mask;array<int,6> idx;array<Z,33> weights{};Z diag=0;array<int,8>b{};array<int,7>l{};int baseq=0,color=0;};
struct Kernel{
 int tr[14],ma[14],p[14],n[14],L[14][14]{},tz[7][14]{},ztz[7][7]{};Mat X,K;Sig sig;
 Kernel(int*t,int*mm,int*a,int*b){copy(t,t+14,tr);copy(mm,mm+14,ma);copy(a,a+14,p);copy(b,b+14,n);
 Mat T(7,vector<int>(14));for(int z=0;z<7;z++)for(int i=0;i<14;i++)T[z][i]=tr[i]>>z&1;X=kern(T,14);assert(X.size()==8);
 for(int z=0;z<7;z++){auto TT=T;for(int k=0;k<7;k++)TT[k].push_back((k==z)-(k==0));auto G=kern(TT,15);bool ok=false;for(auto &v:G)if(v[14]){for(int i=0;i<14;i++)tz[z][i]=md(v[i]*v[14]);ok=true;break;}assert(ok);}
 for(int i=0;i<14;i++)for(int j=0;j<14;j++)L[i][j]=63*(i==j)-21*(ma[i]==j)+12-7*pc(tr[i]&tr[j])-9*((p[i]==p[j])+(n[i]==n[j]))-3*(bit(p[i],n[j])+bit(p[j],n[i]));
 Mat G(8,vector<int>(8));for(int a=0;a<8;a++)for(int b=0;b<8;b++){int s=0;for(int i=0;i<14;i++)for(int j=0;j<14;j++)s+=X[a][i]*L[i][j]*X[b][j];assert(s%3==0);G[a][b]=md(s/3);}
 sig=diag3(G);assert(sig.r<=3&&(sig.r!=3||sig.disc==1));K=Mat(8,vector<int>(14));for(int a=0;a<8;a++)for(int i=0;i<14;i++)for(int b=0;b<8;b++)K[a][i]+=sig.v[a][b]*X[b][i];for(int z=0;z<7;z++)for(int t=0;t<7;t++)for(int i=0;i<14;i++)for(int j=0;j<14;j++)ztz[z][t]+=tz[z][i]*L[i][j]*tz[t][j];}
 void add(Foot &f){int a[14];for(int i=0;i<14;i++)a[i]=-21*((i==f.i)||(i==f.j))+12-7*((tr[i]>>f.z)&1)-9*((p[i]==f.p)+(n[i]==f.n))-3*(bit(p[i],f.n)+bit(f.p,n[i]));
 for(int z=0;z<7;z++){int u=0;for(int i=0;i<14;i++)u+=tz[z][i]*a[i];f.l[z]=u;}
 f.baseq=ztz[f.z][f.z]+2*f.l[f.z]+36-6*bit(f.p,f.n);
 for(int k=0;k<8;k++){int s=0;for(int i=0;i<14;i++){int x=a[i];for(int j=0;j<14;j++)x+=L[i][j]*tz[f.z][j];s+=K[k][i]*x;}assert(s%3==0);f.b[k]=md(s/3);if(k>=sig.r)f.color=3*f.color+f.b[k];}}
 bool twin(const Foot&a,const Foot&b){int r=sig.r;if(a.color!=b.color)return r<1||(r==1&&sig.disc==2);
 if(r<2)return true;int ab=ztz[a.z][b.z]+a.l[b.z]+b.l[a.z]-2-3*(bit(a.p,b.n)+bit(b.p,a.n));int h=a.baseq+b.baseq-2*ab;assert(h%3==0);h=h/3;for(int k=0;k<r;k++)h-=sig.d[k]*(a.b[k]-b.b[k])*(a.b[k]-b.b[k]);h=md(h);return !h||(r==2&&md(h*sig.disc)==1);}
};
int sqtest(I val,Z q){if(val<0||val%q)return 0;val/=q;static bool sq64[64]{};static bool init=false;if(!init){for(int i=0;i<64;i++)sq64[i*i%64]=1;init=1;}if(!sq64[int(val&63)])return 0;auto j=(unsigned long long)sqrtl((long double)val);while(I(j)*j>val)j--;while(I(j+1)*(j+1)<=val)j++;return I(j)*j==val;}
Big gmpgcd(Big a, Big b){Big g;mpz_gcd(g.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t());return g;}
struct Real{
 int tr[14],ma[14],p[14],n[14];U E[43]{},ban[43]{};Z SG[33][33]{},sh=0,q=0;Big residualSquare=1;vector<Foot>ft;vector<vector<int>>cells=vector<vector<int>>(43*43);vector<int>ord;int tar[43*43]{};int mode=0;
 string run(int*t,int*mm,int*a,int*b,int rankNo,int hmode=0){
 copy(t,t+14,tr);copy(mm,mm+14,ma);copy(a,a+14,p);copy(b,b+14,n);Big A[13][26];int KK[14][14];for(int i=0;i<14;i++)for(int j=0;j<14;j++)KK[i][j]=63*(i==j)-21*(ma[i]==j)-7*pc(tr[i]&tr[j])-9*((p[i]==p[j])+(n[i]==n[j]))-3*(bit(p[i],n[j])+bit(p[j],n[i]));
 for(int i=0;i<13;i++)for(int j=0;j<13;j++){A[i][j]=KK[i][j]-KK[i][13]-KK[13][j]+KK[13][13];A[i][j+13]=int(i==j);}
 Big prev=1;
 for(int k=0;k<13;k++){Big d=A[k][k];if(d<0)return "REJECT_PIVOT "+to_string(k);if(d==0){for(int i=k+1;i<13;i++)if(A[k][i]!=0)return "REJECT_OFFDIAGONAL "+to_string(k);return "HOLD_LOWRANK "+to_string(k);}
 for(int i=0;i<13;i++)if(i!=k){Big s=A[i][k];for(int j=0;j<26;j++)if(j!=k){Big z=d*A[i][j]-s*A[k][j];mpz_divexact(A[i][j].get_mpz_t(),z.get_mpz_t(),prev.get_mpz_t());}A[i][k]=0;}prev=d;}
 Big det=prev,g=det;for(int i=0;i<13;i++)for(int j=0;j<13;j++)g=gmpgcd(g,A[i][13+j]);Big h=det/g;
 int K[14][35]{};for(int i=0;i<14;i++){for(int z=0;z<7;z++){K[i][z]=3*(3*(p[i]==z+1)+bit(z+1,n[i]));K[i][z+7]=3*(3*(n[i]==z+1)+bit(p[i],z+1));K[i][z+14]=7*((tr[i]>>z)&1);}K[i][21+i]=21;}
 Big old[35][35];Big mid[13][35];for(int i=0;i<13;i++)for(int j=0;j<35;j++)for(int k=0;k<13;k++)mid[i][j]+=(A[i][k+13]/g)*(K[k][j]-K[13][j]);
 for(int i=0;i<35;i++)for(int j=0;j<35;j++){Big s=0;for(int k=0;k<13;k++)s-=(K[k][i]-K[13][i])*mid[k][j];if(i<7&&j<7)s-=2*h;if(i==j&&i<14)s-=9*h;if(i==j&&i>=14&&i<21)s-=7*h;if(i<7&&j>=7&&j<14&&bit(i+1,j-6))s-=3*h;if(j<7&&i>=7&&i<14&&bit(j+1,i-6))s-=3*h;old[i][j]=s;}
 using Sparse=vector<pair<int,int>>;vector<Sparse>C={{{0,1},{7,1},{14,1},{21,2}}};int bases[4]={0,7,14,21},dims[4]={7,7,7,14};
 for(int k=0;k<4;k++)for(int j=1;j<dims[k];j++)C.push_back({{bases[k]+j,1},{bases[k],-1}});assert(C.size()==32);Big scale=7*h,V[32][32];for(int i=0;i<32;i++)for(int j=0;j<=i;j++){Big v=0;for(auto[a,c]:C[i])for(auto[b,e]:C[j])v+=c*e*old[a][b];V[i][j]=V[j][i]=v;scale=gmpgcd(scale,v);}
 Big s0=7*h/scale;if(!s0.fits_slong_p()||s0>(Big(1)<<45))return "HOLD_BIG_SCALE";sh=s0.get_si();
 for(int i=0;i<32;i++)for(int j=0;j<32;j++){Big v=V[i][j]/scale;if(!v.fits_slong_p()||abs(v)>(Big(1)<<51))return "HOLD_BIG_COEFFICIENT";SG[i][j]=v.get_si();}
 Big sf=21*g*scale,c=1;for(long f=2;f<=2000;f++)while(mpz_divisible_ui_p(sf.get_mpz_t(),f)){mpz_divexact_ui(sf.get_mpz_t(),sf.get_mpz_t(),f);if(mpz_divisible_ui_p(c.get_mpz_t(),f))mpz_divexact_ui(c.get_mpz_t(),c.get_mpz_t(),f);else c*=f;}if(!mpz_perfect_square_p(sf.get_mpz_t()))residualSquare=sf;if(!c.fits_slong_p())return "HOLD_BIG_SQCLASS";q=c.get_si();
 auto edge=[&](int i,int j){E[i]|=U(1)<<j;E[j]|=U(1)<<i;};for(int i=0;i<7;i++)for(int j=0;j<7;j++)if(bit(i+1,j+1))edge(i,j+7);for(int i=0;i<14;i++){edge(29+i,p[i]-1);edge(29+i,n[i]+6);edge(29+i,29+ma[i]);for(int j=0;j<7;j++)if(tr[i]>>j&1)edge(29+i,j+14);}
 for(int i=0;i<43;i++)for(int j=i+1;j<43;j++){int d=2-int((E[i]>>j)&1)-pc(E[i]&E[j]);assert(d>=0);if(!d){ban[i]|=U(1)<<j;ban[j]|=U(1)<<i;}if((i<21||i>=29)&&(j<21||j>=29)&&d){tar[43*i+j]=d;ord.push_back(43*i+j);}}
 Kernel ter(tr,ma,p,n);assert(ter.sig.r==rankNo);
 for(int i=0;i<14;i++)for(int j=i+1;j<14;j++)if(!(ban[29+i]>>(29+j)&1))for(int pp=0;pp<7;pp++)for(int nn=0;nn<7;nn++)for(int z=0;z<7;z++){
  U m=(U(1)<<pp)|(U(1)<<(7+nn))|(U(1)<<(14+z))|(U(1)<<(29+i))|(U(1)<<(29+j));vector<int>u{pp,7+nn,14+z,29+i,29+j};bool yes=true;
  for(int v:u)if(ban[v]&m){yes=false;break;}if(!yes)continue;for(int k=0;k<43;k++)if(pc(E[k]&m)+int((m>>k)&1)>2){yes=false;break;}if(!yes)continue;
  Foot f;f.p=pp+1;f.n=nn+1;f.z=z;f.i=i;f.j=j;f.mask=m;f.idx={0,pp?pp:32,nn?6+nn:32,z?12+z:32,i?18+i:32,j?18+j:32};for(int k=0;k<33;k++)for(int a:f.idx)f.weights[k]+=SG[a][k];
  for(int k:f.idx)f.diag+=f.weights[k];f.diag+=9*sh;if(f.diag<0)continue;if(f.diag>=(Z(1)<<41))return "HOLD_BIG_CUBIC";ter.add(f);int h=ft.size();ft.push_back(f);
  for(int a=0;a<5;a++)for(int b=a+1;b<5;b++)cells[43*u[a]+u[b]].push_back(h);
 }
 int n=ft.size();sort(ord.begin(),ord.end(),[&](int a,int b){if(tar[a]-int(cells[a].size())!=tar[b]-int(cells[b].size()))return tar[a]-int(cells[a].size())>tar[b]-int(cells[b].size());return a<b;});for(int a:ord)if((int)cells[a].size()<tar[a])return "REJECT_CELL "+to_string(a)+" "+to_string(n);
 if(hmode==1){for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(!(ft[i].mask&ft[j].mask)&&ter.twin(ft[i],ft[j]))cout<<"PAIR "<<i<<" "<<j<<"\n";return "TWINLIST";}
 vector<int8_t>cache(n*n,-1),one(n);auto dot=[&](int a,int b){Z w=0;for(int i:ft[b].idx)w+=ft[a].weights[i];return w;};long long tests=0,paired=0,real2=0;
 auto works=[&](int a,int b){auto&u=ft[a];auto&v=ft[b];if((u.mask&v.mask)||!ter.twin(u,v))return false;paired++;Z x=u.diag,y=v.diag,z=dot(a,b);I e=I(x)*y-I(z)*z;if(e<0)return false;real2++;
 fill(one.begin(),one.end(),-1);auto poss=[&](int k){if(one[k]>=0)return int(one[k]);int result=0;auto&f=ft[k];int ca=pc(f.mask&u.mask),cb=pc(f.mask&v.mask);
 if(k!=a&&k!=b&&ca<=2&&cb<=2){Z w=f.diag,ra=dot(a,k),rb=dot(b,k);for(int ov=0;ov<2;ov++)if(ca+ov<=2&&cb+ov<=2){for(int t=0;t<3;t++){int ai=t==1,bi=t==2;if(ca+ov+ai>2||cb+ov+bi>2)continue;Z r=ra+sh*(2-ov-3*ai),s=rb+sh*(2-ov-3*bi);if(I(r)*r>I(x)*w||I(s)*s>I(y)*w)continue;I det=e*w-I(y)*r*r+2*I(z)*r*s-I(x)*s*s;bool issquare=false;if(residualSquare==1)issquare=sqtest(det,q);else if(det>=0&&det%q==0){__uint128_t pos=det/q;unsigned long limbs[2]={(unsigned long)pos,(unsigned long)(pos>>64)};Big big;mpz_import(big.get_mpz_t(),2,-1,sizeof(unsigned long),0,0,limbs);big*=residualSquare;issquare=mpz_perfect_square_p(big.get_mpz_t());}if(issquare){result|=1<<ov;break;}}}}one[k]=result;return result;};
 for(int c:ord){U mask=(U(1)<<(c/43))|(U(1)<<(c%43));int need=tar[c]-((u.mask&mask)==mask)-((v.mask&mask)==mask);if(need<=0)continue;int ct=0;for(int k:cells[c])if(poss(k)&&++ct>=need)break;if(ct<need)return false;}
 int ac=0,s=0,t=0;for(int k=0;k<n;k++){int mask=poss(k);ac+=mask!=0;s+=(mask&1)!=0;t+=(mask&2)!=0;}return ac>=54&&s>=30&&t>=24;};
 for(int c:ord){int ac=0;for(int a:cells[c]){bool ok=false;for(int b=0;b<n&&!ok;b++)if(a!=b){int h=min(a,b)*n+max(a,b);if(cache[h]<0){tests++;cache[h]=works(a,b);}if(cache[h])ok=true;}ac+=ok;if(ac>=tar[c])break;}if(ac<tar[c])return "REJECT_FORCED "+to_string(c)+" "+to_string(n)+" "+to_string(ac)+" "+to_string(tests)+" "+to_string(paired)+" "+to_string(real2);}
 return "HOLD_ALL_W "+to_string(n)+" "+to_string(tests);}
};
int main(int ac,char**av){if(ac<3)return 2;int tr[14],o=0,k=0;for(int i=0;i<7;i++)for(int j=i+1;j<7;j++)for(int h=j+1;h<7;h++,o++)if((2908840579U>>o)&1)tr[k++]=(1<<i)|(1<<j)|(1<<h);
ifstream geof(av[1]);vector<array<int,14>>m;string s;while(getline(geof,s)){istringstream ss(s);int w;for(int i=0;i<15;i++)ss>>w;array<int,14>ma;for(auto&z:ma)ss>>z;m.push_back(ma);}int ct=0;map<string,int>counts;while(getline(cin,s)){if(s.substr(0,5)!="PASS ")continue;istringstream in(s);string t;int g,mm,r,d,p[14],n[14];in>>t>>g>>mm>>r>>d>>t;for(int&a:p)in>>a;in>>t;for(int&a:n)in>>a;Real real;string result=real.run(tr,m.at(g).data(),p,n,r,atoi(av[2]));cout<<"RESULT "<<g<<" "<<ct++<<" "<<result<<'\n';counts[result.substr(0,result.find(' '))]++;}cout<<"DONE "<<ct;for(auto&[k,v]:counts)cout<<" "<<k<<" "<<v;cout<<endl;}

