// Simultaneous exact residual Gram bounds, with arbitrary integer projected anchors.
struct Qrow{array<long long,48> coeff;long long diag;};
vector<Qrow> qr[2];
long long dv1(const Bproj&P,const Qrow &q,const FF&f){
 __int128 w=0;for(int j=0;j<P.nn;j++)w+=(__int128)q.coeff[j]*(P.J+P.L*int(f.v>>j&1));
 int d[]={f.ei,f.bb,f.plain};
 for(int k=0;k<3;k++)w+=(__int128)q.coeff[P.nn+k]*(P.C*(k==0)+P.J*pn[k]+P.L*d[k]);
 assert(w>=LLONG_MIN&&w<=LLONG_MAX);return (long long)w;
}
void projrow(const Bproj &P,const FF&f,Qrow &q){
 vector<int> b;for(int j=0;j<P.nn;j++)b.push_back(P.J+P.L*int(f.v>>j&1));
 int d[]={f.ei,f.bb,f.plain};for(int k=0;k<3;k++)b.push_back(P.C*(k==0)+P.J*pn[k]+P.L*d[k]);
 for(int j=0;j<P.t;j++){__int128 x=0;for(int i=0;i<P.t;i++)x+=(__int128)b[i]*P.N[i][j];
 assert(x>=LLONG_MIN&&x<=LLONG_MAX);q.coeff[j]=(long long)x;}
 q.diag=P.D*P.D*(P.C+P.J)-dv1(P,q,f);assert(q.diag>=0);
}
int bothGram(int i,int j,int a){
 for(int k=0;k<2&&a;k++){auto &P=smallproj[k];auto &u=qr[k][i],&v=qr[k][j];long long q0=P.D*P.D*P.J-dv1(P,u,fine[j]);
 for(int l=0;l<2;l++)if(a>>l&1){__int128 t=q0+l*P.D*P.D*P.L;if(t*t>(__int128)u.diag*v.diag)a^=1<<l;}
 }return a;
}
