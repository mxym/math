using i128s=__int128_t;using intL=long long;struct BoundGram{int n;bool good;intL T[48][48];};BoundGram bg[2];
static constexpr int SCR=1024;
void buildbound(int g,int m,int H[48][48]){
 auto &t=bg[g];t.n=m;t.good=false;long double a[48][96]={};intL Y[48][48],T0[48][48]={};for(int i=0;i<m;i++)for(int j=0;j<m;j++)a[i][j]=H[i][j]+(i==j?0.02L:0.0L),a[i][m+j]=(i==j);
 for(int i=0;i<m;i++){int k=i;for(int j=i+1;j<m;j++)if(fabsl(a[j][i])>fabsl(a[k][i]))k=j;if(fabsl(a[k][i])<1e-17L)return;if(k!=i)for(int j=0;j<2*m;j++)swap(a[k][j],a[i][j]);auto x=a[i][i];for(int j=0;j<2*m;j++)a[i][j]/=x;
 for(int h=0;h<m;h++)if(h!=i){auto c=a[h][i];for(int j=0;j<2*m;j++)a[h][j]-=c*a[i][j];}}
 for(int i=0;i<m;i++)for(int j=0;j<m;j++){auto w=SCR*(a[i][m+j]+a[j][m+i])/2;if(fabsl(w)>90000.0L||!isfinite(w))return;Y[i][j]=llround(w);}
 for(int i=0;i<m;i++)for(int j=0;j<m;j++){intL b=0;for(int k=0;k<m;k++)b+=intL(H[i][k])*Y[k][j];T0[i][j]=b;}
 for(int i=0;i<m;i++)for(int j=0;j<m;j++){i128s b=2*intL(SCR)*Y[i][j];for(int k=0;k<m;k++)b-=i128s(Y[k][i])*T0[k][j];if(b>1000000000||b< -1000000000)return;t.T[i][j]=(intL)b;}t.good=true;
}
intL disc[2],lin[2][33],pairW[2][33][33];long long totalstrict[2],numR[2];int lastsite=-2,lastleaf=-2;
void initbound(int site,int leaf){if(lastsite==site&&lastleaf==leaf)return;lastsite=site;lastleaf=leaf;
 for(int g=0;g<2;g++){auto &z=bg[g];if(!z.good)continue;int w[48],ii[33];int mult=g?11:-63;intL wt[48]={};for(int i=0;i<z.n;i++){if(g)w[i]=-2;else{int f=i<4?-(sites[site].C>>i&1):i<8?-(sites[site].M>>(i-4)&1):i<12?-(leaf>>(i-8)&1):0;w[i]=7*(1+(i>=4&&i<8))+63*f;}}
 for(int i=0;i<33;i++)ii[i]=g?i:(i>=8?i+4:-1);
 intL sc=0;for(int i=0;i<z.n;i++)for(int j=0;j<z.n;j++)wt[i]+=intL(w[j])*z.T[i][j];for(int i=0;i<z.n;i++)sc+=wt[i]*w[i];disc[g]=sc-intL(SCR)*SCR*(g?42:196);
 for(int i=0;i<33;i++){int u=ii[i];lin[g][i]=u<0?0:2*intL(mult)*wt[u]+intL(mult)*mult*z.T[u][u];
 for(int j=0;j<i;j++)pairW[g][i][j]=(u<0||ii[j]<0)?0:2*intL(mult)*mult*z.T[u][ii[j]];}
 }}
bool extrapsd(int site,int leaf,B64 v){initbound(site,leaf);
 for(int g=0;g<2;g++){if(!bg[g].good)continue;numR[g]++;intL b=disc[g];for(B64 p=v;p;p&=p-1){int i=ctz64(p);b+=lin[g][i];for(B64 q=v&((B64(1)<<i)-1);q;q&=q-1)b+=pairW[g][i][ctz64(q)];}if(b>0){totalstrict[g]++;return false;}}
 return true;}
