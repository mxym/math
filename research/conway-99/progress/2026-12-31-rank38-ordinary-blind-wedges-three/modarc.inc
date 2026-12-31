int modarc(vector<U>(&D)[74],const V& used,const Schur&sh,int form){
 // If residual rank <= 1 all remaining columns have coordinates in rank-r subspace
 // or in one additional lane.  form=1 or 3 are the two possible 1D norm forms mod7.
 struct Kind {U m,zero;unsigned char u[41]={};int t=0,sm=0;};
 vector<Kind> opts[74];
 for(int j:used){for(U m:D[j]){Kind a;a.m=m;a.zero=0;for(int i=0;i<41;i++)if(pc(K[i]&m)==2-int(m>>i&1))a.zero|=1ull<<i;
 for(int k=0;k<sh.r;k++){int f=0;for(int l=0;l<sh.r;l++)f+=(m>>sh.ii[l]&1?6:1)*sh.v[k][sh.r+l];a.u[sh.ii[k]]=f%7;a.sm+=f%7;}
 int b=a.sm;each(m,[&](int s){b-=2*a.u[s];});
 for(int t=0;t<(sh.r==38?1:7);t++)if((b+form*t*t)%7==0){a.t=t;opts[j].push_back(a);}
 }if(opts[j].empty())return 0;}
 auto dot=[&](const Kind&x,const Kind&y){int b=x.sm+form*x.t*y.t;
 each(y.m,[&](int i){b-=2*x.u[i];});return (b+840)%7;};
 for(int it=0;it<25;it++){
 bool ch=false;for(int u:used){vector<Kind> keep;for(auto &x:opts[u]){
 U need2=0;for(int k=0;k<41;k++)if(2-int(x.m>>k&1)-pc(K[k]&x.m)==2)need2|=1ull<<k;
 U any=0,mult=0;int deg=0,dlo=0;bool ok=true;
 for(int v:used)if(u!=v){bool c0=0,c1=0;U cov=0;for(auto&y:opts[v]){int b=dot(x,y),s=pc(x.m&y.m);
 if(b==1&&s<=2)c0=1;if(b==6&&s<=1&&!(x.zero&y.m)&&!(y.zero&x.m)){c1=1;cov|=y.m;}}
 if(!c0&&!c1){ok=false;break;}dlo+=!c0;deg+=c1;mult|=any&cov;any|=cov;}
 if(ok&&dlo<=14-pc(x.m)&&deg>=14-pc(x.m)&&!(need2&~mult)&&!(((1ull<<41)-1)&~(x.zero|any)))keep.push_back(x);}
 if(keep.empty())return 0;if(keep.size()!=opts[u].size())ch=1;opts[u].swap(keep);}
 if(!ch)break;}
 return 1;
}

