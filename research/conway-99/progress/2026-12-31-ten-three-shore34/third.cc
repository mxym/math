#include<bits/stdc++.h>
using namespace std;struct F{array<int,8>v;int q,n;vector<int>z;};
bool deny(int q,int n){q=abs(q);return n<11*q||(q==0&&(n>0&&n<14||n==16||n==24||n==26))||(q==1&&n<=21)||(q==2&&(n<=24||n==28||n==30));}
int main(){int L;while(cin>>L){int G[8][8],S[99][8],N[99],p[4];for(auto&row:G)for(int&x:row)cin>>x;for(int i=0;i<L;i++){cin>>N[i];for(int&x:S[i])cin>>x;}for(int j=0;j<4;j++){p[j]=-1;for(int i=0;i<L;i++)if(S[i][j]==3){assert(p[j]<0&&N[i]==1);p[j]=i;}assert(p[j]>=0);}

 int W[99],ng[99],wg[99],tplus=0;for(int i=0;i<L;i++){W[i]=ng[i]=0;wg[i]=-1;for(int j=0;j<4;j++){W[i]+=S[i][4+j]-S[i][j];if(S[i][4+j]<0)ng[i]|=1<<j;if(S[i][j]<0)wg[i]=j;}tplus+=N[i]*(W[i]==1);}
 vector<F>pool;
 for(int z=0;z<6561;z++){F f{};int t=z;for(int j=0;j<8;j++){f.v[j]=t%3-1;t/=3;f.q+=f.v[j]*(1+(j>=4));}if(f.q<0||f.q>9)continue;for(int j=0;j<8;j++)for(int k=0;k<8;k++)f.n+=f.v[j]*f.v[k]*G[j][k];if(f.n>110)continue;f.z.resize(L);for(int i=0;i<L;i++)f.z[i]=inner_product(S[i],S[i]+8,f.v.begin(),0);pool.push_back(f);}
 sort(pool.begin(),pool.end(),[](auto&a,auto&b){return a.n<b.n;});
 int E[99][99]{}; auto ok=[&](int u,int v,int e){
 if((N[u]-(u==v))<=0)return true;
 if(e&&W[u]==-2&&W[v]==-2&&(tplus==2||u<8||v<8))return false;
 if(e&&min(u,v)>=8)for(int j=0;j<4;j++)if((ng[u]&ng[v])>>j&1 && (wg[u]<0||wg[v]<0||wg[u]==j||wg[v]==j))return false;
 for(int j=0;j<4;j++){if(u==p[j]&&S[v][j]!=-e)return false;if(v==p[j]&&S[u][j]!=-e)return false;}
 for(auto&f:pool){for(int a:{-1,1})for(int b:{-1,1}){
 int q=f.q+a+b,n=f.n+46+2*a*b*(2-7*e)+14*(a*f.z[u]+b*f.z[v])+4*f.q*(a+b);
 if(deny(q,n))return false;int rest=n,mu=11*q;auto use=[&](int z){rest-=z*z;mu+=z;};
 for(int j=0;j<4;j++)use(f.z[p[j]]+a*S[u][j]+b*S[v][j]);
 if(*max_element(S[u],S[u]+4)<3)use(f.z[u]+3*a-b*e);
 if(*max_element(S[v],S[v]+4)<3)use(f.z[v]+3*b-a*e);
 if(rest<abs(mu))return false;
 }}return true;};
 bool found=false;for(int u=0;u<L;u++){for(int v=0;v<=u;v++){int z=ok(u,v,0)+2*ok(u,v,1);if(!z)found=true;E[u][v]=E[v][u]=z;}if(found)break;}

 if(found){cout<<"NONE\n";continue;}
 struct Shot{int a,b,q,n;F const *f;array<int,4>cv;int vx,vy;};vector<vector<vector<Shot>>> ss(L*L,vector<vector<Shot>>(2));
 for(int u=0;u<L;u++)for(int v=0;v<L;v++)if(u!=v||N[u]>=2)for(int e=0;e<2;e++)if(E[u][v]&(1<<e)){
 auto&ss0=ss[u*L+v][e];for(auto&f:pool)for(int a:{-1,1})for(int b:{-1,1}){
 int q=f.q+a+b,n=f.n+46+2*a*b*(2-7*e)+14*(a*f.z[u]+b*f.z[v])+4*f.q*(a+b);
 if(n>40 && (n>64 || n-11*abs(q)>10))continue;
 Shot x{a,b,q,n,&f};for(int j=0;j<4;j++)x.cv[j]=f.z[p[j]]+a*S[u][j]+b*S[v][j];x.vx=f.z[u]+3*a-b*e;x.vy=f.z[v]+3*b-a*e;ss0.push_back(x);
 }}
 auto check=[&](int u,int v,int k,int e,int a,int b){
 for(auto&z:ss[u*L+v][e]){const F&f=*z.f;int vk=f.z[k]-z.a*a-z.b*b;
 for(int c:{-1,0,1}){int nn=z.n+23*c*c+2*c*(7*vk+2*z.q),qq=z.q+c;
 if(deny(qq,nn))return false;int r=nn,m=11*qq;auto use=[&](int t){r-=t*t;m+=t;};
 for(int j=0;j<4;j++)use(z.cv[j]+c*S[k][j]);
 if(*max_element(S[u],S[u]+4)<3)use(z.vx-c*a);
 if(*max_element(S[v],S[v]+4)<3)use(z.vy-c*b);
 if(*max_element(S[k],S[k]+4)<3)use(vk+3*c);
 if(r<abs(m))return false;}}
 return true;};
 vector<unsigned char>T(L*L*L);int perm[6][3],diff[6][256]; int ord[3]={0,1,2},pp=0;do{
 for(int i=0;i<3;i++)perm[pp][i]=ord[i];int arm[3]={ord[0]+ord[1]-1,ord[0]+ord[2]-1,ord[1]+ord[2]-1};
 for(int d=0;d<256;d++){int z=0;for(int k=0;k<8;k++)if(d>>k&1){int t0=0;for(int h=0;h<3;h++)t0|=(k>>arm[h]&1)<<h;z|=1<<t0;}diff[pp][d]=z;}
 pp++;}while(next_permutation(ord,ord+3));
 for(int u=0;u<L;u++)for(int v=0;v<=u;v++)for(int w=0;w<=v;w++){
 int d=0;if(N[u]>=(1+(u==v)+(u==w)) && N[v]>=1+(w==v))for(int k=0;k<8;k++){
 int a=k&1,b=(k>>1)&1,c=(k>>2)&1;
 if((E[u][v]&(1<<a))&&(E[u][w]&(1<<b))&&(E[v][w]&(1<<c))&&check(u,v,w,a,b,c)&&check(u,w,v,b,a,c)&&check(v,w,u,c,a,b))d|=1<<k;}
 int ix[]={u,v,w};for(int h=0;h<6;h++)T[(ix[perm[h][0]]*L+ix[perm[h][1]])*L+ix[perm[h][2]]]|=diff[h][d];}
 struct C{array<int,19>v;};vector<C>planes;
 for(int i=0;i<19;i++){C t{};t.v[i]=1;planes.push_back(t);}
 for(int i=0;i<19;i++)for(int j=0;j<i;j++)for(int s:{-1,1}){C t{};t.v[i]=1;t.v[j]=s;planes.push_back(t);}
 auto cost=[&](int w,int bit,int i){
 if(i==18)return int(bit==3);int h=i%9;return (bit>>(i/9)&1)*(h==0?1:S[w][h-1]);};
 int nn=planes.size();
 vector<array<int8_t,16>> low(L*nn),high(L*nn);for(int w=0;w<L;w++)for(int h=0;h<nn;h++){
 int vs[4]{};for(int bit=0;bit<4;bit++)for(int i=0;i<19;i++)vs[bit]+=cost(w,bit,i)*planes[h].v[i];for(int d=1;d<16;d++){
 int a=999,b=-999;for(int i=0;i<4;i++)if(d>>i&1){a=min(a,vs[i]);b=max(b,vs[i]);}assert(a>=-127&&b<=127);low[w*nn+h][d]=a;high[w*nn+h][d]=b;}}
 int cuts=0;bool dead=false;
 for(;;){int bef=cuts;for(int u=0;u<L&&!dead;u++)for(int v=0;v<=u&&!dead;v++)if(u!=v||N[u]>=2)for(int e=0;e<2;e++)if(E[u][v]>>e&1){
 int target[19]={};target[18]=2-e;target[0]=target[9]=14-e;
 for(int i=0;i<8;i++){target[1+i]=-4*S[u][i]-2*(1+(i>=4))-e*S[v][i];target[10+i]=-4*S[v][i]-2*(1+(i>=4))-e*S[u][i];}
 int mask[99],cap[99];bool no=false;for(int w=0;w<L;w++){cap[w]=N[w]-(u==w)-(v==w);if(!cap[w])continue;int d=0;for(int a=0;a<2;a++)for(int b=0;b<2;b++)
 if((E[u][w]>>a&1)&&(E[v][w]>>b&1)&&(T[(u*L+v)*L+w]>>(e+2*a+4*b)&1))d|=1<<(a+2*b);if(!d){no=true;break;}mask[w]=d;}
 for(int h=0;h<nn&&!no;h++){int tg=inner_product(target,target+19,planes[h].v.begin(),0),a=0,b=0;for(int w=0;w<L;w++)if(cap[w]){a+=cap[w]*low[w*nn+h][mask[w]];b+=cap[w]*high[w*nn+h][mask[w]];}no=tg<a||tg>b;}
 if(no){cuts++;E[u][v]=E[v][u]=E[u][v]^(1<<e);if(!E[u][v])dead=true;}}
 if(cuts==bef||dead)break;}
 if(dead){cout<<"EMPTY "<<cuts<<"\n";continue;}cout<<"LIVE "<<cuts<<" ";for(int u=0;u<L;u++)for(int v=0;v<=u;v++)cout<<E[u][v];cout<<"\n";
 }}
