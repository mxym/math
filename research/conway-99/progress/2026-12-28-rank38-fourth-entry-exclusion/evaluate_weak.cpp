#define main rightsmain
#define SKIPWIRES 1
#include "rights.inc"
#undef main
using I=int;const int P0=1009;
struct Native{int k,p[4],n[4],g[16],q[113];};
const Native menus[]={
#include "sig.inc"
};
struct V{int um,vm,good,bad,j1,j2;bool operator <(V const&o)const{return tie(um,vm,good,bad)<tie(o.um,o.vm,o.good,o.bad);}};
int sub[4096][12],sn[4096],bs16[65536][16],sz16[65536];int tri(int a,int i){return a>>i&1;}
int n5(int idx,Col a,Col b){return pop(a&b);}
#include "proj.hpp"
Proj pj;
#include "xcols.hpp"
#include "solo.hpp"
Solo* local=nullptr;
int checksrc(A39 h,int rk,vector<V>&vs,int info){
 pj=Proj{};pj.init(h);delete local; local=new Solo(h,pj);if(!local->X.cover(h))return 0;int p=0;vector<array<int,39>>N;for(int pr:{1009,1013,1019,1021,1031})if(nulls(h,pr,N)==29+rk){p=pr;break;}if(!p)return -1;
 int D=N.size(),cross[12],mates[2][12],sg[2][24];for(int i=0;i<12;i++){cross[i]=ind(h[3+i]>>15&4095);mates[0][i]=ind(h[3+i]>>3&4095);mates[1][i]=ind(h[15+i]>>15&4095);}for(int d=0;d<2;d++)for(int i=0;i<24;i++)sg[d][i]=(h[i+3]>>(30+6*d)&7)?1:-1;
 set<V>S;for(int um=0;um<4096;um++)if(sn[um]==3){bool ok=1;for(int t=0;t<3;t++)if(um>>mates[0][sub[um][t]]&1)ok=0;if(!ok)continue;
 int xv=0;for(int t=0;t<3;t++)xv|=1<<cross[sub[um][t]];for(int vm=0;vm<4096;vm++)if(sn[vm]==3&&pop(vm&xv)>=2){
 bool ok=1;for(int t=0;t<3;t++)if(vm>>mates[1][sub[vm][t]]&1)ok=0;if(!ok)continue;int k=pop(vm&xv);int wing[6],cnt=0;for(int t=0;t<3;t++){int i=sub[um][t];if(vm>>cross[i]&1)wing[cnt++]=i+3;}for(int t=0;t<3;t++){int i=sub[um][t];if(!(vm>>cross[i]&1))wing[cnt++]=i+3;}for(int t=0;t<k;t++)wing[3+t]=15+cross[wing[t]-3];cnt=3+k;for(int t=0;t<3;t++){int i=sub[vm][t];if(!(xv>>i&1))wing[cnt++]=15+i;}
 int masks[12]={},j0[2]={},tar[7]={};for(int t=0;t<6;t++){for(int d=0;d<2;d++)j0[d]+=(t<3?-1:1)*sg[d][wing[t]-3];for(int d=0;d<12;d++)if(h[27+d]>>wing[t]&1)masks[d]|=1<<t;}for(int d=0;d<D;d++){int z=N[d][1]-N[d][0];for(int t=0;t<6;t++)z+=(t<3?1:-1)*N[d][wing[t]];tar[d]=md(z,p);}
 long long dc[12];auto wingq=pj.wo(wing,dc);for(auto&M:menus)if(M.k==k){int proj[64]={};for(int i=0;i<113;i++)if(!(M.q[i]&3))proj[M.q[i]>>2&63]=1;
 int slot[12],dom[12],fth[16]{},dpop=0;for(int d=0;d<12;d++){int m=masks[d];slot[d]=-1;for(int e=0;e<4;e++){if(M.p[e]==m)slot[d]=8+e;if(M.n[e]==m)slot[d]=12+e;}dom[d]=proj[m]+2*(slot[d]>=0);if(!dom[d])break;dpop++;}if(dpop<12)continue;
 int fix[16];fill(fix,fix+16,-1);fix[0]=0;fix[1]=1;for(int i=0;i<6;i++)fix[i+2]=wing[i];
 function<void(int,int,int)>rec=[&](int d,int gp,int bn){if(d<12){if(dom[d]&1)rec(d+1,gp,bn);if(dom[d]&2){int sl=slot[d];if(fix[sl]<0){fix[sl]=27+d;rec(d+1,gp+(sl<12?(1<<d):0),bn+(sl>=12?(1<<d):0));fix[sl]=-1;}}return;}
 for(int q=0;q<D;q++){int z=-tar[q];for(int mm=gp;mm;mm&=mm-1)z+=N[q][27+__builtin_ctz(mm)];for(int mm=bn;mm;mm&=mm-1)z-=N[q][27+__builtin_ctz(mm)];if(z%p)return;}
 int jj[2];for(int q=0;q<2;q++){int plus=7<<(6*q),minus=56<<(6*q);jj[q]=j0[q]/2+pop(gp&plus)-pop(gp&minus)-pop(bn&plus)+pop(bn&minus);if(abs(jj[q])==1||abs(jj[q])>3)return;if(jj[q]>0&&((gp&minus)||(bn&plus)))return;if(jj[q]<0&&((gp&plus)||(bn&minus)))return;}
 if(!pj.ok(gp,bn,dc,wingq))return;int known=0;Col used=0;for(int q=0;q<16;q++)if(fix[q]>=0)known|=1<<q,used|=1ULL<<fix[q];for(int q=0;q<16;q++)if(fix[q]>=0)for(int y=0;y<q;y++)if(fix[y]>=0&&((h[fix[q]]>>fix[y]&1)!=(M.g[q]>>y&1)))return;
 for(int i=0;i<39;i++)if(!(used>>i&1)){int w=0;for(int q=0;q<16;q++)if(fix[q]>=0&&(h[i]>>fix[q]&1))w|=1<<q;bool ok=0;for(int yy:M.q)if((yy&known)==w){ok=1;break;}if(!ok)return;}V v{um,vm,gp,bn,jj[0],jj[1]}; if(!S.count(v)&&local->test(M,fix))S.insert(v);};rec(0,0,0);
 }}}
 vs.assign(S.begin(),S.end());return S.size();
}


struct Weak {
  bool open=false,cut=false;long long nodes=0;
  Weak(A39 const&a,vector<V>const&F){
    int n=F.size();if(n<5)return;if(n>2000){cut=true;return;}
    vector<vector<unsigned char>> edge(n,vector<unsigned char>(n));
    for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){
      int U=F[i].um&F[j].um,VV=F[i].vm&F[j].vm;
      if(pop(U)>1||pop(U)!=pop(VV))continue;
      if(U&&!(a[3+ind(U)]>>(15+ind(VV))&1))continue;
      edge[i][j]=1;
    }
    vector<int>pool(n);iota(pool.begin(),pool.end(),0);
    auto search=[&](auto&self,int depth,const vector<int>&v)->void{
      if(open||cut||depth+(int)v.size()<5)return;
      if(++nodes>5000000){cut=true;return;}
      if(depth==4){open=true;return;}
      for(int j=0;j<(int)v.size()&&!open&&!cut;j++){
        vector<int>w;for(int i=j+1;i<(int)v.size();i++)if(edge[v[j]][v[i]])w.push_back(v[i]);
        self(self,depth+1,w);
      }
    };search(search,0,pool);
  }
};
int main(){ini();for(int m=0;m<4096;m++)for(int i=0;i<12;i++)if(m>>i&1)sub[m][sn[m]++]=i;int k,w,x,m;ll u,v;while(cin>>k>>u>>v>>w>>x>>m){vector<V>F;auto a=make39(u,v,w,x);int n=checksrc(a,8,F,0);Weak G(a,F);cout<<k<<" "<<u<<" "<<v<<" "<<w<<" "<<x<<" "<<m<<" "<<n<<" "<<G.open<<" "<<G.cut<<" "<<local->evals<<" "<<local->yes<<" "<<local->unc<<" "<<local->tree<<"\n"<<flush;}}
