// A heavy unused edge is billed to its actual common neighbour.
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
void check(int branch,Rate f,ll c,ll beta,ll even,ll single,ll price,ll edge,ll leaf){
    assert(even>=0 && single>=0 && price>=0);
    assert(leaf>=0 && edge>=0 && (!branch || !leaf) && (branch!=2 || !edge));
    int empty=branch==2,low=empty;
    
    int z=0;
    ll weighted=INF;
    for(int i=1;i<=12;i++)for(int j=0;j<i;j++){
        W[i][j]=f[z++]; W[j][i]=-W[i][j];
    }
    assert(z==78 && c>=0);
    for(int i=1;i<=12;i++)for(int j=0;j<=12;j++)assert(W[i][j]>=W[i-1][j]);
    tables.clear();

    for(int k=4;k<=14;k++)for(int m=1;m<=M[k];m++)
    for(int j=max(0,k-7);2*j<=k;j++){
        if(m==1&&(k!=4||j!=0))continue;
        if(k==12&&j==6&&m>20)continue;
        int u=14-k,w0=7-k+j,B=C(u)-w0;
        for(int s=max(m,5);s<=min({5*m,C(k)-j-m,84-2*m-B});s++){
            if(k>=10&&!bound[k][j][m][s])continue;
            int p=max(0,bound[k][j][m][s]-1);
            if(m==23&&k==12)p=max(p,125);
            for(int t=0;t<=5;t++)p=max(p,5*m*t-C(t+1)*s);
            ll base=10000LL*(19012*k+292*p-13133*m);
            int R=84-2*m-s-B,A=s+2*m-C(k)+j;
            for(int b=0;b<=(empty?u:0);b++){
                if(R+B+b<low)continue;
                int mate=2*w0, ca=min({m,k-1,12}),cb=min({m,24-m,k,12});
                int cap=mate?max(ca,cb):ca;
                int d=u-b,w=min(w0,d/2),v=C(d)-w;
                for(int z=0;2*z<=84-m-s;z++){
                    int L=min(12,z);
                    if(84-m-s-2*z<12*b-C(b))continue;
                    {
                    int G=C(k)-j-m-s;
                    int I=min({d*L,4*z,z+2*v+12*w+min(G,v),2*z+min(B,C(d))});
                    if(z>G+2*v+12*w || 2*z>I+G)continue;
                    if(k==11&&j==5&&d==3&&z>G+13)continue;
                    int maxO=min({ca*(u-mate)+cb*mate,2*m,m+R,I+m-2*z+R,m+R-z + 2*v+12*w});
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
                        int V=m==23?(k==13&&d==1&&O>=11&&2*z-G>=11):-(cap>=11&&z>=11?min({I/11,d,(m+R)/11}):0);
                        if(m>=20&&m<=22&&s>=38)V-=2*(k==14?4:1);
                        cost+=price*V+leaf*(m==1);
                        if(edge && m>1 && G>=k-5 && R+B+m-2*z>=9){
                            int q=p;
                            for(int t=0;t<=5;t++)q=max(q,(5*m-2)*t-C(t+1)*(s-2));
                            cost+=min(0LL,2920000LL*(q-p)-edge);
                        }
                        weighted=min(weighted,cost);
                        }
                    }
                }
            }
        }
    }
    cout<<branch<<" "<<weighted<<endl;
}
int main(){
    int n;
    cin>>n;
    assert(n==2523);
    for(int k,j,m,s,p; n-- > 0; ){
        cin>>k>>j>>m>>s>>p;
        if(k==12 && j==5 && m==23){
            if(s==34 || s==35 || s==36)continue;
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
    int branch;ll c,beta,even,single,price,edge,leaf;
    while(cin>>branch>>c>>beta>>even>>single>>price>>edge>>leaf){
        Rate w;for(ll &x:w)cin>>x;
        assert(cin && branch>=0 && branch<=2);
        check(branch,w,c,beta,even,single,price,edge,leaf);
    }
}

