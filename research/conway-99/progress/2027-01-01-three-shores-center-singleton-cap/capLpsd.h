// Only a strictly negative signed-integer quadratic form excludes; floating LDL merely proposes vectors.
bool psd1(const U*G,int N,int type){
 double Q[60][60],B[60][60]={};const int z=type?44:27,j=type?-2:1,l=type?11:-9;
 for(int i=0;i<N;i++){B[i][i]=1;for(int k=0;k<N;k++)Q[i][k]=z*(k==i)+j+l*int(G[i]>>k&1);}
 auto witness=[&](int a,int b,int t){double mx=0,v[60];for(int i=0;i<N;i++){v[i]=B[a][i]+t*B[b][i];mx=max(mx,abs(v[i]));}
 if(mx<1e-40||!isfinite(mx))return false;
 for(int e:{100,1000,10000,100000}){long long c[60],s=0,w=0;
 for(int i=0;i<N;i++){c[i]=llround(v[i]/mx*e);s+=c[i];w+=z*c[i]*c[i];}
 w+=j*s*s;for(int i=0;i<N;i++)for(U v=G[i]&(bi(i)-1);v;v&=v-1)w+=2*l*c[i]*c[at(v)];if(w<0)return true;
 }return false;};
 for(int p=0;p<N;p++){
 int k=p;for(int i=p;i<N;i++){if(Q[i][i]<-1e-7&&witness(i,i,0))return false;if(Q[i][i]>Q[k][k])k=i;}
 if(Q[k][k]<1e-8){for(int i=p;i<N;i++)for(int a=p;a<i;a++){if(abs(Q[i][a])>1e-7 && witness(i,a,Q[i][a]>0?-1:1))return false;}return true;}
 if(k!=p){for(int i=0;i<N;i++)swap(B[k][i],B[p][i]);for(int i=p;i<N;i++)swap(Q[k][i],Q[p][i]);for(int i=p;i<N;i++)swap(Q[i][k],Q[i][p]);}
 double iv=1./Q[p][p];for(int i=p+1;i<N;i++){double m=Q[i][p]*iv;if(!m)continue;for(int h=0;h<N;h++)B[i][h]-=m*B[p][h];for(int h=i;h<N;h++)Q[i][h]=Q[h][i]=Q[i][h]-m*Q[p][h];}
 }return true;
}
bool psd(const U*G,int N){return psd1(G,N,0)&&psd1(G,N,1);}
