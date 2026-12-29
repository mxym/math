#include <bits/stdc++.h>
using namespace std;using W=uint64_t;using H=__uint128_t;using I=__int128_t; const int n=35; W A[49]; vector<W> C;int R[35][35],nc; int pc(W x){return __builtin_popcountll(x);}
using List=vector<W>; struct Row{List marks;vector<W> ed;};struct triple{int a,b,c;};
FILE* gridfile=nullptr;FILE* terminalfile=nullptr;int idxroot=0;long long ca,cb,assign,ext0,r7cnt,psdcnt,limitN;bool verbose=false,found=false;
bool comp(W w,W v){if((w&A[2])==(v&A[2]))return false;W h=w&v;int l=pc(h);if(l>2)return false;if(l==2&&R[__builtin_ctzll(h)][__builtin_ctzll(h&(h-1))]<2)return false;return true;}
bool canedge(W w,W v){if(pc(w&v)>1)return false;for(W q=w;q;q&=q-1){int i=__builtin_ctzll(q);if(pc(A[i]&v)>=2-((v>>i)&1))return false;}
 for(W q=v;q;q&=q-1){int i=__builtin_ctzll(q);if(pc(A[i]&w)>=2-((w>>i)&1))return false;}return true;}
void match(List const&l,int u,List&ed,vector<Row>&res){
 if(!u){res.push_back({l,ed});return;}
 int i=__builtin_ctz(u);u^=1<<i;
 for(int t=u;t;t&=t-1){int j=__builtin_ctz(t);if(canedge(l[i],l[j])){ed[i]|=1ull<<j;ed[j]|=1ull<<i;match(l,u^(1<<j),ed,res);ed[i]^=1ull<<j;ed[j]^=1ull<<i;}}}
vector<Row> getrow(int i){
 int d=14-pc(A[i]);assert(d==5||d==6);H tar=0;for(int j=0;j<n;j++)if(i!=j)tar+=H(R[i][j])<<(3*j);
 List c;vector<H> enc;for(int j=0;j<nc;j++)if((C[j]>>i)&1){W w=C[j];c.push_back(w);H e=0;for(W u=w^(1ull<<i);u;u&=u-1)e|=H(1)<<(3*__builtin_ctzll(u));enc.push_back(e);}
 vector<Row>res;int v=c.size();vector<vector<char>> cmp(v,vector<char>(v));for(int a=0;a<v;a++)for(int b=0;b<a;b++)cmp[a][b]=cmp[b][a]=comp(c[a],c[b]);map<H,vector<triple>>bank;
 for(int a=0;a<v;a++)for(int b=a+1;b<v;b++)if(cmp[a][b]){
  if(d==5)bank[enc[a]+enc[b]].push_back({a,b,-1});else for(int j=b+1;j<v;j++)if(cmp[a][j]&&cmp[b][j])bank[enc[a]+enc[b]+enc[j]].push_back({a,b,j});
 }
 for(int a=0;a<v;a++)for(int b=a+1;b<v;b++)if(cmp[a][b])for(int j=b+1;j<v;j++)if(cmp[a][j]&&cmp[b][j]){
 auto key=tar-enc[a]-enc[b]-enc[j];auto z=bank.find(key);if(z==bank.end())continue;
 for(auto s:z->second){
 int last=s.c<0?s.b:s.c;if(last>=a)continue;vector<int> ids={s.a,s.b};if(s.c>=0)ids.push_back(s.c);ids.push_back(a);ids.push_back(b);ids.push_back(j);
 bool good=1;for(int x:ids)for(int y:ids)if(y<x&&!cmp[x][y])good=0;if(!good)continue;
 List l;int u=0;for(int x:ids){int k=l.size();if(!pc(c[x]&A[i]))u|=1<<k;l.push_back(c[x]);}List ed(d,0);match(l,u,ed,res);}}
 return res;
}
int rank7(W*G,int n){int M[49][49];int iv[]={0,1,4,5,2,3,6};for(int i=0;i<n;i++)for(int j=0;j<n;j++)M[i][j]=i==j?0:((G[i]>>j)&1)?6:1;
// 27I+J-9A = diag0, adjacent -8=6, nonadjacent1
 int r=0;for(int j=0;j<n;j++){int p=r;while(p<n&&!M[p][j])++p;if(p==n)continue;
 if(p!=r)for(int k=j;k<n;k++)swap(M[p][k],M[r][k]);
 int t=iv[M[r][j]];for(int i=r+1;i<n;i++)if(M[i][j]){int q=(7-M[i][j])*t%7;for(int k=j;k<n;k++)M[i][k]=(M[i][k]+q*M[r][k])%7;}
 if(++r>38)return r;}return r;}
bool quadratic(W*G,int n,int mode){int K[49][49];long double L[49][49]={};
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)K[i][j]=i==j?(mode?28:42):((G[i]>>j)&1)?(mode?-8:9):(mode?1:-2);
 int ord[49];iota(ord,ord+n,0);for(int i=0;i<n;i++)for(int j=0;j<n;j++)L[i][j]=K[i][j];
 long double Q[49][49]={};for(int i=0;i<n;i++)Q[i][i]=1;
 for(int k=0;k<n;k++){int x=k;for(int i=k+1;i<n;i++)if(L[i][i]>L[x][x])x=i;
 if(x!=k){for(int i=0;i<n;i++){swap(L[k][i],L[x][i]);swap(Q[k][i],Q[x][i]);}for(int i=0;i<n;i++)swap(L[i][x],L[i][k]);}
 if(L[k][k]<-1e-8L){long double ma=1e-15;for(int i=0;i<n;i++)ma=max(ma,abs(Q[k][i]));int64_t w[49];for(int i=0;i<n;i++)w[i]=llroundl(100000*Q[k][i]/ma);I val=0;for(int i=0;i<n;i++)for(int j=0;j<n;j++)val+=I(w[i])*w[j]*K[i][j];if(val<0)return false;return true;}
 if(L[k][k]<1e-8L){
// Check any remaining negative diagonal, not just largest
 for(int a=k;a<n;a++)if(L[a][a]<-1e-8){long double ma=1e-15;for(int i=0;i<n;i++)ma=max(ma,abs(Q[a][i]));int64_t w[49];for(int i=0;i<n;i++)w[i]=llroundl(100000*Q[a][i]/ma);I val=0;for(int i=0;i<n;i++)for(int j=0;j<n;j++)val+=I(w[i])*w[j]*K[i][j];if(val<0)return false;}return true;}
 for(int a=k+1;a<n;a++){long double v=L[a][k]/L[k][k];for(int b=0;b<n;b++)Q[a][b]-=v*Q[k][b];for(int b=k+1;b<n;b++)L[a][b]-=v*L[k][b];}}
 return true;}
void run(Row const&l,Row const&r){
 int d=l.marks.size(),e=r.marks.size(),N=n+d+e; List D=l.marks;D.insert(D.end(),r.marks.begin(),r.marks.end());for(W u:l.marks)for(W v:r.marks)if(!comp(u,v))return;ca++;
 vector<int>left,right;for(int i=0;i<d;i++){int h=2-pc(l.marks[i]&A[1]);if(h<0||h>1)return;if(h)left.push_back(i);}for(int j=0;j<e;j++){int h=2-pc(r.marks[j]&A[0]);if(h<0||h>1)return;if(h)right.push_back(j);}
 if(left.size()!=right.size())return;cb++;
 do{if(found)return;if(limitN&&assign>=limitN){found=true;return;}
  bool good=1;for(int k=0;k<(int)left.size();k++)if(!canedge(l.marks[left[k]],r.marks[right[k]])){good=0;break;}if(!good)continue;assign++;
  W G[49]={};copy(A,A+n,G);for(int k=0;k<d+e;k++){W w=D[k];G[n+k]=w;for(;w;w&=w-1)G[__builtin_ctzll(w)]|=1ull<<(n+k);}
  for(int k=0;k<d;k++)G[n+k]|=l.ed[k]<<n;for(int j=0;j<e;j++)G[n+d+j]|=r.ed[j]<<(n+d);
  for(int k=0;k<(int)left.size();k++){int a=n+left[k],b=n+d+right[k];G[a]|=1ull<<b;G[b]|=1ull<<a;}
  for(int i=0;i<N&&good;i++)for(int j=0;j<i;j++)if(pc(G[i]&G[j])>2-(G[i]>>j&1)){good=0;break;}if(!good)continue;ext0++; if(gridfile){unsigned char n0=N;fwrite(&n0,1,1,gridfile);for(int i=0;i<N;i++){unsigned char h[8];for(int t=0;t<8;t++)h[t]=G[i]>>(8*t);fwrite(h,1,8,gridfile);}} if(rank7(G,N)>38)continue;r7cnt++; if(terminalfile){fprintf(terminalfile,"%d %d",idxroot,N);for(int i=0;i<N;i++)fprintf(terminalfile," %llu",(unsigned long long)G[i]);fputc(10,terminalfile);}if(!quadratic(G,N,0)||!quadratic(G,N,1))continue;psdcnt++;if(verbose){for(int i=0;i<N;i++)cout<<G[i]<<" ";cout<<"\n";}found=true;
 }while(next_permutation(right.begin(),right.end()));}
int main(int ac,char**av){ifstream b(av[1]),m(av[2]);int idx=0;string s;limitN=0;if(ac==7){gridfile=fopen(av[5],"wb");terminalfile=fopen(av[6],"w");assert(gridfile&&terminalfile);}
 while(b>>s){for(int j=0;j<n;j++)b>>A[j];int id,ok;m>>id>>ok>>nc;assert(id==idx+1);C.resize(nc);for(int j=0;j<nc;j++)m>>C[j];for(int i=0;i<n;i++)for(int j=0;j<n;j++)R[i][j]=2-(A[i]>>j&1)-pc(A[i]&A[j]);if(idx<atoi(av[3])||idx>=atoi(av[4])||!ok){idx++;continue;}
  idxroot=idx;ca=cb=assign=ext0=r7cnt=psdcnt=0;found=false;auto L=getrow(0),R0=getrow(1);for(auto&l:L){for(auto&r:R0){run(l,r);if(found)break;}if(found)break;}
 cout<<idx<<" "<<L.size()<<" "<<R0.size()<<" "<<ca<<" "<<cb<<" "<<assign<<" "<<ext0<<" "<<r7cnt<<" "<<psdcnt<<" "<<found<<endl;assert(!found);idx++;}
}
