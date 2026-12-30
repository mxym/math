#include "common.hpp"
int THISROW;array<unsigned,14> curkey;map<array<unsigned,14>,set<array<unsigned,9>>> seeds;int seed=1,stop=2;long by[10]{};long namedcount=0;long px_calls=0,px_live=0,px_cols=0;
#include "named.hpp"
static bool dfs8(int used,int dep,int size,bool any,int&cost,int budget){
 int pmask=0;for(int h=0;h<size;h++)if(liveP[h])pmask|=1<<h;
 int nneg=dep-pc(used&pmask);
 if(nneg<=seed){bool ok=0;for(auto &z:seeds[curkey]){if(used&~z[0])continue;bool yes=1;for(int h=0;h<size;h++)if((used>>h&1)&&selected[h]!=z[1+h])yes=0;if(yes){ok=1;break;}}
 if(!ok)return false;if(nneg==seed&&!(pmask&~used))++namedcount;
 }else if(dep<size){if(failfill(used,size))return false;try{if(!part2(used))return false;}catch(int){return false;}++by[nneg];
 if(nneg==stop){printf("LIVEN");for(auto x:curkey)printf(" %u",x);printf(" %d",used);for(int h=0;h<size;h++)if(used>>h&1)printf(" %u",selected[h]);puts("");return false;}}
 if(++cost>budget){++trunc0;return true;}++visit;
 if(dep==size){++leaf;U br=0;
  for(int i=0;i<28;i++){
   int n=initD[i]+added[i],p=pp[i]+addedP[i];
   if(n==1)return false;if(n==2)br|=B(i);
   if((Is&B(i))&&(n==2&&!p||nnI[i]>(n==2&&p==2)||is2&&(nnI[i]||p*2!=n)))return false;
   if(!( (Eu|Is)&B(i))&&nnI[i]>4+p-n/2)return false;
  }
  for(int i=0;i<28;i++)if(pc(g[i]&br)>((Eu&B(i))?14:(br&B(i))?7:8))return false;
  for(int j=0;j<size;j++)if(pc(selected[j]&br)!=pc(selected[j]))return false;
  ++pass8;try{return outer8();}catch(int){return false;}
 }
 U sat=0,must=0,zpos=0,zneg=0;
 for(int i=0;i<28;i++){int n=initD[i]+added[i],p=pp[i]+addedP[i];if(n==1)must|=B(i);if(n>=2)sat|=B(i);
  if((Is&B(i))&&(nnI[i]||n-p>0))zneg|=B(i); // paired I or one observed E- cannot accept another E-
 } // zpos intentionally empty; PP and PM in either wing remain possible
 if(pc(must)>4*(size-dep))return false;
 if(is2){
  int rem[2]={};for(int h=0;h<size;h++)if(!(used>>h&1))rem[liveP[h]]++;
  for(U v=Is;v;){int i=pop(v);int a=pp[i]+addedP[i],b=initD[i]+added[i]-a;
   if(nnI[i]||a>1||b>1||a>b+rem[0]||b>a+rem[1])return false;
   if(a||(!b&&!rem[0]))zpos|=B(i);if(b||(!a&&!rem[1]))zneg|=B(i);
   if(a!=b)must|=B(i);
  }
 }
 int seen[28]={},nopts[8]={},best=100000,bg=-1,bv=-1;
 vector<U> val[8];
 for(int h=0;h<size;h++)if(!(used>>h&1)){
  for(U S:(*Eop)[h]){bool order=1;for(int a=0;a<size;a++)if((used>>a&1)&&ecur[h].c==ecur[a].c&&ecur[h].m==ecur[a].m&&((a<h)!=(selected[a]<S)))order=false;if(!order)continue;if(S&(sat|(liveP[h]?zpos:zneg)))continue;if(dep+1==size&&must&~S)continue;
   bool ok=true;for(U m=S;m&&ok;){int i=pop(m);for(U j=m;j;)if(!residual[i][pop(j)])ok=false;}if(!ok)continue;
   for(int a=0;a<size&&ok;a++)if((used>>a&1)&&pc(selected[a]&S)>2)ok=false;if(!ok)continue;
   for(U m=must&S;m;)seen[pop(m)]++;val[h].push_back(S);
  }
  if(val[h].empty())return false;if((!is2||!(pmask&~used)||liveP[h])&&(int)val[h].size()<best){best=val[h].size();bg=h;}
 }
 if(is2){
  U can[2]{},force[2]{};int un[2]={};
  for(int h=0;h<size;h++)if(!(used>>h&1)){U always=(1u<<28)-1,any=0;for(U S:val[h]){any|=S;always&=S;}can[liveP[h]]|=any;force[liveP[h]]|=always;++un[liveP[h]];}
  for(U v=Is;v;){int i=pop(v);int a=pp[i]+addedP[i],b=initD[i]+added[i]-a;
   if((a||force[1]&B(i))&&!b&&!(can[0]&B(i)))return false;
   if((b||force[0]&B(i))&&!a&&!(can[1]&B(i)))return false;
  }
 }
 for(U m=must;m;){int v=pop(m);if(!seen[v])return false;if(false&&seen[v]<best){best=seen[v];bv=v;}}
 for(int h=0;h<size;h++)if(!(used>>h&1)&&(bv>=0||h==bg))for(U S:val[h]){
  if(bv>=0&&!(S&B(bv)))continue;
  selected[h]=S;for(U m=S;m;){int i=pop(m);++added[i];addedP[i]+=liveP[h];for(U j=m;j;){int z=pop(j);--residual[i][z];--residual[z][i];}}
  bool ok=dfs8(used|1<<h,dep+1,size,any,cost,budget);
  for(U m=S;m;){int i=pop(m);--added[i];addedP[i]-=liveP[h];for(U j=m;j;){int z=pop(j);++residual[i][z];++residual[z][i];}}
  if(ok)return true;
 }
 return false;
}

set<array<unsigned,14>> filterset;set<int>rowset;long tested=0;void ck(int r,U b1,U b3){
 vector<Types> opts[2];U nl=0;for(U l=leaves;l;)nl|=g[pop(l)];U v[2];for(int s=0;s<2;s++){v[s]=wing(2*s);U t=v[s]&~nl;
 for(U x=t;x;x=(x-1)&t)if(pc(x)==4){bool ok=1;for(U z=x;z;){int k=pop(z);if(g[k]&z)ok=0;}if(!ok)continue;
 U p=v[s]&~(x|b1|b3),i=v[s]&x&b1&b3,e=v[s]&~(x^b1^b3);if(pc(e)!=0&&pc(e)!=2)continue;
 if(e&nl)continue;U nn[4]={s?0:x,b1,s?x:0,b3};int k=enc(p,e&~p,nn);
 opts[s].push_back({x,i,e,p,k});}}
 for(auto&x:opts[0])for(auto&y:opts[1]){
 auto it=Fs.find({x.k,y.k,r});if(it==Fs.end())continue;
 neg[0]=leaves|B(25)|x.zero;neg[1]=b1;neg[2]=leaves|B(24)|y.zero;neg[3]=b3;
 U E=x.E|y.E,Ip=leaves|x.I|y.I,Ep=x.Ep|y.Ep,Em=E&~Ep;
 bool ok=1;int mv[28],ni[28],di[28];U forb=E|leaves;
 for(int v=0;v<28;v++){int a=pc(g[v]&E),b=pc(g[v]&Ep),i=pc(g[v]&Ip);
  if(a>2||((E&B(v))&&a)||((leaves&B(v))&&a)||((Ip&B(v))&&(i>1||pc(g[v]&Em)>1||((g[v]&Em)&&i))))ok=0;
  if(i>(Ep&B(v)?6:Em&B(v)?2:Ip&B(v)?1:5))ok=0;
  if(a==2||E&B(v)||leaves&B(v))forb|=B(v);mv[v]=a;ni[v]=b;di[v]=i;
  for(int h=0;h<4;h++)if(pc(g[v]&neg[h])>4+4*((int)(pos[h]>>v&1)-(int)(neg[h]>>v&1))+pc(g[v]&pos[h]))ok=0;
 }if(!ok)continue;++ct[0];
 U ab[3][16][2]{};vector<U> R[3][16][2]; // options by c=P,Q,far; mask only E+ or E− as given
 for(int z=0;z<3;z++)for(U ne:ext[z]){if(ne&forb)continue;int c=z==2?-1:1+z*2,qnt=pc(ne&Ip);
  for(int m=0;m<16;m++){if(z==2?pc(m)!=1:(m!=0&&(pc(m)!=2||(m>>( (c+2)%4)&1))))continue;bool yes=true;int p=!m;
   if(qnt>(p?6:2))continue;for(int h=0;h<4;h++){
    if(pc(ne&neg[h])>4*(1-(m>>h&1))+pc(ne&pos[h]))yes=0;
    if(m>>h&1)for(U nn=ne;nn;){int v=pop(nn);if(pc(g[v]&neg[h])==4+4*((int)(pos[h]>>v&1)-(int)(neg[h]>>v&1))+pc(g[v]&pos[h]))yes=0;}
   }
   if(!p)for(U n=ne&Ip;n;){int v=pop(n);if(di[v]||g[v]&Em)yes=false;}
   if(yes)R[z][m][p].push_back(ne);
  }
 }
 for(auto &F:it->second){array<unsigned,14> key{(unsigned)THISROW,(unsigned)r,(unsigned)x.zero,(unsigned)neg[2]};int jx=4;for(int v:F.h)key[jx++]=v;for(int v:F.far)key[jx++]=v;
 if(!filterset.count(key))continue;tested++;curkey=key;
 int pt=0;for(int v:F.h)for(int j=0;j<norm(v);j++)pt+=!(v>>(4*j)&15);is2=pt==2;if(is2){bool ok=1;for(U v=Ip;v;){int i=pop(v);if(di[i]||ni[i]>1)ok=0;}if(!ok)continue;}
 ++ct[1];int y[4]={5,5,5,5};for(int i=0;i<6;i++)for(int a:pa[i])y[a]-=F.far[i];vector<extE> ev;
  for(int z=0;z<2;z++){int h=F.h[1+2*z];for(int j=0;j<norm(h);j++){int m=h>>(4*j)&15;ev.push_back({z,m,!m});}}
  for(int h=0;h<4;h++)for(int a=0;a<y[h];a++)ev.push_back({2,1<<h,0});assert((int)ev.size()+pc(E)==8);
  if(any_of(ev.begin(),ev.end(),[&](extE e){return R[e.c][e.m][e.w].empty();}))continue;
  // Check optimistically possible pair hits with only 8 E. For each core site's final ev-neighborhood, count available E per sign.
  bool good=1;
  for(int v=0;v<28;v++){
   int mayP=0,mayM=0;
   for(auto e:ev){U any=0;for(auto ns:R[e.c][e.m][e.w])if(ns&B(v)){any=1;break;}if(any){if(e.w)mayP++;else mayM++;}}
   if(mv[v]==1&&!mayP&&!mayM)good=0;
   if((Ip&B(v))&&di[v]&&ni[v]+mayP<2)good=0;
  }if(!good)continue;ct[2]++;
    Eu=E;Is=Ip;EP0=Ep;fcur=F;ecur=ev;std::copy(mv,mv+28,initD);std::copy(ni,ni+28,pp);std::copy(di,di+28,nnI);
    for(int v=0;v<28;v++)for(int j=0;j<28;j++)residual[v][j]=freep[v][j];
    vector<vector<U>> bins;for(int h=0;h<(int)ev.size();h++){auto e=ev[h];bins.push_back(R[e.c][e.m][e.w]);liveP[h]=e.w;}
    gramset(F);if(certifiedNegative(30,gm8)){++negbase;continue;}bool badbin=0;for(int h=0;h<(int)ev.size();h++){vector<U> ns;for(U S:bins[h]){selected[h]=S;if(is2){bool fail=0;for(U vv=S&Ip;vv;){int i=pop(vv);if(ev[h].w?ni[i]>=1:mv[i]-ni[i]>=1)fail=1;}if(fail)continue;}if(!failfill(1<<h,ev.size()))ns.push_back(S);}bins[h].swap(ns);if(bins[h].empty())badbin=1;}if(badbin){++negfill;continue;}Eop=&bins;int cost=0;if(dfs8(0,0,ev.size(),true,cost,getenv("BUDGET8")?atoi(getenv("BUDGET8")):20000)){ct[3+pc(Ep)]++; if(getenv("TRACK8")){printf("OPEN %d %u %u %u %u %u %u",r,g[0],g[12],b1,b3,neg[0],neg[2]);for(int code:F.h)printf(" %d",code);for(int code:F.far)printf(" %d",code);printf(" cost=%d\n",cost);fflush(stdout);}}

 }
 }}
int main(int argc,char**argv){if(getenv("D8"))branchcap=atoi(getenv("D8"));FILE*cases=fopen(getenv("CASES"),"r");assert(cases);char line[1024];seed=getenv("NS")?atoi(getenv("NS")):1;stop=getenv("STOP")?atoi(getenv("STOP")):2;while(fgets(line,sizeof(line),cases))if(string(line).substr(0,6)=="LIVEN "){array<unsigned,9>z{};array<unsigned,14>key;char*p=line+6;auto rd=[&](){char*e;unsigned a=strtoul(p,&e,10);assert(e!=p);p=e;return a;};for(auto &x:key)x=rd();z[0]=rd();for(int h=0;h<8;h++)if(z[0]>>h&1)z[1+h]=rd();assert(*p=='\n');assert(seeds[key].insert(z).second);filterset.insert(key);rowset.insert(key[0]);}fclose(cases);
 FILE*f=fopen(getenv("O8F")?getenv("O8F"):"o8.frames","r");F u;while(fscanf(f,"%d",&u.h[0])==1){for(int i=1;i<4;i++)assert(fscanf(f,"%d",&u.h[i])==1);for(int &ff:u.far)assert(fscanf(f,"%d",&ff)==1);Fs[{u.h[0],u.h[2],u.far[4]}].push_back(u);}assert(!Fs.empty());int c=0;for(int i=0;i<4;i++){pos[i]=B(cor[(i+1)%4])|B(cor[(i+3)%4]);for(int j=i+1;j<4;j++)pa[c++]={i,j};}
 int id,x,y,s,r,n=0;U b1,b3;while(scanf("%d%d%d%d%d",&id,&x,&y,&s,&r)==5){for(auto &x:g)scanf("%u",&x);scanf("%u%u",&b1,&b3);++n;if(getenv("N8")&&n>atoi(getenv("N8")))break;
 THISROW=n;if(!rowset.count(n))continue;if(argc>1&&id!=atoi(argv[1]))continue;if(getenv("ROWMOD")&&n%atoi(getenv("ROWMOD"))!=atoi(getenv("ROWRES")))continue;
 for(int z=0;z<3;z++)ext[z].clear();
 for(int i=0;i<28;i++)for(int j=0;j<i;j++)freep[i][j]=freep[j][i]=2-(g[i]>>j&1)-pc(g[i]&g[j]);
 for(U a=g[24];a;){int i=pop(a);for(U b=a;b;){int j=pop(b);if((g[i]&B(j))||freep[i][j]!=1)continue;U L=B(i)|B(j);
 for(U c=g[25];c;){int q=pop(c);for(U d=c;d;){int w=pop(d);if((g[q]&B(w))||freep[q][w]!=1)continue;U K=B(q)|B(w);
 if(((L^K)&(3u<<26))||((L|K)&leaves))continue;U ns=L|K;bool ok=1;
 for(U m=ns;m;){int v=pop(m);for(U x=m;x;)if(!freep[v][pop(x)])ok=0;}
 for(int v=0;v<28;v++)if(pc(g[v]&ns)+(ns>>v&1)>2)ok=0;if(ok)ext[L&B(26)?0:L&B(27)?1:2].push_back(ns);
 }}}}
 ck(r,b1,b3);
 if(n%1000==0){fprintf(stderr,"fullO %lld negative %ld/%ld outer %lld live %lld truncated %llu\n",leaf,negbase,negfill,ex_calls,ex_live,trunc0);fprintf(stderr,"%d %d %lld %lld %lld\n",n,id,ct[0],ct[1],ct[2]);fflush(stderr);}
 }assert(tested==filterset.size());long needp=0;for(auto& kv:seeds)needp+=kv.second.size();assert(namedcount==needp);for(int j=0;j<10;j++)if(by[j])printf("DEPTH %d %ld\n",j,by[j]);printf("NAMEDP %ld\n",namedcount);printf("TAILROOT %ld\n",tested);printf("PART %ld live %ld option %ld\n",px_calls,px_live,px_cols);printf("END %d ",n);for(auto x:ct)printf(" %lld",x);printf(" cover %lld live %lld options %lld\n",ex_calls,ex_live,ex_opc);printf("negative %ld %ld\n",negbase,negfill);printf("DFS %llu leaf %llu pass %llu TIME %llu\n",visit,leaf,pass8,trunc0);}
