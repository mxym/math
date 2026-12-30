int ODcap[4][4],totalF0=0;bool opsetup=false;
bool checkLocal(int y,int nO,int nI){if(!opsetup){opsetup=true;for(int x=8;x<99;x++)if(!valw(x)){auto t=sites[x];if(t.C)ODcap[__builtin_ctz(unsigned(t.C))][__builtin_ctz(unsigned(t.M))]++;else totalF0++;}}
 int st=y,cc=sites[st].C,mm=sites[st].M;int w[4],b[4];int known=0;
 for(int j=0;j<4;j++)w[j]=2-((cc>>j)&1),b[j]=4-4*((mm>>j)&1);
 auto take=[&](int x){known++;for(int j=0;j<4;j++){b[j]+=mask_v[x][j+4];if(mask_v[x][j]<0)w[j]--;}}; 
 for(int q=cc;q;q&=q-1)take(__builtin_ctz(unsigned(q)));
 for(int q=nO;q;q&=q-1)take(O[__builtin_ctz(unsigned(q))]);
 for(int q=nI;q;q&=q-1){int k=__builtin_ctz(unsigned(q)),x=ii[k];int both=mm&sites[x].M;if(both&&(!cc||!sites[x].C||((sites[x].C|cc)&both)))return false;take(x);}
 int sw=0,sb=0;for(int j=0;j<4;j++){if(b[j]<0||w[j]<0)return false;sw+=w[j];sb+=b[j];}if(sw!=sb||sw+known>14||sw+known+totalF0<14)return false;
 for(int z=1;z<16;z++){int req=0,cap=0;for(int j=0;j<4;j++)if((z>>j)&1)req+=b[j];
 for(int c=0;c<4;c++){int a=0;for(int j=0;j<4;j++)if((z>>j)&1){if((mm>>j&1)&&(!cc||(cc>>j&1)||c==j))continue;a+=ODcap[c][j];}cap+=min(a,w[c]);}
 if(req>cap)return false;
 }return true;}

std::array<unordered_map<unsigned,bool>,10> localCache;
inline bool checkOdd(int i,int m){unsigned key=(ng[i]<<16)|m;auto &tab=localCache[i];auto it=tab.find(key);if(it!=tab.end())return it->second;bool ret=checkLocal(O[i],ng[i],m); if(tab.size()>200000)tab.clear();tab.emplace(key,ret);return ret;}
