struct Prop {
 vector<vector<int>> features, rows[2];
 vector<int> alive,want,uh,vh; vector<vector<int>> y;
 int kept=0,phase=0,iters=0;long long priceGap=0; long long evals=0; 
 Prop(const A39&a,const vector<XCol>&xs){int P[39][39];for(int i=0;i<39;i++)for(int j=0;j<39;j++)P[i][j]=-1;want.resize(39);
 for(int i=0;i<39;i++){want[i]=14-pop(a[i]);for(int j=i+1;j<39;j++){int need=2-((a[i]>>j)&1)-pop(a[i]&a[j]);if(need>0){P[i][j]=want.size();want.push_back(need);}}}
 int vbase=want.size();want.resize(vbase+60,1);rows[0].resize(60);rows[1].resize(60);int n=xs.size();alive.assign(n,1);features.resize(n);
 for(int k=0;k<n;k++){auto &x=xs[k];rows[0][x.ur].push_back(k);rows[1][x.vr].push_back(k);uh.push_back(x.ur);vh.push_back(x.vr);auto &F=features[k];F.push_back(vbase+x.vr);for(Col z=x.m;z;z&=z-1){int i=ind(z);F.push_back(i);for(Col t=z&(z-1);t;t&=t-1){int j=ind(t);assert(P[i][j]>=0);F.push_back(P[i][j]);}}}
  if(!tags())return;if(!prices(2000))return;phase=2;
 }
 bool tags(){int nc=want.size();vector<Col> lo(nc),hi(nc);vector<int> q(nc); bool any;
 do{any=0;for(int f=0;f<2;f++){fill(lo.begin(),lo.end(),0);fill(hi.begin(),hi.end(),0);
 for(int i=0;i<60;i++){fill(q.begin(),q.end(),0);int cnt=0;for(int k:rows[f][i])if(alive[k]){cnt++;for(int j:features[k])q[j]++;}if(!cnt)return false;
 for(int j=0;j<nc;j++){if(q[j])hi[j]|=1ULL<<i;if(q[j]==cnt)lo[j]|=1ULL<<i;}}
 vector<vector<int>>req(60),no(60);for(int j=0;j<nc;j++){int l=pop(lo[j]),h=pop(hi[j]),b=want[j];if(l>b||h<b)return false;if(l<h&&(l==b||h==b)){for(Col z=hi[j]&~lo[j];z;z&=z-1)(l==b?no:req)[ind(z)].push_back(j);}}
 for(int i=0;i<60;i++)if(req[i].size()||no[i].size()){fill(q.begin(),q.end(),0);for(int j:req[i])q[j]=1;for(int j:no[i])q[j]=2;for(int k:rows[f][i])if(alive[k]){int t=0;bool ok=1;for(int j:features[k]){t+=q[j]==1;if(q[j]==2){ok=0;break;}}if(!ok||t!=(int)req[i].size()){alive[k]=0;any=1;}}}
 }}while(any);phase=1;kept=accumulate(alive.begin(),alive.end(),0);return true;}
 bool prices(int maxIter){int nc=want.size();vector<long long> yy(nc);vector<int> cnt(nc);vector<int>Ks;for(int k=0;k<(int)alive.size();k++)if(alive[k])Ks.push_back(k);
 for(int ep=0;ep<maxIter;ep++){iters++;int xi[60];long long val[60];fill(val,val+60,LLONG_MAX/4);fill(cnt.begin(),cnt.end(),0);long long rhs=0;for(int i=0;i<nc;i++)rhs+=(long long)yy[i]*want[i];for(int k:Ks){long long c=0;for(int j:features[k])c+=yy[j];int i=uh[k];if(c<val[i])val[i]=c,xi[i]=k;}
 long long lhs=accumulate(val,val+60,0LL);if(lhs>rhs){priceGap=lhs-rhs;return false;}int step=ep<60?512:ep<200?128:ep<500?64:ep<1200?24:8;
 for(int i=0;i<60;i++)for(int j:features[xi[i]])cnt[j]++;for(int j=0;j<nc;j++)yy[j]+=step*(cnt[j]-want[j]);
 }return true;}
};
