// All R-negative candidates meeting no hidden R-negative are pairwise nonadjacent.
struct LargeBase{
 int k,nn,z[20],p[20];long long C[20][20];long double Q[20][20];
 void prepare(int id){
  k=id; nn=0; for(int t=0;t<depth;t++)if(!fine[chosenid[t]].ei)z[nn++]=chosenid[t];
  int u=nn; nn=0;
  for(int i=0;i<u;i++){p[i]=z[i];for(int j=0;j<u;j++)Q[i][j]=(long double)allbil[k][z[i]][z[j]];}
  for(int i=0;i<u;i++){int best=i;for(int j=i+1;j<u;j++)if(Q[j][j]>Q[best][best])best=j;
   if(!(Q[best][best]>0.1L))break;
   if(best!=i){swap(p[i],p[best]);for(int j=0;j<u;j++)swap(Q[j][i],Q[j][best]);for(int j=0;j<u;j++)swap(Q[i][j],Q[best][j]);}
   for(int j=i+1;j<u;j++){long double a=Q[i][j]/Q[i][i];for(int s=j;s<u;s++)Q[s][j]=Q[j][s]-=a*Q[i][s];}
   nn++;
  }
  for(int i=0;i<nn;i++)for(int j=0;j<nn;j++)C[i][j]=allbil[k][p[i]][p[j]];
 }
 bool allow(int a)const{
  if(nn<2)return true;long long cr[20];long double v[20],m=allbil[k][a][a];
  for(int i=0;i<nn;i++)v[i]=cr[i]=allbil[k][p[i]][a];
  for(int i=0;i<nn;i++){long double t=v[i]/Q[i][i];m-=t*v[i];
    for(int j=i+1;j<nn;j++)v[j]-=t*Q[i][j];}
  if(!(m<-0.000001L))return true;long double mx=0;
  for(int i=nn-1;i>=0;i--){for(int j=i+1;j<nn;j++)v[i]-=Q[i][j]*v[j];v[i]/=Q[i][i];mx=max(mx,fabsl(v[i]));}
  if(!isfinite((double)mx)||mx>99999)return true;long long den=max(1LL,min(8192LL,(long long)(90000.L/max(1.L,mx))));long long w[20];for(int i=0;i<nn;i++){w[i]=llround(v[i]*den);assert(llabs(w[i])<=100000);}
  __int128 y=(__int128)den*den*allbil[k][a][a];for(int i=0;i<nn;i++){y-=(__int128)2*den*w[i]*cr[i];for(int j=0;j<nn;j++)y+=(__int128)w[i]*w[j]*C[i][j];}
  return y>=0;
 }
};
