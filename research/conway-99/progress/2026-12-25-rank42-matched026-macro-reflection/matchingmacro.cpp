#include<bits/stdc++.h>
using namespace std;int pc(int x){return __builtin_popcount(x);}int a[4][4],m;long raw[5],sub[5],can[5];map<int,long> aa[5];
bool cuts(int r,int c){int h=pc(r),k=pc(c);if(h!=k)return true;int t=0;for(int i=0;i<m;i++)if(r>>i&1)for(int j=0;j<m;j++)if(c>>j&1)t+=a[i][j];return h==1||h==2&&t>=3||h==3&&t>=10||h==4&&t>=21&&t<=27;}
void end(){int mask=(1<<m)-1;for(int r=1;r<(1<<m);r++)for(int c=1;c<(1<<m);c++)if(!cuts(r,c))return;
 int alpha=0;for(int i=0;i<m;i++)for(int j=0;j<m;j++)alpha+=a[i][j];if(m==4){for(int i=0;i<m;i++){int r=0,c=0;for(int j=0;j<m;j++)r+=a[i][j],c+=a[j][i];if(min(r,c)<alpha-22||max(r,c)>alpha-14)return;}}sub[m]++;
 int perm[]={0,1,2,3},goal[4]{};for(int i=0;i<m;i++)for(int j=0;j<m;j++)goal[i]=goal[i]*3+a[i][j];
 do{int rows[4]{};for(int i=0;i<m;i++)for(int j=0;j<m;j++)rows[i]=3*rows[i]+a[i][perm[j]];sort(rows,rows+m);if(lexicographical_compare(rows,rows+m,goal,goal+m))return;}while(next_permutation(perm,perm+m));
 can[m]++;aa[m][alpha]++;cout<<m<<" "<<alpha;for(int i=0;i<m;i++)for(int j=0;j<m;j++)cout<<" "<<a[i][j];cout<<'\n';}
void rec(int i,int lo){int n=1;for(int j=0;j<m;j++)n*=3;if(i==m){raw[m]++;end();return;}for(int row=lo;row<n;row++){int word=row;for(int j=m-1;j>=0;j--){a[i][j]=word%3;word/=3;}rec(i+1,row);}}
int main(){for(m=1;m<=4;m++){rec(0,0);cerr<<m<<" rowordered "<<raw[m]<<" after "<<sub[m]<<" canon "<<can[m]<<" byalpha";for(auto [k,v]:aa[m])cerr<<" "<<k<<":"<<v;cerr<<endl;}}
