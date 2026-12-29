long long hatnodes=0,hatfills=0,hatboards=0;int maxrank=38;
// Principal rank over F7; congruent reduction needs no floating point.
bool rankok(vector<U>const&g){int n=g.size();int a[55][55];for(int i=0;i<n;i++)for(int j=0;j<n;j++)a[i][j]=(27*(i==j)+1-9*int(g[i]>>j&1)+14)%7;
 int inv[]={0,1,4,5,2,3,6},k=0;for(int j=0;j<n;j++){int r=k;while(r<n&&!a[r][j])r++;if(r==n)continue;if(++k>maxrank)return false;r==k-1?void():void(swap(a[r],a[k-1]));int s=inv[a[k-1][j]];for(r=k;r<n;r++){int c=a[r][j]*s%7;if(!c)continue;for(int u=j;u<n;u++)a[r][u]=(a[r][u]-c*a[k-1][u]+42)%7;}}return true;
}
#include "quickrank.inc"
bool hatSearch(G39 &g,vector<U>const&M){constexpr U hat=1ULL<<14;int H=14;vector<U>left,right,cols;vector<int>LL,RR;vector<vector<int>> lr;map<U,int> ll,rr;
 for(U v:M)if(v&hat){auto L=v&g[0],R=v&g[1];if(!ll.count(L)){ll[L]=left.size();left.push_back(L);lr.push_back({});}if(!rr.count(R)){rr[R]=right.size();right.push_back(R);}LL.push_back(ll[L]);RR.push_back(rr[R]);lr[ll[L]].push_back(cols.size());cols.push_back(v);}
 int s=14-pc(g[H]);if(left.size()!=s||right.size()!=s)return false;U nH=g[H],bit39=(1ULL<<39)-1;
 // exact point/pair residual quotas (the row for h is mandatory equality).
 int tar[39],pairQ[39][39];for(int j=0;j<39;j++){tar[j]=j==H?s:2-int(g[j]>>H&1)-pc(g[j]&g[H]);for(int k=0;k<j;k++)pairQ[j][k]=pairQ[k][j]=2-int(g[j]>>k&1)-pc(g[j]&g[k]);}
 QRank qr;qr.init(g,cols);vector<U>chosen;vector<int> sel;
 auto partial=[&](){const int n=sel.size();if(n<3)return true;int m=0;for(int k=0;k<n;k++)if(!(chosen[k]&nH))m|=1<<k;vector<int> mate(n,-1);
  auto part=[&](auto&&again,int mask)->bool{if(!mask)return qr.test(sel,mate);int i=bit(mask),rem=mask^(1<<i);if(again(again,rem))return true;for(int w=rem;w;w&=w-1){int j=bit(w);if(pc(chosen[i]&chosen[j])!=1)continue;mate[i]=j;mate[j]=i;if(again(again,rem^(1<<j)))return true;mate[i]=mate[j]=-1;}return false;};return part(part,m);};
 auto rec=[&](auto&&self,int lm,int rm)->bool{
  hatnodes++;
  if((int)chosen.size()==s){hatfills++;for(int j=0;j<39;j++)if(tar[j])return false;
    vector<int> mt(s,-1);vector<U>G(g.begin(),g.end());G.insert(G.end(),chosen.begin(),chosen.end());int lone=0;
    for(int j=0;j<s;j++){U m=chosen[j];for(U t=m;t;t&=t-1)G[bit(t)]|=1ULL<<(39+j);int dd=pc(m&nH);if(dd>1)return false;if(!dd)lone|=1<<j;}
    auto pair=[&](auto&&again,int mask)->bool{if(!mask){hatboards++;return qr.test(sel,mt);}
      int a=bit(mask);for(int m=mask^(1<<a);m;m&=m-1){int b=bit(m);if(pc(chosen[a]&chosen[b])!=1)continue;bool ok=true;
       for(auto[x,y]:{std::make_pair(a,b),std::make_pair(b,a)})for(U k=chosen[y];k;k&=k-1){int j=bit(k);if(pc(G[39+x]&G[j])>=2-int(chosen[x]>>j&1)){ok=false;break;}}if(!ok)continue;
       G[39+a]|=1ULL<<(39+b);G[39+b]|=1ULL<<(39+a);mt[a]=b;mt[b]=a;ok=again(again,mask^(1<<a)^(1<<b));mt[a]=mt[b]=-1;G[39+a]^=1ULL<<(39+b);G[39+b]^=1ULL<<(39+a);if(ok)return true;
      }return false;};return pair(pair,lone);
  }
  int best=-1;vector<int>bestc;U allpos=0,allmust=bit39;vector<U>uni(s),inter(s,bit39);vector<vector<int>> candidates(s);
  for(int r=0;r<s;r++)if(!(lm>>r&1)){auto &c=candidates[r];for(int ix:lr[r]){if(rm>>RR[ix]&1)continue;U m=cols[ix];bool ok=true;for(U t=m;t;t&=t-1){int j=bit(t);if(!tar[j]){ok=false;break;}for(U q=t&(t-1);q;q&=q-1)if(!pairQ[j][bit(q)]){ok=false;break;}if(!ok)break;}if(!ok)continue;for(U z:chosen)if(pc(z&m)>2){ok=false;break;}if(!ok)continue;c.push_back(ix);uni[r]|=m;inter[r]&=m;}
   if(c.empty())return false;if(best<0||c.size()<candidates[best].size())best=r;
  }
  for(int j=0;j<39;j++){int a=0,b=0;for(int r=0;r<s;r++)if(!(lm>>r&1)){a+=uni[r]>>j&1;b+=inter[r]>>j&1;}if(a<tar[j]||b>tar[j])return false;}
  for(int ix:candidates[best]){U v=cols[ix];for(U t=v;t;t&=t-1){int a=bit(t);tar[a]--;for(U w=t&(t-1);w;w&=w-1){int b=bit(w);pairQ[a][b]--;pairQ[b][a]--;}}chosen.push_back(v);
   sel.push_back(ix);bool ok=(sel.size()>6||partial())&&self(self,lm|1<<best,rm|1<<RR[ix]);sel.pop_back();chosen.pop_back();for(U t=v;t;t&=t-1){int a=bit(t);tar[a]++;for(U w=t&(t-1);w;w&=w-1){int b=bit(w);pairQ[a][b]++;pairQ[b][a]++;}}if(ok)return true;
  }return false;};
 return rec(rec,0,0);
}
