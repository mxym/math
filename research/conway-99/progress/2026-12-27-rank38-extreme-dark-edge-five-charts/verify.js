const fs=require('fs'),crypto=require('crypto'),assert=require('assert/strict');
const src=fs.readFileSync(process.argv[2],'utf8');
assert.equal(crypto.createHash('sha256').update(src).digest('hex'),'1f2385efd91c60373c80c403a5fd2b9a122d5dac2b94c2b9e72c257278c503e2');
const prefix=src.split('const WORDS=')[0].split('\n').slice(1).join('\n');
const [boards,pop]=new Function(prefix+';return [boards,pop]')();
assert.equal(boards.length,137);
const sigs=[],types=[];
let count=0;
for(let id=0;id<boards.length;id++){
 const t=boards[id],mm=[[[0,1],[2,3]],[[0,2],[1,3]],[[0,3],[1,2]]].filter(m=>m.every(([i,j])=>pop(t[i]&t[j])<=1&&[0,1].every(a=>!(t[i]>>a&1&&(t[i]>>(1-a)&1)&&(t[j]>>a&1))&&!(t[j]>>a&1&&(t[j]>>(1-a)&1)&&(t[i]>>a&1)))));
 count+=mm.length;
 for(const m of mm){
  let c=x=>t[x]&3;
  if(![1,2].every(k=>m.some(([a,b])=>c(a)==k&&c(b)==k)))continue;
  assert.equal(t.filter(x=>(x&3)==3).length,1);
  const hh=t.filter(x=>(x&3)==0);assert.equal(hh.length,4);
  assert(hh.every(x=>pop(x)==2));
  for(let h=2;h<6;h++)assert.equal(hh.filter(x=>x>>h&1).length,2);
  const deg=Array.from({length:4},(_,h)=>hh.filter(x=>x>>(h+2)&1));
  types.push(new Set(hh).size==2?'2C4':'C8');
  for(const color of [1,2]){
   let A=t.filter(x=>(x&3)==color);assert.equal(A.length,6);
   let hInc=Array.from({length:4},(_,k)=>A.map((v,i)=>v>>(k+2)&1?i:-1).filter(j=>j>=0));
   assert(hInc.every(p=>p.length==2));assert.equal(new Set(hInc.map(p=>p.join())).size,4);
   let ds=A.map((v,i)=>hInc.filter(p=>p.includes(i)).length);assert.deepEqual(ds.slice().sort(),[1,1,1,1,2,2]);
   assert(hInc.every(p=>ds[p[0]]+ds[p[1]]==3));
  }
  sigs.push(id);
 }
}
assert.equal(count,180);assert.deepEqual(sigs,[45,46,102,103,104]);assert.deepEqual(types,['C8','2C4','2C4','C8','C8']);
assert.equal(Math.ceil((64*374-23096)/53),16);
for(let maj=0;maj<=4;maj++) for(let min=0;min<=6;min++){
 if(2*min+maj==6&&maj<=2)assert(min>=2);
 if(2*min+maj==5)assert(min>=1);
}
assert.equal(4*2+8,16);
console.log('PASS: 137 one-edge charts, 180 matched charts; D374 requires r16; five extreme charts '+sigs+' with H graph '+types+'; universal fourfold wing loads.');
