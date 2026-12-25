#define main oldmain
#include "macrofield.cpp"
#undef main
bool rectok[5][5][9][9][33];bool lg[5][101][31];
int bm2(int n,int s){if(!n)return s?10000:0;return m2(n,s);}
bool test(int h,int k,int br,int bs,int ct){
 for(int sg:{-1,1}){int L=h+sg*k;int nbase=8*L*L+28*(h+k)-14*sg*ct,dq=7*(br-sg*bs),dw=7*(-(2*h-br)+sg*(2*k-bs));
 for(int dx=-2;dx<=2;dx++){int a=2*L+dx,sh=fold(a),n0=nbase+23*dx*dx+8*dx*L-22*a*sh+99*sh*sh;a-=9*sh;int eps=a<0?-1:1;a*=eps;
 for(int v=-10;v<=10;v++)for(int w=-10;w<=10;w++){int n=n0+22*(v*v+w*w)+18*v*w+2*v*dq+2*w*dw;if(n>100)continue;if(absent(a,n))return false;
 int x=3*dx+sh;if(abs(x)>15||!lg[a][n][15+x*eps])return false;
 int near=-4*L-14*dx+14*sh,P=4*h-10*sg*k+7*v-6*w+13*sh,Q=-10*h+4*sg*k-6*v+7*w+13*sh,f=-11*a*eps-x-near-P-Q;
 int rr=4*h-sg*ct+v*br-w*(2*h-br)+2*h*sh,ss=4*sg*k-ct-v*bs+w*(2*k-bs)+2*k*sh;
 int base=x*x+m2(14,near)+m2(58,f)+m2(13-2*h,P-rr)+m2(13-2*k,Q-ss);if(base+bm2(2*h,rr)+bm2(2*k,ss)>n)return false;
 int trans[4]={2+v+sh,2-w+sh,2*sg-v+sh,2*sg+w+sh},counts[]={br,2*h-br,bs,2*k-bs};
 for(int side=0;side<2;side++){
  int low=0,high=0,sq=0;for(int j=2*side;j<2*side+2;j++)if(counts[j]){int lo=100,hi=-100,e=10000;for(int d=0;d<=min(5,2*(side?h:k));d++){int z=eps*(trans[j]-(side?1:sg)*d);if(abs(z)>15||!lg[a][n][z+15])continue;lo=min(lo,d);hi=max(hi,d);e=min(e,z*z);}if(lo>hi)return false;low+=counts[j]*lo;high+=counts[j]*hi;sq+=counts[j]*e;}
  if(ct<low||ct>high)return false;base+=max(sq,bm2(side?2*k:2*h,side?ss:rr));}if(base>n)return false;
 }}}return true;}
int ri[5][4],ci[5][4],row[16],col[16],pop[16],cuts[16][16],ctypes[4][2];long tests[6],passv[6];struct Ttag{int t[4]{},nf[3]{},sums[16]{};};vector<Ttag>tags[5];int keyid(int m,int x,int y,int X,int Y){return (((m*5+x)*5+y)*5+X)*5+Y;}int main(){for(int z=0;z<16;z++)pop[z]=__builtin_popcount(z);for(int a=0;a<5;a++)for(int n=0;n<=100;n++)for(int v=-15;v<=15;v++)lg[a][n][v+15]=legal(a,n,v);
 for(int h=0;h<5;h++)for(int k=0;k<5;k++)for(int a=0;a<=2*h;a++)for(int b=0;b<=2*k;b++)for(int c=0;c<=2*h*k;c++)rectok[h][k][a][b][c]=test(h,k,a,b,c);
 map<int,int>goali; for(int m=1;m<=4;m++)for(int r=0;r<=2;r++)for(int re=0;re+r<=m;re++)for(int y=0;y<=2;y++)for(int ye=0;ye+y<=m;ye++){int r0=m-r-re,y0=m-y-ye,rx=2*r+re,sy=2*y+ye;if(r0>2||y0>2||rx>7||2*m-rx>6||sy>6||2*m-sy>7)continue;goali[keyid(m,r,re,y,ye)]=1;}
 for(int m=1;m<=4;m++){int n=pow(3,m);for(int k=0;k<n;k++){Ttag t;int id=k;for(int i=0;i<m;i++){t.t[i]=id%3;id/=3;t.nf[t.t[i]]++;}for(int r=1;r<1<<m;r++)t.sums[r]=t.sums[r&(r-1)]+t.t[__builtin_ctz(r)];tags[m].push_back(t);}}
 int id,m,alpha,aa[4][4];map<int,long> outall,pass;map<int,set<int>> boards;
 while(cin>>id>>m>>alpha){int n=1<<m;for(int i=0;i<m;i++)for(int j=0;j<m;j++)cin>>aa[i][j];for(int r=0;r<n;r++)for(int c=0;c<n;c++){int v=0;for(int i=0;i<m;i++)if(r>>i&1)for(int j=0;j<m;j++)if(c>>j&1)v+=aa[i][j];cuts[r][c]=v;}
 for(auto &x:tags[m])for(auto&y:tags[m]){int key=keyid(m,x.nf[2],x.nf[1],y.nf[2],y.nf[1]);if(!goali.count(key))continue;outall[key]++;bool ok=true;for(int r=0;r<n&&ok;r++)for(int c=0;c<n;c++)if(!rectok[pop[r]][pop[c]][x.sums[r]][y.sums[c]][cuts[r][c]]){ok=false;break;}if(!ok)continue;pass[key]++;boards[key].insert(id);}
 }
 for(auto [k,n]:outall)cout<<k<<" "<<n<<" "<<pass[k]<<" "<<boards[k].size()<<'\n';
}
