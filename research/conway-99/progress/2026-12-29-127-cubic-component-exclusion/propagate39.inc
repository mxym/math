// Each external station belongs to both a left and a right distance-two label. A label is a mandatory 1-of-n group.
bool propagate(const G39&g,const vector<tuple<int,int,U>>&cols){
 int n=cols.size();if(!n)return false;
 vector<vector<int>> at(780),gp(120);vector<array<int,2>> group(n);
 vector<int> demand;for(int a=0;a<39;a++)demand.push_back(14-pc(g[a]));
 int idx[39][39]{};for(int a=0;a<39;a++)for(int b=0;b<a;b++){
 idx[a][b]=idx[b][a]=demand.size();demand.push_back(2-int(g[a]>>b&1)-pc(g[a]&g[b]));}
 for(int i=0;i<n;i++){auto[l,r,v]=cols[i];group[i]={l,60+r};gp[l].push_back(i);gp[r+60].push_back(i);for(U t=v;t;t&=t-1){int a=bit(t);at[a].push_back(i);for(U b=t&(t-1);b;b&=b-1)at[idx[a][bit(b)]].push_back(i);}}
 vector<char>alive(n,1);int sizes[120]{};for(int l=0;l<120;l++)sizes[l]=gp[l].size();vector<int>stamp(n);int now=0;
 for(bool changing=true;changing;){
  changing=false;for(int z=0;z<780;z++){now++;int yes[120]={};for(int i:at[z])if(alive[i]){stamp[i]=now; for(int j:group[i])yes[j]++;}
   for(int side:{0,60}){int lo=0,hi=0;for(int k=side;k<side+60;k++){if(!sizes[k])return false;lo+=yes[k]==sizes[k];hi+=yes[k]>0;}
    int d=demand[z];if(d<lo||d>hi)return false;if(lo==hi||(d!=lo&&d!=hi))continue;
    for(int k=side;k<side+60;k++)if(yes[k]&&yes[k]<sizes[k])for(int c:gp[k])if(alive[c]&&((stamp[c]==now)==(d==lo))){
     alive[c]=0;changing=true;for(int j:group[c]){if(!--sizes[j])return false;if(stamp[c]==now)yes[j]--;}
    }
   }
  }
 }
 return true;
}
