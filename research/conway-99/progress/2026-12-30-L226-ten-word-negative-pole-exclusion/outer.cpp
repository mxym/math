#include "common.hpp"
struct Exact{vector<int>d=vector<int>(0),free,xx,lo;vector<vector<int>> per,col;vector<int>state;int mk(int v){if(v<0)throw 1;d.push_back(v);return d.size()-1;}
 void add(vector<int> rs){sort(rs.begin(),rs.end());assert(unique(rs.begin(),rs.end())==rs.end());col.push_back(rs);}
 bool propagate(vector<int>*lr){
  per.resize(d.size());for(int j=0;j<(int)col.size();j++)for(int i:col[j])per[i].push_back(j);
  state.assign(col.size(),-1);vector<int>cnt(d.size());for(int i=0;i<d.size();i++)cnt[i]=per[i].size();
  vector<int>queue,sch;vector<char> sched(col.size()),inq(d.size());auto post=[&](int j){if(!sched[j]){sched[j]=1;sch.push_back(j);}};
  auto agenda=[&](int i){if(!inq[i]){inq[i]=1;queue.push_back(i);}};
  auto force=[&](int j,int val)->bool{if(state[j]!=-1)return state[j]==val;state[j]=val;
   for(int i:col[j]){d[i]-=val;cnt[i]--;if(d[i]<0||cnt[i]<d[i])return false;agenda(i);}return true;};
  for(int i=0;i<(int)d.size();i++)agenda(i);
  for(;;){
   while(queue.size()){int i=queue.back();queue.pop_back();inq[i]=0;if(d[i]<0||d[i]>cnt[i])return false;if(cnt[i]&&(!d[i]||d[i]==cnt[i])){int v=!!d[i];for(int j:per[i])if(state[j]<0&&!force(j,v))return false;}}
   for(int axis=0;axis<2;axis++){
    auto& groups=lr[axis];int num=groups.size(),m=d.size();
    vector<int>tab(num*m),deg(num),mn(m),mx(m);
    for(int a=0;a<num;a++){int k=groups[a];if(!d[k])continue;assert(d[k]==1);deg[a]=cnt[k];int off=a*m;
     for(int j:per[k])if(state[j]<0){for(int i:col[j])tab[off+i]++;}
     for(int i=0;i<m;i++)if(tab[off+i]){mx[i]++;mn[i]+=tab[off+i]==deg[a];}}
    for(int i=0;i<m;i++)if(d[i]>mx[i]||d[i]<mn[i])return false;
    for(int a=0;a<num;a++){int k=groups[a];if(!d[k])continue;int off=a*m;
      vector<int>need,zero;
      for(int i=0;i<m;i++){int b=tab[off+i];if(!b||b==deg[a])continue;if(d[i]==mx[i])need.push_back(i);if(d[i]==mn[i])zero.push_back(i);}
      if(need.empty()&&zero.empty())continue;
      for(int j:per[k])if(state[j]<0){bool bad=0;for(int i:need)if(!binary_search(col[j].begin(),col[j].end(),i)){bad=1;break;}if(!bad)for(int i:zero)if(binary_search(col[j].begin(),col[j].end(),i)){bad=1;break;}if(bad)post(j);}
    }
   }
   if(sch.empty())break;for(int j:sch){if(!force(j,0))return false;sched[j]=0;}sch.clear();
  }
  free=cnt;return true;
 }

};

long branch_nodes=0,deep=0;
bool possible(Exact&X, vector<int>*lr,int depth,int budget){
 ++branch_nodes;deep=max(deep,long(depth));if(!X.propagate(lr))return false;if(!budget)return true;
 int best=-1,deg=100000,j0=-1;for(int i=0;i<(int)X.d.size();i++)if(X.d[i]==1&&X.free[i]>=2&&X.free[i]<deg){deg=X.free[i];best=i;}
 if(best<0)return true;
 // pick the lexicographically first available option of that rarest unmet row; branch on its binary value.
 for(int j:X.per[best])if(X.state[j]<0){j0=j;break;}assert(j0>=0);
 for(int a:{0,1}){Exact Y;Y.d=X.d;for(int j=0;j<X.col.size();j++)if(X.state[j]<0&&j!=j0)Y.col.push_back(X.col[j]);
  if(a)for(int i:X.col[j0])--Y.d[i];
  if(possible(Y,lr,depth+1,budget-1))return true;}
 return false;
}


using R=array<int,2>;
bool price=false,meta=false;FILE* rec=nullptr;vector<vector<int>> bank;vector<int> offsets;
long tests=0,open0=0,cols=0,cert=0,minGap=INT_MAX;
bool ext(int hub){
 U sm=1023,hu=B(hub)|1,br=0;int tau[18]{};for(int i=0;i<18;i++){tau[i]=cnt(a[i]&sm)/2;if(tau[i]==1)br|=B(i);}
 auto dbr=[&](int i){return 10+6*(i<10)-tau[i]-2*cnt(a[i]&hu);};
 Exact X;vector<int> lr[2];int deg[18],dgI[18],dgB[18],nf[18][4],pn[18][18]{};
 for(int i=0;i<18;i++){deg[i]=X.mk(14-cnt(a[i]));dgI[i]=X.mk(depI(i)-cnt(a[i]&leaf));dgB[i]=X.mk(dbr(i)-cnt(a[i]&br));for(int h=0;h<4;h++)nf[i][h]=X.mk(quota(i,h)-cnt(a[i]&neg[h]));for(int j=0;j<i;j++)pn[i][j]=pn[j][i]=X.mk(2-int(a[i]>>j&1)-cnt(a[i]&a[j]));}
 map<R,int>roles;
 for(int k=0;k<4;k++){for(int h=0;h<4;h++)if(o[k][h])roles[{k,1<<h}]=o[k][h];if(ic[k])roles[{k,15^(1<<((k+2)%4))}]=ic[k];}
 int fr=51;for(int j=0;j<10;j++)if(c[j]==-1)--fr;for(int j=0;j<6;j++)if(ff[j]){roles[{-1,fids[j]}]=ff[j];fr-=ff[j];}
 roles[{-1,0}]=fr;
 struct Opt{int c,m,row;};vector<Opt> spec;
 for(auto [r,n]:roles)spec.push_back({r[0],r[1],X.mk(n)});
 vector<array<int,3>>descr;map<U,int>slots;int blank=81;for(int i=0;i<10;i++)for(int j=0;j<i;j++)if(int n=X.d[pn[i][j]]){slots[B(i)|B(j)]=n;blank-=n;}slots[0]=blank;
 for(auto [L,num]:slots){vector<vector<int>>options;
  for(auto [r,mask,rr]:spec){int w=(r>=0)-cnt(mask),np=cnt(L&pos),di=4+2*w+np-cnt(L)/2-!!(L&1),db=10-!!L-2*cnt(L&hu);if(di<0||db<0)continue;
   for(int leaves=0;leaves<16;leaves++){if(leaves&&w!=0)continue;if(r>=0&&leaves){if(cnt(leaves)!=1)continue;int el=__builtin_ctz(leaves),er=(el+1)%4;
     if(el==r||er==r||mask!=B((r+el)%2?el:er))continue;}
    U v=L|(leaves<<14)|(r<0?0u:B(10+r));if(cnt(v&leaf)>di||cnt(v&~leaf)>14-di||cnt(v&br)>db||cnt(v&~br)>14-db)continue;
    bool ok=1;for(int i=0;i<18;i++)if(cnt(v&a[i])+int(v>>i&1)>2)ok=false;
    for(int h=0;h<4;h++){int d=4*(1-(mask>>h&1))+cnt(v&bp[h]);if(cnt(v&neg[h])>d||cnt(v&~neg[h])>14-d||(mask>>h&1)&&(r<0||r==h)&&(v&neg[h]))ok=0;
     if(mask>>h&1)for(U it=L;it;){int j=pop(it);if(iso(j,h))ok=0;}}
    if(!ok)continue;vector<int>col{rr};for(U q=v;q;){int i=pop(q);col.push_back(deg[i]);if(w==-2)col.push_back(dgI[i]);if(L)col.push_back(dgB[i]);for(int h=0;h<4;h++)if(mask>>h&1)col.push_back(nf[i][h]);for(U y=q;y;)col.push_back(pn[i][pop(y)]);}
    for(int i:col)if(!X.d[i])ok=0;if(ok){options.push_back(col);if(meta)descr.push_back({int(v),r,mask});}
   }
  }
  if(options.empty()&&num)return false;if(price||meta){if(num){int bin=X.mk(num);for(auto q:options){q.push_back(bin);X.add(q);}}}else for(int i=0;i<num;i++){int bin=X.mk(1);lr[0].push_back(bin);lr[1].push_back(bin);for(auto q:options){q.push_back(bin);X.add(q);}}
 }
 cols+=X.col.size();if(meta){assert(descr.size()==X.col.size());printf("B %zu %zu\n",X.d.size(),X.col.size());for(int d:X.d)printf("%d ",d);puts("");int ix=0;for(auto &v:X.col){auto [sm,r,mask]=descr[ix++];printf("%d %d %d ",sm,r,mask);int h=99;for(int i:v)h=min(h,X.d[i]);printf("%d ",h);for(int i:v)printf("%d ",i);puts("");}return false;}if(!price)return possible(X,lr,0,0);
 int ix,id,ref,nz;assert(fscanf(rec,"%d%d%d%d",&ix,&id,&ref,&nz)==4 && ix==tests-1);
 if(id==-1){assert(ref==0 && nz==-1);return true;}assert(ref>0 && id>=0 && id<=bank.size());const int m=X.d.size();
 if(nz>=0){assert(id==bank.size());vector<int> y(m);int prev=-1;for(int i=0;i<nz;i++){int j,c;assert(fscanf(rec,"%d%d",&j,&c)==2 && j>prev && j<m && c && abs(c)<=1048576);prev=j;y[j]=c;}bank.push_back(y);}else assert(id<bank.size());
 auto &y=bank.at(id);assert(y.size()==m);long long gap=0;for(int i=0;i<m;i++){assert(X.d[i]>=0 && X.d[i]<=99);gap+=(long long)y[i]*X.d[i];}for(auto &v:X.col){int ub=99,sy=0;for(int i:v){ub=min(ub,X.d[i]);sy+=y[i];}gap-=(long long)ub*max(0,sy);}
 assert(gap==ref);minGap=min<int>(minGap,gap);cert++;return false;
}
int main(int argc,char**argv){meta=argc==2 && string(argv[1])=="META";price=argc==2&&!meta;if(price){rec=fopen(argv[1],"r");assert(rec);}
 vector<array<int,46>> data;FILE*f=fopen("pole.rows","r");assert(f);array<int,46>row;
 while(fscanf(f,"%d",&row[0])==1){for(int i=1;i<46;i++)assert(fscanf(f,"%d",&row[i])==1);data.push_back(row);}fclose(f);
 int y;U S,gr[10];while(scanf("%d%d%u",&bi,&y,&S)==3){for(unsigned &u:gr)scanf("%u",&u);auto r=data.at(bi-1);int at=0;for(int i=0;i<10;i++){c[i]=r[at++];m[i]=r[at++];}for(int i=0;i<4;i++){ic[i]=r[at++];for(int&n:o[i])n=r[at++];}for(int&n:ff)n=r[at++];assert(at==46);
 fill(a,a+18,0);pos=0;for(int h=0;h<4;h++){neg[h]=leaf|B(10+(h+2)%4);bp[h]=B(10+(h+1)%4)|B(10+(h+3)%4);edge(10+h,10+(h+1)%4);edge(10+h,14+h);edge(10+(h+1)%4,14+h);}
 for(int i=0;i<10;i++){a[i]|=gr[i];if(c[i]>=0)edge(i,10+c[i]);if(!m[i])pos|=B(i);for(int h=0;h<4;h++)if(m[i]>>h&1)neg[h]|=B(i);}
 bool yes=0;tests++;try{yes=ext(y);}catch(int){}if(yes){++open0;printf("%d %d %u",bi,y,S);for(auto u:gr)printf(" %u",u);puts("");}
 }if(price){assert(cert+open0==tests);int x;assert(fscanf(rec,"%d",&x)==EOF);fprintf(stderr,"PRICES %ld bank %zu minimum %d\n",cert,bank.size(),minGap);}
fprintf(stderr,"COVER %ld open %ld column %ld\n",tests,open0,cols);}
