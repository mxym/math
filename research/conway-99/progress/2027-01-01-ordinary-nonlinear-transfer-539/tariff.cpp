// Local price verification.  Integer input rows from tip.cpp, tariff rates
// in units of 1/10000.  Output minimum for every through multiplicity.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;
using ll=long long;
constexpr ll INF=1000000000000000LL;
constexpr int M[]={0,0,0,0,1,0,3,6,8,11,15,19,23,23,23};
int bound[15][8][24][85];
int C(int n){return n*(n-1)/2;}
using Rate=array<ll,13>;
using Table=array<array<array<ll,121>,11>,13>;

// Exact extrema for the sum of d costs at a given total number of
// transfers, on d directed edges each of individual capacity cap.
void fillCosts(const Rate&f,Table&lo,Table&hi){
    for(int cap=0;cap<=12;cap++){
        lo[cap][0][0]=hi[cap][0][0]=0;
        for(int d=1;d<=10;d++)for(int total=0;total<=cap*d;total++){
            ll a=INF,b=-INF;
            for(int v=max(0,total-(d-1)*cap);v<=min(total,cap);v++){
                a=min(a,f[v]+lo[cap][d-1][total-v]);
                b=max(b,f[v]+hi[cap][d-1][total-v]);
            }
            lo[cap][d][total]=a;
            hi[cap][d][total]=b;
        }
    }
}
void check(int g,int empty,Rate f,ll c,ll beta){
    assert(f[0]==0&&is_sorted(f.begin(),f.end())&&c>=0);
    Table lo{},hi{};fillCosts(f,lo,hi);
    array<ll,24> best;best.fill(INF);best[0]=0;
    for(int k=4;k<=14;k++)for(int m=1;m<=M[k];m++)
    for(int j=max(0,k-7);2*j<=k;j++){
        if(m==1&&(k!=4||j!=0))continue;
        if(k==12&&j==6&&m>20)continue;
        int u=14-k,w0=7-k+j,B=C(u)-w0,cap=min({m,k,12});
        for(int s=max(m,5);s<=min({5*m,C(k)-j-m,84-2*m-B});s++){
            if(k>=10&&!bound[k][j][m][s])continue;
            int p=max(0,bound[k][j][m][s]-1);
            if(m==23&&k==12)p=max(p,125);
            for(int t=0;t<=5;t++)p=max(p,5*m*t-C(t+1)*s);
            ll base=10000LL*(19012*k+292*p-13133*m);
            int R=84-2*m-s-B,A=s+2*m-C(k)+j;
            for(int b=0;b<=(empty?u:0);b++){
                int d=u-b,w=min(w0,d/2),v=C(d)-w;
                for(int z=0;2*z<=84-m-s;z++){
                    int L=min(12,z);
                    int I=min({d*L,4*z,z+g*v+12*w,2*z+min(B,C(d))});
                    int maxO=min({cap*u,2*m,m+R,I+m-2*z+R,m+R-z+(g-1)*v+12*w});
                    for(int pi=0;pi<=(empty?min(m,R):0);pi++){
                        int O=max(m==1?2:0,A+pi);
                        if(O>maxO)continue;
                        ll out=INF;
                        // a units on d edges to nonempty tips; O-a to empty tips.
                        for(int a=max(0,O-b*cap);a<=min(O,d*cap);a++)
                            out=min(out,lo[cap][d][a]+c*(O-a));
                        assert(out<INF);
                        ll cost=base+out-hi[L][d][I]+beta*(2*z-m+pi)-2*c*pi;
                        best[m]=min(best[m],cost);
                    }
                }
            }
        }
    }
    cout<<g<<" "<<empty;
    for(auto v:best)cout<<" "<<v;
    cout<<endl;
}
int main(){
    int k,j,m,s,p;
    while(cin>>k>>j>>m>>s>>p)bound[k][j][m][s]=p+1;
    check(4,0, {0,0,0,0,0,13236970,28615455,43993939,58593939,74750909,87987879,105507879,118744848}, 0,3893242);
    check(3,0, {0,0,0,0,5043745,15661273,28914732,47782472,61984345,67028090,87734307,101936180,106979925}, 0,2521873);
    check(4,1, {0,0,0,0,0,15789795,31579589,47369384,63159178,78948973,94738767,110528562,120370274}, 10030856,4271918);
    check(3,1, {0,0,0,0,5062545,18803273,25866182,49696727,63437455,68500000,85160727,98901455,103964000}, 8253636,2296000);
}

