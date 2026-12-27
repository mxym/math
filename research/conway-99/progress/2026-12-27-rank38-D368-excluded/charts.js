const fs=require('fs'),crypto=require('crypto'),assert=require('assert/strict');
const src=fs.readFileSync(process.argv[2],'utf8');assert.equal(crypto.createHash('sha256').update(src).digest('hex'),'1f2385efd91c60373c80c403a5fd2b9a122d5dac2b94c2b9e72c257278c503e2');
const prefix=src.split('const WORDS=')[0].split('\n').slice(1).join('\n');
const [boards,pop]=new Function(prefix+';return [boards,pop]')();
assert.equal(boards.length,137);
let out=[];for(let j=0;j<boards.length;j++){let t=boards[j], mm=[[[0,1],[2,3]],[[0,2],[1,3]],[[0,3],[1,2]]].filter(m=>m.every(([i,j])=>pop(t[i]&t[j])<=1 && [0,1].every(a=>!(t[i]>>a&1&&(t[i]>>(1-a)&1)&&(t[j]>>a&1))&&!(t[j]>>a&1&&(t[j]>>(1-a)&1)&&(t[i]>>a&1)))));for(let m of mm)out.push([j,t,m]);}assert.equal(out.length,180);console.log(JSON.stringify(out))