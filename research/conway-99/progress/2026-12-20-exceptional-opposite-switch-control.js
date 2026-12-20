// Local finite consistency check for the opposite-position switch lemma.
// Run with Node.js. Not an exhaustive search over Conway graphs.
// See 2026-12-20-exceptional-squares-endpoint.md for the argument and scope.
function audit(){
const P=[[0,1],[2,3]],R=[4,5],C=[6,7],Z=[[8,9],[10,11]],U=[],capK=[12,13],N=16;
const blank=()=>Array.from({length:N},(_,i)=>Array.from({length:N},(_,j)=>i===j?0:-1));
const add=(A,i,j,v)=>{if(A[i][j]!==-1&&A[i][j]!==v)return false; A[i][j]=A[j][i]=v;return true;};
const B=blank();for(let a=0;a<8;a++)for(let b=0;b<a;b++)add(B,a,b,0);
const link=(a,b)=>B[a][b]=B[b][a]=1;
for(let i=0;i<2;i++){link(P[i][0],P[i][1]);link(P[0][i],P[1][i]);for(let j=0;j<2;j++){link(P[i][j],R[i]);link(P[i][j],C[j]);const e=Z[i][j];for(let v=0;v<8;v++)add(B,e,v,+(v===R[i]||v===C[j]));U.push([P[i][j],R[i],C[j],e].sort((x,y)=>x-y).join(','));}}
link(4,5);link(6,7);for(let i=0;i<2;i++)for(let v=0;v<8;v++)add(B,12+i,v,+(v>=4+2*i&&v<6+2*i));
function arms(i,j,kind){let z=Z[i][j],r=R[i],c=C[j];switch(kind){case 0:return [r,[[P[i][1-j]],[r,z]]];case 1:return [c,[[P[1-i][j]],[c,z]]];case 2:return [z,[[r,z],[c,z]]];}} 
function real(A){let ep=0;for(let a=8;a<14;a++)for(let b=8;b<a;b++)if(A[a][b]===1)ep++;if(ep>1)return false;for(let a=0;a<N;a++)for(let b=0;b<a;b++){let t=0;for(let v=0;v<N;v++)t+=A[a][v]===1&&A[b][v]===1;if(t>2-(A[a][b]===1))return false;}return true;}
function force(A,w,desc){return desc.length===1?w===desc[0]:desc.every(v=>add(A,v,w,1));}
let admiss=0, other=0,examples=new Set, matrix=[];
for(let s=0;s<3;s++){matrix[s]=[];for(let t=0;t<3;t++){let [a,aa]=arms(0,0,s),[b,bb]=arms(1,1,t),cnt=0;
for(let j=0;j<N;j++)for(let k=0;k<N;k++)if(new Set([a,b,j,k]).size===4)for(let flip=0;flip<2;flip++){let v=[j,k],A=B.map(row=>row.slice());if(!(add(A,a,b,0)&&add(A,j,k,0)&&v.every(x=>add(A,a,x,1)&&add(A,b,x,1))&&v.every((x,i)=>force(A,x,aa[i])&&force(A,x,bb[i^flip]))))continue;if(!real(A))continue;cnt++;admiss++;let sig=[a,b,j,k].sort((x,y)=>x-y).join(',');examples.add(sig);if(!U.includes(sig))other++;}matrix[s][t]=cnt;}}
if(other!==0)throw Error('unexpected opposite-square witness');return {matrix,admiss,other,examples:[...examples]};}
console.log(audit());
