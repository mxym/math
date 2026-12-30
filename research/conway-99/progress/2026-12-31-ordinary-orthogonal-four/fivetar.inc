map<pair<int,int>,bitset<256>> freq;
// h indices (S masks) are reconstructed by increasing S in each of the two frames.
void loadcols(int i){
 freq.clear();ifstream f("field5mask-"+to_string(sec)+"-"+to_string(i)+".dat");
 assert(f.good());int m,c,h;while(f>>m>>c>>h)freq[{m,c}].set(h);assert(!freq.empty());
}
ofstream hit5;bool dumping=false;set<vector<int>> seen5;
vector<pair<vector<int>,int>> tariffs5;
void loadtar5(int ix){tariffs5.clear();seen5.clear();dumping=getenv("DUMP5");string stem=to_string(sec)+"-"+to_string(ix);
 if(dumping){hit5.close();hit5.open("hits5-"+stem+".txt");}
 ifstream f("tar5-"+stem+".txt");int k,n;while(f>>k>>n){vector<int>w(75*243);for(int i=0,p,v;i<n;i++){f>>p>>v;w[p]=v;}tariffs5.push_back({move(w),k});}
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
 if(!grow83(val,hs,perm,nb))return false;
 vector<int> v5;int bd[75]={},nm=0;map<int,int> sorts;for(int a=8;a<72;a++)sorts[M[a]]=0;sorts[0]=0;for(auto&[x,id]:sorts)id=nm++;
 for(int a=0;a<75;a++){int z=0,pow[]={1,3,9,27,81};for(int j=0;j<5;j++)z+=(val[a][j]+1)*pow[perm[j]];
   auto it=freq.find({a<64?M[8+a]:0,z});if(it==freq.end())return false;avail[a]=&it->second;v5.push_back(sorts[a<64?M[8+a]:0]*243+z);
 }

sort(v5.begin(),v5.end());for(auto &[ww,b]:tariffs5){long long v=b;for(int id:v5)v+=ww[id];if(v<0)return false;}
 if(dumping){if(seen5.insert(v5).second){for(int id:v5)hit5<<id<<" ";hit5<<endl;}return seen5.size()>=size_t(atoi(getenv("DUMP5")));}
 return true;
}
