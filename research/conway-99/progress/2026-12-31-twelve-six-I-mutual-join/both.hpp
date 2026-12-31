#include<gmpxx.h>
struct Proj {
 int r=0,dg=196,bas=7,pen=-63,maxr=44;
 struct Pnt{vector<int> x;vector<mpz_class> z;mpz_class dia;};
 vector<Pnt> pts;vector<vector<mpz_class>> res;vector<vector<unsigned char>> ok;
 mpz_class dd;vector<int>ix;vector<vector<mpz_class>>inv;
 bool init(const vector<vector<int>>&g){
  int n=g.size();vector<vector<mpq_class>> m(n,vector<mpq_class>(n));vector<int>remain(n);iota(remain.begin(),remain.end(),0);
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)m[i][j]=g[i][j]; ix.clear();
  for(int k=0;k<n;k++){int p=k;while(p<n&&m[p][p]==0)p++;if(p==n)break;swap(m[k],m[p]);for(auto &row:m)swap(row[k],row[p]);swap(remain[k],remain[p]);if(m[k][k]<0)return false;ix.push_back(remain[k]);
   for(int i=k+1;i<n;i++)if(m[i][k]!=0){mpq_class v=m[i][k]/m[k][k];for(int j=k+1;j<n;j++)m[i][j]-=v*m[k][j];}
  }r=ix.size();m.assign(r,vector<mpq_class>(2*r));for(int i=0;i<r;i++){for(int j=0;j<r;j++)m[i][j]=g[ix[i]][ix[j]];m[i][i+r]=1;}
  for(int i=0;i<r;i++){mpq_class p=m[i][i];assert(p>0);for(int j=i;j<r*2;j++)m[i][j]/=p;for(int k=0;k<r;k++)if(k!=i&&m[k][i]!=0){mpq_class z=m[k][i];for(int j=i;j<r*2;j++)m[k][j]-=z*m[i][j];}}
  dd=1;for(auto &v:m)for(int j=r;j<2*r;j++)mpz_lcm(dd.get_mpz_t(),dd.get_mpz_t(),v[j].get_den().get_mpz_t());
  inv.assign(r,vector<mpz_class>(r));for(int i=0;i<r;i++)for(int j=0;j<r;j++) inv[i][j]=(dd/m[i][r+j].get_den())*m[i][r+j].get_num();
  pts.clear();return true;
 }
 bool add(const vector<int>&v){
  Pnt p;for(int i:ix)p.x.push_back(v[i]);p.z.assign(r,mpz_class(0));for(int i=0;i<r;i++)for(int k=0;k<r;k++)p.z[i]+=inv[i][k]*p.x[k];
  p.dia=dg*dd;for(int i=0;i<r;i++)p.dia-=p.x[i]*p.z[i];if(p.dia<0)return false;pts.push_back(p);return true;
 }
 void build(){int n=pts.size();res.assign(n,vector<mpz_class>(n));ok.assign(n,vector<unsigned char>(n));for(int i=0;i<n;i++){
   for(int j=0;j<=i;j++){mpz_class x=bas*dd;for(int k=0;k<r;k++)x-=pts[i].x[k]*pts[j].z[k];res[i][j]=res[j][i]=x;
    mpz_class y=x+pen*dd;mpz_class d=pts[i].dia*pts[j].dia;
    ok[i][j]=ok[j][i]=(x*x<=d)+2*(y*y<=d);
   }
 }}
 bool psd(int n,const int *role,const int *ix,const u *nbr){
  if(n<3)return true;mpz_class H[16][16];for(int i=0;i<n;i++){H[i][i]=pts[ix[i]].dia;for(int j=0;j<i;j++)H[i][j]=H[j][i]=res[ix[i]][ix[j]]+(int(nbr[role[i]]>>role[j]&1)*pen)*dd;}
  mpz_class last=1;int r0=0;for(int k=0;k<n;k++){int p=-1;for(int h=k;h<n;h++)if(H[h][h]<0)return false;else if(H[h][h]>0&&p<0)p=h;
   if(p<0){for(int i=k;i<n;i++)for(int j=k;j<i;j++)if(H[i][j]!=0)return false;return true;}
   if(p!=k){for(int i=0;i<n;i++)swap(H[p][i],H[k][i]);for(int i=0;i<n;i++)swap(H[i][p],H[i][k]);}mpz_class d=H[k][k];if(maxr-r<++r0)return false;
   for(int i=k+1;i<n;i++)for(int j=i;j<n;j++){H[i][j]=H[i][j]*d-H[k][i]*H[k][j];if(k)mpz_divexact(H[i][j].get_mpz_t(),H[i][j].get_mpz_t(),last.get_mpz_t());H[j][i]=H[i][j];}last=d;
  }return true;
 }
};
