#include <bits/stdc++.h>
using namespace std;using U=uint64_t;using I=long long;int n;U a[60];int ord[60];
int check(int h){
 double T[60][60]={},y[60]={};int q[60]={};for(int i=0;i<n;i++){ord[i]=i;for(int j=0;j<n;j++){int b=(a[i]>>j)&1;T[i][j]=h?(44*(i==j)+11*b-2):(27*(i==j)-9*b+1);}}
 for(int r=0;r<n;r++){int p=r;double mx=T[r][r];int z=-1;for(int i=r;i<n;i++){if(T[i][i]<-.0001){z=i;break;}if(T[i][i]>mx){p=i;mx=T[i][i];}}
 if(z>=0)y[z]=1;
 else if(mx<.0000001){for(int i=r;i<n&&z<0;i++)for(int j=r;j<i;j++)if(T[i][i]+T[j][j]<2*abs(T[i][j])-.001){z=i;y[i]=1;y[j]=T[i][j]>0?-1:1;break;}if(z<0)return false;}
 if(z>=0){
 for(int j=r-1;j>=0;j--){double v=0;for(int k=j+1;k<n;k++)v+=y[k]*T[j][k];y[j]=-v/T[j][j];}double v=0;for(int i=0;i<n;i++)v=max(v,abs(y[i]));for(int s=50;s<=100000;s*=10){I sum=0,nm=0,ed=0;for(int i=0;i<n;i++)q[ord[i]]=llround(y[i]*s/v);for(int i=0;i<n;i++){sum+=q[i];nm+=I(q[i])*q[i];for(U u=a[i]&((1ULL<<i)-1);u;u&=u-1)ed+=I(q[i])*q[__builtin_ctzll(u)];}I ex=h?44*nm+22*ed-2*sum*sum:27*nm-18*ed+sum*sum;if(ex<0)return true;}return false;}
 if(r!=p){swap(ord[r],ord[p]);for(int j=0;j<n;j++)swap(T[r][j],T[p][j]);for(int i=0;i<n;i++)swap(T[i][r],T[i][p]);}
 double iv=1./T[r][r];for(int i=r+1;i<n;i++){double c=iv*T[r][i];for(int j=i;j<n;j++)T[j][i]=T[i][j]-=c*T[r][j];}
 }return false;
}
int main(int argc,char **argv){int na=argc>1?atoi(argv[1]):2;int l=0,p=0,q=0;string s;while(getline(cin,s)){istringstream f(s);string t;int h,pid;f>>t>>h>>pid;for(int i=0;i<na;i++){int k;f>>k;}if(!na)n=39;else if(na==1&&argc<3)n=43;else f>>n;assert(39<=n&&n<58);for(int i=0;i<n;i++)f>>a[i];l++;if(check(0))p++;else if(check(1))q++;else cout<<s<<'\n';}cerr<<"END "<<l<<' '<<p<<' '<<q<<' '<<l-p-q<<'\n';}
