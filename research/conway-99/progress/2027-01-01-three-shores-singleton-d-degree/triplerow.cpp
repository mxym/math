#include <bits/stdc++.h>
using namespace std;using U=uint64_t;int pc(U z){return __builtin_popcountll(z);}int at(U z){return __builtin_ctzll(z);}U g[39];int M[39][39],T[28][28];const U BB=2047ULL<<28,cen=1|(1<<7)|(1<<14);long long stat[6]={},nrows=0;vector<U>found;U need,banY;int m3;bool Hstar(U t){U D=U(m3)<<21;int neg=0,pos=0,db=-1;int H[40];U gg[40];for(int i=0;i<39;i++)gg[i]=g[i]|((t>>i&1)<<39);gg[39]=t;U C=D|(1ULL<<39);for(int i=0;i<40;i++){int y=i<21?-int(i%7!=0):i<28?1:i<39?-1:0;H[i]=3*int(C>>i&1)-pc(gg[i]&C)-y;if(H[i]<-2||H[i]>1)return false;if(H[i]==-2){if(db>=0)return false;db=i;}pos+=H[i]==1;neg+=H[i]==-1;}
 for(int request=0;request<=1;request++){if(db>=0&&request!=1)continue;int a=7-request-pos,b=29-3*request-neg;if(a<0||b<0||a+b+request-(db>=0)>59)continue;bool ok=true;
 for(int i=0;i<40;i++)if(i<28||i==39){int h=-4*H[i]-4;for(U z=gg[i];z;z&=z-1)h-=H[at(z)];int d=14-pc(gg[i]);int rem=request-(db>=0);bool ex=false;for(int k=0;k<=rem&&k<=d;k++){int dd=d-k,nn=59-rem,hh=h+2*k;if(dd>nn)continue;if(hh<=min(a,dd)-max(0,b-nn+dd)&&hh>=max(0,a-nn+dd)-min(b,dd))ex=true;}if(!ex){ok=false;break;}}
 if(ok)return true;}return false;}
bool newrow(U v){if((v&need)!=need||(v&banY))return false;
 int w[28];for(int i=0;i<28;i++){int u=pc(g[i]&v)+int(v>>i&1);if(u>2)return false;w[i]=2-u;}
 for(int i=0;i<39;i++)if((v>>i)&1)for(int j=i;j<39;j++)if((v>>j)&1&&M[i][j]<1)return false;
 for(int i=0;i<21;i++)for(int j=0;j<28;j++)if(T[i][j]<int((v>>i)&1)*w[j]+w[i]*int(v>>j&1))return false;
 if(!Hstar(v))return false;++nrows;found.push_back(v);return true;
}
int check(int m){int k=pc(m),num=0;U d=U(m)<<21;for(int a=0;a<7;a++)for(int b=7;b<14;b++)for(int c=14;c<21;c++){
 U t=(1ULL<<a)|(1ULL<<b)|(1ULL<<c)|d;int ct=pc(t&cen);if(ct>1)continue;
 U bm=BB;bool bad=false;for(U x=d;x;x&=x-1){int i=at(x);if(pc(g[i]&t)>1){bad=true;break;}if(pc(g[i]&t)==1)bm&=~g[i];for(int j=28;j<39;j++)if(M[i][j]<=0)bm&=~(1ULL<<j);}if(bad)continue;
 for(U b=bm;;b=(b-1)&bm){if(pc(b)==1+k+ct&&newrow(t|b))num++;if(!b)break;}
}return num;}
int main(int argc,char**argv){string line;bool print=argc>1;while(getline(cin,line)){istringstream s(line);int id,p;int h[7],ban[11],n;s>>id>>p;for(int &i:h)s>>i;for(U &i:g)s>>i;for(int &i:ban)s>>i;s>>n;vector<int>sig(n);for(int &i:sig)s>>i;m3=0;for(int a:sig){if(pc(a&15)>1){m3=-1;break;}if(pc(a)==3)m3=a;}if(m3<=0)continue;stat[3]++;need=U(m3)<<21;banY=0;found.clear();
 stat[0]++;for(int i=0;i<39;i++)for(int j=0;j<39;j++)M[i][j]=2+12*(i==j)-int(g[i]>>j&1)-pc(g[i]&g[j]);
 bool ok=true;for(int i=0;i<21;i++)for(int j=0;j<28;j++){int x=2*M[j][j]-M[i][j];for(U t=g[i];t;t&=t-1)x-=M[at(t)][j];T[i][j]=x;if(x<0)ok=false;}if(!ok){stat[1]++;continue;}
 if(!check(m3))ok=false;if(ok){stat[2]++;if(print)for(U w:found)cout<<w<<' '<<line<<'\n';}}
cerr<<"END "<<stat[0]<<' '<<stat[1]<<' '<<stat[2]<<' '<<nrows<<' '<<stat[3]<<'\n';}

