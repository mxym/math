map<pair<int,int>,bitset<256>> freq;
// h indices (S masks) are reconstructed by increasing S in each of the two frames.
void loadcols(int i){
 freq.clear();ifstream f("field5mask-"+to_string(sec)+"-"+to_string(i)+".dat");
 assert(f.good());int m,c,h;while(f>>m>>c>>h)freq[{m,c}].set(h);assert(!freq.empty());
}
bool fullstars5(int n,JoinState&s){
 if(n!=5)return true;
 int val[75][5]={},hs[8][5]={},at[73][2],rt[73],u0[73]={};memset(at,-1,sizeof(at));fill(rt,rt+73,-1);
 for(int k=8;k<72;k++){int tag=idtab[M[k]];at[tag][u0[tag]++]=k-8;}
 map<int,int>bl;int nb=0;
 for(int i=0;i<n;i++)for(int j=0;j<10;j++){int m=rr24[i]->M[j],v=j<5?1:-1,slot=-1;
  if(!m){int eq=s.eq[2*i+int(j>=5)];if(!bl.count(eq))bl[eq]=nb++;if(nb>11)return false;slot=64+bl[eq];}
  else{int u=idtab[m];if(pc(m)==4){hs[u][i]=v;continue;}
   int p=0,rr=s.root(10*i+j,p);if(mult[u]==1)p=0;else{if(rt[u]!=-1&&rt[u]!=rr)return true;rt[u]=rr;}
   slot=at[u][p];assert(slot>=0&&slot<64);}
  val[slot][i]=v;
 }
 if(nb>5)return true;
 const bitset<256>* avail[75];int perm[5]={};for(int i=0;i<5;i++){for(int j=0;j<5;j++)perm[i]+=rr24[j]->S<rr24[i]->S;}
 for(int a=0;a<75;a++){int z=0,pow[]={1,3,9,27,81};for(int j=0;j<5;j++)z+=(val[a][j]+1)*pow[perm[j]];
   auto it=freq.find({a<64?M[8+a]:0,z});if(it==freq.end())return false;avail[a]=&it->second;
 }

 struct Star5{uint64_t h;int b;};vector<Star5> ls[8];int seq[]={0,1,2,3,4,5,6,7};
 for(int t=0;t<8;t++){
   const auto&ds=(*current_kd)[t];int kk=-1;for(uint64_t h:h2raw[t]){++kk;if(!binary_search(ds.begin(),ds.end(),keys[t][kk]))continue;
    int pp[5]={},nn[5]={};for(uint64_t a=h;a;a&=a-1){int u=__builtin_ctzll(a);for(int i=0;i<n;i++){pp[i]+=val[u][i]==1;nn[i]+=val[u][i]==-1;}}
    for(int m=0;m<1<<nb;m++)if(pc(m)<=4&&pc(m)+11-nb>=4){bool ok=true;for(int i=0;i<n&&ok;i++){int p=pp[i],q=nn[i];for(int z=m;z;z&=z-1){int j=__builtin_ctz(z);p+=val[64+j][i]==1;q+=val[64+j][i]==-1;}
     if(!cardok(*rr24[i],t,p,q))ok=false;}
     if(ok)ls[t].push_back({h,m});}
   }
  if(ls[t].empty())return false;
 }
 // Each concrete exterior station must extend to one of its exact 24-site Schur masks.
 static array<bitset<256>,8> high=[](){array<bitset<256>,8> q;for(int t=0;t<8;t++)for(int h=0;h<256;h++)if(h>>t&1)q[t].set(h);return q;}();
 for(int t=0;t<8;t++){auto &ll=ls[t];ll.erase(remove_if(ll.begin(),ll.end(),[&](auto v){
   for(int a=0;a<64+nb;a++){bool want=a<64?(v.h>>a&1):(v.b>>(a-64)&1);
    if(!((*avail[a])&(want?high[t]:~high[t])).any())return true;}return false;}),ll.end());if(ll.empty())return false;}
 sort(seq,seq+8,[&](int a,int b){return ls[a].size()<ls[b].size();});
 int ka[5]={};int lim=3000;Star5 chosen[8];
 array<array<bitset<256>,75>,9> allowed;for(int a=0;a<75;a++)allowed[0][a]=*avail[a];
 auto rec=[&](auto&&self,int l,int hhcoll,int used)->bool{
  if(--lim<0)return true;if(l==8){int need=32-used,den=11-nb,q=need/den,r=need%den;
    if(hhcoll+den*q*(q-1)/2+r*q>40)return false;
    return true;
  }
  int t=seq[l];for(const auto&v:ls[t]){
   int collisions=hhcoll;bool ok=true;for(int i=0;i<l;i++){
    int j=seq[i],cc=__builtin_popcountll(v.h&chosen[i].h)+pc(v.b&chosen[i].b);if(cc+pc(M[t]&M[j])>2){ok=false;break;}collisions+=cc;}
   if(!ok||collisions>40)continue;
   for(int a=0;a<64+nb;a++){bool want=a<64?(v.h>>a&1):(v.b>>(a-64)&1);
    allowed[l+1][a]=allowed[l][a]&(want?high[t]:~high[t]);if(allowed[l+1][a].none()){ok=false;break;}}
   if(!ok)continue;chosen[l]=v;if(self(self,l+1,collisions,used+pc(v.b)))return true;
  }return false;
 };
 return rec(rec,0,0,0);
}
