// Actual 60 distinct U signatures each pay one minimum. No column is deleted.
long long directPrice(const A39&a,const vector<XCol>&X,int maxIt=180){
 int pair[39][39]{};vector<int>w;for(auto r:a)w.push_back(14-pop(r));for(int i=0;i<39;i++)for(int j=i+1;j<39;j++){
  int residual=2-int(a[i]>>j&1)-pop(a[i]&a[j]);if(residual>0){pair[i][j]=w.size();w.push_back(residual);}else pair[i][j]=-1;
 }
 int sv=w.size();for(int i=0;i<60;i++)w.push_back(1);vector<vector<int>> ff(X.size());
 for(int k=0;k<(int)X.size();k++){auto &f=ff[k];f.push_back(sv+X[k].vr);
  for(Col t=X[k].m;t;t&=t-1){int i=ind(t);f.push_back(i);for(Col h=t&(t-1);h;h&=h-1){int j=ind(h);assert(pair[i][j]>=0);f.push_back(pair[i][j]);}}}
 vector<long long>y(w.size());static constexpr long long INF=1LL<<60;
 for(int e=0;e<maxIt;e++){array<long long,60>m;m.fill(INF);array<int,60>s;s.fill(-1);for(int k=0;k<(int)ff.size();k++){
   long long p=0;for(int h:ff[k])p+=y[h];int u=X[k].ur;if(p<m[u])m[u]=p,s[u]=k;}
  long long lhs=0,rhs=0;for(int i=0;i<60;i++){if(s[i]<0)return INF;lhs+=m[i];}for(int i=0;i<(int)y.size();i++)rhs+=w[i]*y[i];if(lhs>rhs)return lhs-rhs;
  vector<int>ds(w.size());for(int k:s)for(int h:ff[k])++ds[h];int step=e<35?64:e<90?24:e<140?8:3;for(int j=0;j<(int)y.size();j++)y[j]+=step*(ds[j]-w[j]);
 }return 0;
}
