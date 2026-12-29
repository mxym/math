struct Opt {
 W w,block;Z b[2],v[2][35],diag[2];
};
bool compatible(const Opt &a,const Opt &b,int e){
 W common=a.w&b.w;int k=pc(common);if(k>2)return false;if(k==2){
 int i=__builtin_ctzll(common),j=__builtin_ctzll(common&(common-1));if(R[i][j]<2||e)return false;}
 if(e&&(a.w&b.block || b.w&a.block))return false;
 for(int m=0;m<2;m++){auto&s=spForms[m];if(!s.scale)continue;
 Z h=a.b[m];for(W q=b.w;q;q&=q-1)h+=a.v[m][__builtin_ctzll(q)];
 Z u=s.scale*(m?(e?-8:1):(e?9:-2))-h;
 if(ZH(u)*u>ZH(a.diag[m])*b.diag[m])return false;
 }
 return true;
}
bool step2(){
 map<W,vector<Opt>> pool;W ALL=(1ull<<35)-1;
 for(W w:ext){Opt o={};o.w=w;for(int i=0;i<35;i++)if(pc(adj[i]&w)==2-(w>>i&1))o.block|=1ull<<i;
 for(int m=0;m<2;m++){auto&s=spForms[m];o.b[m]=s.cn;for(int j=0;j<35;j++)o.v[m][j]=s.hq[j];
 for(W p=w;p;p&=p-1){int i=__builtin_ctzll(p);o.b[m]+=s.hq[i];for(int j=0;j<35;j++)o.v[m][j]+=s.H[i][j];}
 Z h=o.b[m];for(W p=w;p;p&=p-1)h+=o.v[m][__builtin_ctzll(p)];
 o.diag[m]=s.scale*(m?28:42)-h;if(o.diag[m]<0){cerr<<"diag mismatch\n";exit(10);}
 }
 pool[w&adj[2]].push_back(o);
 }
 if(pool.size()!=64)return false;
 for(int it=0;it<4;it++){
 bool ch=false;for(auto &[l,pp]:pool){int z=0;
 for(auto&o:pp){
 W m=o.w;int deglo=0,deghi=0;int lo[35]={},hi[35]={};bool skip=0;
 for(auto&[q,gg]:pool)if(l!=q){
  bool may0=false,may1=false;W req=ALL,av=0;
  for(auto &b:gg){if(!may0&&compatible(o,b,0))may0=true;
  if(compatible(o,b,1)){may1=true;req&=b.w;av|=b.w;}}
  if(!may0&&!may1){skip=1;break;}
  if(may1){deghi++;for(W w=av;w;w&=w-1)hi[__builtin_ctzll(w)]++;}
  if(!may0){deglo++;for(W w=req;w;w&=w-1)lo[__builtin_ctzll(w)]++;}
 }
 if(skip||deglo>14-pc(m)||14-pc(m)>deghi){ch=true;continue;}
 for(int j=0;j<35;j++){int s=2-(m>>j&1)-pc(m&adj[j]);if(lo[j]>s||s>hi[j]){skip=true;break;}}
 if(skip){ch=true;continue;}pp[z++]=o;
 }pp.resize(z);if(!z)return false;
 }
 if(!ch)break;
 }
 ext.clear();for(auto&q:pool)for(auto&o:q.second)ext.push_back(o.w);return true;
}
