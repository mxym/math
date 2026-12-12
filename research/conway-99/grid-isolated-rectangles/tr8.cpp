// Extension over a transverse of a rectangle of parallel grid blocks.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
#ifdef NDEBUG
#error "assertions must be enabled"
#endif
using B=uint64_t;
using D=__uint128_t;
inline B bit(int i){return B(1)<<i;}
inline int first(B x){return __builtin_ctzll(x);}
inline int pos(D x){return B(x)?first(B(x)):64+first(B(x>>64));}
inline int pc(B x){return __builtin_popcountll(x);}
constexpr int H=48;
B N[H];int mem[H],pro[H],n;
void edge(int x,int y){assert(x!=y&&!(N[x]&bit(y)));N[x]|=bit(y);N[y]|=bit(x);}
void del(int x,int y){N[x]^=bit(y);N[y]^=bit(x);}
int contacts(int x,int y){return pc(N[x]&N[y])+int(bool(N[x]&bit(y)));}
bool allowed(int x,int y){
 if(contacts(x,y)>1)return false;
 for(B m=N[x];m;m&=m-1)if(contacts(first(m),y)>=2)return false;
 for(B m=N[y];m;m&=m-1)if(contacts(first(m),x)>=2)return false;
 return true;
}
struct Choice{int x,y;D q;};
vector<Choice> opts[128];
B old[H];
vector<B> marks;
long long charts,support,nonempty,covers,rejects,nodes;
void catalog(int obligations,B S){
 if(!obligations){assert(pc(S)>=2&&pc(S)<=5);marks.push_back(S);if(pc(S)==2)marks.push_back(S);return;}
 int b=obligations&-obligations;
 for(int i=9;i<n;i++)if((mem[i]&b)&&!(mem[i]&~obligations))catalog(obligations^mem[i],S|bit(i));
}
constexpr int K=H*H;
int rem[K];
vector<int> which[K],keys,at[H];
struct Trace{B S;int m,d[28];};
vector<Trace>T;
vector<int> selected;
bool feasible(int j){
 const Trace&t=T[j];
 for(int i=0;i<t.m;i++)if(!rem[t.d[i]])return false;
 return true;
}
void change(int j,int inc){
 const Trace&t=T[j];
 for(int i=0;i<t.m;i++)rem[t.d[i]]+=inc;
}
constexpr int OUT=78;
B traceSet[OUT];
D incident[H];
vector<D> witness[OUT];
int mOut;
long long rowFail,pairFail,rowCalls,maxWitness;
inline int sizeD(D x){return pc(B(x))+pc(B(x>>64));}
D shareOK[OUT],eligible[OUT];
B oneD[OUT],twoD[OUT];
bool row(int v,B one,B two,D cand,D used,bool collect){

 if(!one){
    assert(sizeD(used)==14-pc(traceSet[v]));
    if(collect)witness[v].push_back(used);
    return !collect;
 }
 int best=-1,low=1000;
 for(B m=one;m;m&=m-1){
    int i=first(m),need=1+bool(two&bit(i));
    int q=sizeD(cand&incident[i])-need;
    if(q<0)return false;
    if(q<low){low=q;best=i;if(!q)break;}
 }
 D branch=cand&incident[best];
 for(;branch;branch&=branch-1){
    int a=pos(branch);
    B t=traceSet[a];
    B nOne=one&(~t|two),nTwo=two&~t;
    D R=cand&shareOK[a];
    for(B m=t&~two;m;m&=m-1)R&=~incident[first(m)];
    D nUsed=used|(D(1)<<a);
    if(!(two&bit(best))){if(row(v,nOne,nTwo,R,nUsed,collect))return true;}
    else for(D q=(branch&(branch-1))&R;q;q&=q-1){
        int b=pos(q);B w=traceSet[b];D Q=R&shareOK[b];
        for(B m=w&~nTwo;m;m&=m-1)Q&=~incident[first(m)];
        if(row(v,nOne&(~w|nTwo),nTwo&~w,Q,nUsed|(D(1)<<b),collect))return true;
    }
 }
 return false;
}

long long pivots;
bool star(vector<int>&V,int depth){
 if(depth==int(V.size()))return true;
 int r=depth;
 for(int i=depth;i<int(V.size());i++)
    if(witness[V[i]].size()<witness[V[r]].size())r=i;
 swap(V[depth],V[r]);
 int j=V[depth];auto &W=witness[j];
 for(D y:W){
    vector<D> backup[OUT];bool ok=true;
    int i=depth+1;
    for(;i<int(V.size());i++){
        int k=V[i];auto &Z=witness[k];swap(backup[k],Z);
        for(D z:backup[k])if(((y>>k)&1)==((z>>j)&1)&&sizeD(y&z)+int((y>>k)&1)+pc(traceSet[j]&traceSet[k])==2)Z.push_back(z);
        if(Z.empty()){ok=false;i++;break;}
    }
    if(ok&&star(V,depth+1))return true;
    for(int a=depth+1;a<i;a++)swap(backup[V[a]],witness[V[a]]);
 }
 swap(V[depth],V[r]);return false;
}

long long rep;
bool outside(){
 rep++;
 mOut=int(selected.size());assert(mOut<=OUT);
 fill(incident,incident+H,0);
 for(int i=0;i<mOut;i++){
    traceSet[i]=T[selected[i]].S;
    for(B m=traceSet[i];m;m&=m-1)incident[first(m)]|=D(1)<<i;
    witness[i].clear();
 }
 int v=-1,minC=10000;
 for(int i=0;i<mOut;i++){
    B S=traceSet[i],one=0,two=0;
    D cand=(D(1)<<mOut)-1,once=0;
    for(B t=S;t;t&=t-1){
        D a=incident[first(t)];cand&=~(a&once);once|=a;
    }
    shareOK[i]=cand;
    for(int j=0;j<n;j++){
        int r=2-pc((N[j]|bit(j))&S);assert(r>=0);
        if(r)one|=bit(j);
        else cand&=~incident[j];
        if(r==2)two|=bit(j);
    }
    oneD[i]=one;twoD[i]=two;eligible[i]=cand;
 }
 for(int i=0;i<mOut;i++){
    for(D t=eligible[i];t;t&=t-1){
        int j=pos(t);
        if(!((eligible[j]>>i)&1))eligible[i]^=D(1)<<j;
    }
    if(sizeD(eligible[i])<minC){minC=sizeD(eligible[i]);v=i;}
 }
 rowCalls++;row(v,oneD[v],twoD[v],eligible[v],0,true);
 maxWitness=max(maxWitness,(long long)witness[v].size());
 if(witness[v].empty()){rowFail++;return false;}
 vector<D> cached[OUT];bool ready[OUT]={};
 for(D x:witness[v]){
    pivots++;bool ok=true;
    vector<int> past;
    for(D t=x;t;t&=t-1){
        int j=pos(t);B u=traceSet[v];
        D cand=eligible[j]&shareOK[v];assert(!(u&~oneD[j]));
        for(B m=u&~twoD[j];m;m&=m-1)cand&=~incident[first(m)];
        auto &W=witness[j];W.clear();
        if(!ready[j]){
            ready[j]=true;rowCalls++;
            row(j,oneD[j]&(~u|twoD[j]),twoD[j]&~u,cand,D(1)<<v,true);
            cached[j].swap(W);
        }
        int r=0;
        for(D y:cached[j])if(sizeD(y&x)+pc(traceSet[j]&u)==1){W.push_back(y);r++;}
        W.resize(r);
        if(!r){ok=false;break;}
        for(int k:past){
            auto &V=witness[k];r=0;
            for(D y:W)for(D z:V){
              if(((y>>k)&1)==((z>>j)&1)&&sizeD(y&z)+int((y>>k)&1)+pc(traceSet[j]&traceSet[k])==2){W[r++]=y;break;}
            }
            W.resize(r);if(!r){ok=false;break;}
        }
        if(!ok)break;past.push_back(j);
    }
    if(ok&&star(past,0))return true;
 }
 pairFail++;return false;
}
constexpr int LIM=8192;
vector<int> forbid[LIM]; bool active[LIM];
// Search-order heuristic only: penalize demands whose support fell below their quota.
int penalty[K],lefts[K],history[LIM],depth;
long long visits;
bool hide(int j){
 if(!active[j])return true;
 active[j]=false;history[depth++]=j;
 bool ok=true;
 auto&t=T[j];for(int i=0;i<t.m;i++){int k=t.d[i];if(--lefts[k]<rem[k]){ok=false;if(penalty[k]<1000000)penalty[k]++;}}
 return ok;
}
void undo(int h){
 while(depth>h){
    int j=history[--depth];active[j]=true;
    auto&t=T[j];for(int i=0;i<t.m;i++)lefts[t.d[i]]++;
 }
}
void cover(){
 visits++;if(visits%10000000==0)cerr<<"steps "<<visits<<" covers "<<covers<<endl;
 int best=-1,low=100000,weight=1;
 for(int a:keys)if(rem[a]){
    int m=lefts[a]-rem[a];assert(m>=0);
    int h=penalty[a]+64;
    if((long long)m*weight<(long long)low*h || ((long long)m*weight==(long long)low*h && h>weight)){low=m;best=a;weight=h;if(!m)break;}
 }
 if(best<0){
    assert(int(selected.size())==99-n);covers++;
    if(!outside())rejects++;
    else{cerr<<"unexpected support chart "<<charts<<"\n";for(int i=0;i<n;i++)cerr<<N[i]<<' ';cerr<<endl;exit(4);}
    return;
 }
 // Branch on the first available trace for this demand in an actual solution.
 int saved=depth;
 for(int j:which[best])if(active[j]){
    change(j,-1);selected.push_back(j);
    bool ok=hide(j);
    int now=depth;auto&t=T[j];
    for(int i=0;i<t.m&&ok;i++)if(!rem[t.d[i]])
        for(int u:which[t.d[i]])if(active[u]&&!hide(u)){ok=false;break;}
    if(ok)for(int u:forbid[j])if(active[u]&&!hide(u)){ok=false;break;}
    if(ok)cover();
    undo(now);
    selected.pop_back();change(j,1);
    // j remains hidden. If any demand is now undersupported, no later first choice is possible.
    bool more=true;for(int i=0;i<t.m;i++){int k=t.d[i];more&=lefts[k]>=rem[k];}
    // Two catalogue copies of a length-two trace are interchangeable.
    if(more&&j+1<int(T.size())&&t.S==T[j+1].S)more=hide(j+1);
    if(!more)break;
 }
 undo(saved);
}
B stamps[75];
void leaf(){

 charts++;
 if(charts%2000==0)cerr<<"progress "<<charts<<' '<<support<<' '<<covers<<' '<<visits<<endl;
 for(int a:keys)which[a].clear();
 keys.clear();T.clear();
 B ban[H]={};
 for(int i=0;i<n;i++){
    rem[i]=14-pc(N[i]);if(rem[i]<0)return;
    if(rem[i])keys.push_back(i);
    for(int j=i+1;j<n;j++){
        int k=(i+1)*H+j;
        rem[k]=2-contacts(i,j);if(rem[k]<0)return;
        if(!rem[k]){ban[i]|=bit(j);ban[j]|=bit(i);}
        else keys.push_back(k);
    }
 }
 for(int y=0;y<75;y++)if(stamps[y] && pc(stamps[y])>=3){rem[K-1-y]=1;keys.push_back(K-1-y);}
 for(B s:marks){
    B seen=0,twice=0;bool ok=true;
    for(B m=s;m;m&=m-1){
        int i=first(m);
        if((ban[i]&s)||!rem[i]){ok=false;break;}
        B V=N[i]|bit(i);
        if(twice&V){ok=false;break;}
        twice|=seen&V;seen|=V;
    }
    if(!ok)continue;
    Trace t;t.S=s;t.m=0;
 B base=s&(bit(24)-1);if(pc(base)>=3){int y=0;while(y<75&&stamps[y]!=base)y++;assert(y<75);t.d[t.m++]=K-1-y;}
    for(B m=s;m;m&=m-1){
        int i=first(m);t.d[t.m++]=i;
        for(B b=m&(m-1);b;b&=b-1)t.d[t.m++]=(i+1)*H+first(b);
    }
    for(int i=0;i<t.m;i++)which[t.d[i]].push_back(int(T.size()));
    T.push_back(t);
 }
 for(int i:keys)if(int(which[i].size())<rem[i])return;
 assert(int(T.size())<LIM);fill(active,active+T.size(),true);depth=0;
 for(int k:keys){lefts[k]=which[k].size();penalty[k]=0;}
 support++;if(support%5000==0)cerr<<"sup "<<support<<" "<<charts<<" "<<T.size()<<" "<<covers<<" "<<visits<<endl;
 // Two outside points cannot have three common neighbours in the chart.
 for(int i=0;i<int(T.size());i++){forbid[i].clear();for(int j=0;j<i;j++)if(pc(T[i].S&T[j].S)>=3){forbid[i].push_back(j);forbid[j].push_back(i);}}
 auto before=covers;cover();nonempty+=(covers!=before);
}


using sext=array<B,6>;
using P=pair<B,B>;
vector<P> pairings[3];
long long input,sets,okPos[7],sv[7],cn[7],nd[7],rc[7];
void chart(const sext& Q,B Focus){
 int C[6];B H0=Focus; int r=24;
 for(int i=0;i<6;i++)
     if(pc(Q[i])==1){C[i]=first(Q[i]);H0|=Q[i];}
     else C[i]=r++;
 for(int i=0;i<6;i++)for(int j=0;j<i;j++){
    if(Q[i]==Q[j])return;
    if(C[i]>=24 && C[j]>=24)continue;
    bool adj=C[j]<24?(C[i]<24?bool(N[C[j]]&Q[i]):bool(Q[i]&Q[j])):bool(Q[i]&Q[j]);
    if(adj!=(i/2==j/2||i%2==j%2))return;
 }
 for(int i=0;i<24;i++)if(!(H0&bit(i))){
    int cnt=pc(N[i]&H0);
    for(B t:Q)if(pc(t)>1 && (t&bit(i)))cnt++;
    if(cnt!=1)return;
 }
 n=r; okPos[r-24]++;
 for(int i=0;i<6;i++)if(C[i]>=24){
    for(B m=Q[i];m;m&=m-1)edge(C[i],first(m));
    for(int j=0;j<i;j++)if(C[j]>=24&&(i/2==j/2||i%2==j%2))edge(C[i],C[j]);
 }
 auto temp=vector<B>(stamps,stamps+75);
 marks.clear();
 B prev=0;
 for(B&t:stamps){
    int z=pc(t&H0);
    if(pc(t)==2){
       if(z==1)marks.push_back(t);
       else if(!z && prev!=t)for(int i=24;i<n;i++)marks.push_back(t|bit(i));
       prev=t;continue;
    }
    if(find(Q.begin(),Q.end(),t)!=Q.end()){t=0;continue;}
    if(z==1)marks.push_back(t);
    else if(!z)for(int i=24;i<n;i++)marks.push_back(t|bit(i));
 }
 auto s0=support,c0=covers,n0=visits;
 leaf();
 sv[r-24]+=support-s0;cn[r-24]+=covers-c0;nd[r-24]+=visits-n0;
 copy(temp.begin(),temp.end(),stamps);
 for(int i=0;i<6;i++)if(C[i]>=24){
    for(B m=Q[i];m;m&=m-1)del(C[i],first(m));
    for(int j=0;j<i;j++)if(C[j]>=24&&(i/2==j/2||i%2==j%2))del(C[i],C[j]);
 }
}
void run(int k){
 int fix[]={k,k+3,k+12};
 B Focus=bit(fix[0])|bit(fix[1])|bit(fix[2]);
 for(int j=0;j<3;j++){
   auto& V=pairings[j];V.clear();
   for(B a:stamps)if(pc(a)<=3&&a&bit(fix[j]))
   for(B b:stamps)if(pc(b)<=3&&b&bit(fix[j])&&a<b&&pc(a&b)==1)V.emplace_back(a,b);
   sort(V.begin(),V.end());V.erase(unique(V.begin(),V.end()),V.end());
 }
 pairings[0].emplace_back(bit(k+6),bit(k+18));
 pairings[1].emplace_back(bit(k+9),bit(k+21));
 for(B a:stamps)if(pc(a)==4&&a&bit(k+12))pairings[2].emplace_back(a&(B(7)<<15),a);
 for(auto [a,b]:pairings[0])for(auto[c,d]:pairings[1])
 for(auto[e,f]:pairings[2]){
    sets++;
    for(int j=0;j<4;j++)chart({a,b,j&1?d:c,j&1?c:d,j&2?f:e,j&2?e:f},Focus);
 }
}
int main(){
 while(cin>>N[0]){
  for(int i=1;i<24;i++)assert(cin>>N[i]);
  for(B &u:stamps)assert(cin>>u);
  input++;for(int k=0;k<3;k++)run(k);
  if(input%20==0)cerr<<"input "<<input<<" "<<charts<<" "<<support<<" "<<covers<<" "<<visits<<endl;
 }
 cout<<"all "<<input<<" "<<sets<<" "<<charts<<" "<<support<<" "<<nonempty<<" "<<covers<<" "<<visits<<" "<<rep<<" "<<rowFail<<" "<<pairFail<<" "<<rowCalls<<" "<<maxWitness<<endl;
 for(int i=0;i<=6;i++)cout<<i<<" "<<okPos[i]<<" "<<sv[i]<<" "<<cn[i]<<" "<<nd[i]<<endl;
 assert(input==1959&&rep==covers&&covers==rowFail+pairFail);
}
