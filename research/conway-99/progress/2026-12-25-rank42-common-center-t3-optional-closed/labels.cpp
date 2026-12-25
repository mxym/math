#include <bits/stdc++.h>
using namespace std;static_assert(sizeof(unsigned long)>=8);using L=uint64_t;int pc(L m){return __builtin_popcountll(m);} L bit(int i){return 1UL<<i;}int n=36;L E[36],bk[36],R[36];int W[36][36];double U[36][36];bool exact=false;long tr=0;
bool ps(L m){double v[36];double sq=0;for(int j=0;j<36;j++){double f=j==35?-8.:1.-9.*int((m>>j)&1);for(int i=0;i<j;i++)f-=U[i][j]*v[i];v[j]=f/U[j][j];sq+=v[j]*v[j];}
 if(sq<28.0000001)return true;if(!exact)return false;
 double x[37]{};x[36]=1;for(int i=35;i>=0;i--){double y=v[i];for(int j=i+1;j<36;j++)y+=U[i][j]*x[j];x[i]=-y/U[i][i];}double ma=1;for(int i=0;i<36;i++)ma=max(ma,abs(x[i]));
 for(long long scale:{100LL,10000LL,1000000LL,100000000LL,10000000000LL}){long long c[37];for(int i=0;i<37;i++)c[i]=llround(x[i]/ma*scale);__int128 g=28*(__int128)c[36]*c[36];
 for(int i=0;i<36;i++)if(c[i]){g+=2*(__int128)c[i]*c[36]*(i==35?-8:1-9*int(m>>i&1));for(int j=0;j<36;j++)if(c[j])g+=(__int128)c[i]*c[j]*W[i][j];}if(g<0){tr++;return false;}}
 return true; // conservative keep candidate when no exact negative form
}
vector<L> subsets(int start,int count,int k){vector<L>out;for(int i=0;i<(1<<count);i++)if(pc(i)==k)out.push_back(L(i)<<start);return out;}
bool possible(L m){for(L a=m;a;a&=a-1){int j=__builtin_ctzll(a);if(bk[j]&m)return false;}for(int i=0;i<35;i++)if(pc(m&E[i])+int(m>>i&1)>2)return false;return true;}
int main(int ac,char**av){ifstream f(av[1]);exact=ac>2&&atoi(av[2]);long n0=0,n1=0,n2=0;string line;int id=0;while(getline(f,line)){stringstream ss(line);string ok;int sk;ss>>ok;for(int j=0;j<6;j++)ss>>sk;for(int i=0;i<35;i++)ss>>E[i];E[35]=0;
 for(int i=0;i<36;i++)for(int j=0;j<36;j++)W[i][j]=27*(i==j)+1-9*int((E[i]>>j)&1);
 bool error=false;memset(U,0,sizeof U);for(int j=0;j<36;j++)for(int i=0;i<=j;i++){double u=W[i][j]+(i==j?1e-7:0);for(int k=0;k<i;k++)u-=U[k][i]*U[k][j];if(i<j)U[i][j]=u/U[i][i];else if(u>0)U[i][j]=sqrt(u);else error=true;}
 if(error){cerr<<"W non-PD "<<id<<endl;return 2;}
 for(int i=0;i<35;i++){bk[i]=0;for(int j=0;j<35;j++)if(i!=j&&pc(E[i]&E[j])+int(E[i]>>j&1)>=2)bk[i]|=bit(j);}
 int hist[2]={},touch[35]={},pt[35]={},sz=0;vector<pair<L,int>>out;
 for(int nt:{0,1})for(int b=0;b<=2;b++)for(int y=0;y<=2;y++)for(int v=0;v<=2;v++){
 int k=b+y,l=b+v;if(max(k,l)>2||min(k,l)<1||b+y+v!=nt+2)continue;
 for(L bb:subsets(3,6,b))for(L yy:subsets(17,5,y))for(L vv:subsets(30,5,v)){L neg=bb|yy|vv;if(!possible(neg)||!nt&&(neg&(bit(21)|bit(34))))continue;
 for(int a=0;a<=min(k,l);a++)for(L aa:subsets(0,3,a)){L off=neg|aa;if(!possible(off))continue;
 for(L xx:subsets(9,8,k-a)){L om=off|xx;if(!possible(om))continue;
 for(L uu:subsets(22,8,l-a)){L foot=om|uu;if(!possible(foot))continue;sz++;if(!ps(foot))continue;out.push_back({foot,nt});hist[nt]++;for(int j=0;j<35;j++)if(foot>>j&1){touch[j]++;if(nt)pt[j]++;}}
 }}}
 }
 int mn=*min_element(touch,touch+35);
 cout<<id++<<" "<<sz<<" "<<hist[0]<<" "<<hist[1]<<" "<<mn<<" "<<pt[21]<<" "<<pt[34];for(auto [v,h]:out)cout<<" "<<2*v+h;cout<<endl;n0+=sz;n1+=out.size();n2+=(mn>=2&&hist[0]>=10&&hist[1]>=4&&pt[21]>=2&&pt[34]>=2);
}cerr<<"TOTAL "<<id<<" "<<n0<<" "<<n1<<" "<<n2<<" proved negative "<<tr<<endl;}
