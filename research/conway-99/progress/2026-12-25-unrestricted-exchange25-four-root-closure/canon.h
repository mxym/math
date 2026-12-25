using Key=array<int,7>;
map<array<U,16>,vector<array<int,16>>> aut0;
Key canon(const Core&B){
 array<U,16> K;for(int i=0;i<16;i++)K[i]=B.a[i]&65535;
 if(!aut0.count(K)){
  auto&out=aut0[K];int base[8]={53,77,83,106,154,166,169,212};map<int,int> cols;
  for(int c=0;c<8;c++){int v=0;for(int i=0;i<8;i++)v|=(base[i]>>c&1)<<i;cols[v]=c;}
  array<int,8> p={0,1,2,3,4,5,6,7};
  do{array<int,16> m;copy(p.begin(),p.end(),m.begin());bool ok=1;
   for(int c=0;c<8;c++){int v=0;for(int i=0;i<8;i++)v|=(K[i]>>(8+c)&1)<<p[i];auto it=cols.find(v);if(it==cols.end()){ok=0;break;}m[8+c]=8+it->second;}
   if(ok)out.push_back(m);
  }while(next_permutation(p.begin(),p.end()));
  assert(!out.empty());
 }
 Key best;best.fill(1000000);
 for(const auto&m:aut0[K]){
  auto tr=[&](U z){int v=0;for(int i=0;i<16;i++)if(z>>i&1)v|=1<<m[i];return v;};
  Key pre;pre[0]=tr(B.pr[0]);if(pre[0]>best[0])continue;pre[1]=tr(B.pr[1]);if(pre[0]==best[0]&&pre[1]>best[1])continue;
  int f[4];for(int i=0;i<4;i++)f[i]=tr(B.a[16+i]);array<int,4> p={0,1,2,3};
  do{bool ordered=1;for(int i=1;i<4;i++)if(f[p[i-1]]>f[p[i]])ordered=0;if(!ordered)continue;
   for(int i=0;i<4;i++)pre[2+i]=f[p[i]];
   int e=0,k=0;for(int j=0;j<4;j++)for(int i=0;i<j;i++,k++)e|=(B.a[16+p[i]]>>(16+p[j])&1)<<k;pre[6]=e;
   best=min(best,pre);
  }while(next_permutation(p.begin(),p.end()));
 }
 return best;
}
