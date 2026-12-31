#include "geometry.hpp"
bool generalBounds(const K&k,const vector<tuple<int,int,int>>& pts){int n=pts.size();vector<int>idx(4096,0),target={73};
 int sr=target.size();for(int u=0;u<split;u++)target.push_back(qty[u]);target.push_back(Bh);
 int leaf=target.size();for(int j=0;j<4;j++){target.push_back(10);for(int t=0;t<j;t++)target.push_back(2-(t+j)%2);}
 int sta=target.size();for(int h=0;h<26;h++){
  target.push_back(14-pc(A26[h]));for(int j=0;j<h;j++)target.push_back(2-(A26[h]>>j&1)-pc(A26[h]&A26[j]));
  for(int j=0;j<12;j++){int sum=4*nf[which[h]][j]+(j>=4&&j<8?4:2);for(int m=A26[h];m;m&=m-1)sum+=nf[which[lo(m)]][j];target.push_back(sum);}
  int t=-4*UU[h]-4;for(int m=A26[h];m;m&=m-1)t-=UU[lo(m)];target.push_back(t);
 }
 int u0=target.size(),mu=-22,nn=130-14*wish;
 for(int h=0;h<26;h++){mu-=UU[h];nn-=UU[h]*UU[h];}target.push_back(mu);target.push_back(nn);
 for(int j=0;j<12;j++){int wf=0,sm=0,uf=0;for(int h=0;h<26;h++){wf+=WU[h]*nf[which[h]][j];sm+=oddsgn[h]*nf[which[h]][j];uf+=UU[h]*nf[which[h]][j];}
  for(int u=0;u<split;u++)wf+=qty[u]*wval(u)*nf[u][j];
  assert((wf-7*sm)%2==0);target.push_back((wf-7*sm)/2-uf);
 }

 int hhFirst=target.size();for(int a=0;a<2;a++){
   target.push_back(dmiss[a]);for(int h=0;h<26;h++){int r=-10-4*HJ[a][h];for(int w=A26[h];w;w&=w-1)r-=HJ[a][lo(w)];target.push_back(r);}
 }
 int vs=vnorm,vm=-11*vq;for(int i=0;i<26;i++){vs-=vshort[i]*vshort[i];vm-=vshort[i];}target.push_back(vs);target.push_back(vm);
 for(int h=0;h<26;h++){int r=-4*vshort[h]-2*vq;for(int z=A26[h];z;z&=z-1)r-=vshort[lo(z)];target.push_back(r);}
 vector<Eq> eqs(target.size());for(int i=0;i<(int)eqs.size();i++)eqs[i].b=target[i];
 vector<int>lb(n),ub(n),ids;auto add=[&](int r,int c,int v){if(v)eqs[r].a.emplace_back(c,v);};
 for(int j=0;j<n;j++){auto [u,km,m]=pts[j];int w=km|(m<<14);int U=(wval(u)+pc(m&63)-pc(m>>6))/2,Z=nf[u][0]+nf[u][1]-U;
  int hmax=pX[m];hmax=min(hmax,u<split?qty[u]:Bh);if(pc(w)>=3)hmax=min(hmax,1);
  if(wish==6){if(abs(Z)>2)hmax=0;for(int h=0;h<26;h++)if(abs(ZZ[h])==2&&abs(Z)==2&&((ZZ[h]==Z)==(w>>h&1)))hmax=0;}
  ub[j]=hmax;add(idx[m],j,1);add(sr+min(u,split),j,1);int pos=leaf;if(u>=split){for(int h=0;h<4;h++){add(pos++,j,nf[u][h+8]<0);for(int t=0;t<h;t++)add(pos++,j,(nf[u][h+8]<0)&&(nf[u][t+8]<0));}}
  pos=sta;for(int h=0;h<26;h++){int a=w>>h&1;add(pos++,j,a);for(int t=0;t<h;t++)add(pos++,j,a*(w>>t&1));for(int f=0;f<12;f++)add(pos++,j,-a*nf[u][f]);add(pos++,j,a*U);}
  assert(pos==u0);add(pos++,j,U);add(pos++,j,U*U);for(int f=0;f<12;f++)add(pos++,j,U*nf[u][f]);
  assert(pos==hhFirst);for(int a=0;a<2;a++){int x=-pc(km&(a?906:117));add(pos++,j,x==-2);for(int h=0;h<26;h++)add(pos++,j,x*(w>>h&1));}
  int v=rv(km,m);add(pos++,j,v*v);add(pos++,j,v);for(int h=0;h<26;h++)add(pos++,j,v*(w>>h&1));
  assert(pos==(int)target.size());
 }
 bool diff;do{diff=false;for(auto &r:eqs){int mn=0,mx=0;for(auto [j,v]:r.a){mn+=v*(v<0?ub[j]:lb[j]);mx+=v*(v<0?lb[j]:ub[j]);}
  if(r.b<mn||r.b>mx)return false;
  for(auto [j,v]:r.a){int nl=lb[j],nu=ub[j];if(v>0){nu=min(nu,lb[j]+(r.b-mn)/v);nl=max(nl,ub[j]-(mx-r.b)/v);}else{nu=min(nu,lb[j]+(mx-r.b)/-v);nl=max(nl,ub[j]-(r.b-mn)/-v);}if(nl>nu)return false;if(nl!=lb[j]||nu!=ub[j]){lb[j]=nl;ub[j]=nu;diff=true;}}
 }}while(diff);
 return true;
}

int main(int argc,char**argv){getroles(argv[1]);baseG();startKcache();wish=stoi(argv[2]);K k{};int bn=0;while(cin>>k.a[0]){for(int i=1;i<14;i++)cin>>k.a[i];for(int&x:k.f)cin>>x;for(int&x:A)cin>>x;
 for(int i=0;i<12;i++){val[i]=tv(which[14+i]);k.n[i]=0;for(int j=0;j<14;j++)k.n[i]|=(k.f[j]>>i&1)<<j;}
 for(int j=0;j<12;j++)for(int i=0;i<12;i++)k.fc[i][j]=pc(k.n[i]&k.n[j]);for(int i=0;i<12;i++)for(int j=0;j<14;j++)k.cap[i][j]=2-(k.f[j]>>i&1)-pc(k.a[j]&k.n[i]);
 bn++;if(!shifts(k)||!prepReceipts(k)||!transfers(k)||!admitG(k)){cout<<"SKIP "<<bn<<endl;continue;}Iprep();epoch++;
 vector<tuple<int,int,int>> pts;int M=0;int up[4096]={};
 for(int m=0;m<4096;m++){int s=pc(m);if(s>6||s%2)continue;int limit=73,ok=true;
  for(int i=0;i<12;i++){if(pc(A[i]&m)+(m>>i&1)>2)ok=false;if(m>>i&1){for(int j=0;j<i;j++)if(m>>j&1)limit=min(limit,2-(A[i]>>j&1)-pc(A[i]&A[j])-k.fc[i][j]);}}
  if(!ok||limit<=0)continue;up[m]=limit;
  for(auto &op:candidates(k,m))for(int u:op.roles)pts.emplace_back(u,op.k,m);
 }
 for(int i=0;i<4096;i++)pX[i]=up[i];if(generalBounds(k,pts)){cout<<"LIVE "<<bn<<" "<<pts.size()<<endl;
  for(auto [u,km,m]:pts)cout<<u<<' '<<km<<' '<<m<<'\n';
 }else cout<<"CUT "<<bn<<" "<<pts.size()<<endl;
 }}
