#include <bits/stdc++.h>
using namespace std; using ui=unsigned;
int pc(ui x){return __builtin_popcount(x);} int ct(ui x){return __builtin_ctz(x);}
const int F[8]={53,77,83,106,154,166,169,212};
ui A[28],ms=(1u<<28)-16,side[2][2];int t[2][4],id[2][16],deg[28];
long long seeds,full,dark,validbase;int sid,lim,all=0;
bool good(){for(int i=0;i<28;i++)for(int j=0;j<i;j++)if(pc(A[i]&A[j])+(int)(A[i]>>j&1)>2)return false;return true;}
bool addok(int i,int j){if(pc(A[i]&A[j])>1)return false;for(ui m=A[j];m;m&=m-1){int k=ct(m);if(pc(A[i]&A[k])+(int)(A[i]>>k&1)>=2)return false;}for(ui m=A[i];m;m&=m-1){int k=ct(m);if(pc(A[j]&A[k])+(int)(A[j]>>k&1)>=2)return false;}return true;}
ui hit=0;bool found=0;
bool cycc(ui w,int n){if(pc(w)!=n)return false;ui u=1u<<ct(w),p=0;while(p!=u){p=u;for(ui m=u;m;m&=m-1){int x=ct(m);if(pc(A[x]&w)!=2)return false;u|=A[x]&w;}}return u==w;}
void desc(int start,int u,int k,ui used){if(found)return;if(k==6){if(!(A[u]>>start&1))return;ui rim=0;for(ui m=used;m;m&=m-1){ui q=A[ct(m)]&ms&~used;if(pc(q)!=2||(q&rim))return;rim|=q;}ui r=ms&~(used|rim);if(!cycc(r,6))return;for(ui m=rim;m;m&=m-1)if(pc(A[ct(m)]&r)!=1)return;
 for(ui b=rim;b;){int z=ct(b);ui w=1u<<z,p=0;while(p!=w){p=w;for(ui m=w;m;m&=m-1)w|=A[ct(m)]&rim;}if(pc(w)%4)return;b^=w;}
 hit=used;found=1;return;}
 for(ui m=A[u]&ms&~used&~((1u<<(start+1))-1);m;m&=m-1){int x=ct(m);if(k<5&&(A[x]&(used&~(1u<<u))))continue;if(k==5&&(A[x]&used)!=((1u<<u)|(1u<<start)))continue;desc(start,x,k+1,used|1u<<x);}}
void test(){full++;found=0;for(int a=4;a<28&&!found;a++)desc(a,a,1,1u<<a);if(!found)return;dark++;if(dark<3){cerr<<"hit status "<<sid<<" full="<<full<<" dark="<<dark<<"\n";}if(true){cout<<sid<<' '<<hit;for(ui v:A)cout<<' '<<v;cout<<'\n';}}
vector<int> ord;void rec(int i){if(i==12){test();return;}int x=ord[i],k=deg[x];ui opt=0;int sign=(side[0][1]>>x)&1;for(ui m=side[1][sign];m;m&=m-1){int y=ct(m);if(deg[y]&&addok(x,y))opt|=1u<<y;}
 if(!k){rec(i+1);return;} if(pc(opt)<k)return;
 for(ui m=opt;m;m&=m-1){int y=ct(m);A[x]|=1u<<y;A[y]|=1u<<x;deg[y]--;
 if(k==1)rec(i+1);else for(ui b=m&(m-1);b;b&=b-1){int z=ct(b);if(!addok(x,z))continue;A[x]|=1u<<z;A[z]|=1u<<x;deg[z]--;rec(i+1);deg[z]++;A[z]^=1u<<x;A[x]^=1u<<z;}
 deg[y]++;A[y]^=1u<<x;A[x]^=1u<<y;}}
void run(){
 memset(A,0,sizeof A);memset(side,0,sizeof side);for(int k=0;k<2;k++){int j=4+12*k;for(int i=0;i<16;i++){int h=0;while(h<4&&t[k][h]!=i)h++;id[k][i]=h<4?h:j++;if(h==4)side[k][i/8]|=1u<<id[k][i];}for(int i=0;i<8;i++)for(int j=0;j<8;j++)if(F[i]>>j&1){int a=id[k][i],b=id[k][8+j];A[a]|=1u<<b;A[b]|=1u<<a;}}
 if(!good())return;validbase++;ord.clear();for(int i=4;i<28;i++){deg[i]=pc(A[i]&15);if(i<16)ord.push_back(i);}sort(ord.begin(),ord.end(),[&](int x,int y){return deg[x]>deg[y];});rec(0);}
int main(int ac,char**av){int lo=ac>1?atoi(av[1]):0,hi=ac>2?atoi(av[2]):99999;
 for(sid=0;cin>>t[0][0];sid++){for(int i=1;i<8;i++)cin>>t[i/4][i%4];if(sid<lo||sid>=hi)continue;run();if(sid%250==249)cerr<<sid<<" base "<<validbase<<" struct "<<full<<" hits "<<dark<<endl;}
 if(lo==0&&hi>=5412){assert(sid==5412&&validbase==407&&full==423630&&dark==416);} cerr<<"DONE "<<lo<<" "<<hi<<" base "<<validbase<<" full "<<full<<" dark "<<dark<<endl;}
