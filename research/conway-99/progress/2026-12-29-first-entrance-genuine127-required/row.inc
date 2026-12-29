struct Rule {B p,n;int val;};
struct Rowtest{
 vector<Rule> rules;Force&F;int calls=0;int y;
 Rowtest(Force&F0,int v,const B*ps,const B*ns,const B o[4][2]):F(F0),y(v){
 B may=F.may[y],yes=F.yes[y];
 auto add=[&](B p,B n,int val){val-=pc(p&yes)-pc(n&yes);B un=may&~yes;p&=un;n&=un;if(p||n||val)rules.push_back({p,n,val});};
 add(F.all,0,14);for(int h=0;h<99;h++)if(F.yes[h]==F.may[h])add(F.yes[h],0,h==y?14:2-int(bool(yes&one(h))));
 for(int k=0;k<4;k++)for(int z=0;z<2;z++){B p=z?o[k][0]:ps[k],n=z?o[k][1]:ns[k];add(n,p,(z?2:4)+4*(int(bool(p&one(y)))-int(bool(n&one(y)))));}
 }
 bool dfs(B free,B sel){if(++calls>250)return true; // resource cap means UNRESOLVED, never exclusion
 B orig,d=0;int br0=0;
 do{orig=free;int best=9999;for(auto c:rules){B p=c.p&free,n=c.n&free;int dval=c.val-(pc(sel&c.p)-pc(sel&c.n));int lo=-pc(n),hi=pc(p);
 if(dval<lo||dval>hi)return false;if(dval==lo||dval==hi){sel|=dval==lo?n:p;free&=~(p|n);}
 else{int a=dval-lo,b=hi-dval,nv=a+b,sc=min(a,b)*8+nv;if(sc<best){best=sc;d=p|n;br0=(dval-lo>dval-hi);}}
 }
 }while(orig!=free);
 if(!free){B total=sel|F.yes[y];for(int h=0;h<99;h++)if(h!=y){int t=2-int(bool(total&one(h)));if(pc(total&F.yes[h])>t||pc(total&F.may[h])<t)return false;}return true;}
 if(!d)d=free;B v=d&(-d);free^=v;
 // Prefer completing the sparse row; the two cases cover both truth values.
 return dfs(free,sel)||dfs(free,sel|v);
 }
 bool run(){return dfs(F.may[y]&~F.yes[y],0);}
};
