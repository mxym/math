// A K4 of clean axes cannot occur at a root of an SRG(99,14,1,2).
// Compile: g++ -O3 -std=c++17 clean_k4.cpp -o clean_k4
// Deterministic exhaustive enumeration; no external input or solver.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <map>
#include <vector>
#include <unordered_map>
#include <cstdint>
using namespace std;

using Quad=array<int,4>;
using Rows=array<int,12>;
using ll=long long;
int pc(int x){return __builtin_popcount((unsigned)x);}
int firstbit(int x){return __builtin_ctz((unsigned)x);}
constexpr int ALL=(1<<12)-1;
Rows Par, G;
int cap[12][12];
int ones[3]={};
ll raw=0, normed=0;
int branch;

vector<Rows> relabel;
void init() {
    // 0..3 : cd ; 4..7 : ch ; 8..11 : dh. Labels: 00,01,10,11.
    for (int u=0;u<12;u++) {
        int i=u/8, j=u<4?1:2;
        Par[u]=(1<<(2*i+(u>>1&1))) | (1<<(2*j+(u&1)));
    }
    array<int,3> perm{0,1,2};do{
    for (int t=0;t<8;t++){
        Rows R{};
        for (int u=0;u<12;u++) {
            int v=0;
            for(int i=0;i<6;i++) if(Par[u]>>i&1) {
                int a=i/2,b=(i&1)^(t>>a&1);
                a=perm[a];
                v|=1<<(2*a+b);
            }
            int j=find(Par.begin(),Par.end(),v)-Par.begin();assert(j<12);
            R[u]=j;
        }
        relabel.push_back(R);
    }}while(next_permutation(perm.begin(),perm.end()));
}
bool canonical(){
    for(auto &R:relabel){
        if(branch==1 && R[8]<8)continue;
        for(int u=0;u<12;u++) {
            int r=0;
            for(int j=0;j<12;j++)if(G[R[u]]>>R[j]&1) r|=1<<j;
            if(r<G[u])return false;
            if(r>G[u])break;
        }
    }
    return true;
}
void solve();
void generate(int i) {
    if(i==12){
        raw++;
        // In the one-clean branch the distinguished cell dh must be preserved.
        if(!canonical())return;
        for(int u=0;u<12;u++)for(int v=0;v<u;v++){
            int val=2-(G[u]>>v&1)-pc(G[u]&G[v])-pc(Par[u]&Par[v]);
            if(val<0)return;
            cap[u][v]=cap[v][u]=val;
        }
        normed++;

        solve();return;
    }
    if(pc(G[i])==2){generate(i+1);return;}
    const int lo=G[i]?max(i,31-__builtin_clz((unsigned)G[i])):i;
    for(int j=lo+1;j<12;j++){
        if(pc(G[j])==2)continue;
        if(i/4==j/4 && ones[i/4]>=2)continue; // each unfilled cell is dirty
        bool ok=true;
        for(int u: {i,j}){
            int v=i+j-u;
            if(G[u]){
                int w=firstbit(G[u]);
                // two contacts on one axis give different parent signs there.
                for(int s=0;s<6;s+=2)
                    if((Par[u]&(3<<s)) && (Par[w]&Par[v]&(3<<s)))ok=false;
                if((i/4==j/4&&w/4==u/4)&&((v^u)==3||(w^u)==3))ok=false;
            }
        }
        if(!ok)continue;
        G[i]|=1<<j; G[j]|=1<<i; if(i/4==j/4)++ones[i/4];
        generate(i);
        G[i]^=1<<j; G[j]^=1<<i; if(i/4==j/4)--ones[i/4];
    }
}
struct Packet {
 Quad p,q;
 int d,e;
};

using U=uint64_t;
using Key=array<U,4>;
Key key[4096], wanted;
bool triple[4096];
vector<int> cells[12];
vector<Packet> pool;
void setup(){
 int h=0;
 wanted={};
 for(int i=0;i<12;i++)for(int j=0;j<i;j++,h++) {
    wanted[h/17]|=U(cap[i][j])<<(3*(h%17));
 }
 for(int t=0;t<12;t++)cells[t].clear();
 for(int m=1;m<=ALL;m++)if(pc(m)==3){
    triple[m]=true;key[m]={};int k=0;
    for(int i=0;i<12;i++)for(int j=0;j<i;j++,k++)if((m>>i&1)&&(m>>j&1)){
        if(!cap[i][j])triple[m]=false;
        key[m][k/17]|=U(1)<<(3*(k%17));
    }
    for(int i=0;i<6;i++){
        int n=0;
        for(int j=0;j<12;j++)if(m>>j&1)n+=Par[j]>>i&1;
        if(n>2)triple[m]=false;
    }
    int r=0;for(int s=m;s;s&=s-1)r+=pc(G[firstbit(s)]&m);
    if(r>2)triple[m]=false;
    if(triple[m])cells[firstbit(m)].push_back(m);
 }
}
Quad P,Q;
int D,E;
int Room[12];

ll ps=0;
bool fits(const Quad& p,const Quad &q,int d){
 for(int u=0;u<4;u++){

    for(int j=0;j<12;j++){
        int n=2-(p[u]>>j&1)-pc(G[j]&p[u])-(q[u]>>j&1);
        n-=((ALL^p[u]^p[u^d])>>j&1);
        if(n<0)return false;

    }

 }
 return true;
}
void emit(){
 if(!fits(Q,P,E))return;
 for(int u=0;u<4;u++)for(int v=0;v<4;v++){
    int k=P[u]&Q[v];
    if(pc(k)>1){
        int t=firstbit(k),r=firstbit(k^(1<<t));if(cap[t][r]!=2)return;
    }
 }
 pool.push_back({P,Q,D,E});
}
int movesQ[4][6][3],lenQ[4];
void place(int t){
 if(t==4){emit();return;}
 for(int k=0;k<lenQ[t];k++){
    int vals=P[t];
    bool ok=true;
    for(int u=0;u<3;u++){
        int b=vals&-vals;vals^=b;
        int s=movesQ[t][k][u];
        Q[s]|=b;
        if(pc(Q[s])==3&&!triple[Q[s]])ok=false;
    }
    if(ok)place(t+1);
    for(int u=0;u<4;u++)Q[u]&=~P[t];
 }
}
void orient(){
 // allow y in Q_s only if y has a common-neighbor slot left with the site P_s
 for(int j=0;j<12;j++){
    int m=0;
    for(int s=0;s<4;s++){
        int k=(P[s]>>j&1)+pc(G[j]&P[s])+((ALL^P[s]^P[s^D])>>j&1);
        if(k>2)return;
        if(k<2)m|=1<<s;
    }
    if(!m)return;
    Room[j]=m;
 }
 for(E=1;E<=3;E++){
    bool ok=true;
    for(int u=0;u<4;u++){
        // Equal index and the two formal antipodes (with multiplicity).
        int a[3]={u,u^D,u^E};sort(a,a+3);lenQ[u]=0;
        do {
            int y=P[u];bool works=true;
            for(int i=0;i<3;i++,y&=y-1)if(!(Room[firstbit(y)]>>a[i]&1)){works=false;break;}
            if(works){
                int j=lenQ[u]++;
                for(int v=0;v<3;v++)movesQ[u][j][v]=a[v];
            }
        }while(next_permutation(a,a+3));
        if(!lenQ[u]){ok=false;break;}
    }
    if(ok)place(0);
 }
}
void pp(int t,int used){
 if(t==4){ps++;for(D=1;D<=3;D++)orient();return;}
 for(int m:cells[firstbit(ALL^used)])if(!(m&used)){P[t]=m;pp(t+1,used|m);}
}
Key sumKey(const Packet &p){
 Key a{};
 for(auto x:p.p)for(int i=0;i<4;i++)a[i]+=key[x][i];
 for(auto x:p.q)for(int i=0;i<4;i++)a[i]+=key[x][i];
 return a;
}
struct Hash{
 size_t operator()(const Key&w)const{
    return (w[0]*1024723ULL)^(w[1]*17027ULL)^(w[2]*13367ULL)^(w[3]*321173ULL);}
};
ll nopt=0,tot=0,nsol=0;
void join(Packet &p,Packet &q,Packet &r);
void solve(){

 setup();pool.clear();pp(0,0);
 unordered_map<Key,vector<int>,Hash> Dict;
 vector<Key> L;
 for(int i=0;i<(int)pool.size();i++){
    Key K=sumKey(pool[i]);L.push_back(K);
    Dict[K].push_back(i);
 }
 nopt+=pool.size();

 for(int i=0;i<(int)L.size();i++){

    Key rem;for(int t=0;t<4;t++)rem[t]=wanted[t]-L[i][t];
    // Multiplicities allowed; one list index per ordered pair of opposite packets.
    for(int j=i;j<(int)L.size();j++){
        Key k;for(int t=0;t<4;t++)k[t]=rem[t]-L[j][t];
        auto f=Dict.find(k);
        if(f==Dict.end())continue;
        for(int r:f->second)if(j<=r){
            tot++;
            join(pool[i],pool[j],pool[r]);
        }
    }
 }

}
long long starSolutions=0,signSolutions=0;

int lambdaSign(int bits,int pos){return (bits>>pos)&1;}
void join(Packet &p,Packet &q,Packet &r){
 // P0,P1,P2 correspond to 01,02,03. The Q edges are 23,13,12.
 const Quad group[6]={p.p,p.q,q.p,q.q,r.p,r.q};
 const int diag[6]={p.d,p.e,q.d,q.e,r.d,r.e};
 const int axes[6]={3,12,5,10,9,6};
 int edgeAt[4][3]={},word[6][12]={};
 for(int j=0;j<6;j++){
    for(int x=0;x<4;x++)if(axes[j]>>x&1)edgeAt[x][j/2]=j;
    for(int t=0;t<4;t++)for(int S=group[j][t];S;S&=S-1)word[j][firstbit(S)]=t;
 }
 auto charOK=[&](int j,int m){
    for(int t=0;t<4;t++)if(lambdaSign(m,t)==lambdaSign(m,t^diag[j]))return false;
    return true;
 };
 vector<Quad> allowed[4];
 for(int x=0;x<4;x++){
    int *f=edgeAt[x];
    for(int u=1;u<16;u+=2)if(charOK(f[0],u))
    for(int v=1;v<16;v++)if(charOK(f[1],v))
    for(int w=1;w<16;w++)if(charOK(f[2],w)){
        int s[3]={u,v,w};bool ok=true;
        for(int t=0;t<12;t++){
            int cnt=0;
            for(int i=0;i<3;i++)cnt+=lambdaSign(s[i],word[f[i]][t]);
            if(cnt==0||cnt==3)ok=false;
        }
        if(!ok)continue;
        for(int i=0;i<3;i++)for(int j=i+1;j<3;j++)
        for(int a=0;a<4;a++)for(int b=0;b<4;b++)
            if(pc(group[f[i]][a]&group[f[j]][b])+
                   (lambdaSign(s[i],a)==lambdaSign(s[j],b))>2)ok=false;
        if(ok)allowed[x].push_back({u,v,w,0});
    }
    if(allowed[x].empty())return;
 }
 starSolutions++;
 for(auto a:allowed[0])for(auto b:allowed[1])for(auto d:allowed[2])for(auto e:allowed[3]){
    Quad sign[4]={a,b,d,e};
    bool ok=true;
    for(int i=0;i<6;i++){
        int r=firstbit(axes[i]),s=firstbit(axes[i]^(1<<r));
        if(pc(sign[r][i/2]^sign[s][i/2])!=2)ok=false;
    }
    if(!ok)continue;
    signSolutions++;
    auto need=[&](int j,int t,int k,int u){
        int r=firstbit(axes[j]&axes[k]);
        return 2-pc(group[j][t]&group[k][u])-
            (lambdaSign(sign[r][j/2],t)==lambdaSign(sign[r][k/2],u));
    };
    for(int i=0;i<4;i++)for(int j=0;j<3;j++){
        int A=edgeAt[i][j]^1,B=edgeAt[i][(j+1)%3]^1,C=edgeAt[i][(j+2)%3]^1;
        for(int t=0;t<4;t++)for(int u=0;u<4;u++){
            int n=0;
            for(int v=0;v<4;v++)if(need(A,t,C,v)>0&&need(B,u,C,v)>0)n++;
            if(need(A,t,B,u)>n)ok=false;
        }
    }
    if(ok)nsol++;
 }
}
void square(int cell){
 for(int j=4*cell;j<4*cell+4;j++)G[j]=(1<<(j^1))|(1<<(j^2));
 ones[cell]=4;
}
// Class 0: all three complementary cells clean, class 1: exactly dh clean,
// class 2: none clean. Two clean force the third by the degree constraint.
int main(){
 init();
 cout<<"class labelled canonical partitions opposite_pairs complete_joins star_pass sign_pass support_pass"<<endl;
 for(int i=0;i<3;i++){
    branch=i;
    if(i==0){square(0);square(1);square(2);}
    if(i==1)square(2);
    generate(0);
    cout<<i<<" "<<raw<<" "<<normed<<" "<<ps<<" "<<nopt<<" "<<tot<<" "<<starSolutions<<" "<<signSolutions<<" "<<nsol<<endl;
    if(nsol) return 1;
    G={};ones[0]=ones[1]=ones[2]=0;
    raw=normed=ps=nopt=tot=starSolutions=signSolutions=nsol=0;
 }
}
