using Dv=vector<double>;using LL=long long;
double dp(const Dv&a,const Dv&b){double x=0;for(int i=0;i<(int)a.size();i++)x+=a[i]*b[i];return x;}
struct fitter{
 int n,N;Dv sc,z,fw,pro,mx,sums,ww;vector<LL>intw,bmx;long long YES=0;int it=0,calls=0;
 fitter():n(rhs.size()),N(group.size()),sc(n,1),z(n,0),fw(N),pro(N),mx(80),sums(80),ww(n),intw(n),bmx(80){
 for(int j=0;j<N;j++){double w=1./cnt[group[j]];for(int k=off[j];k<off[j+1];k++)sc[rows[k]]+=w*int(vals[k])*int(vals[k]);}for(auto&v:sc)v=1./sqrt(v);}
 bool exact(){for(int i=0;i<n;i++){if(!isfinite(ww[i])||abs(ww[i])>100000)return false;intw[i]=llround(1000000*ww[i]);}for(LL w:intw)if(llabs(w)>100000000000LL)return false;
 fill(bmx.begin(),bmx.end(),LLONG_MIN);for(int j=0;j<N;j++){LL a=0;for(int k=off[j];k<off[j+1];k++)a+=intw[rows[k]]*int(vals[k]);bmx[group[j]]=max(bmx[group[j]],a);}
 LL a=0;for(int i=0;i<n;i++)a+=rhs[i]*intw[i];for(LL fee:bmx){assert(fee!=LLONG_MIN);a-=fee;}if(a>0){YES=a;return true;}return false;}
 double fg(const Dv&z,Dv&grad,double tau,double lam){
 calls++;for(int i=0;i<n;i++)ww[i]=z[i]*sc[i];fill(mx.begin(),mx.end(),-1e100);
 for(int j=0;j<N;j++){double a=0;for(int k=off[j];k<off[j+1];k++)a+=ww[rows[k]]*int(vals[k]);fw[j]=a;mx[group[j]]=max(mx[group[j]],a);}
 double lhs=0;for(int i=0;i<n;i++)lhs+=rhs[i]*ww[i];for(double u:mx)lhs-=u;if(lhs>1e-5&&exact())return 0;
 fill(sums.begin(),sums.end(),0);for(int j=0;j<N;j++){double a=(fw[j]-mx[group[j]])/tau;sums[group[j]]+=(pro[j]=a < -710?0:exp(a));}
 double value=-lhs+0.5*lam*dp(z,z);for(double e:sums)value+=tau*log(e);
 for(int i=0;i<n;i++)grad[i]=-double(rhs[i]);
 for(int j=0;j<N;j++){double v=pro[j]/sums[group[j]];for(int k=off[j];k<off[j+1];k++)grad[rows[k]]+=v*int(vals[k]);}
 for(int i=0;i<n;i++)grad[i]=grad[i]*sc[i]+lam*z[i];return value;
 }
 void fit(int budget){for(double tau:{.04,.005,.0005}){double lam=tau<.001?1e-6:(tau<.01?1e-5:1e-4);Dv gr(n),nxt(n),ng(n),p;double val=fg(z,gr,tau,lam);if(YES)return;vector<Dv>S,Y;vector<double>R,al;for(int s=0;s<budget;s++){it++;p=gr;int d=S.size();al.resize(d);for(int k=d-1;k>=0;k--){al[k]=R[k]*dp(S[k],p);for(int i=0;i<n;i++)p[i]-=al[k]*Y[k][i];}if(d){double scale=1./R.back()/dp(Y.back(),Y.back());for(double&q:p)q*=scale;}
 for(int k=0;k<d;k++){double b=R[k]*dp(Y[k],p);for(int i=0;i<n;i++)p[i]+=(al[k]-b)*S[k][i];}
 for(double&e:p)e=-e;double der=dp(p,gr);if(der>=-1e-14)break;double step=(d?1.:min(1.,1./sqrt(dp(p,p))));double nv=val;bool ok=0;for(int k=0;k<24;k++){for(int i=0;i<n;i++)nxt[i]=z[i]+step*p[i];nv=fg(nxt,ng,tau,lam);if(YES)return;if(nv<=val+1e-4*step*der){ok=1;break;}step*=.5;}if(!ok)break;
 Dv dx(n),dg(n);for(int i=0;i<n;i++){dx[i]=nxt[i]-z[i];dg[i]=ng[i]-gr[i];}double den=dp(dx,dg);
 if(den>1e-12){if(d>=10){S.erase(S.begin());Y.erase(Y.begin());R.erase(R.begin());}S.push_back(move(dx));Y.push_back(move(dg));R.push_back(1/den);}z.swap(nxt);gr.swap(ng);val=nv;
 }}}
};
