#define main wiresmain
#include "wires.cpp"
#undef main
using Mat=array<array<int,8>,8>;
using L12=array<int,12>;
int W12[3][12]={{2352,1008,672,1008},{2256,864,336,144,96,144,336,864},{2254,861,329,126,49,21,14,21,49,126,329,861}};
int B[12][8]{};
Mat firstmat(){Mat M{};for(int h=0;h<12;h++)for(int k=0;k<12;k++){int w=(h==k?3:0)-int((h/6==k/6)&&(h%6/3!=k%6/3)&&(h%3!=k%3));for(int a=0;a<8;a++)for(int b=0;b<8;b++)M[a][b]+=5040*w*B[h][a]*B[k][b];}return M;}
Mat compute(int x,const array<int,6>&U,const array<int,6>&V){
 int a[4];for(int i=3;i>=0;i--)a[i]=x%6,x/=6;int ma[12],ch[12];for(int i=0;i<3;i++){ma[i]=3+par[a[0]][i];ma[ma[i]]=i;ma[i+6]=9+par[a[1]][i];ma[ma[i+6]]=i+6;ch[i]=9+par[a[2]][i];ch[ch[i]]=i;ch[3+i]=6+par[a[3]][i];ch[ch[3+i]]=i+3;}
 int basis[12][8];for(int i=0;i<12;i++){int h=(i<6?U[i]:V[i-6]);for(int j=0;j<8;j++)basis[i][j]=B[h/6][j]+B[6+h%6][j];}
 int marked=0;Mat M{};for(int i=0;i<12;i++)if(!(marked>>i&1)){vector<int>s;int k=i;do{s.push_back(k);marked|=1<<k;k=(s.size()%2?ma:ch)[k];}while(k!=i);
 int n=s.size();assert(n==4||n==8||n==12);
 for(int t=0;t<n;t++){int v=s[t],temp[8]{};for(int r=0;r<n;r++){int w=W12[n/4-1][(n+t-r)%n];for(int z=0;z<8;z++)temp[z]+=w*basis[s[r]][z];}
 for(int z=0;z<8;z++)for(int b=0;b<8;b++)M[z][b]+=basis[v][z]*temp[b];}}
 return M;
}
// Result true only for a literal negative integer quadratic form in an 8-coordinate vector.
inline bool negative(const Mat &m){
 double l[8][8]{};double d[8];for(int i=0;i<8;i++){
  for(int j=0;j<i;j++){double x=m[i][j];for(int k=0;k<j;k++)x-=l[i][k]*l[j][k]*d[k];l[i][j]=x/d[j];}
  double x=m[i][i];for(int j=0;j<i;j++)x-=d[j]*l[i][j]*l[i][j];d[i]=x;l[i][i]=1;
  if(!isfinite(x)||abs(x)<.001)return false;
  if(x<0){double a[8]={};a[i]=1;for(int t=i-1;t>=0;t--){double y=0;for(int k=t+1;k<=i;k++)y-=a[k]*l[k][t];a[t]=y;}double mx=0;for(auto h:a){if(!isfinite(h))return false;mx=max(mx,abs(h));}if(!(mx>0))return false;
   for(int K:{100,1000,10000,100000}){long long A[8]={};for(int j=0;j<=i;j++){A[j]=llround(a[j]*K/mx);if(abs(A[j])>K)return false;}__int128 v=0;for(int j=0;j<=i;j++)for(int k=0;k<=i;k++)v+=(__int128)A[j]*A[k]*m[j][k];if(v<0)return true;}return false;}
 }return false;}
int main(int ac,char**av){ini();for(int g=0;g<4;g++)for(int i=0;i<2;i++)B[3*g+i][2*g+i]=1,B[3*g+2][2*g+i]=-1;Mat init=firstmat();int key,n0,n1,idx=0,live=0;ll u,v,tot=0,pass=0;
 int lo=ac>1?atoi(av[1]):0,hi=ac>2?atoi(av[2]):10000000;
 while(cin>>key>>u>>v>>n0){vector<int>w0(n0);for(auto&x:w0)cin>>x;cin>>n1;vector<int>w1(n1);for(auto&x:w1)cin>>x;idx++;if(idx<=lo||idx>hi)continue;array<vector<int>,4>A,B;for(int i=0;i<36;i++){int z=(i/6/3)*2+(i%6/3);if(u>>i&1)A[z].push_back(i);if(v>>i&1)B[z].push_back(i);}
 vector<Mat> ms[2];for(int j=0;j<2;j++){array<int,6>U,V;for(int i=0;i<6;i++){int z=i<3?j:3-j;U[i]=A[z][i%3];V[i]=B[z][i%3];}for(auto w:(j?w1:w0))ms[j].push_back(compute(w,U,V));}
 int lp=0;for(int i=0;i<n0;i++){Mat pre=init;for(int h=0;h<8;h++)for(int k=0;k<8;k++)pre[h][k]-=ms[0][i][h][k];for(int j=0;j<n1;j++){Mat m=pre;for(int h=0;h<8;h++)for(int k=0;k<8;k++)m[h][k]-=ms[1][j][h][k];tot++;if(!negative(m)){pass++;lp++;if(ac>3)cout<<key<<" "<<u<<" "<<v<<" "<<w0[i]<<" "<<w1[j]<<"\n";}}}if(lp)live++;
 }
 cerr<<"strict Gram sieve "<<tot-pass<<"/"<<tot<<"; "<<pass<<" residual on "<<live<<" splits\n";}

