void resetPair(); int allowPair(uint64_t x,int bx,uint64_t y,int by);
namespace Ex{

using namespace std;using M=uint64_t;int bc(M a){return __builtin_popcountll(a);}int ctz(M a){return __builtin_ctzll(a);}
struct Site{int c,b;M k;};struct Group{int c,b,num,l;bool must;};struct Row{int g;M m;};
struct Eq{int lo,hi;vector<int>cols;};struct Obj{int st=0;vector<int>eqs;};
int coreN=33,eO,maxd=4,nodes=0,limit=10000;long long evs[12],depC[10],sumOpts[10];struct Outcome{int live=0,open=0;};
int val(int i,int m,const Site&r){return i<4?((i+m)%2?1:-(i!=m)):-int(r.b>>m&1);}
bool solve(vector<Site>const&K,vector<Group>const&G,vector<Row>&X,int dep){int n=K.size();depC[dep]++;if(++nodes>limit){evs[10]++;return true;}
 vector<M>sat(n);int q4=5-eO/4;M hit=0;int tau[64];
 for(int i=0;i<n;i++){tau[i]=bc((K[i].k>>8)&1023)/2;if(tau[i]==2)hit|=M(1)<<i;
 for(int j=0;j<i;j++){int common=bc(K[i].k&K[j].k),tar=2-int(K[i].k>>j&1);if(common>tar){evs[0]++;return false;}if(common==tar)sat[i]|=M(1)<<j,sat[j]|=M(1)<<i;}}
 q4-=bc(hit);if(q4<0)return false;
 vector<Row>q;for(auto z:X){
 if(!q4&&bc((z.m>>8)&1023)==4)continue;
 bool good=true;for(M u=z.m;u&&good;u&=u-1)if(sat[ctz(u)]&z.m)good=false;
 for(int i=0;i<n&&good;i++)if(bc(z.m&K[i].k)>2-int(z.m>>i&1))good=false;
 if(good)q.push_back(z);}
 X.swap(q);vector<int>nums(G.size());for(auto z:X)nums[z.g]++;
 for(int g=0;g<(int)G.size();g++)if(G[g].must&&nums[g]<G[g].num){evs[1]++;return false;}
 vector<Eq>eq;vector<Obj>vv(X.size());auto newE=[&](int b){eq.push_back({b,0,{}});return int(eq.size())-1;};auto connect=[&](int k,int r){eq[r].cols.push_back(k);eq[r].hi++;vv[k].eqs.push_back(r);};
 int occ=newE(99-n),p4=newE(q4),type[80],dg[64],pair_[64][64],resB[64][4],twin[64],e4[64];
 for(int g=0;g<(int)G.size();g++)type[g]=G[g].must?newE(G[g].num):-1;
 for(int i=0;i<n;i++){auto &v=K[i];dg[i]= newE(14-bc(v.k));
 for(int j=0;j<i;j++)pair_[j][i]=newE(2-int(v.k>>j&1)-bc(v.k&K[j].k));
 for(int j=0;j<4;j++){int r=4+4*val(i,j,v);for(M x=v.k;x;x&=x-1){int l=ctz(x);r+=val(l,j,K[l]);}resB[i][j]=newE(r);}
 if(i>=8&&i<18)e4[i]=newE(2-tau[i]-bc(v.k&hit));}
 for(int k=0;k<(int)X.size();k++){auto &r=X[k];auto &g=G[r.g];connect(k,occ);if(type[r.g]>=0)connect(k,type[r.g]);bool f4=(bc((r.m>>8)&1023)==4);if(f4)connect(k,p4);
 for(M x=r.m;x;x&=x-1){int i=ctz(x);connect(k,dg[i]);if(i>=8&&i<18&&f4)connect(k,e4[i]);
 for(int j=0;j<4;j++)if(g.b>>j&1)connect(k,resB[i][j]);
 for(M y=x&(x-1);y;y&=y-1)connect(k,pair_[i][ctz(y)]);}}
 vector<int>todo;vector<char>flag(eq.size());auto add=[&](int j){if(!flag[j]){flag[j]=1;todo.push_back(j);}};for(int j=0;j<(int)eq.size();j++)add(j);
 while(todo.size()){int j=todo.back();todo.pop_back();flag[j]=0;auto& r=eq[j];if(r.lo<0||r.hi<r.lo){evs[2]++;return false;}
 bool absent=!r.lo,present=r.lo==r.hi;if(!absent&&!present)continue;
 for(auto k:r.cols)if(!vv[k].st){int state=absent?-1:1;vv[k].st=state;for(int j0:vv[k].eqs){eq[j0].hi--;if(state==1)eq[j0].lo--;add(j0);}}}
 int gbest=-1,opt=INT_MAX;vector<int>gn(G.size());for(int k=0;k<(int)X.size();k++)if(vv[k].st>=0)gn[X[k].g]++;
 for(int g=0;g<(int)G.size();g++)if(G[g].must&&G[g].num>0&&gn[g]<opt){opt=gn[g];gbest=g;}
 if(dep>=maxd||gbest<0){evs[9]++;return true;}
 vector<int>opts;for(int k=0;k<(int)X.size();k++)if(X[k].g==gbest&&vv[k].st>=0){opts.push_back(k);if(vv[k].st==1){opts.assign(1,k);break;}}
 sumOpts[dep]+=opts.size();
 vector<Group>GG=G;GG[gbest].num--;vector<Site>KK;
 for(int k:opts){const auto x=X[k];const auto&g=GG[x.g];KK=K;for(int i=0;i<n;i++)if(x.m>>i&1)KK[i].k|=M(1)<<n;
 KK.push_back({g.c,g.b,x.m});vector<Row>NX;NX.reserve(2*X.size());
 for(int h=0;h<(int)X.size();h++)if(h!=k&&vv[h].st>=0){const auto y=X[h];auto &gy=GG[y.g];if(gy.must&&!gy.num)continue;
 int intr=bc(x.m&y.m);if(intr>2)continue;int allow=allowPair(x.m,g.b,y.m,gy.b);
 if(allow&1)NX.push_back(y);
 if((allow&2)&&intr<=1&&(!(gy.b&g.b)||!((gy.c|g.c)&g.b&gy.b)))NX.push_back({y.g,y.m|(M(1)<<n)});}
 if(solve(KK,GG,NX,dep+1))return true;}
 evs[4]++;return false;}

}
long long KernelTries=0,KernelNodes=0,KernelOpen=0;

bool extendedPacking(){
    vector<Ex::Site> K;vector<Ex::Group> G;vector<Ex::Row> X;
    for(int i=0;i<nVS;i++)K.push_back({sites[VS[i]].C,sites[VS[i]].M,n33[i]});
    for(auto &g:grO)G.push_back({g.C,g.M,g.num,g.leaf,g.must});
    for(auto [k,m]:allMasks)X.push_back({k,m});
    resetPair();Ex::nodes=0;Ex::eO=e33;bool pass=Ex::solve(K,G,X,0);
    KernelTries++;KernelNodes+=Ex::nodes;KernelOpen+=pass;return pass;
}
