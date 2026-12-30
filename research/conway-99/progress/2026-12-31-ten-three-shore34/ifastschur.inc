// Exact Schur quadratic on 1, all named neighbor bits, four mother bits.
// Directed rounding first, exact GMP fallback in the at-most-C(k+1,2) indeterminate window.
constexpr int NP=40;struct Poly{int n=0;BI e[NP][NP],null[10][NP];ll up[NP][NP];};Poly polys[2];
void prepareP(int g){
 auto& p=polys[g];const int n=p.n=1+nVS+4,nb=iv[g].n;
 int nraw[NP][30]={};for(int j=0;j<nb;j++){
 nraw[0][j]=g?-2:7*(1+int(j>=4&&j<8));
 int h=g?(j<8?j+1:j-8+18+1):(j<4?j+1:j<8?1+nVS+j-4:j<12?1+4+j-8:1+18+j-12);
 nraw[h][j]=g?11:-63;}
 ll ur[NP][30]={};BI cross[10][NP];auto& z=XS[g];
 for(int h=0;h<n;h++){
 for(int a=0;a<nb;a++)for(int b=0;b<nb;b++)ur[h][a]+=iv[g].U[a][b]*nraw[h][b];
 for(int i=0;i<10;i++){ll u=iv[g].d*((h==0)?(g?-2:7):h==9+i?(g?11:-63):0);
 for(int a=0;a<nb;a++)u-=z.hit[i][a]*nraw[h][a];cross[i][h]=long(u);}
 }
 for(int h=0;h<n;h++)for(int k=0;k<=h;k++){ll u=(!h&&!k)?iv[g].d*(g?42:196):0;for(int b=0;b<nb;b++)u-=ur[h][b]*nraw[k][b];p.e[h][k]=long(u);}
 unsigned live=1023;
 for(auto& e:z.steps){
 live^=1u<<e.p;const auto& uu=cross[e.p];
 for(int h=0;h<n;h++)for(int k=0;k<=h;k++){BI w=e.pivot*p.e[h][k]-uu[h]*uu[k];mpz_divexact(p.e[h][k].get_mpz_t(),w.get_mpz_t(),e.prev.get_mpz_t());}
 for(unsigned q=live;q;q&=q-1){int i=__builtin_ctz(q);for(int h=0;h<n;h++){BI w=e.pivot*cross[i][h]-e.col[i]*uu[h];mpz_divexact(cross[i][h].get_mpz_t(),w.get_mpz_t(),e.prev.get_mpz_t());}}
 }
 for(int i=0;i<z.n;i++)for(int h=0;h<n;h++)p.null[i][h]=cross[z.rem[i]][h];
 BI m=1,vv,dv;for(int h=0;h<n;h++)for(int k=0;k<=h;k++){if(k<h)p.e[h][k]*=2;mpz_abs(vv.get_mpz_t(),p.e[h][k].get_mpz_t());if(vv>m)m=vv;}
 mpz_fdiv_q_2exp(dv.get_mpz_t(),m.get_mpz_t(),42);dv+=1;
 for(int h=0;h<n;h++)for(int k=0;k<=h;k++){mpz_cdiv_q(vv.get_mpz_t(),p.e[h][k].get_mpz_t(),dv.get_mpz_t());assert(vv.fits_slong_p());p.up[h][k]=vv.get_si();}}
bool Xrow(int site,int lf,uint64_t v){(void)lf;tryExact++;if(needExact){goodExact=makeEX();if(goodExact)for(int g=0;g<2;g++)prepareP(g);needExact=false;}if(!goodExact)return false;
 const B64 vec=(v<<1)|1|(B64(sites[site].M)<<(1+nVS));int a[NP],len=0;for(B64 q=vec;q;q&=q-1)a[len++]=ctz64(q);
 for(int g=0;g<2;g++){auto&p=polys[g];auto&z=XS[g];
 for(int k=0;k<z.n;k++){BI sum=0;for(int h=0;h<len;h++)sum+=p.null[k][a[h]];if(sum!=0){noExact[g]++;return false;}}
 ll hi=0;for(int h=0;h<len;h++)for(int k=0;k<=h;k++)hi+=p.up[a[h]][a[k]];if(hi<0){noExact[g]++;return false;}
 if(hi<len*(len+1)/2){BI u=0;for(int h=0;h<len;h++)for(int k=0;k<=h;k++)u+=p.e[a[h]][a[k]];if(u<0){noExact[g]++;return false;}}
 }return true;}
