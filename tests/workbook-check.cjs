// Run with Node.js 18 or later from a trusted copy of this repository.
// Test only the calculation from the checked-in HTML, without opening the UI.
'use strict';
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');
const assert=require('node:assert/strict');
const html=fs.readFileSync(path.join(__dirname,'..','examples','workbook-check.html'),'utf8');
const code=html.match(/<script id="calculation">([\s\S]*?)<\/script>/);
assert(code);
const calculate=vm.runInNewContext(code[1]+'\ncalculate',Object.create(null),{timeout:1000});
const inventory=['record-1\taccepted\taccepted','record-2\taccepted\taccepted','record-3\taccepted\trejected'].join('\n');
const rows=[
 'Manual\trecord-1\t1\t0\t0\t0\t20','Manual\trecord-2\t1\t0\t0\t0\t20','Manual\trecord-3\t1\t0\t0\t0\t20',
 'AI\trecord-1\t1\t0.1\t0\t0\t10','AI\trecord-1\t2\t0.1\t0\t0\t15','AI\trecord-2\t1\t0.1\t0\t0\t15','AI\trecord-3\t1\t0.1\t0\t0\t5'
].join('\n');
const retry='AI\trecord-1\t3\t5\t0\t0\t0';
const run=(i=inventory,a=rows,r='24',s='24')=>JSON.parse(JSON.stringify(calculate(i,a,r,s)));
const add=(v,n=14,a=rows)=>a+'\n'.repeat(n-13)+v;
let cases=0;
function check(value,want){assert.deepEqual(value,want);cases++}
function reject(inputs,pattern){assert.throws(()=>run(...inputs),pattern);cases++}
check(run(),{size:3,counts:[3,4],accepted:[3,2],total:['24.00','18.40'],unit:['8.00','9.20']});
check(run(inventory,add(retry)).unit,['8.00','11.70']);
check(run(inventory,add(retry,36)).unit,['8.00','11.70']);
for(const pos of [37,100,101,200])reject([inventory,add(retry,pos)],new RegExp('Attempts row '+pos+' is outside'));
reject([inventory+'\n'.repeat(8)+'extra\taccepted\taccepted'],/Results row 17/);
reject([inventory,add(retry.replace('record-1','record-99'))],/Attempts row 14 B/);
for(const key of ['record-1*','*ecord-1','record-?','~abc','>1','1 ','+A1','=2+2','<p>','']){
 reject([inventory,add(retry.replace('record-1',key))],/Attempts row 14 B/);
}
reject([inventory,add(retry.replace('record-1','RECORD-1'))],/match one result ID exactly/);
reject([inventory,add(retry.replace('\t3\t','\t1\t'))],/repeats an attempt ID/);
reject([inventory.replace('record-3','RECORD-1')],/repeats a result ID/);
reject([inventory.replace('accepted','pending')],/pending/);
reject([inventory.replace('accepted','OK')],/final outcome/);
reject([inventory,rows.replace('Manual','manual')],/Manual or AI/);
reject([inventory,rows.split('\n').slice(0,-1).join('\n')],/Results row 9 needs a matching AI/);
reject([''],/Results/);
reject([inventory,''],/Attempts/);
reject([inventory,rows+'\nwrong,columns'],/tab-separated/);
reject([inventory,rows.replace('0.1','')],/row 10 D/);
reject([inventory,rows+' '.repeat(200000)],/too long/);
for(const bad of ['-1','',' ','1,200','1e2','1.1234567','NaN','Infinity','1000000000']){
 reject([inventory,rows,'24',bad],/hourly rate/);
 reject([inventory,add(retry.replace('\t5\t','\t'+bad+'\t'))],/row 14 D/);
}
check(run(inventory.replaceAll('accepted','error')).unit,['n.a.','n.a.']);
check(run(inventory,rows,'0','0').unit,['0.00','0.20']);
check(run(inventory,rows.replaceAll('\n','\r\n')).unit,['8.00','9.20']);
check(run(inventory,add(retry.replace('\t3\t','\t01\t'))).unit,['8.00','11.70']);
check(run(inventory,add(retry.replace('\t5\t','\t0.01\t'))).unit,['8.00','9.21']);
check(run(inventory,add(retry.replace('\t5\t','\t0.009999\t'))).unit,['8.00','9.20']);
check(run(inventory.replaceAll('record-','مورد-'),rows.replaceAll('record-','مورد-')).total,['24.00','18.40']);
const full=Array.from({length:10},(_,i)=>'id'+i);
check(run(full.map(s=>s+'\taccepted\taccepted').join('\n'),full.flatMap(s=>[
 'Manual\t'+s+'\t1\t1\t0\t0\t5','AI\t'+s+'\t1\t0.3\t0.25\t0\t5','AI\t'+s+'\t2\t0.15\t0\t0.3\t10'
]).join('\n')).unit,['3.00','7.00']);
// The 19 manual fees straddle both break-even amounts, in cents.
for(const cents of [0,100,200,300,359,360,361,400,500,600,700,800,900,1000,1100,1109,1110,1111,1200]){
 const fee=(cents/100).toFixed(2);
 const manual=rows.replace('\t0\t0\t0\t20','\t0\t'+fee+'\t0\t20');
 const rate=(Math.round((2400+cents)/3)/100).toFixed(2);
 check(run(inventory,manual).unit,[rate,'9.20']);
 check(run(inventory,add(retry,14,manual)).unit,[rate,'11.70']);
 reject([inventory,add(retry.replace('record-1','record-1*'),14,manual)],/row 14 B/);
}
console.log(cases+' workbook companion checks passed.');
