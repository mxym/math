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
long long pairs_seen=0,pairs_kept=0;U gg[41];int HQ[41],HR[41];
bool matchpair(U v,U w,int m,int mate,int r){
 if((v&w)!=(U(m)<<21))return false;const U S=(U(m)<<21)|(3ULL<<39), JS=S|(mate<0?0:1ULL<<mate);int pos=0,neg=0,db=0,pr=0,nr=0;for(int i=0;i<39;i++)gg[i]=g[i]|((v>>i&1)<<39)|((w>>i&1)<<40);gg[39]=v; gg[40]=w;
 for(int i=0;i<41;i++){int y=i<21?-(i%7!=0):i<28?1:i<39?-1:0;int h=HQ[i]=3*int(S>>i&1)-pc(gg[i]&S)-y;
 if(h>1||h<-2)return false;pos+=(h==1);neg+=(h==-1);db+=(h==-2);
 if(mate>=0){int z=HR[i]=h+3*(i==mate)-int(gg[i]>>mate&1);if(z<int((1ULL<<i&JS)!=0 &&(i>=39||i==mate))){if(z< -1||i>=39||i==mate)return false;}if(z>int(i==mate||i>=39))return false;pr+=(z==1);nr+=(z==-1);}}
 int a=7-r-pos,b=29-3*r-neg,j=r-db;if(a<0||b<0||j<0||a+b+j>58)return false;
 if(mate>=0&&(pr!=3||nr>36))return false;
 for(int i=0;i<41;i++)if(i<28||i>=39){int d=14-pc(gg[i]);if(d<0)return false;int h=-4*HQ[i]-4,hR=mate<0?0:-4*HR[i]-6;
 for(U z=gg[i];z;z&=z-1){int l=at(z);h-=HQ[l];if(mate>=0)hR-=HR[l];}
 bool ok=false;for(int k=0;k<=min(d,j);k++){int dd=d-k,N=58-j;if(dd<=N&&h+2*k<=min(dd,a)-max(0,b-N+dd)&&h+2*k>=max(0,a-N+dd)-min(dd,b))ok=true;}if(!ok)return false;
 if(mate>=0&&(hR> -max(0,36-nr-(58-d))||hR< -min(36-nr,d)))return false;
 }
 return true;}
int main(int argc,char**argv){string line;bool print=argc>1;while(getline(cin,line)){istringstream s(line);int id,p;int h[7],ban[11],n;s>>id>>p;for(int &i:h)s>>i;for(U &i:g)s>>i;for(int &i:ban)s>>i;s>>n;vector<int>sig(n);for(int &i:sig)s>>i;int m=0;for(int w:sig)if(pc(w)==2&&pc(w&15)==1&&count(sig.begin(),sig.end(),w)==2)m=w;if(!m)continue;
  need=U(m)<<21;banY=0;found.clear();
  stat[0]++;for(int i=0;i<39;i++)for(int j=0;j<39;j++)M[i][j]=2+12*(i==j)-int(g[i]>>j&1)-pc(g[i]&g[j]);
 bool ok=true;for(int i=0;i<21;i++)for(int j=0;j<28;j++){int x=2*M[j][j]-M[i][j];for(U t=g[i];t;t&=t-1)x-=M[at(t)][j];T[i][j]=x;if(x<0)ok=false;}if(!ok){stat[1]++;continue;}
 if(!check(m))continue;int k=pc(m&15),mate=k?21+((at(m&15))^1):-1;U J0=need|(k?(1ULL<<mate):0ULL);vector<U> rows;
 for(U v:found){bool ok=true;if(k){for(U s=J0;s;s&=s-1){int x=at(s);if(pc(g[x]&v)!=2-int((v>>x)&1))ok=false;}}
 if(ok)rows.push_back(v);}
 vector<int> cost;for(U v:rows){int c=2;for(U d=need;d;d&=d-1)c-=pc(g[at(d)]&v);cost.push_back(c);}
 for(int i=0;i<(int)rows.size();i++)for(int j=0;j<i;j++){int r=k+cost[i]+cost[j];if(r>1||(rows[i]&rows[j])!=need)continue;
 pairs_seen++;if(!matchpair(rows[i],rows[j],m,mate,r))continue;pairs_kept++;
 if(print)cout<<rows[i]<<' '<<rows[j]<<' '<<line<<'\n';}
 }
cerr<<"END "<<stat[0]<<' '<<stat[1]<<' '<<stat[2]<<' '<<nrows<<' '<<stat[3]<<' '<<pairs_seen<<' '<<pairs_kept<<'\n';}

