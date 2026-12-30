#include<bits/stdc++.h>
using namespace std;using U=unsigned long long;int bc(int x){return __builtin_popcount(unsigned(x));}
struct T{int i,u,h,d,x,y;};constexpr int ALL=1024;int n,K,Z,t,e,ep,a,k,S[99][8],N[99],O[10],ord[45][2],pm;int E[512][512],pt[99][3][5],xo[10],C[10],NG[10],dd[1024][10],pp[10][10],ww[99],sm[99],wm[99],roi[4],XI[99],YI[99];T xx[512];int pop[1024];vector<int>outTypes;
int main(){cin>>n>>K>>Z>>t>>e>>ep>>a>>k;assert(n<99&&K<512);for(int i=0;i<n;i++)cin>>N[i];for(int i=0;i<n;i++){for(auto &z:S[i])cin>>z;for(int l=0;l<4;l++){wm[i]+=(S[i][l]<0)<<l;sm[i]+=(S[i][4+l]<0)<<l;ww[i]+=S[i][4+l]-S[i][l];}if(ww[i]%2==0)outTypes.push_back(i);}
 memset(pt,-1,sizeof pt);for(int z=0;z<10;z++){cin>>O[z];pm+=(ww[O[z]]==1)<<z;C[z]=wm[O[z]];for(int l=0;l<4;l++)if(C[z]>>l&1)roi[l]|=1<<z;}for(int i=0;i<K;i++){auto &z=xx[i];cin>>z.i>>z.u>>z.h>>z.d>>z.x>>z.y;pt[z.i][z.u][z.h]=i;}for(int i=0;i<K;i++)for(int j=0;j<K;j++)cin>>E[i][j];int idx=0;for(int i=0;i<10;i++)for(int j=0;j<i;j++){ord[idx][0]=i;ord[idx][1]=j;pp[i][j]=pp[j][i]=idx++;}for(int m=0;m<1024;m++)pop[m]=bc(m);
 vector<U> ret;int stage[5]{};for(int w=0;w<Z;w++){U wd;cin>>wd;fill(NG,NG+10,0);for(int l=0;l<45;l++)if(wd>>l&1){int i=ord[l][0],j=ord[l][1];NG[i]|=1<<j;NG[j]|=1<<i;}bool ok=true;
 for(int i=0;i<10;i++){int u=pop[NG[i]]/2,h=pop[NG[i]&pm];xo[i]=pt[O[i]][u][h];if(xo[i]<0){ok=false;break;}for(int j=0;j<i;j++)if(!(E[xo[i]][xo[j]]>>(NG[i]>>j&1)&1))ok=false;}
 if(!ok){stage[0]++;continue;}
 // Each outside site must have a single 0,2,4-word signature. Test possible role+mask intersections with given odd states and internal O codegrees.
 vector<vector<int>> rows(n);vector<int>need(45);for(int l=0;l<45;l++){int i=ord[l][0],j=ord[l][1];need[l]=2-((NG[i]>>j)&1)-bc(NG[i]&NG[j]);}
 for(int i:outTypes){for(int m=0;m<1024;m++){int d=pop[m];if(d!=0&&d!=2&&d!=4)continue;int r=pt[i][d/2][pop[m&pm]];if(r<0)continue;if(i<4&&roi[i]!=m||i>=4&&i<8&&m)continue;bool good=true;for(int h=0;h<10&&good;h++){int u=m>>h&1;if(!(E[r][xo[h]]>>u&1))good=false;
 int cc=bc(wm[i]&C[h])+bc(m&NG[h]);if(cc>2-u)good=false;
 if(u)for(int g=0;g<h;g++)if(m>>g&1){if(need[pp[h][g]]==0)good=false;}}
 for(int h=0;h<4&&good;h++)if(i!=h){int adj=(i<4)?(-S[i][h]==1):(wm[i]>>h&1);int c0=bc(roi[h]&m)+bc(wm[i]&((1<<((h+1)%4))|(1<<((h+3)%4))));if(i<4){int opp=((i+2)%4)==h;c0+=(!opp);/* the corners share a triangle leaf iff adjacent */}if(c0>2-adj)good=false;}
 if(good)rows[i].push_back(m);}if(rows[i].empty()){ok=false;break;}}
 if(!ok){stage[1]++;continue;}
 // Integral projection of all exterior masks: per O vertex degree, eight anchored field sums, signed transfer degree and four-hit count; plus all pair slots.
 int sc=0;for(int l=0;l<10&&ok;l++){int tar[12]{};tar[0]=14-pop[NG[l]];tar[9]=-4*xx[xo[l]].x-2*(7-t);tar[10]=-4*xx[xo[l]].y-6;tar[11]=2-pop[NG[l]]/2;
 for(int h=0;h<8;h++)tar[1+h]=-4*S[O[l]][h]-2*(1+(h>=4));
 for(int h=0;h<10;h++)if(NG[l]>>h&1){for(int z=0;z<8;z++)tar[1+z]-=S[O[h]][z];tar[9]-=xx[xo[h]].x;tar[10]-=xx[xo[h]].y;tar[11]-=(pop[NG[h]]==4);}
 for(int s=0;s<12 && ok;s++){int lo=0,hi=0;for(int i:outTypes){int a=999,b=-999;for(int m:rows[i]){int r=pt[i][pop[m]/2][pop[m&pm]];int p0=(m>>l&1)*(s==0?1:(s<=8?S[i][s-1]:(s==9?xx[r].x:(s==10?xx[r].y:(pop[m]==4)))));a=min(a,p0);b=max(b,p0);}lo+=N[i]*a;hi+=N[i]*b;}if(tar[s]<lo||tar[s]>hi)ok=false;}}
 if(!ok){stage[2]++;continue;}for(int k=0;k<45 && ok;k++){int i=ord[k][0],j=ord[k][1];int m0=(1<<i)|(1<<j),lo=0,hi=0;for(int v:outTypes){bool p=false,a=true;for(int m:rows[v]){p|=(m&m0)==m0;a&=(m&m0)==m0;}lo+=N[v]*a;hi+=N[v]*p;}if(need[k]<lo||need[k]>hi)ok=false;}if(!ok){stage[3]++;continue;}ret.push_back(wd);}
 cout<<"COUNTS";for(int z:stage)cout<<" "<<z;cout<<" LIVE "<<ret.size()<<"\n";for(U z:ret)cout<<z<<"\n";}
