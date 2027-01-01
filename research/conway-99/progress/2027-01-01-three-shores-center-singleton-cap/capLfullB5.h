struct FarB{
 int N,K,sz,base;U old[64],inc[12],h[64],br[12];int owner[12],d[12][3],prev[3],cnt[64][64],M[64][64];unsigned long long work,nfull,good,cut;bool rank38,found,budget;
 #include "capLremote4.h"
 int prime(int p,int bound){
  int A[64][64]={},inv[128]={};for(int i=1;i<p;i++){inv[i]=1;while(inv[i]*i%p!=1)inv[i]++;}
  for(int i=0;i<N;i++)for(int j=0;j<N;j++)A[i][j]=(27*(i==j)+1+2*p-9*int(h[i]>>j&1))%p;
  int r=0;for(int j=0;j<N;j++){int l=r;while(l<N&&!A[l][j])l++;if(l==N)continue;
   if(l!=r)for(int k=j;k<N;k++)swap(A[l][k],A[r][k]);int b=inv[A[r][j]];for(int i=r+1;i<N;i++){int v=A[i][j]*b%p;if(v)for(int k=j;k<N;k++)A[i][k]=(A[i][k]+p*p-v*A[r][k])%p;}
   if(++r>bound)return r;}return r;
 }
 bool full(){
  nfull++;N=K+sz;for(int i=0;i<K;i++)h[i]=old[i];for(int q=0;q<sz;q++){h[K+q]=inc[q]|(br[q]<<K);for(U b=inc[q];b;b&=b-1)h[at(b)]|=bi(K+q);}
  for(int i=0;i<N;i++)for(int j=0;j<=i;j++){M[i][j]=M[j][i]=(i==j?14:2-int(h[i]>>j&1))-pc(h[i]&h[j]);if(M[i][j]<0)return false;}
  for(int i=0;i<N;i++)for(int j=0;j<N;j++){int v=2*M[j][j]-M[i][j];for(U b=h[i];b;b&=b-1)v-=M[at(b)][j];if(v<0)return false;}
  if(reflEdge){U rm=reflN;for(int a=K;a<N;a++)if(h[a]&reflEdge)rm|=bi(a);
   for(U x1=rm;x1;x1&=x1-1){int i=at(x1);int d=pc(h[i]&reflP)-2;if(d<0||d>1||pc(h[i]&rm)>d)return false;}}
  if(!psd(h,N)||prime(101,44)>44||prime(19,44)>44 || (rank38&&prime(7,38)>38))return false;
  // All remaining sites are remote from the entire rooted triangle: each sees a distinct nonmate pair in every private wing.
  int old3=0;for(int z=n0;z<K;z++)old3+=pc(h[z]&dm)==3;assert(old3<=1);U T=x|y|s,one[3];vector<U> slots[3];
  for(int a=0;a<3;a++){one[a]=h[yy[a]]&~T;assert(pc(one[a])==12);
   for(U i=one[a];i;i&=i-1)for(U j=i&(i-1);j;j&=j-1){int l=at(i),m=at(j);if(M[l][m]){if(M[l][m]!=1)return false;slots[a].push_back(bi(l)|bi(m));}}
   if(slots[a].size()!=size_t(99-N))return false;}
  vector<U> potential;vector<int> cov[3];for(int i=0;i<3;i++)cov[i].resize(99-N);
  U priv=one[0]|one[1]|one[2],remote=(bi(N)-1)&~(T|priv);assert(pc(remote)==N-39);
  // Remaining named vertices outside the 39 are precisely 5 D, 5 remote Y-negatives, 3-c other old centres.
  U Yneg=Yn|((bi(N)-1)^((bi(K)-1)));U allRn=Rn|(bits(n0,K));
  for(int i=0;i<(99-N);i++)for(int j=0;j<(99-N);j++){
   U u=slots[0][i]|slots[1][j];bool qok=true;for(U t=slots[0][i];t;t&=t-1)for(U z=slots[1][j];z;z&=z-1)if(!M[at(t)][at(z)])qok=false;if(!qok)continue;
   for(int k=0;k<(99-N);k++){U v=u|slots[2][k];bool ok=true;
    for(U t=slots[2][k];t;t&=t-1)for(U z=u;z;z&=z-1)if(!M[at(t)][at(z)])ok=false;
    if(!ok)continue;for(int l=0;l<3;l++)if(pc(v&(127ULL<<(l*7)))>1)ok=false;if(!ok)continue;
    // Complete the 12 or 13 remote bits. Filter required old-shore coordinates before selecting other D and B.
    U rs=remote&bits(0,21),dd=remote&dm,bb=remote&bits(29,n0);assert((rs|dd|bb)==remote);
    for(U w=rs;;w=(w-1)&rs){U v0=v|w;bool maskok=true;for(int l=0;l<3;l++)if(pc(v0&(127ULL<<(7*l)))!=1)maskok=false;
     if(maskok)for(U b=bb;;b=(b-1)&bb){U q=v0|b;int d0=pc(q&Yneg)-4;
      if(d0>=0&&d0<=3-old3&&d0==2+pc(q&Rp)-pc(q&allRn))for(U dt=dd;;dt=(dt-1)&dd){if(pc(dt)==d0){U z=q|dt;bool fine=reflectRow(z);
       for(U a=z;a&&fine;a&=a-1)for(U b1=a;b1;b1&=b1-1)if(!M[at(a)][at(b1)]){fine=false;break;}
       for(int a=0;a<N&&fine;a++)if(pc(z&h[a])>2-int(z>>a&1))fine=false;
       if(fine){cov[0][i]++;cov[1][j]++;cov[2][k]++;potential.push_back(z);}}
       if(!dt)break;}
      if(!b)break;}
     if(!w)break;}
    passslot:;
   }
  }
  for(int r=0;r<3;r++)if(find(cov[r].begin(),cov[r].end(),0)!=cov[r].end())return false;
  if(!cover(potential,old3))return false;good++;return true;
 }
 bool possible(int i,int j){
 if(pc(inc[i]&inc[j])>1)return false;
 for(U x1=inc[i];x1;x1&=x1-1){int a=at(x1);if(pc(inc[j]&old[a])+int(inc[j]>>a&1)>1)return false;}
 for(U x1=inc[j];x1;x1&=x1-1){int a=at(x1);if(pc(inc[i]&old[a])+int(inc[i]>>a&1)>1)return false;}
 return true;
 }
 void edges(int i,int j){
 if(budget||found)return;if(++work>cut){budget=true;return;}
 while(i<sz&&!d[i][j]){if(++j==3){i++;j=0;}}
 if(i==sz){if(full())found=true;return;}
 for(int z=i+1;z<sz;z++)if(owner[z]==j&&d[z][owner[i]]&&possible(i,z)){
 d[i][j]=0;d[z][owner[i]]=0;br[i]|=bi(z);br[z]|=bi(i);edges(i,j);br[i]^=bi(z);br[z]^=bi(i);d[i][j]=1;d[z][owner[i]]=1;if(budget||found)return;}
 }
 void groups(int k,int cntB){
 if(budget||found)return;
 if(k==3){sz=cntB;fill(br,br+sz,0);edges(0,0);return;}
 for(auto &cl:BT[k]){int add=0;
  for(int ix:cl){auto &v=bcan[k][ix];bool ok=true;for(int j=0;j<cntB+add;j++)if(pc(v.v&inc[j])>2)ok=false;
   for(U a=v.v;a&&ok;a&=a-1)for(U b=a;b;b&=b-1)if(cnt[at(a)][at(b)]<=0){ok=false;break;}
   if(!ok)break;int u=cntB+add;owner[u]=k;inc[u]=v.v;copy(v.d.begin(),v.d.end(),d[u]);for(U a=v.v;a;a&=a-1)for(U b=a;b;b&=b-1)--cnt[at(a)][at(b)];add++;}
  if(add==szg[k])groups(k+1,cntB+add);
  for(int h=0;h<add;h++){U v=inc[cntB+h];for(U a=v;a;a&=a-1)for(U b=a;b;b&=b-1)++cnt[at(a)][at(b)];}
  if(budget||found)return;
 }}
 bool run(U G[],int n0a,int MM[][48]){K=n0a;copy(G,G+K,old);for(int i=0;i<K;i++)for(int j=0;j<K;j++)cnt[i][j]=MM[i][j];found=budget=false;work=0;cut=500000;
 groups(0,0);return found||budget;}
} farB;
