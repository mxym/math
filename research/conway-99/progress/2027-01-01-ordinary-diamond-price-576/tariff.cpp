// Integer charge verification with full-edge and degree-split bounds.
// Here empty is an upper bound on the number of empty vertices.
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

#include <map>
#include <tuple>
using Rate=array<ll,78>;
ll W[13][13];
// For each pair of individual caps store the minimum joint charge at
// length d with total outgoing amount r and incoming amount s.
struct Cells{
 static constexpr ll NONE=-INF;
 vector<ll> cell;
 Cells():cell(11*47*121,NONE){}
};
map<pair<int,int>,Cells> tables;
ll opt(Cells&v,int U,int V,int d,int r,int s){
    if(!d){assert(!r&&!s);return 0;}
    assert(0<=r && r<=46 && r<=U*d && 0<=s && s<=V*d);
    ll&best=v.cell[(d*47+r)*121+s];
    if(best!=Cells::NONE)return best;
    best=INF;
    for(int x=max(0,r-U*(d-1));x<=min(U,r);x++)
    for(int y=max(0,s-V*(d-1));y<=min(V,s);y++)
        best=min(best,W[x][y]+opt(v,U,V,d-1,r-x,s-y));
    assert(best<INF);
    return best;
}
void check(int g,int empty,Rate f,ll c,ll beta,ll even,ll single){
    assert(even>=0 && single>=0);
    int z=0, cheap=0;
    for(int i=1;i<=12;i++)for(int j=0;j<i;j++){
        W[i][j]=f[z++]; W[j][i]=-W[i][j];
    }
    assert(z==78 && c>=0);
    for(int i=1;i<=12;i++)for(int j=0;j<=12;j++)assert(W[i][j]>=W[i-1][j]);
    tables.clear();
    array<ll,24> best;best.fill(INF);best[0]=0;
    for(int k=4;k<=14;k++)for(int m=1;m<=M[k];m++)
    for(int j=max(0,k-7);2*j<=k;j++){
        if(m==1&&(k!=4||j!=0))continue;
        if(k==12&&j==6&&m>20)continue;
        int u=14-k,w0=7-k+j,B=C(u)-w0,cap=min({m,k-(k-j==7),12});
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
                        if(b+pi>empty)continue;
                        int O=max(m==1?2:0,A+pi);
                        if(O>maxO)continue;
                        ll out=INF;auto &T=tables[{cap,L}];
                        // a units on d edges to nonempty tips; O-a to empty tips.
                        for(int a=max(0,O-b*cap);a<=min(O,d*cap);a++)
                            out=min(out,opt(T,cap,L,d,a,I)+c*(O-a));
                        assert(out<INF);
                        ll cost=base+out+beta*(2*z-m+pi)-2*c*pi;
                        cost-=even*(m%2==0)+single*(b==1);

                        if(g==3 && empty==1 && cost<=-213964330LL+973378){
                            cheap++;
                            assert(m==1 || m==18 || m==19 || m==22 || m==23);
                            if(m==1)assert(pi==1);
                            if(b==1)assert(k==12 && j==5 && m==23 && s>=36);
                        }
                        best[m]=min(best[m],cost);
                    }
                }
            }
        }
    }
    if(g==3 && empty==1)assert(cheap==10);
    cout<<g<<" "<<empty;
    for(ll v:best)cout<<" "<<v;
    cout<<endl;
}
int main(){
    int n;
    cin>>n;
    assert(n==2523);
    for(int k,j,m,s,p; n-- > 0; ){
        cin>>k>>j>>m>>s>>p;
        if(k==12 && j==5 && m==23){
            if(s==34 || s==35)continue;
        }
        if(k==12 && j==5 && m==22){
            if(s==33 || s==34)continue;
        }
        if(k==11 && j==4 && m==19 && s==31)continue;
        if(k==11 && j==5 && m==18 && s==31)continue;
        if(k==11 && j==4 && m==18 && s==30)p=max(95,p);
        if(k==11 && j==4 && m==19 && s==32)p=max(p,96);
        if(k==11 && j==5 && m==18 && s==32)p=max(p,85);
        bound[k][j][m][s]=p+1;
    }
    int g,e;ll c,beta,even,single;
    while(cin>>g>>e>>c>>beta>>even>>single){
        Rate w;for(ll &x:w)cin>>x;
        assert(cin && (g==3||g==4) && 0<=e && e<=99);
        check(g,e,w,c,beta,even,single);
    }
}

