#include <bits/stdc++.h>
using namespace std;using mat=array<array<int,18>,18>;mat M{};int n,cap[20]={0,0,0,0,1,2,4,6,9,12,15,19,23,28,33};map<string,int>save,nexts;vector<pair<int,int>> basis;long long tried,kept;int degs[18],rowv[18],wt,curd;vector<int> triples;
int piv[18],rankmax=6;int det(int r){
 int a[6][6],d=1;static int inv[]={0,1,4,5,2,3,6};for(int i=0;i<r;i++)for(int j=0;j<r;j++)a[i][j]=M[piv[i]][piv[j]];
 for(int j=0;j<r;j++){int i=j;while(i<r&&!a[i][j])i++;if(i==r)return 0;
 if(i!=j){d=7-d;for(int l=j;l<r;l++)swap(a[j][l],a[i][l]);}d=d*a[j][j]%7;
 for(int i=j+1;i<r;i++){int q=a[i][j]*inv[a[j][j]]%7;for(int l=j;l<r;l++)a[i][l]=(a[i][l]+7-q*a[j][l]%7)%7;}}return d;}
int rank7(int size){int a[18][18];for(int i=0;i<size;i++)for(int j=0;j<size;j++)a[i][j]=M[i][j];int r=0;static int inv[]={0,1,4,5,2,3,6};
 for(int j=0;j<size;j++){int k=r;while(k<size&&!a[k][j])k++;if(k==size)continue;for(int l=j;l<size;l++)swap(a[k][l],a[r][l]);for(int i=r+1;i<size;i++)if(a[i][j]){int q=a[i][j]*inv[a[r][j]]%7;for(int l=j;l<size;l++)a[i][l]=(a[i][l]+7-q*a[r][l]%7)%7;}piv[r]=j;if(++r>6)return r;}
 if(r==6){int d=det(r);assert(d);if(d!=1&&d!=2&&d!=4)return 7;}return r;}
using part=vector<vector<int>>;
string canon(part p){
 while(true){bool split=false;part pp;for(auto cs:p){map<vector<int>,vector<int>>cl;for(int v:cs){vector<int> sig;for(auto c:p){int ct[7]{};for(int w:c)if(v!=w)ct[M[v][w]]++;for(int k:ct)sig.push_back(k);}cl[sig].push_back(v);}split|=cl.size()>1;for(auto &i:cl)pp.push_back(i.second);}p=pp;if(!split)break;}
 int j=-1;for(int i=0;i<p.size();i++)if(p[i].size()>1&&(j<0||p[i].size()<p[j].size()))j=i;
 if(j==-1){string s;for(int i=0;i<p.size();i++)for(int j=0;j<i;j++)s+=48+M[p[i][0]][p[j][0]];return s;}
 string best="z";vector<int>seen;for(int x:p[j]){bool dupe=0;for(int y:seen){bool tw=true;for(int i=0;i<n;i++)if(i!=x&&i!=y&&M[i][x]!=M[i][y])tw=false;if(tw){dupe=true;break;}}if(dupe)continue;seen.push_back(x);part pp=p;auto &g=pp[j];g.erase(find(g.begin(),g.end(),x));pp.insert(pp.begin()+j,vector<int>{x});best=min(best,canon(pp));}return best;
}
void rec(int pos,int d,int mask){if(pos==n-1){if(d)return;for(int tri:triples)if(!(tri&mask))return;tried++;for(int i=0;i<n-1;i++)M[i][n-1]=M[n-1][i]=rowv[i];if(rank7(n)>6)return;kept++;part p(1);for(int i=0;i<n;i++)p[0].push_back(i);nexts[canon(p)]++;return;}
 for(int w=0;w<=min({6,d,curd-degs[pos]});w++){rowv[pos]=w;rec(pos+1,d-w,mask+(w?(1<<pos):0));}}
int main(int argc,char**argv){int top=atoi(argv[1]),capv=atoi(argv[2]);cap[top]=capv;for(int j=top;j>=2;j--)cap[j-1]=cap[j]*(j-2)/j;save[""]=1;for(n=2;n<=top;n++){tried=kept=0;nexts.clear();for(auto&[s,ct]:save){wt=0;memset(degs,0,sizeof(degs));int k=0;for(int i=0;i<n;i++)M[i][i]=2;for(int i=0;i<n-1;i++)for(int j=0;j<i;j++){int g=s[k++]-48;M[i][j]=M[j][i]=g;wt+=g;degs[i]+=g;degs[j]+=g;}triples.clear();int z=atoi(argv[3])-1;for(unsigned m=z>=n?1u<<(n-1):(1u<<z)-1;m<(1u<<(n-1));){bool ok=true;for(int i=0;i<n-1;i++)if(m>>i&1)for(int j=0;j<i;j++)if((m>>j&1)&&M[i][j])ok=false;if(ok)triples.push_back(m);unsigned u=m&(-m),v=m+u;m=v+(((v^m)/u)>>2);}
 for(curd=*max_element(degs,degs+n-1);curd<=cap[n]-wt;curd++)rec(0,curd,0);
 }cerr<<n<<" tried "<<tried<<" passed "<<kept<<" named "<<nexts.size()<<endl;save.swap(nexts);}
 for(auto&[s,ct]:save)cout<<s<<endl;}
