#include "prop.hpp"
M rd(){string s;cin>>s;auto p=s.find(':');return M(stoull(s.substr(0,p),nullptr,16))<<64 | stoull(s.substr(p+1),nullptr,16);}
int ix,nf,mid,fr,root,tip,ns,sets[50],z[6],wing[6],drk[3],mode;M I,RR;board cur;int outn[4];bool mom=false;
bool viable(){for(M u=I;u;u&=u-1){int a=first(u);for(M v=I&((bit(a))-1);v;v&=v-1){int b=first(v);M c=cur.lo[a]&cur.lo[b];int k=pop(c),e=!!(cur.lo[a]&bit(b));if(k>2-e)return false;if(k>=2-e){M needa=cur.lo[b]&~c,needb=cur.lo[a]&~c;if((needa&(~cur.hi[a]))!=needa){/* extension check weaker here */}}}}
 return true;}
bool force(int a,M row,M pat){if((row&~cur.hi[a])||((pat&~row)&cur.lo[a]))return false;for(M u=pat;u;u&=u-1){int v=first(u);if(row&bit(v))cur.lo[v]|=bit(a);else cur.hi[v]&=~bit(a);}cur.lo[a]|=row;cur.hi[a]&=~(pat&~row);return true;}
int ar[6];bool perm6(const int a[6]){return true;}
int main(int argc,char**argv){bool dump=argc>1;while(cin>>ix>>n>>fr>>mid>>nf>>ns){root=fr;tip=fr?5:3;F.clear();I=0;for(int i=0;i<ns;i++){cin>>sets[i];I|=bit(sets[i]);}
 for(int j=0;j<nf;j++){W w;cin>>w.q>>w.cost;w.po=rd();w.ne=rd();w.roots=j<4?(j%2?34:9):0;for(int i=0;i<99;i++)w.f[i]=!!(w.po&bit(i))-!!(w.ne&bit(i));F.push_back(w);}
 board initial;for(int i=0;i<99;i++){initial.lo[i]=rd();initial.hi[i]=rd();}cur=initial;RR=initial.lo[root];bool ok=true;for(int i=0;i<7;i++){int a,b;cin>>a>>b;ok&=force(a,bit(b),RR&~bit(a));ok&=force(b,bit(a),RR&~bit(b));}
 if(!ok)abort();initial=cur;M NN=F[fr].ne,PP=F[fr].po,Wing=NN&~RR&initial.lo[tip],Dark=NN&~(RR|Wing),Zero=RR&~(NN|PP);if(pop(Wing)!=6||pop(Dark)!=3||pop(Zero)!=6)abort();auto fill=[](int*b,M x){while(x){*b++=first(x);x&=x-1;}};fill(z,Zero);fill(wing,Wing);fill(drk,Dark);memset(outn,0,sizeof outn);int wi[6]={0,1,2,3,4,5};
 do{cur=initial;bool ok=true;for(int i=0;i<6&&ok;i++)ok=force(wing[i],bit(tip)|bit(z[wi[i]]),RR);if(!ok||!viable())continue;outn[0]++;board wings=cur;int di[6]={0,1,2,3,4,5};
  do {if(di[0]>di[1]||di[2]>di[3]||di[4]>di[5])continue;cur=wings;bool ok=true;for(int i=0;i<3&&ok;i++)ok=force(drk[i],bit(z[di[2*i]])|bit(z[di[2*i+1]]),RR);if(!ok||!viable())continue;outn[1]++;for(M y=I;y;y&=y-1){int j=first(y);if((cur.lo[j]&I)!=(cur.hi[j]&I))abort();}
   board b=cur;if(prop(b))continue;outn[2]++;if(dump){cout<<ix<<" "<<n*100<<" F";for(int jj=0;jj<F.size();jj++){if(jj)cout<<" F";W w=F[jj];cout<<" "<<w.q<<" "<<w.cost<<" ";pr(w.po);cout<<" ";pr(w.ne);}cout<<" A";for(int i=0;i<99;i++){cout<<" ";pr(b.lo[i]);cout<<" ";pr(b.hi[i]);}cout<<" Info "<<fr<<" "<<mid<<" "<<outn[2]<<endl;}
  }while(next_permutation(di,di+6));}while(next_permutation(wi,wi+6));cerr<<ix<<" "<<fr<<" "<<mid<<" "<<outn[0]<<" "<<outn[1]<<" "<<outn[2]<<endl;}}
