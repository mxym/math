#include <bits/stdc++.h>
using namespace std;using U=unsigned;using L=unsigned long long;typedef array<int,6> V;struct T{V wi,am;int rank;};struct W{int w,a,b;array<int,4>h;};int invv[]={0,1,4,5,2,3,6};int mo(int a){return (a%7+7)%7;}vector<W>a;vector<vector<char>>G;int qb[12][12],n,deg[12],K[12][12];U mm[12],sm[1000],wm[1000],bb[12];int ind[12];map<L,vector<T>>pmap;
L key(T&z){L t=0;for(int x:z.wi)t+=(1ULL<<(4*a[x].a))+(1ULL<<(4*a[x].b));return t;}
long long cnt[10]={},nrFree[37]={};int Nrow;array<array<int,37>,100> E;vector<int>pv;
void row(){E[Nrow++].fill(0);}
int Red(){int d=0;pv.clear();
 for(int k=0;k<36;k++){int r=d;while(r<Nrow&&!E[r][k])r++;if(r==Nrow)continue;swap(E[r],E[d]);int s=invv[E[d][k]];for(int j=k;j<=36;j++)E[d][j]=E[d][j]*s%7;
  for(int i=0;i<Nrow;i++)if(i!=d&&E[i][k]){s=E[i][k];for(int j=k;j<=36;j++)E[i][j]=(E[i][j]+49-s*E[d][j])%7;}
  pv.push_back(k);d++;
 }
 for(int i=d;i<Nrow;i++)if(E[i][36])return -1;return d;
}
void join(const T&p,const T&q){
 cnt[0]++;int c[12][12]={};for(int i=0;i<12;i++){ind[i]=(i<6?p.wi[i]:q.wi[i-6]);mm[i]=(i<6?p.am[i]:q.am[i-6]<<6);deg[i]=__builtin_popcount(mm[i])+1;int x=ind[i];if(++c[a[x].a][a[x].b]>qb[a[x].a][a[x].b])return;}
 cnt[1]++;int H[4][12];for(int i=0;i<4;i++)for(int j=0;j<12;j++)H[i][j]=a[ind[j]].h[i];int rr=0;vector<int>lead;for(int k=0;k<12&&rr<4;k++){
 int r=rr;while(r<4&&!H[r][k])r++;if(r==4)continue;for(int j=0;j<12;j++)swap(H[rr][j],H[r][j]);int s=invv[H[rr][k]];for(int j=k;j<12;j++)H[rr][j]=H[rr][j]*s%7;
 for(int i=0;i<4;i++)if(i!=rr&&H[i][k]){s=H[i][k];for(int j=k;j<12;j++)H[i][j]=(H[i][j]+49-s*H[rr][j])%7;}lead.push_back(k);rr++;}
 vector<array<int,12>> Z;for(int j=0;j<12;j++)if(find(lead.begin(),lead.end(),j)==lead.end()){array<int,12>z{};z[j]=1;for(int k=0;k<rr;k++)z[lead[k]]=mo(-H[k][j]);Z.push_back(z);}
 for(int i=0;i<12;i++)for(int j=0;j<12;j++)K[i][j]=mo(G[ind[i]][ind[j]]+3*int(i==j)-int(mm[i]>>j&1u));
 Nrow=0;for(int i=0;i<12;i++){row();for(int j=0;j<6;j++)E[Nrow-1][i<6?6*i+j:6*j+i-6]=1;E[Nrow-1][36]=deg[i];}
 for(int i=0;i<6;i++)for(int j=0;j<6;j++)if(__builtin_popcount(sm[ind[i]]&sm[ind[6+j]])>=2){row();E[Nrow-1][6*i+j]=1;}
 for(int ia=0;ia<(int)Z.size();ia++)for(int ib=0;ib<=ia;ib++){auto&u=Z[ia];auto&v=Z[ib];int val=0;row();auto&r=E[Nrow-1];for(int i=0;i<12;i++)if(u[i])for(int j=0;j<12;j++)if(v[j])val+=u[i]*K[i][j]*v[j];r[36]=val%7;for(int i=0;i<6;i++)for(int j=0;j<6;j++)r[6*i+j]=(u[i]*v[6+j]+u[6+j]*v[i])%7;}
 int rank=Red();if(rank<0)return;cnt[2]++;vector<int>non;for(int j=0;j<36;j++)if(find(pv.begin(),pv.end(),j)==pv.end())non.push_back(j);nrFree[non.size()]++;assert(non.size()<25);
 for(unsigned z=0;z<(1u<<non.size());z++){int x[36]={};bool ok=1;for(int j=0;j<(int)non.size();j++)x[non[j]]=int(z>>j&1);
 for(int i=0;i<rank;i++){int val=E[i][36];for(int a:non)val-=E[i][a]*x[a];x[pv[i]]=mo(val);if(x[pv[i]]>1){ok=false;break;}}if(!ok)continue;cnt[3]++;U adj[12];copy(mm,mm+12,adj);
 for(int i=0;i<6;i++)for(int b=0;b<6;b++)if(x[6*i+b]){adj[i]|=1u<<(6+b);adj[6+b]|=1u<<i;}
 for(int i=0;i<12&&ok;i++)for(int j=0;j<i;j++)if(__builtin_popcount(adj[i]&adj[j])+__builtin_popcount(sm[ind[i]]&sm[ind[j]])+__builtin_popcount(wm[ind[i]]&wm[ind[j]])+int(adj[i]>>j&1)>2){ok=false;break;}
 if(ok){cnt[4]++;if(cnt[4]<5){printf("UNRESOLVED ");for(int i:ind)printf("%d ",i);printf(" masks ");for(U w:adj)printf("%u ",w);puts("");}}
 }}
bool parse(string&line,T&s){if(line.rfind("ROW ",0)!=0)return false;istringstream r(line);string k;r>>k;for(int&x:s.wi)r>>x;r>>s.rank;for(int&x:s.am)r>>x;return true;}
long long checkedRows(const char*name){ifstream f(name);assert(f);string l;long long n=0,w=-1;int tails=0,boxes=0;while(getline(f,l)){if(l.rfind("ROW ",0)==0)n++;if(l.find(" shapes ")!=string::npos)boxes++;if(l.rfind("rk0=",0)==0){tails++;long long a,b,c,d,e;assert(sscanf(l.c_str(),"rk0=%lld rk1=%lld rk2=%lld rk3=%lld rk4=%lld",&a,&b,&c,&d,&e)==5);w=a+b+c+d+e;}}assert(tails==1&&boxes==37&&n==w);return n;}
int main(int argc,char**argv){FILE*f=fopen("global4-2164.in","r");int nr,t;fscanf(f,"%d",&nr);for(int i=0;i<24*24+30;i++)fscanf(f,"%d",&t);U wm0[1000]{};for(int i=0;i<nr;i++){fscanf(f,"%d",&t);for(int j=0;j<4;j++){fscanf(f,"%d",&t);wm0[i]|=1u<<t;}}fclose(f);
 f=fopen(argv[1],"r");assert(f);fscanf(f,"%d",&n);a.resize(n);G.resize(n,vector<char>(n));for(int i=0;i<n;i++){fscanf(f,"%d%d%d",&a[i].w,&a[i].a,&a[i].b);for(int&h:a[i].h)fscanf(f,"%d",&h);sm[i]=(1u<<a[i].a)|(1u<<a[i].b);wm[i]=wm0[a[i].w];}for(auto&v:G)for(auto&h:v){fscanf(f,"%d",&t);h=t;}for(auto&v:qb)for(auto&h:v)fscanf(f,"%d",&h);fclose(f);
 long long npComplete=checkedRows(argv[2]),nmComplete=checkedRows(argv[3]);ifstream fp(argv[2]);string ln;T t0;int pp=0,nq=0;while(getline(fp,ln))if(parse(ln,t0)&&t0.rank<4){pmap[key(t0)].push_back(t0);pp++;}
 ifstream fq(argv[3]);while(getline(fq,ln))if(parse(ln,t0)){nq++;auto it=pmap.find(key(t0));if(it!=pmap.end())for(auto&p:it->second)join(p,t0);}assert(nq==nmComplete&&pp<=npComplete);printf("RESULT defplus=%d allminus=%d loadpairs=%lld qbpairs=%lld mod7pairs=%lld binarycross=%lld paircap=%lld\n",pp,nq,cnt[0],cnt[1],cnt[2],cnt[3],cnt[4]);}

