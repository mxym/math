#include <cstdio>
#include <cstdint>
#include <algorithm>
#include <vector>
#include <tuple>
#include <array>
#include <set>
#include <cstdlib>
using namespace std; using V=vector<int>; using A=array<int,6>;struct Root{int mask;V ends;};using L=vector<Root>;
int pc(int x){return __builtin_popcount((unsigned)x);}int lb(int x){return __builtin_ctz((unsigned)x);}int bit(int x){return 1<<x;}
const int ALL=(1<<24)-1;int fw[24],f[12],g[12];vector<A> maps,parts;V six;int pre[64][64],baseF[12];long long hist[50][50],sup[50],total,cg,valid,has;int mf=0,mr=0;
void edge(int i,int j){f[i]|=bit(j);g[j]|=bit(i);}
void cycle(int start,int len){for(int i=0;i<len;i++){edge(start+i,start+i);edge(start+i,start+(i+1)%len);}}
int mirr(A x){int y[7]={},cur=0;int code=0;for(int j=0;j<6;j++){int v=x[j];if(!y[v])y[v]=++cur;code=3*code+y[v]-1;}return code;}
void prep(){A b={0,0,1,1,2,2};set<int> s;do{maps.push_back(b);if(s.insert(mirr(b)).second)parts.push_back(b);}while(next_permutation(b.begin(),b.end()));for(int i=0;i<4096;i++)if(pc(i)==6)six.push_back(i);}
vector<V> comps(int mask){vector<V> ans;while(mask){V r;int x=lb(mask),v=x,last=-1;do{r.push_back(v);mask^=bit(v);int n=fw[v]&(mask|bit(x));if(last>=0)n&=~bit(last);if(!n)abort();int w=lb(n);last=v;v=w;}while(v!=x);ans.push_back(r);}return ans;}
void subsets(int* a,V& out){for(int m:six){bool ok=true;for(int j=0;j<12&&ok;j++)ok=(pc(a[j]&m)==2);if(ok)out.push_back(m);}}
bool endpoint(int U){for(int s=U;s;s&=s-1){int a=lb(s);for(int t=s&(s-1);t;t&=t-1){int b=lb(t);if(pc(fw[a]&fw[b])+((fw[a]>>b)&1)>1)return false;}}return true;}
vector<int> ends(int C,vector<V>&cc){V out={0};for(auto &r:cc){V t;for(int i=0;i<4;i++){int x=0;for(int j=0;j<(int)r.size();j++)if((i+j)%4<2)x|=bit(r[j]);for(int u:out)t.push_back(x|u);}out=move(t);}V ans;for(int u:out)if((u&(C&-C))&&endpoint(u)&&endpoint(C^u))ans.push_back(u);return ans;}
bool compat(int a,int b,int c,int d){for(int x:{a,b})for(int y:{c,d})if(pc(x&y)>2)return false;
// For every common pair of support sites charged at both roots, its two exterior endpoints saturate budget; cannot already share a signed site or be adjacent.
for(int x:{a,b})for(int y:{c,d}){int z=x&y;if(pc(z)==2){int s=lb(z),t=lb(z&(z-1));if((fw[s]&fw[t])||((fw[s]>>t)&1))return false;}}return true;}
int upper(L&ls,int target,V chosen,vector<int> candidate,int depth){if(depth>=target)return depth;int best=depth;
for(int i0=0;i0<(int)candidate.size();i0++){int i=candidate[i0];if(depth+(int)candidate.size()-i0<=best)break;
 for(int x:ls[i].ends){bool good=true;for(int z:chosen){int j=z>>8,k=z&255;int y=ls[j].ends[k];if(!compat(x,ls[i].mask^x,y,ls[j].mask^y)){good=false;break;}}if(!good)continue;
 V v;for(int h=i0+1;h<(int)candidate.size();h++){int j=candidate[h];if(pc(ls[i].mask&ls[j].mask)>8)continue;for(int y:ls[j].ends)if(compat(x,ls[i].mask^x,y,ls[j].mask^y)){v.push_back(j);break;}}
 auto c=chosen;c.push_back((i<<8)|int(find(ls[i].ends.begin(),ls[i].ends.end(),x)-ls[i].ends.begin()));best=max(best,upper(ls,target,c,v,depth+1));if(best>=target)return best;
 }}return best;}
// generated independent local scan, no numerical filters
long long filt[12]={};
void work(int ii,int jj,int depth,int ix=0){
 total++;for(int i=0;i<12;i++)for(int j=0;j<i;j++)if(pc(f[i]&f[j])>2||pc(g[i]&g[j])>2)return;cg++;
 for(int i=0;i<12;i++){fw[i]=f[i]<<12;fw[12+i]=g[i];}
 int Corig=63|(63<<12);auto c0=comps(Corig);auto d0=ends(Corig,c0);if(!d0.size())return;valid++;
 static V masks;if(masks.empty())for(int p=0;p<4096;p++)if(pc(p)==5)masks.push_back(p);
 for(int p:masks){int n=0;for(int j=0;j<12;j++)if(pc(g[j]&p)>=2)n|=1<<j;if(pc(n)!=5)continue;
 bool ok=true;for(int i=0;i<12&&ok;i++)if((pc(f[i]&n)>=2)!=bool((p>>i)&1))ok=false;if(!ok)continue;
 int e=0;for(int a=p;a;a&=a-1)e+=pc(f[lb(a)]&n);e-=12;if(e<1||e>3)continue;filt[e]++;
 static vector<int> ext[4096];
 auto get=[&](int P,const int *rows,int N){V xs;for(int a=P;;a=(a-1)&P){if(pc(a)>=2&&pc(a)<=4)xs.push_back(a);if(!a)break;}V ret;
 for(int u:xs){int v=0;bool ok=true;for(int a=P;a;a&=a-1){int i=lb(a),need=4-pc(rows[i]&N)-((u>>i)&1);if(need<0||need>1){ok=false;break;}v|=need<<i;}if(!ok||u>v||pc(v)<2||pc(v)>4)continue;
 for(int a=P;a&&ok;a&=a-1)for(int b=a&(a-1);b;b&=b-1){int i=lb(a),j=lb(b);if(pc(rows[i]&rows[j]&N)+((u>>i)&(u>>j)&1)+((v>>i)&(v>>j)&1)!=2){ok=false;break;}}
 if(ok)ret.push_back(u|(v<<12));}return ret;};
 auto x=get(p,f,n),y=get(n,g,p);if(x.empty()||y.empty())continue;filt[3+e]++;for(int a:x)for(int b:y){int xm[]={a&4095,a>>12},ym[]={b&4095,b>>12};for(int s=0;s<16;s++){if(pc(s)!=e)continue;bool good=true;
 for(int i=0;i<2;i++){if(pc(xm[i])+pc((s>>(2*i))&3)!=4)good=false;if(pc(ym[i])+((s>>i)&1)+((s>>(2+i))&1)!=4)good=false;}
 if(!good)continue;
 for(int i=0;i<12&&good;i++){if((p>>i)&1)for(int j=0;j<2;j++){int c=pc(f[i]&ym[j]);for(int k=0;k<2;k++)c+=((xm[k]>>i)&(s>>(2*k+j))&1);if(c!=2)good=false;}
 if((n>>i)&1)for(int j=0;j<2;j++){int c=pc(g[i]&xm[j]);for(int k=0;k<2;k++)c+=((ym[k]>>i)&(s>>(2*j+k))&1);if(c!=2)good=false;}}
 if(!good)continue;
 if(pc(xm[0]&xm[1])+pc(s&(s>>2)&3)!=2||pc(ym[0]&ym[1])+pc(s&(s>>1)&5)!=2)continue;
 filt[6+e]++;if(depth>7){printf("F %d %d %d %d %d %d %d %d %d",ii,jj,p,n,a,b,s,e,(int)d0.size());for(int i=0;i<12;i++)printf(" %x",f[i]);for(int ep:d0)printf(" %x",ep);puts("");}
 }}}
}
int main(int argc,char**argv){prep();int typ=argc>1?atoi(argv[1]):0,limit=argc>2?atoi(argv[2]):0, depth=argc>3?atoi(argv[3]):7;
fill(f,f+12,0);fill(g,g+12,0);if(typ==0)cycle(0,6);else if(typ==1){cycle(0,4);cycle(4,2);}else{cycle(0,2);cycle(2,2);cycle(4,2);}cycle(6,3);cycle(9,3);
int bf[12],bg[12];copy(f,f+12,bf);copy(g,g+12,bg);V B;for(int i=0;i<6;i++)B.push_back(g[i]);sort(B.begin(),B.end());A per={0,1,2,3,4,5};vector<A> aut;
do{V v;for(int i=0;i<6;i++){int h=0;for(int j=0;j<6;j++)if(g[i]&bit(j))h|=bit(per[j]);v.push_back(h);}sort(v.begin(),v.end());if(v==B)aut.push_back(per);}while(next_permutation(per.begin(),per.end()));
set<pair<int,int>>seen;int cn=0;
for(auto p:parts)for(auto q:parts){int kp=mirr(p),kq=mirr(q);pair<int,int>e={min(kp,kq),max(kp,kq)};if(seen.count(e))continue;for(auto perm:aut){A pp,qq;for(int i=0;i<6;i++){pp[i]=p[perm[i]];qq[i]=q[perm[i]];}int v=mirr(pp),w=mirr(qq);seen.insert({min(v,w),max(v,w)});}
for(auto m:maps)for(auto n:maps){copy(bf,bf+12,f);copy(bg,bg+12,g);for(int i=0;i<6;i++){edge(i,6+p[i]);edge(i,9+q[i]);edge(6+m[i],i);edge(9+n[i],i);}work(typ,cn,depth);if(limit&&total>=limit)goto done;}cn++;}
done:for(int k=0;k<10;k++)printf("f%d=%lld ",k,filt[k]);puts("");printf("type %d aut %zu normalized %d all %lld cg %lld valid %lld max %d\n",typ,aut.size(),cn,total,cg,valid,mf);for(int i=1;i<50;i++)for(int j=1;j<50;j++)if(hist[i][j])printf("H %d %d %lld\n",i,j,hist[i][j]);}
