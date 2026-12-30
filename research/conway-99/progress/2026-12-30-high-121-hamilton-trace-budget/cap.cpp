#include<bits/stdc++.h>
using namespace std;int a[7][7],r[7],cnt[40],best=-1;long long n;int saved[7][7];
void rec(int i,int j,int x){
 if(i==6){if(r[6])return;int m=1;for(int k=0;k<7;k++)for(int y=0;y<7;y++)if((m>>y)&1)for(int z=0;z<7;z++)if(a[y][z])m|=1<<z;if(m!=127)return;cnt[x]++;n++;if(x>best){best=x;memcpy(saved,a,sizeof(a));}return;}
 if(j==7){if(r[i]==0)rec(i+1,i+2,x);return;}
 for(int t=0;t<=min({4,r[i],r[j]});t++){a[i][j]=a[j][i]=t;r[i]-=t;r[j]-=t;rec(i,j+1,x+t*(t-1)/2);r[i]+=t;r[j]+=t;}a[i][j]=a[j][i]=0;
}
int main(){fill(r,r+7,6);rec(0,1,0);cout<<n<<" "<<best<<"\n";for(auto &v:saved){for(int m:v)cout<<m;cout<<"\n";}for(int i=0;i<40;i++)if(cnt[i])cout<<i<<":"<<cnt[i]<<" ";cout<<endl;}
