#include<bits/stdc++.h>
using namespace std;using U=uint64_t;int pc(U x){return __builtin_popcountll(x);}int ct(U x){return __builtin_ctzll(x);}U bit(int p){return 1ull<<p;}
int H[]={18,34,12,68,40,80,96},p,q,ma[7],order[]={0,1,2},levels=2;U G[54];vector<array<int,7>>PP;long long nodes[3],mats[3],done[3],n7[3],n5[3],limit;bool cutoff=false,checkrank=true;int Dbudget,consumed=0;
void edge(int a,int b){G[a]^=bit(b);G[b]^=bit(a);}
bool legal(int a,int b){
 if(G[a]&bit(b))return false;if(pc(G[a]&G[b])>1)return false;
 for(U f=G[a];f;f&=f-1){int x=ct(f);if(pc(G[x]&G[b])+bool(G[x]&bit(b))>=2)return false;}
 for(U f=G[b];f;f&=f-1){int x=ct(f);if(pc(G[x]&G[a])+bool(G[x]&bit(a))>=2)return false;}return true;}
int rankq(int n,int prime){
 int b[54][54],r=0;for(int i=0;i<n;i++)for(int j=0;j<n;j++)b[i][j]=(100*prime+(prime==7?(4+3*(i==j)-bool(G[i]&bit(j))):(1+27*(i==j)-9*(G[i]&bit(j)?1:0))))%prime;
 for(int j=0;j<n;j++){int a=r;while(a<n&&!b[a][j])a++;if(a==n)continue;swap(b[a],b[r]);int f=1;while((f*b[r][j])%prime!=1)f++;for(int a=r+1;a<n;a++)if(b[a][j]){int x=prime-b[a][j]*f%prime;for(int k=j;k<n;k++)b[a][k]=(b[a][k]+x*b[r][k])%prime;}r++;}
 return r;
}
struct Row{U m,t;int ar[14],n,multi;};
struct Layer{
 int lv,hi,n0,rem[52]{},cap[52][52]{},minimum[52]{},id[8]{};vector<Row>rows;vector<int>hit[52];
 bool finish(int mask){
 if(cutoff)return false;mats[lv]++;if(!mask){++done[lv];if(checkrank&&n0+8>38&&rankq(n0+8,7)>38){n7[lv]++;return false;}if(checkrank&&n0+8>44&&rankq(n0+8,5)>44){n5[lv]++;return false;}
  if(lv+1==levels)return true;Layer next;return next.run(lv+1);}
 int i=ct(mask),a=i+n0;for(int j=i+1;j<8;j++)if(mask>>j&1){int b=j+n0;if(legal(a,b)){edge(a,b);bool good=finish(mask^(1<<i)^(1<<j));edge(a,b);if(good)return true;}}return false;}
 bool possible(int t){const Row&v=rows[t];if(v.multi+consumed>Dbudget)return false;for(int i=0;i<v.n;i++){int a=v.ar[i];if(!rem[a]||t<minimum[a])return false;for(int j=0;j<i;j++)if(!cap[a][v.ar[j]])return false;}return true;}
 bool rec(int dep){
 if(cutoff)return false;if(++nodes[lv],nodes[0]+nodes[1]+nodes[2]>limit&&limit){cutoff=true;return false;}if(dep==8){for(int i=0;i<n0;i++)if(rem[i])return false;return finish(255);}
 int best=-1,cost=100000000;for(int i=0;i<n0;i++)if(rem[i]){if(rem[i]>8-dep)return false;int n=0;for(int t:hit[i])if(possible(t)&&++n-rem[i]>=cost)break;if(n<rem[i])return false;if(n-rem[i]<cost){cost=n-rem[i];best=i;}}
 if(best<0)return false;int old=minimum[best],y=n0+dep;for(int t:hit[best])if(possible(t)){const Row&v=rows[t];bool ok=true;for(int j=0;j<dep;j++)if(pc(rows[id[j]].m&v.m)>2){ok=false;break;}if(!ok)continue;
 minimum[best]=t+1;id[dep]=t;edge(y,hi);
 for(int i=0;i<v.n;i++){int a=v.ar[i];--rem[a];edge(a,y);for(int j=0;j<i;j++){--cap[a][v.ar[j]];--cap[v.ar[j]][a];}}
 consumed+=v.multi;bool done=rec(dep+1);consumed-=v.multi;for(int i=0;i<v.n;i++){int a=v.ar[i];++rem[a];edge(a,y);for(int j=0;j<i;j++){++cap[a][v.ar[j]];++cap[v.ar[j]][a];}}edge(y,hi);
 if(done){minimum[best]=old;return true;}if(cutoff)break;
 }minimum[best]=old;return false;}
 bool run(int depth){lv=depth;hi=order[lv]*7;n0=28+8*lv;int col[2],n=0;for(int i:{0,7,14})if(i!=hi)col[n++]=i;
 for(int i=0;i<n0;i++)for(int j=0;j<n0;j++)cap[i][j]=2-bool(G[i]&bit(j))-pc(G[i]&G[j]);
 for(int b:col)for(int a=1;a<7;a++){rem[b+a]=cap[hi][b+a];assert(rem[b+a]==(a>=5?2:1));}for(int i=21;i<n0;i++)rem[i]=cap[hi][i];
 for(int a=col[0]+1;a<col[0]+7;a++)for(int b=col[1]+1;b<col[1]+7;b++)for(int d=0;d<128;d++){
 int nd=pc(d),multi=nd*(nd-1)/2;if(multi+consumed>Dbudget)continue;U zz=bit(a)|bit(b)|(U(d)<<21);vector<U> vv{zz};bool possible=true;
 for(int l=0;l<lv;l++){int v=7*order[l],ix=(a/7==order[l]?a:b)-v;assert(ix>0&&ix<7);if(ix<5)continue;vector<U>nn;for(int y=28+8*l;y<36+8*l;y++)if(rem[y])for(U z:vv)nn.push_back(z|bit(y));vv.swap(nn);}
 for(U s:vv){U m=s|bit(hi);bool valid=true;for(int i=0;i<n0;i++)if(pc(G[i]&m)+!!(m&bit(i))>2||((s&bit(i))&&!rem[i])){valid=false;break;}if(!valid)continue;
 Row v{};v.m=m;v.t=s;v.multi=multi;for(U f=s;f;f&=f-1)v.ar[v.n++]=ct(f);for(int i=0;i<v.n;i++)for(int j=0;j<i;j++)if(!cap[v.ar[i]][v.ar[j]])valid=false;if(!valid)continue;
 int t=rows.size();rows.push_back(v);for(int i=0;i<v.n;i++)hit[v.ar[i]].push_back(t);}
 }return rec(0);}
};
int main(int argc,char**argv){if(argc>1)levels=atoi(argv[1]);if(argc>2)limit=atoll(argv[2]);if(argc>3)for(int i=0;i<3;i++)order[i]=argv[3][i]-'0';if(argc>4)checkrank=atoi(argv[4]);array<int,7>o{0,1,2,3,4,5,6};do{PP.push_back(o);}while(next_permutation(o.begin(),o.end()));int e;
 while(cin>>p>>q>>e){for(int &a:ma)cin>>a;memset(G,0,sizeof G);memset(nodes,0,sizeof nodes);memset(mats,0,sizeof mats);memset(done,0,sizeof done);memset(n7,0,sizeof n7);memset(n5,0,sizeof n5);cutoff=false;
 auto ed=[&](int a,int b){G[a]|=bit(b);G[b]|=bit(a);};
 for(int h=0;h<3;h++)for(auto v:vector<pair<int,int>>{{0,1},{0,2},{0,3},{0,4},{1,2},{3,4},{5,6},{1,5},{3,5},{2,6},{4,6}})ed(7*h+v.first,7*h+v.second);ed(0,7);ed(0,14);ed(7,14);for(int i=0;i<7;i++){int h[]={H[i],H[PP[p][i]],H[PP[q][i]]};for(int z=0;z<3;z++)for(int j=0;j<7;j++)if(h[z]>>j&1)ed(21+i,7*z+j);for(int j=0;j<i;j++)if(ma[i]>>j&1)ed(21+i,21+j);}
 Dbudget=9-3*e;for(int a:ma){int k=pc(a);Dbudget-=k*(k-1)/2;}if(Dbudget<0)abort();consumed=0;Layer z;bool ans=z.run(0);cout<<(ans?"YES":cutoff?"OPEN":"NO")<<" "<<p<<" "<<q<<" "<<e;for(int k:ma)cout<<" "<<k;cout<<" |";for(int i=0;i<levels;i++)cout<<" "<<nodes[i]<<":"<<done[i]<<":"<<n7[i]<<":"<<n5[i];cout<<endl;}}
