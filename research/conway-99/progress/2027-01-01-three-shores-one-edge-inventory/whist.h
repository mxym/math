// Partition the 60 exterior sites by the exact seven-bit D pattern. Test one
// integral (v,w) marginal at a time, w=(HV)_j and v=V_j in this class.
bool whist(){
 int M[39][39],T[39][39],d[39],A[8],mask[8];
 for(int i=0;i<39;i++)for(int j=0;j<39;j++)M[i][j]=rem(i,j);
 int total=ll.size();for(int i=0;i<7;i++){A[i]=6-2*pc(g[21+i]&DB);for(int l:ll)A[i]-=l>>i&1;total+=A[i];mask[i]=1<<i;}
 A[7]=60-total;mask[7]=0;for(int x:A)assert(x>=0);
 for(int j=0;j<39;j++)for(int i=0;i<39;i++){int t=2*M[j][j]-M[i][j];for(U s=g[i];s;s&=s-1)t-=M[at(s)][j];T[i][j]=t;if(t<0)return false;}
 for(int j=0;j<39;j++){
 int sig=14*M[j][j],tau=12*M[j][j]+2*M[j][j]*M[j][j]-T[j][j];for(int i=0;i<39;i++){sig-=M[i][j];tau-=M[i][j]*M[i][j];}
 if(tau<sig||(tau-sig)%2)return false;int nc=(tau-sig)/2,nb=T[j][j];
 if(nc<0||sig-2*nc<0||60-sig+nc<0||nb>sig-2*nc||nb>M[j][j])return false;
 int ntag=(g[j]>>21)&127, own=(j>=21&&j<28)?1<<(j-21):0; int a[8],p[8],cap[8];
 int va=0,pa=0;for(int i=0;i<7;i++){a[i]=M[21+i][j];p[i]=T[21+i][j];va+=a[i];pa+=p[i];}a[7]=M[j][j]-va;p[7]=sig-pa;
 for(int i=0;i<8;i++)cap[i]=2-pc(ntag&mask[i]);
 auto test=[&](int b,int c){int blo=0,bhi=0,clo=0,chi=0;for(int i=0;i<8;i++){
 int n=A[i],v=a[i],w=p[i];if(v<0||v>n||w<0||w>2*n||own&&(v!=((mask[i]&own)?n:0)))return false;
 if(!n)continue;if(cap[i]<0||cap[i]==0&&(v||w)||cap[i]==1&&v+w>n)return false;
 if(cap[i]<=1)continue;int l=max(0,w-2*(n-v)),h=min(v,w);if(l>h)return false;
 blo+=l;bhi+=h;clo+=max(0,w-h-(n-v));chi+=(w-l)/2;
 }return blo<=b&&b<=bhi&&clo<=c&&c<=chi;};
 auto solve=[&](auto&&self,int k,int b,int c)->bool{
 if(b<0||c<0)return false;if(k==(int)ll.size())return test(b,c);
 int m=ll[k],cap=2-pc(ntag&m),n=pc(m)-1;for(int v=0;v<2;v++){if(own&&v!=bool(own&m))continue;
 for(int w=0;w<=cap-v;w++){for(int q=m;q;q&=q-1){int i=at(q);a[i]-=v;p[i]-=w;}a[7]+=n*v;p[7]+=n*w;
 bool y=self(self,k+1,b-v*w,c-int(w==2));
 for(int q=m;q;q&=q-1){int i=at(q);a[i]+=v;p[i]+=w;}a[7]-=n*v;p[7]-=n*w;if(y)return true;}}return false;};
 if(!solve(solve,0,nb,nc))return false;
 }return true;
}

