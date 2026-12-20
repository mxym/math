#include<bits/stdc++.h>
using namespace std;using U=uint64_t;struct Pattern{array<char,8> x{};int m[3]{},p[3]{},sz=0;};int k,n,d[36],Q[36][36],W[36][36];vector<Pattern> h;vector<int> bin[10][10][10];vector<int> val;vector<U> words;vector<unsigned char> live;
void build(int i,int kleft,Pattern x){if(i<7){for(int z=0;z<=kleft;z++){x.x[i]=z;build(i+1,kleft-z,x);}return;}x.x[7]=kleft;for(int j=0;j<8;j++)for(int t=0;t<3;t++)if(j>>t&1){x.m[t]+=x.x[j];if(j>>((t+1)%3)&1)x.p[t]+=x.x[j];}
 for(int t=0;t<3;t++)if(x.p[t]>2)return;int num=h.size();h.push_back(x);bin[x.m[0]][x.m[1]][x.m[2]].push_back(num);}
struct Gate{int a,b,c,nblo=0;array<int,8> lo,hi;long long cnt;};vector<Gate> strong;
int main(int ac,char**av){ifstream in(av[1]);k=atoi(av[2]);int dummy;in>>n>>dummy;for(auto&v:d)in>>v;for(int j=0;j<36;j++)in>>dummy;val.resize(n);words.resize(n);live.assign(n,1);for(auto&v:val)in>>v;for(int j=0;j<36;j++)in>>dummy;for(U&w:words)for(int j=0;j<6;j++){int a;in>>a;w|=1ull<<a;}for(auto&row:Q)for(int&v:row)in>>v;for(auto&row:W)for(int&v:row)in>>v;build(0,k,Pattern{});int maxround=ac>3?atoi(av[3]):10;for(int round=0;round<maxround;round++){
 int removed=0,lowest=INT_MAX,exact=0;strong.clear();
 for(int a=0;a<36;a++)for(int b=a+1;b<36;b++)for(int c=b+1;c<36;c++){int J[]={a,b,c},held[3][8]{},q[]={Q[a][b],Q[b][c],Q[c][a]};vector<pair<int,int>> cls[3][8];
 for(int i=0;i<n;i++)if(live[i]){U w=words[i];int m=(w>>a&1)|((w>>b&1)<<1)|((w>>c&1)<<2);held[1+val[i]][m]++;}
 int allowed[3][8]{},pmin[8],pmax[8]{};fill(pmin,pmin+8,999);long long matches=0;int nP=0;
 for(auto&P:h){int da=P.m[0]-d[a],db=P.m[1]-d[b],dc=P.m[2]-d[c];if(min({da,db,dc})<0||max({da,db,dc})>k)continue;bool good=1,worked=0;
 for(int t=0;t<8;t++)if(P.x[t]>held[2][t])good=0;for(int t=0;t<3;t++)if(P.p[t]>q[t])good=0;if(!good)continue;
 for(int u:bin[da][db][dc]){auto&N=h[u];bool yes=1;for(int t=0;t<8;t++)if(N.x[t]>held[0][t])yes=0;for(int t=0;t<3;t++)if(N.p[t]+P.p[t]>q[t])yes=0;if(!yes)continue;
 for(int z=P.x[7]+N.x[7];z<=min({q[0],q[1],q[2]});z++){
 int total[8]{};total[7]=z;total[3]=q[0]-z;total[6]=q[1]-z;total[5]=q[2]-z;total[1]=10-total[3]-total[5]-z;total[2]=10-total[3]-total[6]-z;total[4]=10-total[5]-total[6]-z;total[0]=60-accumulate(total+1,total+8,0);
 bool possible=1;for(int t=0;t<8;t++){total[t]-=P.x[t]+N.x[t];if(total[t]<0||total[t]>held[1][t])possible=0;}if(!possible)continue;
 for(int t=0;t<8;t++){allowed[1][t]|=total[t];allowed[0][t]|=N.x[t];allowed[2][t]|=P.x[t];}
 worked=true;matches++;
 }}
 if(worked){nP++;for(int t=0;t<8;t++){pmin[t]=min(pmin[t],int(P.x[t]));pmax[t]=max(pmax[t],int(P.x[t]));}}
 }
 if(!matches){cout<<"EMPTY "<<round<<" "<<a<<" "<<b<<" "<<c<<endl;return 0;}
 lowest=min(lowest,nP);if(nP==1)exact++;if(nP<=8){Gate gg;gg.a=a;gg.b=b;gg.c=c;gg.cnt=nP;copy(pmin,pmin+8,gg.lo.begin());copy(pmax,pmax+8,gg.hi.begin());strong.push_back(gg);}
 bool change=0;for(int s=0;s<3;s++)for(int m=0;m<8;m++)if(!allowed[s][m]&&held[s][m])change=1;
 if(change){for(int i=0;i<n;i++)if(live[i]){U w=words[i];int m=(w>>a&1)|((w>>b&1)<<1)|((w>>c&1)<<2);if(!allowed[1+val[i]][m]){live[i]=0;removed++;}}}
 }
 cout<<"ROUND "<<round<<" removed="<<removed<<" exact="<<exact<<" tight="<<strong.size()<<" min="<<lowest<<endl;if(!removed)break;
 }
 if(ac>4){ofstream out(av[4]);for(auto&g:strong){out<<g.a<<" "<<g.b<<" "<<g.c<<" "<<g.cnt;for(auto z:g.lo)out<<" "<<z;for(auto z:g.hi)out<<" "<<z;out<<"\n";}ofstream ids(string(av[4])+".dead");for(int i=0;i<n;i++)if(!live[i])ids<<i<<"\n";}
}
