// Induced positive and negative coloured source, Γ1 type; all 19 negative P-neighbour masks are distinct in this finite atlas.
struct Emb {
 array<int,8> perm;array<int,256> inv{};int T;int ex;
};vector<Emb> types;
void initEmb(const set<int>&live){
 array<int,8> per; iota(per.begin(),per.end(),0);
 do{if(per[6]<6||per[7]<6)continue;bool ok=true;for(int j=0;j<3;j++)if(per[2*j]/2!=per[2*j+1]/2)ok=false;if(!ok)continue;
  for(int t:live){Emb e;e.T=t;e.perm=per;e.inv.fill(-1);for(int j=8;j<27;j++){int mask=0;for(int i=0;i<8;i++)if((bank[t][j]>>per[i])&1)mask|=1<<i;if(e.inv[mask]!=-1)abort();e.inv[mask]=j;}
   types.push_back(e);}
 }while(next_permutation(per.begin(),per.end()));
}
struct Child{
 array<int,8> P;
 U N,have[256]{};
 vector<int> occ;
 array<bool,256> negs{};
 int mask(U v)const{int a=0;for(int i=0;i<8;i++)a|=int(v>>P[i]&1)<<i;return a;}
 bool derive(G39&g,const sixbank::FF&f){N=f.N;int n=0;for(U t=f.P;t;t&=t-1){int i=bit(t);U w=g[i]&f.P;if(w&&bit(w)>i){P[n++]=i;P[n++]=bit(w);}}
 if(n!=6)return false;for(U t=f.iso;t;t&=t-1)P[n++]=bit(t);if(n!=8)return false;
 vector<int> neg,keys;for(U t=N;t;t&=t-1){int a=bit(t);neg.push_back(a);int m=mask(g[a]);if(have[m])return false;have[m]=1ULL<<a;keys.push_back(m);}
 for(int z=0;z<(int)types.size();z++){auto &ee=types[z];bool ok=true;int vv[19];for(int k=0;k<(int)neg.size();k++){vv[k]=ee.inv[keys[k]];if(vv[k]<0){ok=false;break;}for(int j=0;j<k;j++)if(((g[neg[k]]>>neg[j])&1)!=((bank[ee.T][vv[k]]>>vv[j])&1)){ok=false;break;}if(!ok)break;}
  if(ok){occ.push_back(z);for(int i=0;i<256;i++)if(ee.inv[i]>=0&&!have[i])negs[i]=true;}
 }return !occ.empty();}
};
