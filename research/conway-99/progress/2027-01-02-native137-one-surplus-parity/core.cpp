#include <bits/stdc++.h>
using namespace std;
int e,n,k,r,d,ii,dt,cost,tag,A[10],B[10],vbase[10],ma[10],mb[10],U[10],src,nm,colTarget[4],rowTarget[4],hcol[4],hrow[4],M[4][4],singles;long long ct[10];
int pc(int z){return __builtin_popcount(z);}int par(int row,int i){return(row>>i)&1;}
int E0[5]={0,1,3,5,7},E1[5]={1,2,4,6,8};
bool sheet(int *x,int *y,int *deg,int *o,bool fully){
 int oldUsed=0; // allowed physical root common-neighbor slack
 for(int u=0;u<n;u++){
  int own=pc(U[u]),du=pc(x[u]),far=4+own-du;if(far<0)return false;
  if(fully && far>r)return false;
  if(fully && cost<=28 && abs(3*(1+(u==1))-own-par(U[u],1)+du+par(x[u],1)-e)>(cost>0))return false;
  int w=0;
  // no prior restriction on caps
  for(int v=0;v<u;v++)if(pc(x[u]&x[v])+pc(U[u]&U[v])>2-par(U[u],v))return false;
  if(fully){
   for(int v=0;v<n;v++){if(v!=u)w+=pc(U[u]&U[v]);if(par(x[u],v))w+=pc(y[v])-1;}
   if(3*far-ii+w>2*(n-1)-own)return false;
   // Every cost28 or 0 (or other short) is constrained by the exact fixed entries.
   int val=3*(1+(u==1))-own-par(U[u],1)+du+par(x[u],1)-e;oldUsed+=val*val;
  }
 }
 if(fully) *o+=oldUsed;
 for(int u=2;u<e;u++)if((x[E0[u]]&x[E1[u]])&&deg[u-2]==1)return false; // unpaid cannot have opposite cap
 return true;
}
bool code(bool full){
 int u2=0;if(!sheet(A,B,hrow,&u2,full)||!sheet(B,A,hcol,&u2,full)||u2>cost)return false;
 for(int u=0;u<n;u++)for(int v=0;v<n;v++)
  if(pc(U[u]&B[v])+pc(U[v]&A[u])>2-par(A[u],v))return false;
 return true;
}
struct Opt{int m;vector<int> sites,pair;};
using Family=array<int,16>;
vector<Family> decks(int *rows,int *cols,int *degs,bool onlyFirst){
 // residual bits on the opposite old shore. Equal-mask options can be reused if size<=2.
 int pop[8]={1,3,4,1,3,1,1,0},room[100]{},need[10]{};
 if(rows==A){int ox[]={1,3,4,1,3,1,1,0};copy(ox,ox+8,pop);}
 vector<Opt> opts[8];vector<Family> found;
 for(int j=0;j<n;j++){pop[rows[j]&7]--;need[j]=4+pc(U[j])-pc(cols[j]);
  if(need[j]<0||need[j]>r)return {};
  for(int q=0;q<j;q++){room[10*j+q]=2-par(U[j],q)-pc(cols[q]&cols[j])-pc(U[q]&U[j]);if(room[10*j+q]<0)return {};}
 }
 for(int s=0;s<(1<<n);s++){
  int f=4-pc(s),type=s&7;if(f<0||f>ii||pop[type]<=0)continue;
  int val=pc(s)+par(s,1)-e;if(cost<=28&&abs(val)>(cost>0))continue;
  bool ok=true;Opt z;z.m=s;
  for(int j=0;j<n;j++){
   if(pc(s&U[j])>2-par(s,j)||pc(s&rows[j])>2)ok=false;
   if(par(s,j)){z.sites.push_back(j);if(!need[j])ok=false;
    for(int q=0;q<j;q++)if(par(s,q)){z.pair.push_back(10*j+q);if(room[10*j+q]<=0)ok=false;}}
  }
  if(ok)opts[type].push_back(z);
 }
 vector<int> ord;for(int j=0;j<8;j++)for(int q=0;q<pop[j];q++)ord.push_back(j);
 if((int)ord.size()!=r)return {};
 stable_sort(ord.begin(),ord.end(),[&](int x,int y){return opts[x].size()<opts[y].size();});
 Family used{};
 auto rec=[&](auto self,int t,int st)->void{
  if(onlyFirst&&!found.empty())return;
  if(t==r){
   for(int j=0;j<n;j++)if(need[j])return;
   for(int j=0;j<k;j++){
    int P=3<<(3+2*j),g=0;for(int u=0;u<n;u++)if((rows[u]&P)==P)g++;
    for(int u=0;u<r;u++)if((used[u]&P)==P)g++;
    if(g!=degs[j]-1)return;
   }
   found.push_back(used);return;
  }
  int type=ord[t];
  for(int z=st;z<(int)opts[type].size();z++){
   auto &o=opts[type][z];bool ok=true;
   for(int h:o.sites)if(!need[h])ok=false;
   for(int h:o.pair)if(!room[h])ok=false;
   for(int u=0;u<t;u++)if(pc(o.m&used[u])>2)ok=false;if(!ok)continue;
   for(int h:o.sites)need[h]--;for(int h:o.pair)room[h]--;
   used[t]=o.m;self(self,t+1,t+1<r&&ord[t+1]==type?z:0);
   for(int h:o.sites)need[h]++;for(int h:o.pair)room[h]++;
  }
 };
 rec(rec,0,0);return found;
}
void done(){
 if(!code(true))return;ct[0]++;
 auto left=decks(A,B,hcol,true);if(left.empty())return;ct[1]++;
 auto right=decks(B,A,hrow,true);if(right.empty())return;ct[2]++;
 
}
void leg(int pos,int budget){
 if(budget<0)return;
 if(pos==k*k){if(!budget)done();return;}
 int u=pos/k,v=pos%k;if(!M[u][v]){leg(pos+1,budget);return;}
 int pa=3+2*u,pb=3+2*v;
 for(int z : {1,2,4,8,3,5,6,9,10,12}){
  int use=pc(z)==1;if(use>budget)continue;
  if((z==3||z==12)&&hcol[v]==1)continue;
  if((z==5||z==10)&&hrow[u]==1)continue;
  A[pa]|=(z&3)<<pb;A[pa+1]|=(z>>2)<<pb;
  B[pb]|=((z&1)|((z>>1)&2))<<pa;B[pb+1]|=(((z>>1)&1)|((z>>2)&2))<<pa;
  bool ok=true;
  // Keep both endpoint orders.
  // delay whole 18-point codegree test until an edge pair of rows is assigned
  if(ok && (v!=k-1||code(false)))leg(pos+1,budget-use);
  A[pa]&=~(3<<pb);A[pa+1]&=~(3<<pb);B[pb]&=~(3<<pa);B[pb+1]&=~(3<<pa);
 }
}
int main(int argc,char**argv){
 int count;cin>>count>>e>>d;assert((e==4||e==5)&&d>=1&&d<=e-2);n=2*e-1;k=e-2;r=14-n;
 for(int j=0;j<e;j++){U[E0[j]]|=1<<E1[j];U[E1[j]]|=1<<E0[j];}
 for(int ix=0;ix<count;ix++){
 cin>>tag>>ii>>dt;for(int u=0;u<n;u++)cin>>ma[u];for(int u=0;u<n;u++)cin>>mb[u];
 if(argc>1&&(tag<atoi(argv[1])||tag>=atoi(argv[2])))continue;
 fill(A,A+n,0);fill(B,B+n,0);fill(ct,ct+10,0);
 for(int u=0;u<n;u++)for(int v=0;v<n;v++)if((u<3&&par(ma[v],u))||(v<3&&par(mb[u],v))){A[u]|=1<<v;B[v]|=1<<u;}
 int C=2*(e*e-2*e+d)-dt;cost=14*(C-2*e*e+4*e+2);
 singles=dt;
 for(int u=0;u<e;u++)for(int v=0;v<e;v++)if(u<2||v<2){
  int mask=(1<<E0[v])|(1<<E1[v]),sum=pc(A[E0[u]]&mask)+pc(A[E1[u]]&mask);if(sum==1)singles--;
 }
 // rmask,cmask mark isolated one-holes; rp,cp are actual opposite-capped isolated edges.
 for(int rmask=0;rmask<(1<<k);rmask++)for(int cmask=0;cmask<(1<<k);cmask++){
 if(pc(rmask)!=d-1 || pc(cmask)!=d-2)continue;
 for(int rp=0;rp<(1<<k);rp++)for(int cp=0;cp<(1<<k);cp++){
 if((rmask&rp)||(cmask&cp))continue;
 bool bad=false;for(int j=0;j<e;j++){
 int a=ma[E0[j]],b=ma[E1[j]];if(min(a,b)==0&&max(a,b)==1&&j<2)bad=true;
 }
 if(!bad)continue;
 for(int u=0;u<k;u++){hrow[u]=1+par(rp,u);hcol[u]=1+par(cp,u);
   rowTarget[u]=e-2+par(rmask,u); colTarget[u]=e-2+par(cmask,u);
   for(int v=0;v<2;v++){
    int mask=(1<<E0[v])|(1<<E1[v]);
    if((A[3+2*u]|A[4+2*u])&mask)rowTarget[u]--;
    if((B[3+2*u]|B[4+2*u])&mask)colTarget[u]--;
   }
  }
  if(!code(false))continue;
  for(int bits=0;bits<(1<<(k*k));bits++){
   int aa[4]{},bb[4]{};for(int u=0;u<k;u++)for(int v=0;v<k;v++){aa[u]+=M[u][v]=par(bits,k*u+v);bb[v]+=M[u][v];}
   bool ok=true;for(int u=0;u<k;u++)if(aa[u]!=rowTarget[u]||bb[u]!=colTarget[u])ok=false;
   if(ok)leg(0,singles);
  }
 }
 }
 cout<<"TAG "<<tag<<" "<<ct[0]<<" "<<ct[1]<<" "<<ct[2]<<endl;
 }
}

