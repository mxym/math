#define main parent_main
#include "capL31.cpp"
#undef main
U forbid[40],kt,zm;int root,ng,bg,lim[40],low[40],cur[40],ind[8],bnd[40],eps[40],maxhidden;
struct Row{U v;int de,ei;};vector<Row> rr[7];Row chosen[8];long long steps,sup[10],tot[5],guard;vector<vector<U>> outs;
bool valid(U v,int d,int q){
 if(d<q||d>epos+1)return false;
 // Every negative adjacent edge whose endpoints both miss the positive s is isolated and has its cap in Rp.
 for(U t=v&Rn;t;t&=t-1){int i=at(t);
  if(root!=28&&!(g[i]&s) && (d!=1||pc(g[i]&Rp)!=3||pc(g[i]&v&Rp)!=1))return false;}
 if(d-q>maxhidden)return false;
 for(U t=v;t;t&=t-1)if(forbid[at(t)]&v)return false;
 int twice=0;for(int i=0;i<n;i++){int a=pc(g[i]&v);if(a>2-int(v>>i&1))return false;if(v&bi(i))twice+=a;}
 return 2*pc(v)-twice<=14;
}
int dfs(int j,int left,int cost,int maxsol){
 if(++steps>guard)return -1;
 if(j==ng){for(int i=0;i<n;i++)if(cur[i]<low[i])return 0;vector<U> v;for(int k=0;k<ng;k++)v.push_back(chosen[k].v);outs.push_back(v);return outs.size()>=size_t(maxsol);}
 int a=ind[j];auto &ls=rr[a];for(int i=left;i<(int)ls.size();i++){
  Row r=ls[i];if(cost+r.ei>maxhidden*2)continue;U v=r.v;bool ok=true;
  for(U t=v;t;t&=t-1)if(cur[at(t)]>=lim[at(t)]){ok=false;break;}
  if(!ok)continue;for(int k=0;k<j;k++){U h=v&chosen[k].v;if(pc(h)>2){ok=false;break;}
   if(pc(h)==2){for(U t=h;t;t&=t-1)if(M[at(h)][at(t)]<2){ok=false;break;}}if(!ok)break;}
  if(!ok)continue;
  for(U t=v;t;t&=t-1)++cur[at(t)];
  chosen[j]=r;int s=dfs(j+1,(j+1<ng&&ind[j+1]==a)?i+1:0,cost+r.ei,maxsol);
  for(U t=v;t;t&=t-1)--cur[at(t)];if(s)return s;
 }
 return 0;
}
int check(int r,int maxsol){
 root=r;ng=(r==28?6-c:3);bg=(r==28?3+c:3);int k=0;outs.clear();steps=0;
 U av=bi(n)-1;for(int i=0;i<n;i++){if(!M[r][i])av^=bi(i);forbid[i]=0;for(int j=0;j<n;j++)if(!M[i][j])forbid[i]|=bi(j);}
 for(int i=0;i<7;i++){rr[i].clear();for(int j=0;j<M[r][i];j++)ind[k++]=i;}assert(k==ng);
 U extra=av&((dm^x^y)|bits(29,n));U shore=av&bits(0,21);
 for(int i=0;i<7;i++)for(int j=7;j<14;j++)for(int k=14;k<21;k++){
  U triple=bi(i)|bi(j)|bi(k);if(triple&~shore)continue;
  for(U a=extra;;a=(a-1)&extra){U v=triple|a|bi(r);
   int de=pc(v&Rp)-2,ei=de-pc(v&Rn);
   if(valid(v,de,pc(v&Rn)))rr[i].push_back({v,de,ei});
   if(!a)break;}
 }
 for(int i=0;i<n;i++){cur[i]=0;lim[i]=min(nn[i],M[root][i]);low[i]=max(0,M[root][i]-min(bg,nb[i]));}
 return dfs(0,0,0,maxsol);
}
int main(int argc,char**v){guard=argc>1?atoll(v[1]):200000;int maxsol=argc>2?atoi(v[2]):1;bool dump=argc>3;string ln;long long unk[4]={};
 while(getline(cin,ln)){istringstream is(ln);is>>id>>n>>yy[0]>>yy[1];yy[2]=28;
 for(int i=0;i<n;i++)is>>g[i];x=bi(yy[0]);y=bi(yy[1]);c=pc(g[28]&cm);h=2-c;
 Yp=dm;Yn=le|bits(29,n);Rp=s|(le&~(g[yy[0]]|g[yy[1]]|g[28]))|bits(29,n);Rn=((dm^x)^y)|(g[28]&cm);
 assert(readpos()&&full());for(int i=0;i<n;i++)bnd[i]=14-pc(g[i]);
 maxhidden=1+epos;for(U t=Rn;t;t&=t-1)maxhidden-=nn[at(t)];assert(maxhidden>=0);
 bool ok=1;tot[0]++;for(int j=0;j<3;j++){int z=check(yy[j],maxsol);if(z==-1)unk[j]++;if(z==0&&outs.empty()){ok=false;break;}tot[1+j]++;}
 if(ok&&dump)cout<<ln<<'\n';if(tot[0]%1000==0)cerr<<tot[0]<<' '<<tot[3]<<'\n';
 }
 cerr<<"END ";for(int j=0;j<4;j++)cerr<<tot[j]<<' ';for(int j=0;j<3;j++)cerr<<unk[j]<<' ';cerr<<'\n';}

