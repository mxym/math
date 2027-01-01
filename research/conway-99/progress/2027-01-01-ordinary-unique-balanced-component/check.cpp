// Two disjoint balanced octets on the same edge. Zhang, Yongxian.
// Read the six cubics and their automorphism groups from verify.py.
// No time, node, orbit or survivor cutoffs. No floating point.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using Perm=array<int,8>;
using Row=array<int,16>;
array<Row,16> G{};
array<int,12> edgeEnds{};
array<array<bool,8>,8> graph{};
vector<Perm> auts;
long long first_count=0,accepted=0,second_nodes=0,solutions=0;
int bit(int i){return 1<<i;}
int wt(int a){return __builtin_popcount(unsigned(a));}
int mod7(int a){return (a%7+7)%7;}

// The rank-six quotient has square determinant. Smaller ranks are allowed.
bool possible(int n){
    static const int inv[7]={0,1,4,5,2,3,6};
    array<Row,16> A; int pivot[7],r=0;
    for(int i=0;i<n;i++)for(int j=0;j<n;j++)A[i][j]=mod7(G[i][j]);
    for(int j=0;j<n;j++){
        int k=r;
        while(k<n&&!A[k][j])k++;
        if(k==n)continue;
        if(r==6)return false;
        for(int c=j;c<n;c++)swap(A[k][c],A[r][c]);
        pivot[r]=j;
        for(int i=r+1;i<n;i++){
            int q=A[i][j]*inv[A[r][j]]%7;
            if(q)for(int c=j;c<n;c++)A[i][c]=mod7(A[i][c]-q*A[r][c]);
        }
        r++;
    }
    if(r<6)return true;
    for(int i=0;i<6;i++)for(int j=0;j<6;j++)
        A[i][j]=mod7(G[pivot[i]][pivot[j]]);
    int det=1;
    for(int j=0;j<6;j++){
        int k=j;
        while(k<6&&!A[k][j])k++;
        assert(k<6);
        if(k!=j){
            for(int c=j;c<6;c++)swap(A[k][c],A[j][c]);
            det=-det;
        }
        det=mod7(det*A[j][j]);
        for(int i=j+1;i<6;i++){
            int q=A[i][j]*inv[A[j][j]]%7;
            for(int c=j;c<6;c++)A[i][c]=mod7(A[i][c]-q*A[j][c]);
        }
    }
    return det==1||det==2||det==4;
}

namespace outside {
// A private triple is a matching of the first cubic. vertices is its six ends.
struct Choice {int slots,vertices;};
vector<Choice> candidates;
vector<int> allowed[12];
int occ[12],use_after[12],chosen[8];
int degree[8],sum[8],negative[8],light[8];
void place(int k);
void entry(int k,int j){
    second_nodes++;
    if(j==k){
        for(int i=0;i<=k;i++){
            int h=3-degree[i]; // number of future slot-sharing partners
            int left=7-k;
            if(h<0||h>left)return;
            if(sum[i]+4*h+2*(left-h)<12)return;
            if(sum[i]+2*h-2*(!negative[i])>12)return;
        }
        if(possible(9+k))place(k+1);
        return;
    }
    bool common=chosen[k]&chosen[j];
    for(int w:{-2,0,1,2,4}){
        if(common?w<2:w==4)continue;
        int a=w==-2;
        int b=a||(common&&w==2);
        if(a&&(negative[k]||negative[j]))continue;
        if(b&&(light[k]>=3||light[j]>=3))continue;
        if(k==7&&sum[j]+w!=12)continue;
        if(sum[j]+w>14||sum[k]+w>14)continue;
        G[k+8][j+8]=G[j+8][k+8]=w;
        for(int i:{k,j}){sum[i]+=w;negative[i]+=a;light[i]+=b;}
        entry(k,j+1);
        for(int i:{k,j}){sum[i]-=w;negative[i]-=a;light[i]-=b;}
    }
}
void contact(int k,int v){
    for(int j=0;j<8;j++)G[k+8][j]=G[j][k+8]=(v&bit(j))?4:2;
}
void place(int k){
    if(k==8){
        for(int j:occ)assert(j==2);
        for(int j:sum)assert(j==12);
        solutions++;return;
    }
    int s=0;
    while(s<12&&occ[s]==2)s++;
    assert(s<12);
    for(int t:allowed[s]){
        if(t<use_after[s])continue;
        auto [a,v]=candidates[t];
        bool ok=true;
        for(int i=0;i<k;i++)if(wt(chosen[i]&a)>1)ok=false;
        for(int i=0;i<12;i++)if((a&bit(i))&&occ[i]>=2)ok=false;
        if(!ok)continue;
        // If this slot is still empty, select its two owners in index order.
        int old=use_after[s];
        if(!occ[s])use_after[s]=t+1;
        chosen[k]=a;contact(k,v);
        for(int i=0;i<12;i++)if(a&bit(i))occ[i]++;
        for(int i=0;i<k;i++)if(chosen[i]&a){degree[i]++;degree[k]++;}
        entry(k,0);
        for(int i=0;i<k;i++)if(chosen[i]&a){degree[i]--;degree[k]--;}
        for(int i=0;i<12;i++)if(a&bit(i))occ[i]--;
        use_after[s]=old;
    }
}
void run(){
    for(auto& b:allowed)b.clear();
    for(int t=0;t<int(candidates.size());t++){
        auto [a,v]=candidates[t];contact(0,v);
        if(possible(9))for(int i=0;i<12;i++)if(a&bit(i))allowed[i].push_back(t);
    }
    place(0);
}
void prepare(){
    candidates.clear();
    for(int a=0;a<4096;a++)if(wt(a)==3){
        int v=0;
        for(int i=0;i<12;i++)if(a&bit(i))v|=edgeEnds[i];
        if(wt(v)==6)candidates.push_back({a,v});
    }
}
}
namespace inside {
int sum[8],negative[8];
bool least(int done){
    for(const auto& p:auts){
        for(int i=0;i<done;i++)for(int j=i+1;j<8;j++){
            int a=p[i],b=p[j];
            if(min(a,b)>=done)goto next_map; // unknown image
            if(G[a][b]<G[i][j])return false;
            if(G[a][b]>G[i][j])goto next_map;
        }
        next_map:;
    }
    return true;
}
void entry(int i,int j){
    if(j==8){
        if(sum[i]!=12||!least(i+1))return;
        if(i<6){entry(i+1,i+2);return;}
        if(sum[7]!=12)return;
        first_count++;
        if(!possible(8))return;
        accepted++;
        outside::run();return;
    }
    for(int w:{-2,0,1,2,4}){
        if(graph[i][j]?w<2:w==4)continue;
        int neg=w==-2;
        if(neg&&(negative[i]||negative[j]))continue;
        if(sum[i]+w+4*(7-j)<12||sum[j]+w+4*(6-i)<12)continue;
        if(sum[i]+w>14||sum[j]+w>14)continue;
        bool ok=true;
        for(int a=0;a<i;a++)for(int b=a+1;b<i;b++)
            if(G[a][b]+G[a][i]+G[b][i]+G[a][j]+G[b][j]+w<3)ok=false;
        if(!ok)continue;
        G[i][j]=G[j][i]=w;
        for(int x:{i,j}){negative[x]+=neg;sum[x]+=w;}
        entry(i,j+1);
        for(int x:{i,j}){negative[x]-=neg;sum[x]-=w;}
    }
}
}
int main(){
    int total;
    cin>>total;
    assert(total==6);
    for(int i=0;i<16;i++)G[i][i]=16;
    for(int q=0;q<total;q++){
        graph={};
        int count;cin>>count;assert(count>0);
        for(int k=0;k<12;k++){
            int i,j;cin>>i>>j;assert(0<=i&&i<j&&j<8);
            graph[i][j]=true;edgeEnds[k]=bit(i)|bit(j);
        }
        auts.resize(count);
        for(auto& p:auts)for(auto& v:p)cin>>v;
        assert(cin);
        outside::prepare();
        inside::entry(0,1);
        cout<<q<<" cumulative "<<first_count<<" "<<accepted<<" "<<second_nodes<<" "<<solutions<<endl;
    }
    assert(first_count==450991&&accepted==33563&&solutions==0);
    cout<<"PASS no pair of balanced octets"<<endl;
}

