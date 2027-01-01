// Exactly one blind home-remote negative for every common blue pair.
// Even with unrestricted contacts, root and earlier chosen rows do not change
// how many of these flags remain to be used. Remove a mask only if none
// of the triples of surviving signature masks covers the pending set.
inline bool flag_reduce(int left, Grid& g, const int* pending){
 for(int i=0;i<4;i++){
  int a[3]={},m=0,S[3]={},K[3]={},want=pending[i];
  for(int j=3*i;j<3*i+3;j++)if(left&(1<<j))a[m++]=j;
  if(!m){if(want)return false;continue;}
  for(int j=0;j<m;j++){auto& r=g[a[j]];
   for(int t=want;;t=(t-1)&want){
    for(int b:r.idx)if(r.masks[b]&keyed[a[j]].exact[t][b]){S[j]|=1<<t;break;}
    if(!t)break;
   }
   if(!S[j])return false;
  }
  for(int x=S[0];x;x&=x-1){int u=__builtin_ctz(x);
   if(m==1){if(u==want)K[0]|=1<<u;continue;}
   for(int y=S[1];y;y&=y-1){int v=__builtin_ctz(y);if(u&v)continue;
    int w=want^(u|v);if(m==2?w!=0:!(S[2]&(1<<w)))continue;
    K[0]|=1<<u;K[1]|=1<<v;if(m==3)K[2]|=1<<w;
   }
  }
  if(!K[0])return false;
  for(int j=0;j<m;j++){auto&r=g[a[j]];int c=0,n=0;
   for(auto z:r.idx){
    Word q=0;for(int x=K[j];x;x&=x-1)q|=keyed[a[j]].exact[__builtin_ctz(x)][z];
    auto z0=r.masks[z]&q;r.masks[z]=z0;if(z0){r.idx[n++]=z;c+=__builtin_popcountll(z0);}
   }
   r.idx.resize(n);r.cnt=c;if(!c)return false;
  }
 }return true;
}
