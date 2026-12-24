const assert=require('assert');const pc=n=>{let c=0;for(;n;n&=n-1)c++;return c};let H={},mincount=14,minmass=100,tot=0;
require('readline').createInterface({input:process.stdin}).on('line',l=>{const [id,C]=JSON.parse(l),d=C.map(pc);assert(d.length===14&&d.reduce((x,y)=>x+y,0)===28);const m=Math.max(...d),high=d.filter(v=>v>=3);H[m]=(H[m]||0)+1;mincount=Math.min(mincount,high.length);minmass=Math.min(minmass,high.reduce((x,y)=>x+y,0));tot++}).on('close',()=>{
assert.deepStrictEqual(H,{'3':23,'4':17});assert.equal(mincount,2);assert.equal(minmass,7);
const ok=[];for(let a=0;a<=41;a++)for(let b=0;a+b<=41;b++){let c=41-a-b,v=a*a+b*b+c*c-a*b-a*c-b*c;if(a+2*b+4*c<=84&&v<=49)ok.push([a,b,c,v,a+2*b+4*c])}
assert.deepStrictEqual(ok,[[16,16,9,49,84],[18,13,10,49,84]]);console.log('PASS',tot,H,mincount,minmass,ok)});
