// All-rank. Given complete supports and two complete root neighborhoods on 43 stations,
// test 56 necessary outside vertices using physical degrees, codegrees and the exact s11 deficit.
namespace ENV {
const int NI=43,NX=56,D=2*NX;U ban[NI],may2[D][NI],must[D],may[D];
int nr[D],mnk[D],mxk[D],mnc[D],mxc[D],minhit[D][NI],maxhit[D][NI];
long long calls=0,lastSum=0,lastn=0,open=0;int firstMiss[6]={};
bool compatible(U w){for(U q=w;q;q&=q-1)if(ban[lo(q)]&w)return false;for(int i=0;i<NI;i++)if(pc(a[i]&w)>2-int(w>>i&1))return false;return true;}
void observe(int l,U v,int k,int c){
 nr[l]++;must[l]&=v;may[l]|=v;mnk[l]=min(mnk[l],k);mxk[l]=max(mxk[l],k);mnc[l]=min(mnc[l],c);mxc[l]=max(mxc[l],c);
 for(U w=v;w;w&=w-1){int i=lo(w);may2[l][i]|=v;minhit[l][i]=min(minhit[l][i],k);maxhit[l][i]=max(maxhit[l][i],k);}}
bool pass(U co){
 U all=(1ULL<<NI)-1,b0=(65535ULL<<6)|S,b1=n|co|(3ULL<<36)|(31ULL<<38),X=b0&~b1,Y=b1&~b0,R=b0&b1;
 int kd[NI],dt=2,sumd=154;U fset=S|(127ULL<<36);
 if(pc(X)!=11||pc(Y)!=11)abort();
 for(int i=0;i<NI;i++){kd[i]=pc(a[i]&X);sumd-=kd[i];
  if((X|Y)>>i&1){if((X>>i&1)&&(a[i]&X))return false;if((Y>>i&1)&&(a[i]&Y))return false;continue;}
  if(kd[i]!=pc(a[i]&Y))return false;int k=kd[i]-(P>>i&1?2:R>>i&1?0:1);dt-=k*(k-1)/2;}
 if(dt<0)return false;calls++;
 for(int i=0;i<NI;i++){ban[i]=0;for(int j=0;j<NI;j++)if(i!=j&&pc(a[i]&a[j])>=2-int(a[i]>>j&1))ban[i]|=1ULL<<j;}
 vector<U> far[5][5];for(unsigned j=0;j<1<<15;j++){U w=U(j)<<28;int nb=pc(w&b0),nc=pc(w&b1);
  if(nb>4||nc>4)continue;bool ok=true;for(U q=w;q;q&=q-1)if(ban[lo(q)]&w){ok=false;break;}if(ok)far[nb][nc].push_back(w);}
 vector<U> side[2];for(int t=0;t<2;t++){int p=26+t;U roots=a[p];for(U w=roots;w;w&=w-1){int i=lo(w);for(U s=(w&(w-1))&~a[i];s;s&=s-1){U f=(s&-s)|(1ULL<<i);bool used=false;for(int j=0;j<NI;j++)if(j!=p&&(a[j]&roots)==f)used=true;if(!used)side[t].push_back(f);}}if(side[t].size()!=NX)abort();}
 memset(may2,0,sizeof(may2));memset(nr,0,sizeof(nr));memset(may,0,sizeof(may));memset(maxhit,0,sizeof(maxhit));
 for(int i=0;i<D;i++){must[i]=all;mnk[i]=mnc[i]=8;mxk[i]=mxc[i]=-1;fill(minhit[i],minhit[i]+NI,8);}
 for(int i=0;i<NX;i++){for(int j=0;j<NX;j++){U u=side[0][i],v=side[1][j];if((u^v)&3)continue;U c=u|v;int nb=4-pc(c&b0),nc=4-pc(c&b1);if(nb<0||nc<0||!compatible(c))continue;
  for(U s:far[nb][nc]){U w=c|s;int k=pc(w&X),d=(k-1)*(k-2)/2;if(k>3||d>dt||!compatible(w))continue;observe(i,w,k,d);observe(NX+j,w,k,d);}}
 if(!nr[i]){firstMiss[0]++;return false;}}
 for(int i=NX;i<D;i++)if(!nr[i]){firstMiss[0]++;return false;}
 for(int o:{0,NX}){
  int gl[2]={},gu[2]={};for(int h=o;h<o+NX;h++){gl[0]+=mnk[h];gl[1]+=mnc[h];gu[0]+=mxk[h];gu[1]+=mxc[h];}
  if(gl[0]>sumd||gu[0]<sumd||gl[1]>dt||gu[1]<dt){firstMiss[1]++;return false;}
  for(int i=0;i<NI;i++){int dlo=0,dhi=0,kl=0,ku=0;for(int h=o;h<o+NX;h++){dlo+=int(must[h]>>i&1);dhi+=int(may[h]>>i&1);kl+=(must[h]>>i&1)?minhit[h][i]:0;ku+=maxhit[h][i];}
   int dd=14-pc(a[i]);if(dlo>dd||dd>dhi){firstMiss[2]++;return false;}int kk=22+12*int(X>>i&1)-kd[i];for(U s=a[i];s;s&=s-1)kk-=kd[lo(s)];
   if(kl>kk||kk>ku){firstMiss[3]++;return false;}
   for(int j=0;j<i;j++){int l=0,u=0,req=2-int(a[i]>>j&1)-pc(a[i]&a[j]);for(int h=o;h<o+NX;h++){l+=int((must[h]>>i)&(must[h]>>j)&1);u+=int(may2[h][i]>>j&1);}
    if(l>req||req>u){firstMiss[4]++;return false;}}}}
 open++;return true;
}
}
