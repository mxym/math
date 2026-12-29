#include<bits/stdc++.h>
using namespace std;using u=unsigned;int col[22];u G[22];vector<int> best;
void search(vector<vector<int>> cl){
 while(1){vector<vector<int>>n;
 for(auto&c:cl){map<vector<int>,vector<int>> split;
 for(int i:c){vector<int>k;for(auto&w:cl){int s=0;for(int j:w)s+=(G[i]>>j)&1;k.push_back(s);}split[k].push_back(i);}for(auto &item:split)n.push_back(item.second);}
 bool stop=n.size()==cl.size();cl=move(n);if(stop)break;}
 int sel=-1;for(int i=0;i<(int)cl.size();i++)if(cl[i].size()>1&&(sel<0||cl[i].size()<cl[sel].size()))sel=i;
 if(sel>=0){for(int v:cl[sel]){auto n=cl;auto&g=n[sel];g.erase(find(g.begin(),g.end(),v));n.insert(n.begin()+sel,{v});search(n);}return;}
 vector<int>k;for(auto&v:cl)k.push_back(col[v[0]]);for(auto&v:cl){u w=0;for(int j=0;j<22;j++)w|=((G[v[0]]>>cl[j][0])&1)<<j;k.push_back(w);}if(best.empty()||k<best)best=k;}
int main(){string sym;u P;set<vector<int>>seen;int total=0;while(cin>>sym>>P){for(int i=0;i<22;i++){cin>>col[i];col[i]=2*col[i]+(P>>i&1);}for(auto&g:G)cin>>g;map<int,vector<int>>grp;for(int i=0;i<22;i++)grp[col[i]].push_back(i);vector<vector<int>>cl;for(auto&t:grp)cl.push_back(t.second);best.clear();search(cl);if(seen.insert(best).second){u z=0;for(int i=0;i<22;i++)z|=(best[i]%2)<<i;cout<<"G "<<z;for(int i=0;i<22;i++)cout<<" "<<best[i]/2;for(int i=22;i<44;i++)cout<<" "<<best[i];cout<<endl;}total++;}cerr<<total<<" "<<seen.size()<<endl;}
