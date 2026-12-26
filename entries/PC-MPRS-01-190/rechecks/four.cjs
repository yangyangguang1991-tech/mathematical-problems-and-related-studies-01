"use strict";
// Run after checking the incidence matrices in check_four.py.
const fs=require("fs"), path=require("path");
const rows=JSON.parse(fs.readFileSync(path.join(__dirname,"tree43.json"),"utf8")).records;
const need=(yes,note)=>{ if(!yes) throw Error(String(note)); };
const cap=2192830, composite=new Uint8Array(cap+3), primes=[];
for(let i=2;i<=cap+2;i++)if(!composite[i]){
  primes.push(i);
  for(let j=i*i;j<=cap+2;j+=i)composite[j]=1;
}
function factor(n){
  let facts=[];
  for(const p of primes){
    if(p*p>n)break;
    if(n%p)continue;
    let e=0;
    do{e++;n/=p;}while(n%p===0);
    facts.push([p,e]);
  }
  if(n>1)facts.push([n,1]);
  return facts;
}
function jacobi(a,n){
  let value=1;
  while(a){
    while(a%2===0){
      a/=2;
      if(n%8===3||n%8===5)value=-value;
    }
    if(a%4===3&&n%4===3)value=-value;
    const b=n%a;n=a;a=b;
  }
  return n===1?value:0;
}
function local(s,p,e){
  if(p===2&&s%2===1)return false;
  let d=p===2?(s/2)**2-1:s*s-4;
  let j=0;
  while(j<e&&d%p===0){d/=p;j++;}
  if(j===e)return true;
  if(j%2)return false;
  if(p===2)return d%2**Math.min(3,e-j)===1;
  return jacobi(d%p,p)===1;
}
function direct(n){
  need(n<=1000000,["large survivor",n]);
  const traces=new Set(),sums=new Set();
  for(let x=1;x<n;x++){
    let a=n,b=x,u=0,v=1;
    while(b){const q=Math.floor(a/b);[a,b]=[b,a%b];[u,v]=[v,u-v*q];}
    if(a!==1)continue;
    const y=(u+n)%n;
    need(y>0&&x*y%n===1,"inverse");
    traces.add((x+y)%n);sums.add(x+y);
  }
  return [traces.size,sums.size];
}
const early=new Map();
function shortList(i,j){
  const k=100*i+j;
  if(!early.has(k)){
    const list=[];
    for(let s=3;s<=8192;s++)
      if((!i||local(s,2,i))&&(!j||local(s,3,j)))list.push(s);
    early.set(k,list);
  }
  return early.get(k);
}
const counted=new Set(), hits=[],full=[];
let candidates=0, tested=0, largest=0;
function inspect(n,fac){
  tested++;
  if(counted.has(n))return;
  counted.add(n);
  candidates++;
  largest=Math.max(largest,n);
  let i=0,j=0;
  for(const [p,e] of fac){
    if(p===2)i=e;
    if(p===3)j=e;
  }
  next:for(const s of shortList(i,j)){
    for(const [p,e] of fac)if(p>3&&!local(s,p,e))continue next;
    if(s*s<4*n+4)return;
    if(s>n)break;
    for(let x=1;2*x<=s;x++)if((x*(s-x)-1)%n===0)continue next;
    return;
  }
  if(n>1000000){
    look:for(let s=8193;s<=2000000;s++){
      for(const [p,e] of fac)if(!local(s,p,e))continue look;
      if(s*s<4*n+4)return;
      for(let x=1;2*x<=s;x++)if((x*(s-x)-1)%n===0)continue look;
      return;
    }
  }
  const [b,z]=direct(n);
  full.push([n,b,z]);if(z===2*b)hits.push(n);
}
let positions=0;
function inspectValue(h,P,num){
  positions++;
  const factors=factor(num);
  if(factors.length<4)return;
  const fac=[];
  for(const [p,e] of factors){
    if(p===2&&h===0)continue;
    fac.push([p,e,p===2?h:P.includes(p)?2:0]);
  }
  if(fac.length<4)return;
  const chosen=[];
  function pick(k,n,repeat){
    if(chosen.length+fac.length-k<4)return;
    if(k===fac.length){
      if(repeat&&chosen.length===4)inspect(n,chosen);
      return;
    }
    const [p,e,low]=fac[k];
    if(!low)pick(k+1,n,repeat);
    if(chosen.length===4)return;
    let m=n;
    for(let t=1;t<=e;t++){
      m*=p;
      if(p===2&&h!==7&&t>h+1)break;
      if(t<low)continue;
      chosen.push([p,t]);pick(k+1,m,repeat||t>1);chosen.pop();
    }
  }
  pick(0,1,false);
}
// Every candidate must be divisible by M. The progression sieve uses a
// single factor of M, followed by a test of the full mandatory divisor.
const terminal=new Map();
let maxS=0, traces=0;
for(const {h,P,s:values} of rows){
  const M=2**h*P.reduce((t,p)=>t*p*p,1);
  const L=Math.max(2**h,...P.map(p=>p*p));
  for(const s of values){
    maxS=Math.max(s,maxS);traces++;
    need(s<=cap&&Number.isSafeInteger(s)&&s>=3,"trace");
    if(P.length+Number(h>0)===3){
      const odd=new Set();
      for(const z of [s-2,s+2])for(const [p,e] of factor(z)){
        if(p!==2&&e%2&&!odd.delete(p))odd.add(p);
      }
      for(const p of odd){
        const Q=[...P,p].sort((a,b)=>a-b);
        terminal.set([h,...Q].join(","),[h,Q]);
      }
    }
    if(s*s<4*M+4)continue;
    for(let b=1;b<=L&&2*b<=s;b++){
      if((b*(s-b)-1)%L)continue;
      for(let x=b;2*x<=s;x+=L){
        const num=x*(s-x)-1;
        if(num%M===0)inspectValue(h,P,num);
      }
    }
  }
}
// If the last unknown prime divides a listed square class and occurs
// repeatedly, the support is fixed. A new locally admissible trace gives
// a bound even when none of the listed traces applies at that prime.
let lastS=0;
for(const [h,P] of terminal.values()){
  let s=3;
  while(s<=cap){
    if((!h||local(s,2,h===7?100:h+1))&&P.every(p=>local(s,p,100)))break;
    s++;
  }
  need(s<=cap,"terminal bound");
  lastS=Math.max(lastS,s);
  const bound=Math.floor(s*s/4)-1;
  let M=2**h,large=false;
  for(const p of P){
    if(M>Math.floor(bound/(p*p))){large=true;break;}
    M*=p*p;
  }
  if(large)continue;
  for(let x=1;2*x<=s;x++){
    const num=x*(s-x)-1;
    if(num%M===0)inspectValue(h,P,num);
  }
}
full.sort((a,b)=>a[0]-b[0]);hits.sort((a,b)=>a-b);
console.log(JSON.stringify({nodes:rows.length,traces,maxS,terminals:terminal.size,
  lastS,positions,tested,candidates,largest,fullChecks:full.length,hits,
  attained:full.filter(([n,b,z])=>2*b===z)},null,2));
