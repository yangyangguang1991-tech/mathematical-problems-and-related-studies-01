"use strict";
// Independent check for c_6. Use node bound_reverse.cjs [qLimit] [m] [scale].
// Read prime q first and factor (q-1)/2, reversing the forward product construction.
const limit=Number(process.argv[2] || 100000000);
const m=Number(process.argv[3] || 15);
const scale=BigInt(process.argv[4] || "100000000000000000000");
if (!Number.isSafeInteger(limit) || limit<12 || limit>1000000000 ||
    !Number.isSafeInteger(m) || m<1 || m>18 || scale<1n) throw Error("Invalid parameter");
const oddComposite=new Uint8Array(Math.floor((limit+1)/2));
oddComposite[0]=1;
for (let p=3; p*p<=limit; p+=2) {
  if (oddComposite[(p-1)/2]) continue;
  for (let k=(p*p-1)/2; k<oddComposite.length; k+=p) oddComposite[k]=1;
}
function prime(n) {
  return n===2 || (n>=3 && n<=limit && n%2===1 && !oddComposite[(n-1)/2]);
}
const anchors=[];
for (let p=5; 2*p+1<=limit && anchors.length<m; p+=2) {
  if (prime(p) && !prime(2*p+1)) anchors.push(p);
}
if (anchors.length!==m) throw Error("Too few anchors.");
const count=2**m;
const badMasks=new Set();
const causeToPrime=new Map();
const lower=0, upper=1;
const common=[scale,scale];
function keep(interval, s) {
  const num=BigInt(s-2), den=num+1n;
  interval[lower]=(interval[lower]*num)/den;
  interval[upper]=(interval[upper]*num+den-1n)/den;
}
let sg=0;
for (let t=5; t<oddComposite.length; t+=2) {
  // q=2*t+1 runs through candidate primes congruent to 3 mod 4.
  if (oddComposite[t] || t%3===0) continue;
  if (prime(t)) {
    keep(common,t);
    sg++;
    continue;
  }
  let mask=0,s=t;
  for (let j=0; j<anchors.length; ++j) {
    const r=anchors[j];
    if (s<r) break;
    if (s%r!==0) continue;
    s/=r;
    if (s%r===0) {s=0; break;}  // not square-free on the anchors
    mask |= 1<<j;
  }
  if (!mask || !s) continue;
  if (s===1) {
    badMasks.add(mask);
    continue;
  }
  if (!prime(s) || prime(2*s+1)) continue; // composite or already covered by common
  if (!causeToPrime.has(mask)) causeToPrime.set(mask,[]);
  causeToPrime.get(mask).push(s);
}
let viable=0,updates=0;
const terms=[0n,0n];
const div=4n*anchors.reduce((n,r)=>n*BigInt(r-1),1n);
const witness=new Uint32Array(Math.floor(limit/(4*anchors[0]))+2);
outer: for (let A=0; A<count; ++A) {
  for (const removed of badMasks) if ((A&removed)===removed) continue outer;
  viable++;
  let coefficient=1n;
  for (let j=0;j<anchors.length;j++) if ((A&(1<<j))===0) coefficient*=BigInt(anchors[j]-2);
  const excluded=[];
  for (const [cause,primes] of causeToPrime) {
    if ((A&cause)!==cause) continue;
    for (const s of primes) {
      const slot=(s-1)/2;
      if (witness[slot]===A+1) continue;
      witness[slot]=A+1;
      excluded.push(s);
    }
  }
  excluded.sort((a,b)=>a-b);
  const interval=common.slice();
  for (const s of excluded) keep(interval,s);
  updates+=excluded.length;
  terms[lower]+=interval[lower]*coefficient;
  terms[upper]+=interval[upper]*coefficient;
}
const result = {
  q_max:limit,m,anchors,scale,sg,viable,updates,
  numerator:terms[upper],denominator:scale*div,
  upper_scaled:(terms[upper]+div-1n)/div,
  lower_scaled_finite_product_only:terms[lower]/div,
  independent_cause_masks: causeToPrime.size,independent_bad_masks:badMasks.size
};
console.log(JSON.stringify(result,(_,v)=>typeof v==="bigint" ? v.toString() : v,2));
