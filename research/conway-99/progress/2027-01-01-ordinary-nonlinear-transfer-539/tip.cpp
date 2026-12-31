// Minimum double-count of pair coincidences among full tip pairs.
// Coordinates are (through multiplicity, private incidences, full neighbours).
#include <algorithm>
#include <array>
#include <iostream>
#include <vector>
using namespace std;
int pairs(int n){return n*(n-1)/2;}
int index3(int x,int y,int z){return (x*47+y)*169+z;}
int main(){
    const int INF=100000;
    for(int k=10;k<=14;k++) for(int j=k-7;j<=k/2;j++){
        vector<int> dp(93*47*169,INF),next(dp);
        dp[0]=0;
        for(int t=0;t<k;t++){
            // Paired tips have their mate in the active set.
            int paired=(t<2*j), orphans=k-2*j-(1-paired);
            vector<array<int,4>> rows;
            for(int a=1;a<=23;a++)for(int b=0;b<=a;b++)for(int c=2;b+c<=k-1-paired;c++){
                int x=3*a-b;
                if(x<c)continue;
                auto nonmates=[&](int n){return pairs(n)-max(0,n-(k-j-1));};
                if(3*a>nonmates(b+c)||3*a-2*b>nonmates(c))continue;
                int e=min(orphans,c);
                if(x>e*((k-2-paired)/2)+(c-e)*((k-3-paired)/2))continue;
                int q=x/c,rem=x%c;
                rows.push_back({a,b,c,c*pairs(q)+rem*q});
            }
            fill(next.begin(),next.end(),INF);
            for(int r=t;r<=92;r++)for(int p=0;p<=46;p++)for(int s=2*t;s<=168;s++){
                int val=dp[index3(r,p,s)];
                if(val>=INF)continue;
                for(auto [a,b,c,v]:rows){
                    if(r+a>92||p+b>46||s+c>168)continue;
                    int &out=next[index3(r+a,p+b,s+c)];
                    out=min(out,val+v);
                }
            }
            dp.swap(next);
        }
        for(int m=1;m<=23;m++)for(int s=1;s<=84;s++){
            int v=dp[index3(4*m,2*m,2*s)];
            if(v<INF)cout<<k<<' '<<j<<' '<<m<<' '<<s<<' '<<(v+1)/2<<'\n';
        }
    }
}

