using Z=long long;using ZH=__int128_t;
struct Proj{Z H[35][35]={},hq[35]={},cn=0,scale=0;};Proj spForms[2];
bool pscut(int mode){
 int G[35][35]; const int alpha=mode? -9:11,beta=mode?1:-2,d0=mode?28:42;
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)G[i][j]=i==j?d0:beta+alpha*(adj[i]>>j&1);
 // Approximate choice of a principal inverse is discovery only. Every decision uses integer quadratic witnesses.
 vector<int> piv;double M[35][35]={};
 for(int j=0;j<35;j++){
  int k=piv.size();double b[35]={},v=G[j][j];for(int i=0;i<k;i++){for(int h=0;h<k;h++)b[i]+=M[i][h]*G[piv[h]][j];v-=b[i]*G[piv[i]][j];}
  if(v<.0001)continue;
  for(int a=0;a<k;a++)for(int b0=0;b0<k;b0++)M[a][b0]+=b[a]*b[b0]/v;
  for(int a=0;a<k;a++)M[a][k]=M[k][a]=-b[a]/v;M[k][k]=1/v;piv.push_back(j);
 }
 int k=piv.size(),c=4096;double bound=0;for(int i=0;i<k;i++)for(int j=0;j<k;j++)bound=max(bound,abs(M[i][j]));
 while(c>1&&c*bound>5000)c/=2;if(c*bound>5000){memset(&spForms[mode],0,sizeof(Proj));return true;}
 Z U[35][35]={},GU[35][35]={},V[35][35]={};for(int i=0;i<k;i++)for(int j=0;j<k;j++)U[i][j]=llround(c*M[i][j]);
 for(int i=0;i<k;i++)for(int j=0;j<k;j++)for(int h=0;h<k;h++)GU[i][j]+=G[piv[i]][piv[h]]*U[h][j];
 for(int i=0;i<k;i++)for(int j=0;j<k;j++){Z z=c*(U[i][j]+U[j][i]);for(int h=0;h<k;h++)z-=U[h][i]*GU[h][j];V[i][j]=z;}
 ZH target=ZH(c)*c*d0;
 for(int t=0;t<35;t++){ZH row=0;for(int i=0;i<k;i++)for(int j=0;j<k;j++)row+=ZH(V[i][j])*G[t][piv[i]]*G[t][piv[j]];if(row>target)return false;}
 // w is 0/1. Expand the signed squared-norm test once and reuse it for all ext signatures.
 Z con=0,lin[35]={},tri[35][35]={};
 for(int i=0;i<k;i++)for(int j=0;j<k;j++){auto z=V[i][j];con+=beta*beta*z;lin[piv[i]]+=2*beta*alpha*z;if(i==j)lin[piv[i]]+=alpha*alpha*z;else tri[piv[i]][piv[j]]=2*alpha*alpha*z;}
 auto &pp=spForms[mode];memset(&pp,0,sizeof pp);pp.cn=con;pp.scale=c*c;
 for(int i=0;i<k;i++)for(int j=0;j<k;j++){pp.hq[piv[i]]+=alpha*beta*V[i][j];pp.H[piv[i]][piv[j]]=alpha*alpha*V[i][j];}
 int end=0;for(auto w:ext){ZH v=con;for(W p=w;p;p&=p-1){int i=__builtin_ctzll(p);v+=lin[i];for(W q=p&(p-1);q;q&=q-1)v+=tri[i][__builtin_ctzll(q)];}if(v<=target)ext[end++]=w;}ext.resize(end);return true;
}
