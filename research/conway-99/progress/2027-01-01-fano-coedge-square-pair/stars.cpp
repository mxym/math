#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <set>
#include <sstream>
#include <string>
#include <vector>
using namespace std;using U=uint64_t;using V=vector<U>;
U bt(int i){return U(1)<<i;}int ct(U x){return __builtin_popcountll(x);}int low(U x){return __builtin_ctzll(x);}void edge(V&m,int i,int j){m[i]|=bt(j);m[j]|=bt(i);}
int cap[4][4]={{0,4,0,10},{4,0,0,10},{0,0,0,14},{1,1,3,9}};
bool upper(V const&m){int n=m.size();for(int i=0;i<n;i++){if(ct(m[i])>14)return false;for(int j=0;j<i;j++)if(ct(m[i]&m[j])>2-(int(m[i]>>j)&1))return false;}return true;}
struct Lin{int n,r=0,a[48][96]{},piv[48]{},tot[48]{};Lin(V const&m){n=m.size();for(int i=0;i<n;i++){for(int j=0;j<n;j++)a[i][j]=i==j?0:(m[i]&bt(j))?6:1;a[i][n+i]=1;}
int inv[7]={0,1,4,5,2,3,6};for(int j=0;j<n;j++){int i=r;while(i<n&&!a[i][j])i++;if(i==n)continue;for(int k=0;k<2*n;k++)swap(a[i][k],a[r][k]);int c=inv[a[r][j]];for(int k=0;k<2*n;k++)a[r][k]=a[r][k]*c%7;for(int y=0;y<n;y++)if(y!=r&&a[y][j]){int b=7-a[y][j];for(int k=0;k<2*n;k++)a[y][k]=(a[y][k]+b*a[r][k])%7;}piv[r++]=j;}for(int i=0;i<n;i++)for(int k=0;k<n;k++)tot[i]+=a[i][n+k];}
bool possible(U m){if(r<37)return true;int e[48];for(int i=n-1;i>=0;i--){int s=tot[i];for(U u=m;u;u&=u-1)s+=5*a[i][n+low(u)];e[i]=s%7;if(i>=r&&e[i])return false;}if(r<38)return true;int t=0;for(int i=0;i<r;i++)t+=(m&bt(piv[i])?6:1)*e[i];return t%7==0;}
};
using Arr=array<U,3>;
struct Test{vector<V> sides; set<V> siderec; U bad[48]{};void getbad(V const&m){fill(bad,bad+48,0);for(int i=0;i<int(m.size());i++)for(int j=0;j<i;j++)if(ct(m[i]&m[j])==2-int(m[i]>>j&1))bad[i]|=bt(j),bad[j]|=bt(i);}int n,t[48],p,q,flip,d;U knownX,knownY,far,sh[3][2]{};V a;vector<int>xs,ys,rows[3],mate;vector<Arr>op[3];long long sidecount=0,rankcount=0,wingcount=0;
 int ty(int id,int i){return t[id]>>(2*i)&3;}
 void ops(int h,U D,U Q,U rem,Arr &s,int k){if(k==3){op[h].push_back(s);return;}int id=rows[h][k];U f=a[id]&knownX;for(U x=rem;x;x&=x-1){int i=low(x);for(U y=rem&~((bt(i)<<1)-1);y;y&=y-1){int j=low(y);U u=bt(i)|bt(j);if(mate[i]==j||(u&knownX)!=f)continue;s[k]=u;ops(h,D,Q,rem^u,s,k+1);}}}
 bool one(int h,U need,V const&m){return false;}
 bool wing(V const&m,Lin &K,int wing,bool all=false){
  int rr=n,nn=m.size();U*bb=bad;
  vector<int>ot=ys;if(!all)ot.push_back(-1);
  for(int y:ot){U b=bt(rr)|bt(wing)|(y<0?0:bt(y));if((bb[rr]&b)||(bb[wing]&b)||(y>=0&&(bb[y]&b)))continue;V z[3];
   for(int h=0;h<3;h++){bool pos=sh[h][0]&b,neg=sh[h][1]&b;U a=far&sh[h][0],c=far&sh[h][1];
    if(!pos&&!neg)z[h].push_back(0);if(pos&&neg)z[h].push_back(0);
    else if(pos){for(U x=c;x;x&=x-1)z[h].push_back(bt(low(x)));}else if(neg){for(U x=a;x;x&=x-1)z[h].push_back(bt(low(x)));}
    else{for(U x=a;x;x&=x-1)for(U u=c;u;u&=u-1)z[h].push_back(bt(low(x))|bt(low(u)));}}
   for(U h0:z[0])for(U h1:z[1])for(U h2:z[2]){U w=b|h0|h1|h2;bool ok=true;for(U x=w;x;x&=x-1)if(bb[low(x)]&w){ok=false;break;}if(!ok)continue;for(int i=0;i<nn;i++)if(ct(m[i]&w)>2-int(w>>i&1)){ok=false;break;}if(ok&&K.possible(w))return true;}
  }return false;}
 bool run(V M,vector<int>const&T,int f){n=M.size();a=M;flip=f;p=f?7:0;q=f?0:7;knownX=a[p]&~bt(q);knownY=a[q]&~bt(p);assert(!(knownX&knownY));d=12-ct(knownX);far=(bt(n)-1)&~(knownX|knownY|bt(p)|bt(q));assert(ct(far)==18);for(int i=0;i<n;i++){t[i]=T[i];for(int h=0;h<3;h++)if(ty(i,h)<2)sh[h][ty(i,h)]|=bt(i);}for(U x=knownX;x;x&=x-1)xs.push_back(low(x));for(U x=knownY;x;x&=x-1)ys.push_back(low(x));
  int nn=n+1+d;mate.resize(nn,-1);M.resize(nn);edge(M,p,n);edge(M,q,n);int next=n+1;for(int x:xs){U mm=knownX&M[x];if(ct(mm)>1)return false;if(mm)mate[x]=low(mm);else{if(next>=nn)return false;mate[x]=next;mate[next]=x;edge(M,x,next++);}}if((nn-next)%2)return false;for(int i=next;i<nn;i+=2)mate[i]=i+1,mate[i+1]=i,edge(M,i,i+1);U Q=knownX;for(int i=n+1;i<nn;i++){Q|=bt(i);edge(M,p,i);xs.push_back(i);}
  for(int h=0;h<3;h++){U D=knownX&sh[h][1^f],rem=Q&~D;for(U x=D;x;x&=x-1)rem&=~bt(mate[low(x)]);assert(ct(D)==3&&ct(rem)==6);for(U x=far&sh[h][1^f];x;x&=x-1)rows[h].push_back(low(x));Arr s;ops(h,D,Q,rem,s,0);if(op[h].empty())return false;}
  sort(xs.begin(),xs.end(),[&](int i,int j){auto w=[&](int x){int c=0;for(int h=0;h<3;h++)if(sh[h][1^f]&bt(x))c++;return c;};return make_pair(-w(i),i)<make_pair(-w(j),j);});
  vector<vector<int>> sy;{vector<int> p;for(int i=0;i<d;i++)p.push_back(i);do{bool ok=true;for(int i=0;i<d;i++){int a=mate[n+1+i],b=mate[n+1+p[i]];if(a<=n?(b!=a):(b!=n+1+p[a-n-1]))ok=false;}if(ok)sy.push_back(p);}while(next_permutation(p.begin(),p.end()));}for(auto u:op[0])for(auto v:op[1])for(auto w:op[2]){V Z=M;Arr*ar[3]={&u,&v,&w};for(int h=0;h<3;h++)for(int r=0;r<3;r++){U e=(*ar[h])[r]&~knownX;for(U z=e;z;z&=z-1)edge(Z,rows[h][r],low(z));}
   V key;for(auto const&p:sy){V v;for(int i:p)v.push_back(Z[n+1+i]&((bt(n+1))-1));if(key.empty()||v<key)key=move(v);}if(!siderec.insert(key).second||!upper(Z))continue;sidecount++;Lin K(Z);if(K.r>38)continue;rankcount++;getbad(Z);bool ok=true;for(int x:xs)if(!wing(Z,K,x)){ok=false;break;}if(ok){wingcount++;sides.push_back(Z);}}
  return !sides.empty();}
};
int mod(int x){x%=7;return x<0?x+7:x;}
int smallrank(int m[][16],int size,int limit){int r=0,inv[7]={0,1,4,5,2,3,6};for(int c=0;c<size;c++){int j=r;while(j<size&&!m[j][c])j++;if(j==size)continue;if(r==limit)return r+1;if(j!=r)for(int z=c;z<size;z++)swap(m[j][z],m[r][z]);int b=inv[m[r][c]];for(int i=r+1;i<size;i++)if(m[i][c]){int zz=m[i][c]*b%7;for(int k=c;k<size;k++)m[i][k]=mod(m[i][k]-zz*m[r][k]);}r++;}return r;}
struct Border{
 int n,r,d,f,freei[12]{},en[36][48]{},left[36][12]{},W[36][36]{};U mask[36]{};bool permitted[6][6]{};
 Border(Lin const&L,V const&v,V const&uu,int k,int dd){d=dd;n=L.n;r=L.r;f=n-r;assert(f<=10);bool is[48]{};for(int a=0;a<r;a++)is[L.piv[a]]=1;int ff=0;for(int z=0;z<n;z++)if(!is[z])freei[ff++]=z;assert(f==ff);
 for(int i=0;i<d;i++)for(int j=0;j<d;j++){int t=i*d+j;U m=(v[k+i]&(bt(k)-1))|bt(k+j);mask[t]=m;
  bool ok=true;for(int x=0;x<n;x++)if(ct(uu[x]&m)>2-int(m>>x&1)){ok=false;break;}
  for(int a=0;a<n;a++){int ss=L.tot[a];for(U h=m;h;h&=h-1)ss+=5*L.a[a][n+low(h)];en[t][a]=ss%7;if(r>=37&&a>=r&&en[t][a])ok=false;}
  for(int h=0;h<f;h++){int x=freei[h],ss=(m&bt(x)?6:1);for(int a=0;a<r;a++)ss-=(m&bt(L.piv[a])?6:1)*L.a[a][x];left[t][h]=mod(ss);}permitted[i][j]=ok;
 }
 for(int i=0;i<d*d;i++)for(int j=0;j<d*d;j++){int si=i/d,sj=j/d,ss=si==sj?0:((v[k+si]&bt(k+sj))?6:1);
 for(int a=0;a<r;a++)ss-=(mask[i]&bt(L.piv[a])?6:1)*en[j][a];W[i][j]=mod(ss);
 if(i==j&&r==38&&W[i][j])permitted[si][i%d]=false;}
 }
 bool pass(int const*p){int m[16][16]{};int ids[6]{};for(int i=0;i<d;i++)ids[i]=i*d+p[i];
 for(int i=0;i<d;i++){int y=ids[i];for(int z=0;z<f;z++){m[z][f+i]=en[y][r+z];m[f+i][z]=left[y][z];}for(int j=0;j<d;j++)m[f+i][f+j]=W[y][ids[j]];}
 return smallrank(m,f+d,38-r)<=38-r;}
};
int hostrecord;long long completed=0,wingpass=0;bool ext45(Test&A,V const&m,Lin&K){
 int n=m.size(),root=A.n;assert(n==45);U sites=(bt(n)-1);int cl[3][48];U typ[3][4]{};
 for(int h=0;h<3;h++)for(int i=0;i<n;i++){int t=i<root?A.ty(i,h):3;cl[h][i]=t;typ[h][t]|=bt(i);}
 int want[3],both[3][3]{};for(int i=0;i<3;i++){want[i]=15-ct(typ[i][2]);if(want[i]<0)return false;for(int j=0;j<i;j++){int hh=ct((typ[i][0]|typ[i][1])&(typ[j][0]|typ[j][1]));assert(hh==2||hh==4);both[i][j]=(hh==4?5:2)-ct(typ[i][2]&typ[j][2]);if(both[i][j]<0)return false;}}
 bool okpat[8]={},has=false;for(int t=0;t<=15;t++){int v[8];v[7]=t;v[3]=both[1][0]-t;v[5]=both[2][0]-t;v[6]=both[2][1]-t;
 v[1]=want[0]-v[3]-v[5]-t;v[2]=want[1]-v[3]-v[6]-t;v[4]=want[2]-v[5]-v[6]-t;v[0]=54;for(int i=1;i<8;i++)v[0]-=v[i];if(*min_element(v,v+8)<0)continue;has=true;for(int i=0;i<8;i++)if(v[i])okpat[i]=true;}
 if(!has)return false;
 U forbidden[8]={};for(int pat=0;pat<8;pat++)for(int h=0;h<3;h++){int c=pat>>h&1?2:3;for(int i=0;i<n;i++)if(ct(m[i]&typ[h][c])>=cap[cl[h][i]][c])forbidden[pat]|=bt(i);}
 V ls[2][2];auto slots=[&](int side,vector<int>const&xs){U Q=0;for(int x:xs){Q|=bt(x);ls[side][0].push_back(bt(x));}set<U>used;for(U z=A.far;z;z&=z-1){U vv=m[low(z)]&Q;if(ct(vv)!=2)return false;used.insert(vv);}if(used.size()!=18)return false;
 for(int i=0;i<12;i++)for(int j=0;j<i;j++){U u=bt(xs[i])|bt(xs[j]);if(!(m[xs[i]]&bt(xs[j]))&&!used.count(u))ls[side][1].push_back(u);}return ls[side][1].size()==42;};
 if(!slots(0,A.xs)||!slots(1,A.ys))return false;
 vector<array<U,3>> opts;U can[2][42]={},covered[48]{},colors[3][2]{},Pold[48]{};int pop[8]{};
 auto good=[&](U w,int pat){if(!okpat[pat]||w&forbidden[pat]||ct(w)>14)return false;for(U u=w;u;u&=u-1)if(A.bad[low(u)]&w)return false;
 for(int h=0;h<3;h++){int c=pat>>h&1?2:3;for(int b=2;b<4;b++)if(ct(w&typ[h][b])>cap[c][b])return false;}
 for(int i=0;i<n;i++)if(ct(m[i]&w)>2-int(w>>i&1))return false;if(!K.possible(w))return false;
 pop[pat]++;for(U u=w;u;u&=u-1)covered[low(u)]|=w;for(int h=0;h<3;h++)colors[h][pat>>h&1]|=w;return true;};
 for(int mode=0;mode<2;mode++){
 auto &L=ls[0][mode],&R=ls[1][mode];for(int i=0;i<int(L.size());i++){
 for(int j=0;j<int(R.size());j++){U base=L[i]|R[j]|(mode?0:bt(root));bool cross=false;for(U z=base;z;z&=z-1)if(A.bad[low(z)]&base){cross=true;break;}if(cross)continue;V opt[3];
 for(int h=0;h<3;h++){int a=ct(base&typ[h][0]),b=ct(base&typ[h][1]);if(max(a,b)>1)break;if(!a&&!b)opt[h].push_back(0);
 U us=a?1:(A.far&typ[h][0]),vs=b?1:(A.far&typ[h][1]);for(U u=us;u;u&=u-1)for(U v=vs;v;v&=v-1)opt[h].push_back((a?0:(u&-u))|(b?0:(v&-v)));}
 for(U a:opt[0])for(U b:opt[1])for(U c:opt[2]){U w=base|a|b|c;int pat=(!(w&typ[0][0]))+2*(!(w&typ[1][0]))+4*(!(w&typ[2][0]));if(good(w,pat)){can[mode][i]|=bt(j);opts.push_back({w,U(i+(mode?12:0)),U(j+(mode?12:0))});}}}
 if(!can[mode][i])return false;}
 int mate[42];fill(mate,mate+42,-1);auto dfs=[&](auto&&me,int a,U&seen)->bool{for(U u=can[mode][a]&~seen;u;u&=u-1){int b=low(u);if(seen&bt(b))continue;seen|=bt(b);if(mate[b]<0||me(me,mate[b],seen)){mate[b]=a;return true;}}return false;};for(int i=0;i<int(L.size());i++){U w=0;if(!dfs(dfs,i,w))return false;}
 }
 for(int i=0;i<n;i++){if(ct(m[i])<14&&!covered[i])return false;for(int j=0;j<i;j++)if(ct(m[i]&m[j])<2-int(m[i]>>j&1)&&!(covered[i]&bt(j)))return false;
 for(int h=0;h<3;h++)for(int b=0;b<2;b++)if(ct(m[i]&typ[h][b?2:3])<cap[cl[h][i]][b?2:3]&&!(colors[h][b]&bt(i)))return false;}
 cout<<"Z "<<hostrecord<<" "<<++completed<<" "<<K.r<<" "<<opts.size();for(U v:m)cout<<" "<<v;for(int i=0;i<n;i++)cout<<" "<<(i<root?A.t[i]:63);cout<<"\n";for(auto u:opts)cout<<u[0]<<" "<<u[1]<<" "<<u[2]<<"\n";return false;
}
int combine(Test &A,Test &B,int maxw,long long &sigs,long long &checked,long long &satrank){int n=A.n,d=A.d,k=n+1;A.ys.clear();for(U x=A.knownY;x;x&=x-1)A.ys.push_back(low(x));for(int i=0;i<d;i++)A.ys.push_back(k+d+i);int tries=0;
 for(V const&u:A.sides){Lin L(u);for(V const&v:B.sides){Border Z(L,v,u,k,d);int ma[6]={};for(int i=0;i<d;i++)for(int j=0;j<d;j++)if(Z.permitted[i][j])ma[i]|=1<<j;int pp[6]={0,1,2,3,4,5};do{bool ok=true;for(int i=0;i<d;i++)if(!(ma[i]>>pp[i]&1)){ok=0;break;}if(!ok)continue;
 sigs++;if(!Z.pass(pp))continue;V z=u;z.resize(k+2*d);for(int i=0;i<d;i++){int y=k+d+i;for(U a=v[k+i];a;a&=a-1){int j=low(a);edge(z,y,j<k?j:j+d);}edge(z,y,k+pp[i]);}if(!upper(z))continue;checked++;Lin K(z);assert(K.r<=38);satrank++;A.getbad(z);bool pass=true;for(int x:A.xs)if(!A.wing(z,K,x,true)){pass=false;break;}if(pass){wingpass++;ext45(A,z,K);}
 }while(next_permutation(pp,pp+d));}}return 0;}
int main(int ac,char**av){int j=atoi(av[1]),lo=atoi(av[2]),hi=atoi(av[3]);ifstream h("host"+to_string(j)+".dat"),m("orbits"+to_string(j)+".rows");vector<vector<int>>tt;string st;while(getline(h,st)){istringstream r(st);int rid,n;r>>rid>>n;getline(h,st);istringstream sr(st);vector<int>a(n);for(auto&x:a)sr>>x;tt.push_back(a);for(int i=0;i<n-23;i++)getline(h,st);}
 int ix=0,ct[5]{};long long a=0,b=0,sigs=0,checked=0,satrank=0;while(getline(m,st)){if(st.empty()||st[0]!='M')continue;if(ix>=hi)break;if(ix++<lo)continue;istringstream in(st);char c;int id;in>>c>>id;V M(tt[id].size());for(auto&x:M)in>>x;
 hostrecord=ix-1;Test z[2];int f;for(f=0;f<2;f++){bool ok=z[f].run(M,tt[id],f);a+=z[f].sidecount;b+=z[f].rankcount;if(!ok)break;}if(f==2)f+=combine(z[0],z[1],ac>4?atoi(av[4]):1000,sigs,checked,satrank);ct[f]++;if(f>=3)cout<<"keep "<<ix-1<<" "<<id<<" "<<f<<endl;if(ix%100==0)cerr<<ix<<" "<<ct[0]<<" "<<ct[1]<<" "<<ct[2]<<" "<<ct[3]<<" "<<ct[4]<<" combos "<<sigs<<" "<<checked<<" "<<satrank<<" wings "<<wingpass<<" complete "<<completed<<endl;}
 cerr<<"DONE "<<ix<<" "<<ct[0]<<" "<<ct[1]<<" "<<ct[2]<<" "<<ct[3]<<" "<<ct[4]<<" "<<sigs<<" "<<checked<<" "<<satrank<<" wings "<<wingpass<<" complete "<<completed<<endl;}
