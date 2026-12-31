#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <set>
using namespace std;
using Key=array<int,7>;
int col[14],want[7];long long leaves,ok;
Key key;
set<Key> seen;
void dfs(int rem,int t){
    if(!rem){
        ++leaves;
        int cover[7]={};
        for(int ij:key)for(int c:{ij/256,ij%256}){
            int d=(ij/256)^(ij%256)^c;
            for(int w=c;w;w&=w-1)cover[__builtin_ctz(w)]|=d;
        }
        for(int i=0;i<7;i++)if(want[i]&~cover[i])return;
        ++ok;Key w=key;sort(w.begin(),w.end());
        if(seen.insert(w).second){
            for(int i:w)cout<<i<<" ";
            cout<<'\n';
        }
        return;
    }
    int v=__builtin_ctz(rem);
    rem&=rem-1;
    int last=-1;
    for(int h=rem;h;h&=h-1){
        int j=__builtin_ctz(h);
        if((col[v]&col[j])||col[j]==last)continue;
        key[t]=256*col[v]+col[j];last=col[j];
        dfs(rem^(1<<j),t+1);
    }
}
int main(){
    while(cin>>col[0]){
        for(int i=1;i<14;i++)assert(cin>>col[i]);
        sort(col,col+14);
        fill(want,want+7,0);
        for(int i=0;i<7;i++)for(int j=0;j<i;j++){
            int k=0;
            for(int w:col)k+=w>>i&w>>j&1;
            if(k==1){want[i]|=1<<j;want[j]|=1<<i;}
        }
        dfs(16383,0);
    }
    cerr<<leaves<<" "<<ok<<" "<<seen.size()<<"\n";
}
