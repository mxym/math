#include<bits/stdc++.h>
using namespace std;
using U=unsigned long long;
U bit(int i){return U(1)<<i;}
int ch(int x){return 1-2*__builtin_parity(x);}
int first(U x){return __builtin_ctzll(x);}
#define EACH(i,m) for(U v##i=(m),i;v##i&&(i=first(v##i),true);v##i&=v##i-1)
U mask[64];
struct Frame{
 U X,Y,Z;
 int i,j,k;
 vector<U> signs,fix;
 Frame(int i,int j,int k,U X,U Y,U Z):X(X),Y(Y),Z(Z),i(i),j(j),k(k){}
};
struct P{U M,T;};
vector<P> planes;
vector<Frame> F;
map<U,vector<int>> qm;
U add(U a,U b){U z=0;EACH(x,a)EACH(y,b)z|=bit(x^y);return z;}
void init(){
 for(int i=0;i<64;i++)for(int j=0;j<64;j++)if(ch(i&j)<0)mask[i]|=bit(j);
 for(int i=1;i<64;i++)for(int j=i+1;j<64;j++)if((i^j)>j)planes.push_back({1|bit(i)|bit(j)|bit(i^j),~(mask[i]|mask[j])});
 assert(planes.size()==651);
 for(int i=0;i<651;i++)for(int j=i+1;j<651;j++){
  P a=planes[i],b=planes[j];if((a.M&b.M)!=1)continue;
  U span=add(a.M,b.M);
  for(int k=j+1;k<651;k++){
     P d=planes[k];if((d.M&~span)||((d.M&(a.M|b.M))!=1))continue;
     qm[a.T|b.T|d.T].push_back(F.size());
     F.emplace_back(i,j,k,a.T,b.T,d.T);
  }
 }
 fprintf(stderr,"layouts=%zu qm=%zu\n",F.size(),qm.size());
}
vector<U> reps(U e){
 U used=0;vector<U> r;
 for(int x=0;x<64;x++)if(!(used&bit(x))){r.push_back(x);EACH(y,e)used|=bit(x^y);}
 return r;
}
void gen(Frame&f){
 if(f.signs.size())return;
 U a=planes[f.i].M,b=planes[f.j].M,c=planes[f.k].M,span=add(a,b);
 vector<U> r=reps(a),s=reps(b),t=reps(c),z=reps(span);
 U L=f.X&f.Y&f.Z;
 for(int x:r)for(int y:s)if(!(bit(x^y)&span))for(int h:t)if(!((bit(x^h)|bit(y^h))&span)){
   U signs=((mask[x]&f.X)^(mask[y]&f.Y)^(mask[h]&f.Z)^L)&~1ULL;
   f.signs.push_back(signs);
   if(!x&&find(z.begin(),z.end(),y)!=z.end())f.fix.push_back(signs);
 }
 assert(f.signs.size()==1536&&f.fix.size()==24);
}
int tot=0,both=0,tri[11];
U X,Y,Z;
U mw[256];
long long tested=0;
// Independent normalized lift cross-check: a reversed basis, split in two
// blocks and enumerate matched XOR and weight-residue bins. No kernel or Gray walk.
long long passweight=0;
void solve(vector<int> B){
    sort(B.begin(),B.end(),greater<int>());
    assert(B.size()==36 && adjacent_find(B.begin(),B.end())==B.end());
    int piv[9]={};vector<int> R,A;
    for(int x:B){
        int v=x|256;
        for(int j=8;j>=0;j--)if(v>>j&1){
            if(!piv[j]){piv[j]=v;break;}
            v^=piv[j];
        }
        if(v)A.push_back(x);
        else R.push_back(x);
    }
    assert(A.size()==9&&R.size()==27);
    auto key=[&](int m,int off,int len){
        int p=0,z=0;
        for(int i=0;i<len;i++)if((m>>i)&1){p^=R[off+i];z++;}
        return pair<int,int>{p,z%4};
    };
    U neg[256]={};
    for(int u=0;u<256;u++){
        int j=0;
        for(int v:R)neg[u]|=U(__builtin_popcount(u&v)&1)<<j++;
        for(int v:A)neg[u]|=U(__builtin_popcount(u&v)&1)<<j++;
        assert(j==36);
    }
    vector<int> bins[256][4];
    for(int m=0;m<(1<<14);m++){
        auto [p,r]=key(m,13,14);
        bins[p][r].push_back(m);
    }
    for(int n=0;n<(1<<13);n++){
        auto [p,r]=key(n,0,13);
        for(int m:bins[p][(6-r)%4]){
            U z=(U(m)<<13)|n;tested++;
            int w=__builtin_popcountll(z);
            if(w!=14 && w!=18 && w!=22)continue;
            passweight++;
            bool fails=false;
            for(int u=255;u>0;u--){
                int t=__builtin_popcountll(z^neg[u]);
                if(t!=14&&t!=18&&t!=22){fails=true;break;}
            }
            assert(fails);
        }
    }
}
void check(U a,U b,U c){
 vector<int>D{64,128,192};U R=(X&Y&Z)^1;
 EACH(x,R){
   int v=x;
   if(!(a&bit(x)))v^=64;
   if(!(b&bit(x)))v^=128;
   D.push_back(v);
 }
 bool occ[256]={};for(int d:D)occ[d]=true;
 int n=0;for(int i:D)for(int j:D)if(occ[i^j])n++;
 assert(n%6==0&&n<=60);tri[n/6]++;
 vector<int>Bset;
 for(auto p:{pair<U,U>{X,a},{Y,b},{Z,c}}){
   int pref=Bset.size()==0?64:(Bset.size()==12?128:192);
   for(int x=0;x<64;x++){
     int t=12;EACH(u,p.first^1)t+=4*ch(x&u)*(p.second&bit(u)?-1:1);
     assert(t==0||t==64);
     if(t)Bset.push_back(pref+x);
   }
 }
 for(int u=1;u<256;u++){
    int v=0;for(int x:Bset)v+=ch(u&x);
    assert(v==4||v==-4||v==-12);assert((v==-12)==occ[u]);
 }
 solve(Bset);
}
extern "C" int run(){
 init();
 X=0;
 U sx=0;
 int A[]={0,1,2,3,16,20,24,28,32,37,42,47};
 for(int v=0;v<64;v++){
   int h=0;for(int x:A)h+=ch(v&x);
   if(h)X|=bit(v);if(h<0)sx|=bit(v);
 }
 assert(qm.count(X));
 for(auto &q:qm){
   Y=q.first;Z=~(X^Y);if(!qm.count(Z))continue;
   if(Y>Z)continue;
   tot++;
   U R=(X&Y&Z)^1;
   for(int u:q.second)for(int v:qm.at(Z)){
      Frame &y=F[u],&z=F[v];gen(y);gen(z);
      for(U t:y.fix)for(U w:z.signs)if(!((sx^t^w^R)&R)){both++;check(sx,t,w);}
   }
   for(int v:q.second){vector<U>().swap(F[v].signs);vector<U>().swap(F[v].fix);}
   for(int v:qm.at(Z)){vector<U>().swap(F[v].signs);vector<U>().swap(F[v].fix);}
 }
 fprintf(stderr,"tot=%d both=%d\n",tot,both);for(int j=0;j<=10;j++)fprintf(stderr," %d",tri[j]);fprintf(stderr,"\n");fprintf(stderr,"COMPLETE: %lld normalized candidate signs, none valid\n",tested);return 0;
}

int main(){int r=run();fprintf(stderr,"PASS ZERO FREQ %lld\n",passweight);return r;}

