struct Small{
 int a[85][43][4]={};
 int avail[3][3],d,k,mate,opp[3][3]{},cnt[3]{},sing[3]{};
 Small(int D,int M):d(D),k(14-D),mate(M) {
  for(int i=0;i<d;i++)for(int j=0;j<i;j++)avail[i][j]=(mate && !j && i==1)?12:2;
  for(int G=0;G<=84;G++)for(int z=0;z<=42;z++)for(auto&v:a[G][z])v=-1;
  same(0,0,0);
  for(int G=1;G<=84;G++)for(int z=0;z<=42;z++)for(int i=0;i<4;i++)a[G][z][i]=max(a[G][z][i],a[G-1][z][i]);
 }
 int ix[3]={1,2,2},jx[3]={0,0,1};
 void same(int n,int z,int g) {
  if(n>=d*(d-1)/2){edges(0,z,g);return;}
  int i=ix[n],j=jx[n];same(n+1,z,g);
  if(mate && n==0)return;
  cnt[i]++;cnt[j]++;
  same(n+1,z+1,g+1);
  if(d==3){int t=3-i-j;cnt[t]++;sing[t]++;opp[max(i,t)][min(i,t)]++;opp[max(j,t)][min(j,t)]++;
   same(n+1,z+1,g);opp[max(j,t)][min(j,t)]--;opp[max(i,t)][min(i,t)]--;sing[t]--;cnt[t]--;}
  cnt[i]--;cnt[j]--;
 }
 void edges(int n,int z,int g){
  if(n>=d*(d-1)/2){blank(0,z,g);return;}
  int i=ix[n],j=jx[n];
  int lim=avail[i][j]-opp[i][j];for(int t=0;t<=lim;t++){
   cnt[i]+=t;cnt[j]+=t;sing[i]+=t;sing[j]+=t;edges(n+1,z+t,g);cnt[i]-=t;cnt[j]-=t;sing[i]-=t;sing[j]-=t;}
 }
 void blank(int i,int z,int g){
  if(i<d){int lim=min(k-!((mate==1)&&i<2)-sing[i],12-cnt[i]);
   for(int n=0;n<=lim;n++){cnt[i]+=n;blank(i+1,z+n,g+n);cnt[i]-=n;}return;}
  for(int zz=z;zz<=42 && g+2*(zz-z)<=84;zz++){auto&t=a[g+2*(zz-z)][zz];
    t[3]=max(t[3],cnt[0]+cnt[1]+cnt[2]);for(int j=0;j<d;j++)t[j]=max(t[j],cnt[j]);}
 }
};
