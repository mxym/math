// Enforce optional arc consistency on small pairs. A value is removed only
// when the other variable has no remaining compatible value.
bool short_arcs(int left,Grid& cur,const Domains& d,const int* pending){
 if(pop(left)>10)return true;
 bool change=false;
 for(int a=0;a<12;a++)if(left>>a&1)for(int b=0;b<12;b++)if(a!=b&&(left>>b&1)){
    auto&A=cur[a];auto&B=cur[b];if(A.cnt*B.cnt>720||B.cnt>24||A.cnt<1)continue;
    bool paired=a/3==b/3&&pop(left&(7<<(3*(a/3))))==2;
    int n=0,c=0;
    for(int group:A.idx){Word w=A.masks[group],surv=0;
      for(Word x=w;x;x&=x-1){
       int ix=group*64+__builtin_ctzll(x);U row=d[a][ix];int want=pending[a/3]^(int)(row>>84);
       auto&table=arcs[a][ix][b].rows;bool hit=false;
       for(int g:B.idx){
         Word q=B.masks[g];if(paired)q&=keyed[b].exact[want][g];
         if(!table.empty()){if(q&table[g]){hit=true;break;}continue;}
         for(;q;q&=q-1){int iy=g*64+__builtin_ctzll(q);if(compatible(a,b,row,d[b][iy])){hit=true;break;}}
         if(hit)break;
       }
       if(hit)surv|=x&-x;
      }
      A.masks[group]=surv;if(surv){A.idx[n++]=group;c+=__builtin_popcountll(surv);}
    }
    A.idx.resize(n);if(c!=A.cnt){A.cnt=c;change=true;if(!c)return false;}
 }
 return !change||flag_reduce(left,cur,pending);
}
