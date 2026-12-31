#include <array>
#include <iostream>
#include <algorithm>
#include <cassert>
using namespace std;
using ll=long long;
int C(int n){return n*(n-1)/2;}
const int M[]={0,0,0,0,1,0,3,6,8,11,15,19,23,23,23};
const ll INF=1000000000000000;
using Costs=array<ll,24>;

int LB[15][8][24][85];
ll charge[13][13];
ll cache[13][13][11][47][121];
int seen[13][13][11][47][121],ticket;
ll sumfee(int d,int U,int L,int O,int I){
  if(!d)return (!O&&!I)?0:INF;
  auto &v=cache[U][L][d][O][I];auto &z=seen[U][L][d][O][I];
  if(z==ticket)return v;
  v=INF;z=ticket;
  for(int i=min(I,L);i>=0&&I-i<=L*(d-1);--i)
  for(int o=min(O,U);o>=0&&O-o<=U*(d-1);--o)
    v=min(v,sumfee(d-1,U,L,O-o,I-i)+charge[o][i]);
  return v;
}
Costs run(int g,int empty,array<ll,78> f,ll c,ll beta){
 ticket++;
 for(int x=0;x<=12;x++)for(int y=0;y<=12;y++){
   int a=max(x,y),b=min(x,y);charge[x][y]=a==b?0:(x>y?1:-1)*f[C(a)+b];
 }

  assert(c==0 && !empty && g==3);
  for(int i=1;i<=12;i++)for(int j=0;j<=12;j++)assert(charge[i][j]>=charge[i-1][j]);
  Costs best;best.fill(INF);best[0]=0;
  for(int m=1;m<=23;m++)for(int k=4;k<=14;k++)if(m<=M[k]&&(m>1||k==4))
  for(int j=0;j<=k/2;j++)if(7-k+j>=0&&(m>1||j==0)&&!(k==12&&j==6&&m>20))
  for(int s=max(5,m);s<=5*m;s++){
    int B=C(14-k)-(7-k+j),U=84-s-2*m,R=U-B;
    if(R<0||s+m>C(k)-j)continue;
    if(k>=10&&!LB[k][j][m][s])continue;
    int P=(k==12&&m==23?125:0);
    for(int i=0;i<=5;i++)P=max(P,5*m*i-C(i+1)*s);
    P=max(P,LB[k][j][m][s]-1);
    for(int d=0;d<=14-k;d++){
       int b=14-k-d;if(!empty&&b)continue;
       
       int w=min(d/2,7-k+j),v=C(d)-w;
       for(int z=0;2*z<=U+m;z++){
         int I=min({12*d,4*z,z*d,z+g*v+12*w,2*z+min(B,C(d))});
         for(int pi=0;pi<=(empty?min(R,m):0);pi++){
            int O=max(m==1?2:0,s+2*m-C(k)+j+pi);
            if(O>2*m||O>m+R||O-I>m-2*z+R||O+z>m+R+(g-1)*v+12*w)continue;

            int Q=min({12,k-(k-j==7),m});if(O>Q*(b+d))continue;
            ll q=INF;
            for(int x=min(O,b*Q);x>=0&&O-x<=Q*d;x--){
               ll val=sumfee(d,Q,min(z,12),O-x,I)+c*(x-2*pi)+beta*(2*z-m+pi);
               q=min(q,val);
            }
            ll cost=q+10000LL*(19012*k+292*P-13133*m);
            ll penalty=cost+(m%2?236155305LL:209223530LL);
            if(penalty<=20189220)cout<<m<<' '<<U<<' '<<z<<' '<<penalty<<endl;
            best[m]=min(best[m],cost);
         }
       }
    }
  }
  return best;
}
int main(){
    int k,j,m,s,p;
    while(cin>>k>>j>>m>>s>>p)LB[k][j][m][s]=p+1;
        run(3,0, {0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,24836471,24836471,24836471,24836471,17530980,2198235,40169216,40169216,40169216,40169216,32863725,23360000,1476471,78861961,78861961,78861961,78861961,71556471,48196471,37970980,17530980,86167451,86167451,86167451,86167451,78861961,55501961,48196471,30665490,7305490,103698431,103698431,103698431,103698431,96392941,73032941,55501961,48196471,24836471,17530980,111003922,111003922,111003922,111003922,103698431,86167451,65727451,55501961,32141961,24836471,15332745,111003922,111003922,111003922,111003922,103698431,86167451,65727451,55501961,32141961,24836471,15332745,0}, 0, 3652745);
}

