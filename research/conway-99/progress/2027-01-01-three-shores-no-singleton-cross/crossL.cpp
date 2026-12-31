#include <bits/stdc++.h>
using namespace std;using U=uint64_t;int pc(U z){return __builtin_popcountll(z);}int at(U z){return __builtin_ctzll(z);}U g[39];int M[39][39],T[28][28];const U BB=2047ULL<<28,cen=1|(1<<7)|(1<<14);long long stat[6]={},nrows=0;vector<U>found;U need,banY;bool newrow(U v){if((v&need)!=need||(v&banY))return false;
 int w[28];for(int i=0;i<28;i++){int u=pc(g[i]&v)+int(v>>i&1);if(u>2)return false;w[i]=2-u;}
 for(int i=0;i<39;i++)if((v>>i)&1)for(int j=i;j<39;j++)if((v>>j)&1&&M[i][j]<1)return false;
 for(int i=0;i<21;i++)for(int j=0;j<28;j++)if(T[i][j]<int((v>>i)&1)*w[j]+w[i]*int(v>>j&1))return false;
 ++nrows;found.push_back(v);return true;
}
int check(int m){int k=pc(m),num=0;U d=U(m)<<21;for(int a=0;a<7;a++)for(int b=7;b<14;b++)for(int c=14;c<21;c++){
 U t=(1ULL<<a)|(1ULL<<b)|(1ULL<<c)|d;int ct=pc(t&cen);if(ct>1)continue;
 U bm=BB;bool bad=false;for(U x=d;x;x&=x-1){int i=at(x);if(pc(g[i]&t)>1){bad=true;break;}if(pc(g[i]&t)==1)bm&=~g[i];for(int j=28;j<39;j++)if(M[i][j]<=0)bm&=~(1ULL<<j);}if(bad)continue;
 for(U b=bm;;b=(b-1)&bm){if(pc(b)==1+k+ct&&newrow(t|b))num++;if(!b)break;}
}return num;}
int main(int argc,char**argv){string line;bool print=argc>1;while(getline(cin,line)){istringstream s(line);int id,p;int h[7],ban[11],n;s>>id>>p;for(int &i:h)s>>i;for(U &i:g)s>>i;for(int &i:ban)s>>i;s>>n;vector<int>sig(n);for(int &i:sig)s>>i;int m[2]={};int nc=0;bool single=false;for(int a:sig){
 if((a&3)==3||(a&12)==12)single=true;
 if((a&3)&&(a&12)){m[0]=a;nc++;}}
 if(single||!nc)continue;stat[3]++;if(nc!=1||pc(m[0])!=2)continue;const U K=15ULL<<21;need=banY=0;
 int nneg2=1,nother=0;
 for(int j=0;j<39;j++){int y=j<21?-(j%7!=0):j<28?1:-1;
 int val=3*int(K>>j&1)-pc(g[j]&K)-y;if(val<0)banY|=1ULL<<j;
 if(val<=-2)nneg2++;if(val>0&&!(K>>j&1)){need|=1ULL<<j;nother++;}}
 if(nneg2>1)continue;assert(nother==2);found.clear();
 stat[0]++;for(int i=0;i<39;i++)for(int j=0;j<39;j++)M[i][j]=2+12*(i==j)-int(g[i]>>j&1)-pc(g[i]&g[j]);
 bool ok=true;for(int i=0;i<21;i++)for(int j=0;j<28;j++){int x=2*M[j][j]-M[i][j];for(U t=g[i];t;t&=t-1)x-=M[at(t)][j];T[i][j]=x;if(x<0)ok=false;}if(!ok){stat[1]++;continue;}
 for(int x:m)if(x&&!check(x))ok=false;if(ok){stat[2]++;if(print)for(U w:found)cout<<w<<' '<<line<<'\n';}}
cerr<<"END "<<stat[0]<<' '<<stat[1]<<' '<<stat[2]<<' '<<nrows<<' '<<stat[3]<<'\n';}

