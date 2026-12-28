#define main grmain
#include "gram.inc"
#undef main
bool modfull(Mat a){const int p=1009;static int iv[p];if(!iv[1]){iv[1]=1;for(int i=2;i<p;i++)iv[i]=p-((long long)(p/i)*iv[p%i])%p;}for(auto&r:a)for(auto&v:r)v=(v%p+p)%p;
for(int i=0;i<8;i++){int j=i;while(j<8&&!a[j][i])j++;if(j==8)return false;swap(a[j],a[i]);for(int k=i+1;k<8;k++){int t=a[k][i]*iv[a[i][i]]%p;for(int h=i+1;h<8;h++)a[k][h]=(a[k][h]-t*a[i][h]+p*p)%p;}}return true;}
int main(int ac,char**av){ini();for(int g=0;g<4;g++)for(int i=0;i<2;i++)B[3*g+i][2*g+i]=1,B[3*g+2][2*g+i]=-1;auto base=firstmat();int key,w0,w1,mul;ll u,v;map<int,int> ct;ll oldu=0,oldv=0;array<vector<int>,4>as,bs;array<array<int,6>,2>U,V;map<int,Mat>M[2];while(cin>>key>>u>>v>>w0>>w1>>mul){if(u!=oldu||v!=oldv){for(auto&t:as)t.clear();for(auto&t:bs)t.clear();M[0].clear();M[1].clear();for(int i=0;i<36;i++){int z=2*(i/18)+(i%6)/3;if(u>>i&1)as[z].push_back(i);if(v>>i&1)bs[z].push_back(i);}for(int j=0;j<2;j++)for(int k=0;k<6;k++){int z=k<3?j:3-j;U[j][k]=as[z][k%3];V[j][k]=bs[z][k%3];}oldu=u;oldv=v;}
 Mat m=base;for(int j=0;j<2;j++){int w=j?w1:w0;if(!M[j].count(w))M[j][w]=compute(w,U[j],V[j]);auto&qq=M[j][w];for(int h=0;h<8;h++)for(int k=0;k<8;k++)m[h][k]-=qq[h][k];}
 if(negative(m)){ct[-1]++;continue;}if(modfull(m)){ct[8]++;continue;}ct[7]++;cout<<key<<" "<<u<<" "<<v<<" "<<w0<<" "<<w1<<" "<<mul;for(const auto& line:m)for(int t:line)cout<<" "<<t;cout<<"\n";}
for(auto [k,v]:ct)cerr<<k<<":"<<v<<" ";cerr<<"\n";}
