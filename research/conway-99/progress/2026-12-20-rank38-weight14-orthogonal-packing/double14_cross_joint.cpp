#include<bits/stdc++.h>
using namespace std;struct Form{int id,g[21],c[21];};struct T{int a,b,c,d,u,v,w;};int X[9]={1,2,2,2,1,1,2,1,1};vector<T>V[9];int DD[9],N;array<T,9>tmp;vector<array<T,9>>profiles;using U=uint64_t;int pc(U a){return __builtin_popcountll(a);}int ct(U a){return __builtin_ctzll(a);}
void pp(int k){if(k<9){for(auto t:V[k])tmp[k]=t,pp(k+1);return;}for(int i=0;i<3;i++)for(int j=0;j<3;j++){int u=0,v=0,w=0;for(int s=0;s<3;s++)for(int t=0;t<3;t++){if(s==i||t==j)continue;int p=s==(i+1)%3?1:-1,q=t==(j+1)%3?1:-1;auto x=tmp[3*s+t];u+=p*x.u;v+=q*x.v;w+=p*q*x.w;}if(w ||(!DD[3*i+j]&&abs(u)+abs(v)!=2))return;}profiles.push_back(tmp);}
struct Item{int a,b,i;};long long nodes=0,maps=0;bool pairtest(Form &a,Form &b,int& rid){
 static int P[6][3]={{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{1,0,2}}; P[5][0]=2;P[5][1]=1;P[5][2]=0;for(int ar=0;ar<6;ar++)for(int br=0;br<6;br++){
  U am[6]{},bm[6]{};for(int j=0;j<21;j++)am[a.c[j]]|=1ULL<<j,bm[b.c[j]]|=1ULL<<j;
  for(int ip=0;ip<(int)profiles.size();ip++){auto&t=profiles[ip];vector<Item>Q;int cnt[2][6]{};
   for(int i=0;i<3;i++)for(int j=0;j<3;j++){int rs=2*P[ar][i],cs=2*P[br][j];int nn[]={t[3*i+j].a,t[3*i+j].b,t[3*i+j].c,t[3*i+j].d};for(int z=0;z<4;z++)for(int v=0;v<nn[z];v++){int aa=rs+z/2,bb=cs+z%2;Q.push_back({aa,bb,0});cnt[0][aa]++;cnt[1][bb]++;}}
   bool ok=true;for(int i=0;i<6;i++)if(cnt[0][i]>pc(am[i])||cnt[1][i]>pc(bm[i]))ok=false;if(!ok)continue;
   sort(Q.begin(),Q.end(),[&](auto&j,auto&k){int u=pc(am[j.a])*pc(bm[j.b]),v=pc(am[k.a])*pc(bm[k.b]);if(u!=v)return u<v;return tie(j.a,j.b)<tie(k.a,k.b);});
   int l[14],r[14];auto visit=[&](auto&&go,int k,U A,U B)->bool{nodes++;
    if(k==N){++maps;
 U g[42]{};int id[21],p=21;for(int j=0;j<N;j++)id[r[j]]=l[j];for(int j=0;j<21;j++)if(!(B>>j&1))id[j]=p++;
 for(int j=0;j<21;j++){g[j]|=a.g[j];for(U rem=b.g[j];rem;rem&=rem-1)g[id[j]]|=1ULL<<id[ct(rem)];}
 for(int j=0;j<p;j++)for(int i=0;i<j;i++)if(pc(g[i]&g[j])>2-int(g[j]>>i&1))return false; return true;}
    auto z=Q[k];U L=am[z.a]&~A,R0=bm[z.b]&~B;
    if(k&&Q[k-1].a==z.a&&Q[k-1].b==z.b)L&=~((2ULL<<l[k-1])-1);
    for(;L;L&=L-1){int v=ct(L);U R=R0;for(int j=0;j<k;j++)R&=(a.g[v]>>l[j]&1)?b.g[r[j]]:~b.g[r[j]];
     for(;R;R&=R-1){int w=ct(R);l[k]=v;r[k]=w;if(go(go,k+1,A|(1ULL<<v),B|(1ULL<<w)))return true;}}
    return false;};
   if(visit(visit,0,0,0)){rid=ip;return true;}
  }
 }
 return false;}
int main(int argc,char**av){
int d[9]; if(argc!=11)return 2; N=atoi(av[10]); for(int i=0;i<9;i++)DD[i]=atoi(av[i+1]);
for(int i=0;i<9;i++){int x=0;for(int t=0;t<3;t++)x+=DD[i/3*3+t]+DD[t*3+i%3];X[i]=x-2*DD[i]+N-12; if(X[i]<0) return 3;}
for(int i=0;i<9;i++)for(int a=0;a<=X[i];a++)for(int b=0;b<=X[i]-a;b++)for(int c=0;c<=X[i]-a-b;c++){int d=X[i]-a-b-c;V[i].push_back({a,b,c,d,a+b-c-d,a+c-b-d,a+d-b-c});}
pp(0);cout<<"profiles "<<profiles.size()<<"\n"<<flush;
set<int>live={0,3,10,13,19,38,39,40};ifstream f("double14-A2forms.tsv");Form s;vector<Form>forms;while(f>>s.id){for(int&j:s.c)f>>j;for(int&j:s.g)f>>j;if(live.count(s.id))forms.push_back(s);}
for(auto&a:forms)for(auto&b:forms){nodes=maps=0;int r=-1;bool ok=pairtest(a,b,r);cout<<a.id<<" "<<b.id<<" "<<ok<<" "<<r<<" "<<nodes<<" "<<maps<<"\n"<<flush;if(ok)return 0;}
}