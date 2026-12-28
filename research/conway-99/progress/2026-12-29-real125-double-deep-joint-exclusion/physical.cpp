#include "geometric.hpp"
struct LState:B{
 U64 forbid[59],as[59],ns[59],gg[42];int self;
 void prep(int i){self=i;for(int j=0;j<59;j++){as[j]=(U64)a[j] & ((1ull<<59)-1);ns[j]=(U64)n[j] & ((1ull<<59)-1);forbid[j]=1ull<<j;}
 for(int j=0;j<59;j++)for(int k=0;k<j;k++)if(pc(a[j]&a[k]&~bit(i))>=2-int(!!(a[j]&bit(k)))){forbid[j]|=1ull<<k;forbid[k]|=1ull<<j;}
 for(int g=0;g<ng;g++)gg[g]=(U64)sets[g]&((1ull<<59)-1);}
 struct Opts{int n=0;U64 q[16];};
 bool candidate(const V&x){
 U64 fixed=(U64)a[self]&((1ull<<59)-1),blocked=(U64)n[self]&((1ull<<59)-1);
 Opts pp[40];int ct=0;U64 ban=0;for(U64 f=fixed;f;f&=f-1)ban|=forbid[__builtin_ctzll(f)];if(fixed&ban&~fixed)abort();
 for(int g=0;g<ng;g++)if(gg[g]){
 U64 z=gg[g]&~(fixed|blocked|ban);int want=x[g]-__builtin_popcountll(fixed&gg[g]);if(want<0||want>__builtin_popcountll(z))return false;if(!want)continue;Opts alt;
 for(U64 t=z;t;t=(t-1)&z)if(__builtin_popcountll(t)==want){bool ok=true;for(U64 h=t;h;h&=h-1)if(forbid[__builtin_ctzll(h)]&(h&(h-1)))ok=false;if(ok)alt.q[alt.n++]=t;}if(!alt.n)return false;
 if(alt.n==1){U64 t=alt.q[0];fixed|=t;for(U64 h=t;h;h&=h-1)ban|=forbid[__builtin_ctzll(h)];}else pp[ct++]=alt;
 }
 sort(pp,pp+ct,[](auto&x,auto&y){return x.n<y.n;});
 auto recurse=[&](auto&&rec,int g,U64 m,U64 b)->bool{
 if(g==ct){
 for(int j=0;j<59;j++)if(j!=self&&__builtin_popcountll(m&as[j])>2-int(!!(m>>j&1)))return false;return true;}
 for(int k=0;k<pp[g].n;k++){U64 t=pp[g].q[k];if(t&b)continue;U64 q=b;for(U64 h=t;h;h&=h-1)q|=forbid[__builtin_ctzll(h)];if(rec(rec,g+1,m|t,q))return true;}return false;};
 return recurse(recurse,0,fixed,ban);
 }

 int anchor(int k){return (k<8?51+k:k<12?k-4:k==12?10:15+10*((k-13)/2)+(k-13)%2);}
 bool reduce(bool full,vector<int>*res){
  for(int rep=0;rep<20;rep++){if(!run(true))return false;ch=false;
   int cnt=0;for(int i=0;i<60;i++){
    prep(i);int sel=-1;for(int k=0;k<nd;k++)if(anchor(k)==i)sel=choice[k];
    int lo[42],hi[42];for(int g=0;g<ng;g++){lo[g]=pc(a[i]&sets[g]);hi[g]=sz[g]-pc(n[i]&sets[g]);}
    vector<int>pass;const auto&zs=res[i];int vl[42],vh[42];fill(vl,vl+ng,14);fill(vh,vh+ng,0);
    for(int j:zs){if(sel>=0&&sel!=j)continue;auto&x=opts[i][j];bool gd=true;for(int g=0;g<ng;g++)if(x[g]<lo[g]||x[g]>hi[g]){gd=false;break;}if(!gd)continue;
     if(full)for(int k=0;k<nd&&gd;k++){
      int v=anchor(k);if(i==v)continue;auto&y=opts[v][choice[k]];bool ok=false;
      for(int e=0;e<=1&&!ok;e++){if((e?n[i]:a[i])&bit(v))continue;int L=0,H=0;for(int g=0;g<ng&&L<=2-e;g++){
       int p=x[g]-e*(group[v]==g),q=y[g]-e*(group[i]==g),s=sz[g]-(group[i]==g)-(group[v]==g);
       U G=sets[g]&~(bit(i)|bit(v));int ra=pc(a[i]&G),rb=pc(a[v]&G),za=pc(n[i]&G),zb=pc(n[v]&G);if(p<ra||q<rb||p>s-za||q>s-zb){L=10;break;}
       int both=pc(a[i]&a[v]&G),na=pc(a[i]&n[v]&G),nb=pc(a[v]&n[i]&G),forbid=pc(n[i]&n[v]&G);
       L+=max({both,p+q-s+forbid,p+rb-s+za-nb,q+ra-s+zb-na});H+=min({p-na,q-nb,pc(G&~(n[i]|n[v]))});
      }if(L<=2-e&&H>=2-e)ok=true;}gd=ok;
     }
     if(gd && (!full||candidate(x))){pass.push_back(j);for(int g=0;g<ng;g++){vl[g]=min(vl[g],int(x[g]));vh[g]=max(vh[g],int(x[g]));}}
    }
    if(pass.empty())return false;cnt+=pass.size();res[i].swap(pass);
    try{for(int g=0;g<ng;g++)if(vl[g]>lo[g]||vh[g]<hi[g]){if(i!=59)bound(i,sets[g],vl[g],vh[g]);else for(int j=59;j<99;j++)bound(j,sets[g],vl[g],vh[g]);}}catch(Fail&f){return false;}
   }
   if(!ch)return true;
  }return true;
 }
};
int main(int ac,char**av){string s=av[1],p=av[2];ifstream pr("prop"+s),z(p+".in"),b(p+".bin",ios::binary),sel(av[3],ios::binary),src("board"+s);ofstream all(av[4],ios::binary);int ns=atoi(av[5]),mx=ac>6?atoi(av[6]):0;if(ns<=0||ns>21)return 2;for(int i=0;i<59;i++){U64 y;pr>>y;aa[i]=y;}for(int i=0;i<59;i++){U64 y;pr>>y;nn[i]=y;}for(int r:roots){root|=bit(r);nn[r]|=ALL^(bit(59)-1);}for(int i=59;i<99;i++)nn[i]=root|bit(i);string line;for(int i=0;i<3;i++)getline(src,line);for(int k=0;k<10;k++)for(int i=0;i<59;i++){int h;src>>h;if(h==1)pos[k]|=bit(i);if(h==-1)neg[k]|=bit(i);}z>>ng>>nf;int t;for(int g=0;g<ng;g++)z>>sz[g];for(int k=0;k<nf*(2+ng);k++)z>>t;for(int i=0;i<60;i++){z>>t>>t>>group[i];for(int j=0;j<2*ng;j++)z>>t;}for(int i=60;i<99;i++)group[i]=group[59];for(int i=0;i<99;i++)sets[group[i]]|=bit(i);char c;while(b.get(c)){V x={};b.read((char*)&x,ng);opts[(int)c].push_back(x);}ifstream dd(p+".ac");for(int i=0;i<60;i++){getline(dd,line);istringstream l(line);while(l>>t)Dom[i].push_back(t);}
 int tot=0,ct[4]={};char oo[21];while(sel.read(oo,ns)){LState g;g.nd=ns;for(int i=0;i<ns;i++)g.choice[i]=(unsigned char)oo[i];tot++;if(!g.run(false))continue;ct[0]++;vector<int> ds[60];for(int i=0;i<60;i++)ds[i]=Dom[i];if(!g.reduce(false,ds))continue;ct[1]++;if(!g.reduce(true,ds))continue;ct[2]++;{ostringstream fn;fn<<(ns>13?"ax-":"dom-")<<s<<"-"<<ns<<"-"<<tot<<".txt";ofstream o(fn.str());for(auto &r:ds){for(int v:r)o<<v<<" ";o<<"\n";}}all.write(oo,ns);if(ct[2]<=1){for(auto&r:ds)cout<<r.size()<<" ";cout<<endl;}if(mx&&tot>=mx)break;}
 cout<<tot<<" "<<ct[0]<<" "<<ct[1]<<" "<<ct[2]<<endl;
}
