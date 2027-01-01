bool cover(const vector<U>& rows,int old3){
 const int n=N,m=rows.size();
 vector<int> rem(n*n+1),tar(n*n+1),used(n*n+1);vector<vector<int>> cols(n*n+1),sets(m);vector<int8_t> stat(m,-1);
 for(int i=0;i<n;i++)for(int j=i;j<n;j++)tar[i*n+j]=M[i][j];
 for(int a=0;a<m;a++){U v=rows[a];if(pc(v&dm)==3){rem[n*n]++;cols[n*n].push_back(a);sets[a].push_back(n*n);}for(U l=v;l;l&=l-1){const int i=at(l);for(U k=l;k;k&=k-1){int j=i*n+at(k);rem[j]++;cols[j].push_back(a);sets[a].push_back(j);}}}
 for(int r=0;r<100;r++){bool change=false;if(used[n*n]>1-old3)return false;if(used[n*n]==1-old3){for(int z:cols[n*n])if(stat[z]<0){stat[z]=0;change=true;for(int y:sets[z])rem[y]--;}}for(int i=0;i<n;i++)for(int j=i;j<n;j++){
  int k=i*n+j;if(used[k]>tar[k]||used[k]+rem[k]<tar[k])return false;
  if(!rem[k])continue;int f=used[k]==tar[k]?0:used[k]+rem[k]==tar[k]?1:-1;if(f<0)continue;
  for(int z:cols[k])if(stat[z]<0){stat[z]=f;change=true;for(int y:sets[z]){rem[y]--;used[y]+=f;}}
 }if(!change)break;}return true;
}
