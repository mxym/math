// Outside masks over an actual 39-vertex panel. All exclusions are physical, signed equations, or explicit integral Gram forms.
struct XCol { Col m; int ur,vr; long long b; };
struct XGen { vector<XCol> cols; vector<int> by[60];int id[2][4096];
  XGen(const A39 &a, Proj &pr) {
   Col bad[39]{}, neighbor[39]{}; for(int i=0;i<39;i++)for(int j=0;j<i;j++)if(2-int(a[i]>>j&1)-pop(a[i]&a[j])==0)bad[i]|=1ULL<<j,bad[j]|=1ULL<<i;
   auto val=[&](Col m){for(Col z=m;z;z&=z-1){int i=ind(z);if(bad[i]&m||pop(a[i]&m)>1)return false;}return true;};
   vector<int> tip[2];int sgn[2][2][4096]{};for(int v=0;v<2;v++)
    for(int sz=1;sz<=2;sz++)for(int m=1;m<4096;m++)if(pop(m)==sz&&val(Col(m)<<(3+12*v))){id[v][m]=tip[v].size();tip[v].push_back(m);for(int q=m;q;q&=q-1){int h=3+12*v+ind(q);for(int b=0;b<2;b++)sgn[v][b][m]+=(a[h]>>(30+6*b)&7)?1:-1;}}
   assert(tip[0].size()==60&&tip[1].size()==60);
   // Physical Schur allowance via rounded integral approximation D <= h^2 K^{-1}.
   long long rows[37]{},tot=0;for(int i=0;i<37;i++)for(int j=0;j<37;j++)rows[i]+=pr.d[i][j];for(auto x:rows)tot+=x;
   auto sc=[&](Col m){long long b=28*pr.h*pr.h-tot,dia=0;for(Col v=m;v;v&=v-1){int i=ind(v)-2;b+=18*rows[i]-81*pr.d[i][i];for(Col t=v&(v-1);t;t&=t-1)b-=162*pr.d[i][ind(t)-2];}return b;};
   int sa[64];for(int k=0;k<64;k++)sa[k]=pop(k&7)-pop(k>>3);vector<int> hopt[2][7];for(int z=0;z<2;z++)for(int u=0;u<64;u++)if(val(Col(u)<<(27+6*z)))hopt[z][sa[u]+3].push_back(u);
   for(int i=0;i<60;i++)for(int j=0;j<60;j++){if((i<12)!=(j<12))continue;int u=tip[0][i],v=tip[1][j];Col base=Col(u)<<3|Col(v)<<15|Col(i<12?4:0);if(!val(base))continue;int aa=-(sgn[0][0][u]+sgn[1][0][v]),bb=-(sgn[0][1][u]+sgn[1][1][v]);assert(aa%2==0&&bb%2==0);
   for(int aa0:hopt[0][3+aa/2]){Col x=base|Col(aa0)<<27;if(!val(x))continue;for(int bb0:hopt[1][3+bb/2]){Col y=x|Col(bb0)<<33;if(!val(y))continue;if(!pr.ker.empty()){int c[37];for(int k=2;k<39;k++)c[k-2]=1-9*int((y>>k)&1);if(!pr.null(c))continue;}auto res=sc(y);if(res<0)continue;by[i].push_back(cols.size());cols.push_back({y,i,j,res});}}
   }
  }
  bool cover(const A39&a){int have[39][39]{};for(auto &x:cols){for(Col z=x.m;z;z&=z-1){int i=ind(z);have[i][i]++;for(Col t=z&(z-1);t;t&=t-1)have[i][ind(t)]++;}}for(int i=0;i<39;i++){if(have[i][i]<14-pop(a[i]))return false;for(int j=i+1;j<39;j++)if(have[i][j]<2-int(a[i]>>j&1)-pop(a[i]&a[j]))return false;}return true;}
};

