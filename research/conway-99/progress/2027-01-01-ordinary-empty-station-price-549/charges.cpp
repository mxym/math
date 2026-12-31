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
Costs run(int g,int mode,array<ll,78> f,ll c,ll beta){
 ticket++;
 int empty=1;ll scale=mode==1?16:10000;
 for(int x=0;x<=12;x++)for(int y=0;y<=12;y++){
   int a=max(x,y),b=min(x,y);charge[x][y]=a==b?0:(x>y?1:-1)*f[C(a)+b];
 }

  for(int i=1;i<=12;i++)for(int j=0;j<=12;j++)assert(charge[i][j]>=charge[i-1][j]);
  assert(c>=0);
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
            if (mode==1 && b+pi>1)continue;
            int O=max(m==1?2:0,s+2*m-C(k)+j+pi);
            if(O>2*m||O>m+R||O-I>m-2*z+R||O+z>m+R+(g-1)*v+12*w)continue;

            int Q=min({12,k-(k-j==7),m});if(O>Q*(b+d))continue;
            ll q=INF;
            for(int x=min(O,b*Q);x>=0&&O-x<=Q*d;x--){
               ll val=sumfee(d,Q,min(z,12),O-x,I)+c*(x-2*pi)+beta*(2*z-m+pi);
               q=min(q,val);
            }
            auto price=q+scale*(19012*k+292*P-13133*m);
            if(mode==1)price-=24273*(m%2==0)+204359*b;
            else price-=31259811*(m%2==0)+6749416*(b==1);
            best[m]=min(best[m],price);
         }
       }
    }
  }
  return best;
}
int main(){
    int k,j,m,s,p;
    while(cin>>k>>j>>m>>s>>p)LB[k][j][m][s]=p+1;
    for (auto arr:{
    run(3,1, {0,0,0,0,0,0,0,0,0,0,9660,1728,0,0,0,32492,24560,16628,9473,1541,0,51521,51521,51521,51521,32655,12475,0,89818,89818,89818,89818,51521,40372,14765,6833,117715,117715,117715,117715,94883,77768,69836,55481,33097,133929,131008,131008,131008,123076,108721,86337,71982,64050,11149,161961,161961,161961,161961,139577,125222,117290,100175,77343,39046,18866,161961,161961,161961,161961,139577,125222,117290,100175,77343,39046,18866,0},31114,3966),
    run(3,2, {0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,23542606,23542606,23542606,23542606,19708808,10868669,41896266,41896266,41896266,41896266,29072028,19708808,8970909,66187610,66187610,66187610,66187610,51818049,37448489,23471240,14238790,75158519,75158519,75158519,75158519,65926069,51818049,37710030,23340470,9101680,89397309,89397309,89397309,89397309,80295629,66056839,51687279,37579259,23471240,14238790,98498989,98498989,98498989,98498989,89397309,75158519,65926069,51948820,37579259,23209699,8840139,98498989,98498989,98498989,98498989,89397309,75158519,65926069,51948820,37579259,23209699,8840139,0}, 8143230, 1916899)
    })cout<<*min_element(arr.begin()+1,arr.end())<<endl;
}

