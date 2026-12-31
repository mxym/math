using Q=__int128;using L64=long long;
struct CopyR{
 U m,zero;int cf[35];long long H[35],sumcf=0,scale=10000,norm,energy;
 // R_m=scale*v_m - sum cf_i*v_i with an INTEGER vector. Approximate fit only selects valid witnesses.
 bool prepare(const RG&g,U raw){
 m=raw;zero=0;double c[35];for(int i=0;i<35;i++){c[i]=g.base[i];each(m,[&](int j){c[i]+=g.delta*g.v[i][j];});}
 double M=0;for(double d:c)M=max(M,abs(d));if(!(M<1e7))scale=0;else if(M>40)scale=long(400000/M);
 for(int i=0;i<35;i++){cf[i]=scale?llround(scale*c[i]):0;assert(abs(cf[i])<=400001);sumcf+=cf[i];}
 long long sr=0;for(int i=0;i<35;i++){int h=g.off+g.delta*int(m>>i&1);sr+=h*cf[i];H[i]=scale*h;
 for(int j=0;j<35;j++)H[i]-=1LL*g.k[i][j]*cf[j];if(2-int(m>>i&1)==pc(K[i]&m))zero|=1ull<<i;}
 norm=scale*(scale*g.diag-sr);for(int i=0;i<35;i++)norm-=cf[i]*H[i];
 if(norm<0)return false;
 Q e=Q(g.delta<0?63:77)*norm;for(int i=0;i<35;i++)e-=Q(H[i])*H[i];
 long long self=scale*g.diag-sr;e-=Q(self)*self;
 if(e<0)return false;
 assert(e<LLONG_MAX);energy=(long long)e;return true;
 }
 // Conditional q = <R_m,v_w>, known once the edge bit is chosen.
 long long q0(const RG&g,const CopyR&w)const{long long v=g.off*(scale-sumcf);each(w.m,[&](int i){v-=g.delta*cf[i];});return v;}
 long long cross(const CopyR&w,long long fee)const{long long c=w.scale*fee;for(int i=0;i<35;i++)c-=H[i]*w.cf[i];return c;}
};
