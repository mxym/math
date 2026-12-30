#include<bits/stdc++.h>
using namespace std;using ll=long long; ll fl(ll a,ll b){if(b<0)a=-a,b=-b;return a/b-(a%b<0);}int main(){
int R,C;if(!(cin>>R>>C))return 0;vector<int>lo(C),hi(C),b(R),eq(R);for(auto&h:hi)cin>>h;vector<vector<pair<int,int>>>A(R),T(C);
for(int i=0;i<R;i++){int n;cin>>b[i]>>eq[i]>>n;for(int k=0;k<n;k++){int j,c;cin>>j>>c;if(c){A[i].push_back({j,c});T[j].push_back({i,c});}}}
cin>>ws;if(!cin.eof()){cerr<<"bad input";return 2;}queue<int>q;vector<bool>mark(R);for(int i=0;i<R;i++)q.push(i),mark[i]=true;int z=0;
while(!q.empty()){int i=q.front();q.pop();mark[i]=false;ll a=0,d=0;for(auto [j,c]:A[i]){a+=ll(c)*(c>0?lo[j]:hi[j]);d+=ll(c)*(c>0?hi[j]:lo[j]);}
 if(a>b[i]||(eq[i]&&d<b[i])){cout<<"EMPTY "<<i<<" "<<z<<"\n";return 0;}
 for(auto [j,c]:A[i]){int l=lo[j],h=hi[j];ll al=b[i]-a,dl=d-b[i];if(c>0){hi[j]=min<ll>(hi[j],l+fl(al,c));if(eq[i])lo[j]=max<ll>(l,h-fl(dl,c));}else{lo[j]=max<ll>(l,h-fl(al,-c));if(eq[i])hi[j]=min<ll>(h,l+fl(dl,-c));}
 if(l!=lo[j]||h!=hi[j]){if(lo[j]>hi[j]){cout<<"EMPTYBOX "<<j<<" "<<z<<"\n";return 0;}z++;for(auto[k,v]:T[j])if(!mark[k]){mark[k]=true;q.push(k);}}}}
cout<<"BOUNDS "<<z<<"\n";for(auto x:lo)cout<<x<<' ';cout<<"\n";for(auto x:hi)cout<<x<<' ';cout<<"\n";}
