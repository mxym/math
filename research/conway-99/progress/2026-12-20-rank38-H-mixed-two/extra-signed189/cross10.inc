int fastmod(int x){return (x%7+7)%7;}int hvRaw[10000],oppbase[10000],sf[10000];U positiveOld[10000];
struct Fixed {array<unsigned short,5> id;unsigned short edges;unsigned char e,w,a2,b2,ab,L;};
struct Bucket{vector<Fixed>g[2];};unordered_map<U,Bucket> bp;vector<Fixed> now5;
struct Basis{int h[4][4]{},c[4][5]{},pv[4]{},n=0,u[5]{},nu=0;
 bool add(const int*v,int j){int z[4],b[5]={};copy(v,v+4,z);if(j>=0)b[j]=1;
 for(int l=0;l<n;l++){int f=(7-z[pv[l]])%7;for(int k=0;k<4;k++)z[k]=(z[k]+f*h[l][k])%7;for(int k=0;k<5;k++)b[k]=(b[k]+f*c[l][k])%7;}
 int k=0;while(k<4&&!z[k])k++;if(k==4){copy(b,b+5,u);nu++;return false;}int inv[7]={0,1,4,5,2,3,6};int d=inv[z[k]];for(int t=0;t<4;t++)h[n][t]=z[t]*d%7;for(int t=0;t<5;t++)c[n][t]=b[t]*d%7;pv[n++]=k;return true;}
 void project(const int*v,int*b)const{fill(b,b+5,0);int z[4];copy(v,v+4,z);for(int l=0;l<n;l++){int x=z[pv[l]];for(int k=0;k<4;k++)z[k]=(z[k]+(7-x)*h[l][k])%7;for(int k=0;k<5;k++)b[k]=(b[k]+x*c[l][k])%7;}assert(!(z[0]||z[1]||z[2]||z[3]));}
};
int edgei(int i,int j){if(i<j)swap(i,j);return i*(i-1)/2+j;}
int eg(const Fixed&v,int i,int j){return i==j?0:(v.edges>>edgei(i,j))&1;}
struct Pinfo{Basis b;int pe[5][5]{},cnt[5]{},sd[5]{},need[5]{},id[5],di[5],u[5],D[5][5]{};};
Pinfo prep(const Fixed&A){Pinfo p;for(int i=0;i<5;i++){p.id[i]=A.id[i];p.di[i]=lookup1[p.id[i]];p.b.add(h4[p.di[i]],i);}
 if(p.b.n!=4)return p;
 for(int i=0;i<5;i++){p.u[i]=p.b.u[i];for(int j=0;j<5;j++){int v=eg(A,i,j);p.pe[i][j]=v;p.cnt[i]+=v;p.D[i][j]=fastmod(F[p.di[i]][p.di[j]]-v);}p.need[i]=p.cnt[i]+oppbase[p.id[i]];}
 return p;}
struct Poss{int alpha[5]{},val[5]{},dpa[5]{},pu=0,q=0,extra[32]{},ok[5][32]{},n[5]{};};
void possibilities(const Pinfo&p,int raw,Poss&z){
 z=Poss{};int g=lookup1[raw];p.b.project(h4[g],z.alpha);for(int i=0;i<5;i++)z.val[i]=F[p.di[i]][g];
 int ban=0;for(int i=0;i<5;i++){int f=p.id[i];if(__builtin_popcountll(m[f]&m[raw])>=2||(blockedOld[f]&m[raw])||(blockedOld[raw]&m[f]))ban|=1<<i;
 int d=0;for(int j=0;j<5;j++)d+=p.D[i][j]*z.alpha[j];z.dpa[i]=d%7;z.pu+=p.u[i]*(z.val[i]-z.dpa[i]);z.q+=z.alpha[i]*(z.dpa[i]-2*z.val[i]);}
 z.pu=fastmod(z.pu);z.q=fastmod(z.q+F[g][g]);for(int l=0;l<32;l++){
 int n=__builtin_popcount(l),loc=n-oppbase[raw];if(loc<0||loc>4||(l&ban))continue;int k1=0,k2=0;U seen=0,twice=0;bool ok=true;
 for(int i=0;i<5;i++){int ci=0;for(int j=0;j<5;j++)if(l>>j&1)ci+=p.pe[i][j];
 if(ci+__builtin_popcountll(m[p.id[i]]&m[raw])>2-(l>>i&1)){ok=false;break;}
 if(!(l>>i&1))continue;k1+=p.u[i];k2+=z.alpha[i];U a=m[p.id[i]];if(a&(twice|(seen&positiveOld[raw]))){ok=false;break;}twice|=seen&a;seen|=a;
 }
 if(!ok|| (k1%7)!=z.pu || ((z.q+2*k2)%7)!=0)continue;z.ok[loc][z.n[loc]++]=l;
 }}
int pairbase[5][5];int chosen[5]{},remaining[5],multi[5];const Poss*images[5];int aAdj[5][5];int cb[5],nraw[5],ndeg[5];U visits=0,leaves=0;
bool closure(int t){
 if(t==5){for(int i=0;i<5;i++)if(remaining[i])return false;leaves++;return true;}
 const Poss&z=*images[t];for(int it=0;it<z.n[ndeg[t]];it++){int l=z.ok[ndeg[t]][it];bool ok=true;for(int j=0;j<5;j++){int n=remaining[j]-(l>>j&1);if(n<0||n>4-t)ok=false;}if(!ok)continue;
 for(int s=0;s<t&&ok;s++){int h=pairbase[s][t];for(int j=0;j<5;j++)h+=z.alpha[j]*(chosen[s]>>j&1)+images[s]->alpha[j]*(l>>j&1);if(fastmod(h)!=aAdj[s][t])ok=false;}
 if(!ok)continue;chosen[t]=l;for(int j=0;j<5;j++)remaining[j]-=l>>j&1;bool pass=closure(t+1);for(int j=0;j<5;j++)remaining[j]+=l>>j&1;if(pass)return true;
 }return false;}
int testpair(const Pinfo&p,const Fixed&b,const Poss*im){
 int ord[5]={0,1,2,3,4},deg[5]={};for(int i=0;i<5;i++){int f=b.id[i];for(int j=0;j<5;j++)deg[i]+=eg(b,i,j);if(!im[f].n[deg[i]])return 0;}
 sort(ord,ord+5,[&](int i,int j){return im[b.id[i]].n[deg[i]]<im[b.id[j]].n[deg[j]];});
 for(int i=0;i<5;i++){int x=ord[i];nraw[i]=b.id[x];images[i]=im+nraw[i];ndeg[i]=deg[x];remaining[i]=p.need[i];
 for(int j=0;j<i;j++){int y=ord[j];aAdj[j][i]=eg(b,x,y);int h=F[lookup1[nraw[i]]][lookup1[nraw[j]]];
 for(int k=0;k<5;k++)h+=images[i]->alpha[k]*(images[j]->dpa[k]-images[j]->val[k])-images[j]->alpha[k]*images[i]->val[k];pairbase[j][i]=fastmod(h);}}
 return closure(0)?2:1;}
