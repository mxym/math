'use strict';
const assert=require('node:assert/strict');let best=Infinity,at=[],near={};for(let D=0;D<=2277;D++){let s=16*D-2079, b=Math.max(0,2*s,s+9);if(D===130)b=Math.max(b,12);let price=14894+26*(259-D)+2*b;if(D>=128&&D<=132)near[D]=[b,price];if(price<best){best=price;at=[D]}else if(price===best)at.push(D)}
assert.equal(best,18272);assert.deepEqual(at,[130]);assert.deepEqual(near,{128:[0,18300],129:[0,18274],130:[12,18272],131:[34,18290],132:[66,18328]});
let e=[];for(let d=0;d<=6;d++)e.push(d+(16-2*d));assert.equal(Math.min(...e),10);
console.log('PASS',best,at,near,'four low sites need at least',Math.min(...e),'distinct empty nonedges');