struct Solo {
 bool boundpsd(const long long V[9][9],int n)const{
  // Numerical proposal only; exclusion condition is an exact negative quadratic form.
  double L[9][9]{},D[9]{};
  for(int i=0;i<n;i++){
   for(int j=0;j<i;j++){double q=V[i][j];for(int k=0;k<j;k++)q-=L[i][k]*L[j][k]*D[k];L[i][j]=q/D[j];}
   double q=V[i][i];for(int k=0;k<i;k++)q-=D[k]*L[i][k]*L[i][k];
   if(!isfinite(q)||abs(q)<1e-7)return true;D[i]=q;L[i][i]=1;if(q>=0)continue;
   double v[9]{};v[i]=1;double mx=1;for(int j=i-1;j>=0;j--){double v0=0;for(int k=j+1;k<=i;k++)v0-=v[k]*L[k][j];if(!isfinite(v0))return true;v[j]=v0;mx=max(mx,abs(v0));}
   for(int sc:{1000,10000,100000,1000000}){long long z[9];for(int a=0;a<=i;a++){z[a]=llround((v[a]/mx)*sc);if(z[a]>sc||z[a]<-sc)return true;}
     __int128 pq=0;for(int a=0;a<=i;a++)for(int b=0;b<=a;b++)pq+=(__int128)z[a]*z[b]*V[a][b]*(a==b?1:2);
     if(pq<0)return false;
   }return true;
  }return true;
 }
 const A39 &a; Proj &pr; XGen X;int rank=0,ix[37]{},din=0;array<Col,39> bad{};
 vector<Col> inc[39];vector<array<long long,37>> zx;vector<long long>smx;vector<array<unsigned char,37>> phi;vector<int> di;
 long long evals=0,yes=0,unc=0,tree=0;
 Solo(const A39 &h,Proj&q):a(h),pr(q),X(h,q){
  // Independent columns of the symmetric 37x37 restriction give an invertible principal minor.
  int b[37][74]{};for(int i=0;i<37;i++)for(int j=0;j<37;j++)b[i][j]=md(27*(i==j)+1-9*tri64(a[i+2],j+2),7);
  for(int j=0;j<37;j++){int k=rank;while(k<37&&!b[k][j])k++;if(k==37)continue;for(int c=0;c<37;c++)swap(b[rank][c],b[k][c]);int inv=iv(b[rank][j]);for(int t=rank+1;t<37;t++){int d=b[t][j]*inv;for(int l=j;l<37;l++)b[t][l]=md(b[t][l]-d*b[rank][l],7);}ix[rank++]=j+2;}
  for(int i=0;i<rank;i++)for(int j=0;j<2*rank;j++)b[i][j]=j>=rank?(i==j-rank):md(27*(i==j)+1-9*tri64(a[ix[i]],ix[j]),7);
  for(int j=0;j<rank;j++){int k=j;while(k<rank&&!b[k][j])k++;assert(k<rank);for(int c=0;c<2*rank;c++)swap(b[j][c],b[k][c]);int v=iv(b[j][j]);for(int l=0;l<2*rank;l++)b[j][l]=b[j][l]*v%7;for(int t=0;t<rank;t++)if(t!=j&&b[t][j]){int d=b[t][j];for(int c=0;c<2*rank;c++)b[t][c]=md(b[t][c]-d*b[j][c],7);}}
  vector<int> one(rank);for(int i=0;i<rank;i++)for(int j=0;j<rank;j++)one[i]+=b[i][rank+j];din=38-rank;
  int nw=(X.cols.size()+63)/64;for(int i=0;i<39;i++)inc[i].resize(nw);for(int k=0;k<(int)X.cols.size();k++)for(Col t=X.cols[k].m;t;t&=t-1)inc[ind(t)][k/64]|=1ULL<<(k%64);zx.resize(X.cols.size());smx.resize(X.cols.size());long long dt[37]{};for(int i=0;i<37;i++)for(int j=0;j<37;j++)dt[i]+=pr.d[i][j];for(int z=0;z<(int)X.cols.size();z++)for(int i=0;i<37;i++){long long t=dt[i];for(Col h=X.cols[z].m;h;h&=h-1)t-=9*pr.d[i][ind(h)-2];zx[z][i]=t;smx[z]+=t;}phi.resize(X.cols.size());di.resize(X.cols.size());for(int s=0;s<(int)X.cols.size();s++){auto &c=X.cols[s];int sm=0;for(int i=0;i<rank;i++){int x=one[i];for(int j=0;j<rank;j++)if(tri64(c.m,ix[j]))x-=9*b[i][rank+j];phi[s][i]=md(x,7);sm+=(1-9*tri64(c.m,ix[i]))*phi[s][i];}di[s]=md(28-sm,7);}
 }
 static int tri64(Col a,int b){return (a>>b)&1;}static int iv(int x){const int in[]={0,1,4,5,2,3,6};return in[x];}
 int pro(int x,int y){int sc=0;for(int i=0;i<rank;i++)sc+=phi[x][i]*(1-9*tri64(X.cols[y].m,ix[i]));return md(sc,7);}
 static int rank7(int m,int z[8][8]){int b[8][8];memcpy(b,z,sizeof b);int rr=0;for(int j=0;j<m;j++){int k=rr;while(k<m&&!b[k][j])k++;if(k==m)continue;for(int l=0;l<m;l++)swap(b[rr][l],b[k][l]);int u=iv(b[rr][j]);for(int t=rr+1;t<m;t++){int d=b[t][j]*u%7;for(int l=j;l<m;l++)b[t][l]=md(b[t][l]-d*b[rr][l],7);}rr++;}return rr;}
 struct Dom {int t,n;vector<int> c;};
 bool test(const Native&M,int fix[16],long long budget=15000){
  evals++;int known=0;Col pos=0,neg=0;for(int i=0;i<16;i++)if(fix[i]>=0){known|=1<<i;if(i==0||(i>=5&&i<=11))pos|=1ULL<<fix[i];else neg|=1ULL<<fix[i];}
  array<long long,37> L{};long long tt=0,dot=0,sig=pr.h*pr.h;for(int i=2;i<39;i++){for(Col v=pos&~3ULL;v;v&=v-1)L[i-2]+=pr.d[i-2][ind(v)-2];for(Col v=neg&~3ULL;v;v&=v-1)L[i-2]-=pr.d[i-2][ind(v)-2];tt+=L[i-2];dot+=(tri64(pos,i)-tri64(neg,i))*L[i-2];}long long margin=16*sig-63*dot;if(margin<0)return false;
  vector<long long> ER(X.cols.size()); vector<Dom>dom;for(int r=8;r<16;r++)if(fix[r]<0){dom.push_back({r,0,{}});auto &c=dom.back().c;int req[16],no[16],nr=0,nn=0;for(int t=0;t<16;t++)if(fix[t]>=2)((M.g[r]>>t&1)?req[nr++]:no[nn++])=fix[t];assert(nr);
   for(int w=0;w<(int)inc[0].size();w++){Col pm=inc[req[0]][w];for(int z=1;z<nr&&pm;z++)pm&=inc[req[z]][w];for(int z=0;z<nn&&pm;z++)pm&=~inc[no[z]][w];
    for(Col mask=pm;mask;mask&=mask-1){int j=64*w+ind(mask);const auto&x=X.cols[j];long long v=tt;for(Col t=x.m;t;t&=t-1)v-=9*L[ind(t)-2];long long e=sig*(r<12?1:-1)-v;ER[j]=v;if((__int128)63*e*e<=(__int128)margin*x.b)c.push_back(j);}
   }if(c.empty())return false;}
  for(auto &d:dom)if(d.c.empty())return false;sort(dom.begin(),dom.end(),[](auto &x,auto &y){return x.c.size()<y.c.size();});
  int must[9][39][256]{}; // 1 permits a zero bit and 2 a one bit at the next blind role.
  for(int h=0;h<39;h++){if(tri64(pos|neg,h))continue;int f0=0;for(int j=0;j<16;j++)if(fix[j]>=0&&tri64(a[h],fix[j]))f0|=1<<j;
   for(int yy:M.q)if((yy&known)==f0){int pref=0;for(int u=0;u<(int)dom.size();u++){int b=(yy>>dom[u].t)&1;must[u][h][pref]|=1<<b;pref|=b<<u;}}}
  long long GW[9][9]{};GW[0][0]=63*margin;int prefix[39]{};int chosen[8],rr[8][8]{};long long local=0;
  auto probe=[&](auto &self,int dep,Col U,Col V)->bool{
    if(dep==(int)dom.size())return true;if(++local>budget){unc++;return true;}
    Col one=0,zero=0;for(int i=0;i<39;i++)if(!tri64(pos|neg,i)){int x=must[dep][i][prefix[i]&((1<<dep)-1)];if(x==0)return false;if(x==1)zero|=1ULL<<i;if(x==2)one|=1ULL<<i;}
    auto &D=dom[dep];for(int cc:D.c){auto &v=X.cols[cc];if(((U>>v.ur)|(V>>v.vr))&1)continue;if((one&~v.m)||(zero&v.m))continue;
     int s=D.t,cn[8]{};bool ok=1;Col oldNeighbors=0;for(int j=0;j<dep;j++){int y=dom[j].t,edge=(M.g[s]>>y&1),ycol=chosen[j];Col cm=v.m&X.cols[ycol].m;cn[j]=pop(cm)+pop(M.g[s]&M.g[y]&~known);if(cn[j]>2-edge){ok=0;break;}
      if(pop(cm)>=2){int i=ind(cm),h=ind(cm&(cm-1));if(tri64(a[i],h)||bool(a[i]&a[h])){ok=0;break;}}
      long long q=smx[cc];for(Col t=X.cols[ycol].m;t;t&=t-1)q-=9*zx[cc][ind(t)-2];long long e=sig*(1-9*edge)-q;if((__int128)e*e>(__int128)v.b*X.cols[ycol].b){ok=0;break;}
      GW[1+dep][1+j]=e;rr[dep][j]=rr[j][dep]=md(1-9*edge-pro(cc,ycol),7);if(edge)oldNeighbors|=1ULL<<j;}
     if(!ok)continue;
     // Codegrees between 39 old vertices and the new one; named old neighbors are complete, outside candidates are aware of each named core edge.
     for(int i=0;i<39;i++){int n=pop(a[i]&v.m);for(Col t=oldNeighbors;t;t&=t-1)n+=tri64(X.cols[chosen[ind(t)]].m,i);if(n>2-tri64(v.m,i)){ok=0;break;}}if(!ok)continue;
     rr[dep][dep]=di[cc];if(dep+1>din&&rank7(dep+1,rr)>din)continue;GW[1+dep][0]=63*(sig*(s<12?1:-1)-ER[cc]);GW[1+dep][1+dep]=v.b;
     if(dep>=1&&!boundpsd(GW,dep+2))continue;
     chosen[dep]=cc;for(int i=0;i<39;i++)prefix[i]=(prefix[i]&((1<<dep)-1))|(tri64(v.m,i)<<dep);if(self(self,dep+1,U|(1ULL<<v.ur),V|(1ULL<<v.vr)))return true;
    }return false;
  };
  bool ok=probe(probe,0,0,0);tree+=local;yes+=ok;return ok;
 }
};
