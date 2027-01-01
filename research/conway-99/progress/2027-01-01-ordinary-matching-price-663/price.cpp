// One empty site: count a family of unmarked arrows.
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
void check(int branch,Rate f,ll c,ll beta,ll even,ll single,ll price,ll edge,ll chi,ll nu,ll eta){
    assert(even>=0 && single>=0 && price>=0);
    assert(nu>=0 && eta>=0 && chi>=0 && edge>=0);
    int empty=branch>=3, low=empty;
    assert(branch==0||branch==1||branch==3||branch==4);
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
        if(m==1&&(k!=4||j!=0||branch==3||branch==0))continue;
        if(k==12&&j==6&&m>20)continue;
        int u=14-k,w0=7-k+j,B=C(u)-w0;
        for(int s=max(m,5);s<=min({5*m,C(k)-j-m,84-2*m-B});s++){
            if(k>=10&&!bound[k][j][m][s])continue;
            if(k==11 && (m>18 || (j==5 && m>17)))continue;
            if(k==11 && j==4 && ((m==17 && s<29)||(m==18 && s<31)))continue;
            if(k==12 && j==5 && s<m+12)continue;
            int p=max(0,bound[k][j][m][s]-1);
            if(k==12 && (m>22 || (m==22 && s<36) || (m==21 && s<34)))continue;
            if(k==13 && m==23 && s<=36)continue;
            if(k==9&&m>10)continue;
            if(k==13 && m==23 && s==37)p=max(p,130);
            for(int t=0;t<=5;t++)p=max(p,5*m*t-C(t+1)*s);
            if(k==13&&m==23&&s==38)p=max(p,121);
            if(k==13&&m==17&&s>=29&&s<=32){const int table[]={104,93,84,76};p=max(p,table[s-29]);}
            if(k==13&&m==18&&s>=29&&s<=33){const int table[]={120,111,101,93,83};p=max(p,table[s-29]);}
            if(k==13&&m==19&&s>=30&&s<=34){const int table[]={126,117,108,99,90};p=max(p,table[s-30]);}
            if(k==13&&m==20&&s>=31&&s<=35){const int table[]={132,124,114,107,96};p=max(p,table[s-31]);}
            if(k==13&&m==21&&s>=32&&s<=35){const int table[]={140,132,123,114};p=max(p,table[s-32]);}
            if(k==13&&m==22&&s>=33&&s<=36){const int table[]={147,138,129,120};p=max(p,table[s-33]);}
            if(k==13&&m==23&&s>=34&&s<=37){const int table[]={153,146,137,126};p=max(p,table[s-34]);}
            
            if(s*((k-2)/2)<5*m)continue;
            if(k<10){
                int a=k-2*j,h0=min(s,C(a)),h1=min(s-h0,2*j*a);
                if(h0*((k-2)/2)+h1*((k-3)/2)+(s-h0-h1)*((k-4)/2)<5*m)continue;
            }
            ll base=10000LL*(19012*k+292*p-13133*m+(branch!=3?36*(23-m):0));
            int R=84-2*m-s-B,A=s+2*m-C(k)+j;
            for(int b=0;b<=(empty?u:0);b++){
                if(R+B+b<low)continue;
                bool hole=false;
                int pstar=hole?max(p,128):p;
                int mate=2*w0, ca=min({m,k-1,12}),cb=min({m,24-m,k,12});
                int cap=mate?max(ca,cb):ca;
                int d=u-b,w=min(w0,d/2),v=C(d)-w;
                for(int z=0;2*z<=84-m-s;z++){
                    int L=min(12,z);
                    if(84-m-s-2*z<12*b-C(b))continue;
                    {
                    int G=C(k)-j-m-s;
                    int I=min({d*L,4*z,z+2*v+12*w+min(G,v),2*z+min(B,C(d))});
                    if(hole)I=min(I,z+2);
                    if(z>G+6*d || 3*z>3*G+2*v+12*w+k*d-max(0,d-mate))continue;
                    if(branch<3 && 3*z>3*G+2*v+12*w+k*d-max(0,d-mate)-w*((d-1)/2))continue;
                    L=d?min(L,G+2*(d-1)+10*(w>0)):0;
                    I=min(I,d*L);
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
                        ll cost=base+2920000LL*(pstar-p)+out+beta*(2*z-m+pi)-2*c*pi;
                        cost-=even*(m%2==0)+single*(b==1);
                        bool mark=(k==13 && m>=22 && m+O>=34) || (k==12 && m==23);
                        int V=mark?d:-(L>=11 ? min(d,I/11):0);
                        int other=m==23?(k==13&&d==1&&O>=11&&2*z-G>=11):-(cap>=11&&z>=11?min({I/11,d,(m+R)/11}):0);
                        // Group zero with one, since it only weakens the tariff.
                        int maxPairs=(k==14&&19<=m&&m<=22&&s>=39)?4:1;
                        ll fixed_cost=cost;int fixed_V=V;
                        for(int use=0;use<=int(k==13&&m==22&&(s==39||s==40));use++)
                        for(int l=1;l<=maxPairs;l++){
                        int H=(m>=20&&m<=22&&s>=39+(k>=13))?l:0;
                        if(use)H=0;
                        V=fixed_V;
                        cost=fixed_cost;
                        int joint=max(pstar,10*m-3*s+C(l)*(26-m));
                        if(!use&&k==13&&m==22&&(s==40||s==39))joint=max(joint,s==39?106:104);
                        cost+=2920000LL*(joint-pstar);
                        V-=2*H;
                        cost+=price*V;
                        if(branch==1&&m==1)cost+=chi;
                        if(branch==4 || branch==6 || branch==7)cost+=chi*max(0,(branch==7?5:1)+empty-b-R-B);
                        int score=0;
                        int lowIn=max(0,2*z-G);
                        if(m==23){
                            if(k==13 && d==1 && O+lowIn>=21)score=1;
                            
                        }else if(cap+L>=21 && !(m==22 && d==1 && b==0 && O+lowIn>=22)){
                            score=-min({d,I/(21-cap),(m+R)/(21-L),(I+m+R)/21});
                        }
                        if((!use||s!=39) && m>=19 && m<=22 && s>=38+(k>=13||m>=22))score-=2*l;
                        cost+=nu*(other-2*H)+eta*score;
                        if(edge && m>1 && G>=k-5 && R+B+m-2*z>=9){
                            int q=joint;
                            for(int t=0;t<=5;t++)q=max(q,(5*m-2)*t-C(t+1)*(s-2));
                            cost+=min(0LL,2920000LL*(q-joint)-edge);
                        }
                        ll alpha=branch<3?0:(branch==3?20700000:2700000);
                        bool src=b && k==12 && j==5 && m==22 && s>=36 && z<=3;
                        cost+=alpha*(int(src)-b);
                        if(!b && !pi && !mark && L>=8){
                            int a=L>=11?min(d,I/11):0;
                            for(int n=1;n<=min({2,d,I/8});n++){
                                if(O>(d-n)*cap+3*n)continue;
                                weighted=min(weighted,cost+price*max(0,a-(d-n))-alpha*n);
                            }
                        }
                        weighted=min(weighted,cost);
                        }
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
    int branch;ll c,beta,even,single,price,edge,chi,nu,eta;
    while(cin>>branch>>c>>beta>>even>>single>>price>>edge>>chi>>nu>>eta){
        Rate w;for(ll &x:w)cin>>x;
        assert(cin && branch>=0 && branch<=13);
        check(branch,w,c,beta,even,single,price,edge,chi,nu,eta);
    }
}


