#include <bits/stdc++.h>
using namespace std; int s[6],dc[6],co[6][6],k; using U=unsigned long long;set<U> seen;long long all;
U rep(const array<int,6>&rows){array<int,6> cols{},p={0,1,2,3,4,5};U best=-1ull;do{for(int j=0;j<6;j++){int a=0;for(int i=0;i<6;i++)if(rows[p[i]]>>j&1)a|=1<<i;cols[j]=a;}sort(cols.begin(),cols.end());U code=0;for(auto c:cols)code=(code<<6)|c;best=min(best,code);}while(next_permutation(p.begin(),p.end()));return best;}
void dfs(int l){if(l==6){all++;array<int,6>w,r;for(int i=0;i<6;i++){w[i]=s[i];r[i]=0;for(int j=0;j<6;j++)r[i]|=(s[j]>>i&1)<<j;}
seen.insert(min(rep(w),rep(r)));return;}
 for(int m=0;m<64;m++){if(__builtin_popcount(m)!=4-(l<k/2))continue;if(l>0&&l!=k/2&&m<=s[l-1])continue;
 bool ok=1;for(int i=0;i<6;i++){int d=dc[i]+(m>>i&1),t=4-(i<k/2);if(d>t||d+5-l<t)ok=0;if(m>>i&1)for(int j=0;j<i;j++)if((m>>j&1)&&co[i][j]>=2)ok=0;}for(int i=0;i<l;i++)if(__builtin_popcount(m&s[i])>2)ok=0;if(!ok)continue;
 s[l]=m;for(int i=0;i<6;i++)if(m>>i&1){dc[i]++;for(int j=0;j<i;j++)if(m>>j&1)co[i][j]++;}dfs(l+1);for(int i=0;i<6;i++)if(m>>i&1){dc[i]--;for(int j=0;j<i;j++)if(m>>j&1)co[i][j]--;}}
}
int main(){for(k=8;k<=10;k+=2){seen.clear();all=0;dfs(0);cerr<<k<<" "<<all<<" "<<seen.size()<<endl;for(U u:seen)cout<<k<<" "<<u<<endl;}}
