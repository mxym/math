#include<bits/stdc++.h>
using namespace std;using U=uint64_t;using V=vector<int>;int pc(U m){return __builtin_popcountll(m);}int ct(U m){return __builtin_ctzll(m);}
int main(int argc,char**av){int start=argc>1?atoi(av[1]):1,end=argc>2?atoi(av[2]):44;long long limit=argc>3?atoll(av[3]):100000000;ifstream f("double14-A2forms.tsv");int id,C[21],G[21];while(f>>id){for(auto&c:C)f>>c;for(auto&g:G)f>>g;if(id<start||id>=end)continue;int ca[21][21],co[3][21];for(int h=0;h<3;h++)for(int a=0;a<21;a++)co[h][a]=(C[a]/2==h)?0:(C[a]/2==((h+1)%3)?1:-1)*(C[a]%2?1:-1);
 vector<pair<int,int>>qs;vector<int>aux;for(int a=0;a<21;a++)for(int b=a;b<21;b++){ca[a][b]=ca[b][a]=(a==b)?14-pc(G[a]):2-((G[a]>>b)&1)-pc(G[a]&G[b]);if(a==b||!ca[a][b])continue;bool t=0;for(int h=0;h<3;h++)if(co[h][a]&&co[h][a]==co[h][b])t=1;if(t){assert(ca[a][b]==1);qs.emplace_back(a,b);}}
 assert(qs.size()<64);int nr=qs.size();vector<V>dom(nr);V W,Dc[3],DD[3],isD,hs;vector<U>mask;V ub,bas;array<U,3>Dold{};for(int h=0;h<3;h++)for(int k=0;k<21;k++)if(!co[h][k]){
 int u=0;for(int j=0;j<21;j++)if(co[h][j])u+=(G[k]>>j)&1;if(u==4)Dold[h]|=1ull<<k;}
 int cap[3];for(int h=0;h<3;h++){int ct=0;for(int k=0;k<21;k++)if(Dold[h]>>k&1)ct+=pc(Dold[h]&G[k]);cap[h]=3-ct/2;}
 ifstream in("double14-A2words-"+to_string(id)+".tsv");int m,b,c[3];while(in>>m>>b>>c[0]>>c[1]>>c[2]){U ma=0;int j=W.size();for(int q=0;q<nr;q++){auto [a,b]=qs[q];if(m>>a&m>>b&1){ma|=1ull<<q;dom[q].push_back(j);}}
 int di=0;for(int h=0;h<3;h++){int d=0;for(int k=0;k<21;k++)if(co[h][k])d+=(m>>k)&1;if(d==4)di|=1<<h;Dc[h].push_back(c[h]);}
 assert(bool(di)==bool(ma));W.push_back(m);mask.push_back(ma);hs.push_back(di);ub.push_back(b);if(!ma)bas.push_back(j);
 }
 int n=W.size();V allow(n,1),sel;long long nodes=0,sol=0,rem=0;int mi=99,mx=0;bool cut=0;map<int,long long>hist;ofstream out("double14-A2covers-"+to_string(id)+".tsv");auto rec=[&](auto&&me,U target,V A)->void{
 if(++nodes>limit){cut=1;return;}if(!target){sol++;mi=min(mi,(int)sel.size());mx=max(mx,(int)sel.size());hist[sel.size()]++;
 // all residual non-D must cover every physical quota after all D-old contacts.
 int hsup=0,cc[21][21]{};for(int j:bas)if(A[j]){int m=W[j],u=ub[j];if(pc(m)>=3)u=min(u,1);for(int a=0;a<21;a++)if(m>>a&1)for(int b=a;b<21;b++)if(m>>b&1)u=min(u,ca[a][b]);if(u<=0)continue;hsup+=u;
 for(int a=0;a<21;a++)if(m>>a&1)for(int b=a;b<21;b++)if(m>>b&1)cc[a][b]+=u;}
 if(hsup<78-(int)sel.size())return;for(int a=0;a<21;a++)for(int b=a;b<21;b++)if(cc[a][b]<ca[a][b])return;
 rem++; for(int a:sel)out<<W[a]<<' ';out<<'\n';return;}
 int qx=-1,low=100000;for(U z=target;z;z&=z-1){int q=ct(z),s=0;for(int j:dom[q])s+=A[j];if(s<low)low=s,qx=q;}if(!low)return;
 for(int j:dom[qx])if(A[j]){bool good=true;for(int h=0;h<3;h++)if(Dc[h][j]>cap[h])good=false;int m=W[j];for(int a=0;a<21&&good;a++)if(m>>a&1)for(int b=a;b<21;b++)if((m>>b&1)&&ca[a][b]<=0)good=false;if(!good)continue;
 V B=A;U t=mask[j];for(int k=0;k<n;k++)if(B[k]&&((mask[k]&t)||pc(W[k]&m)>2))B[k]=0;
 for(int a=0;a<21;a++)if(m>>a&1)for(int b=a;b<21;b++)if(m>>b&1)ca[a][b]--;
 for(int h=0;h<3;h++)cap[h]-=Dc[h][j];sel.push_back(j);me(me,target&~t,B);sel.pop_back();for(int h=0;h<3;h++)cap[h]+=Dc[h][j];
 for(int a=0;a<21;a++)if(m>>a&1)for(int b=a;b<21;b++)if(m>>b&1)ca[a][b]++;
 if(cut)return;}};rec(rec,(1ull<<nr)-1,allow);cout<<id<<" req "<<nr<<" nodes "<<nodes<<" exact "<<sol<<" pass "<<rem<<" size "<<mi<<":"<<mx<<" cut "<<cut<<" hist";for(auto v:hist)cout<<" "<<v.first<<":"<<v.second;cout<<endl;
 }}
