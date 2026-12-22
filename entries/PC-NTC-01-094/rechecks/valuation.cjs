"use strict";
const assert = require("node:assert/strict");
const fs = require("node:fs");
const body=fs.readFileSync(require("node:path").join(__dirname, "denominators.py"),"utf8");
const n=16000000, m=250000;
// At most 16,000,000 squared, every product in power() is an exact integer below 2^53.
// The large certificates and rounded bounds use BigInt.
const divisor=new Uint32Array(n+1);
for (let p=2;p<=n;p++) if (!divisor[p]) {
    for (let k=p;k<=n;k+=p) divisor[k]=p;
}
const prime=p=>p>1 && p<=n && divisor[p]===p;
function modpow(a,d,p) {
    let b=1n;
    for (;d;d>>=1n) {if (d&1n) b=b*a%p; a=a*a%p;}
    return b;
}
function gcd(a,b) {while (b) [a,b]=[b,a%b];return a;}
const certs=new Set();
function certify(block) {
    for (const row of block.trim().split("\n")) {
        const [p,a,...qs]=row.trim().split(/\s+/).map(BigInt);
        assert.equal(modpow(a,p-1n,p),1n);
        let cofactor=p-1n;
        for (const q of qs) {
            assert(prime(Number(q)) || certs.has(q));
            assert.equal(cofactor%q,0n);
            assert.equal(gcd(modpow(a,(p-1n)/q,p)-1n,p),1n);
            while (cofactor%q===0n) cofactor/=q;
        }
        assert(((p-1n)/cofactor)**2n>p);
        certs.add(p);
    }
}
certify(body.split('records = """')[1].split('"""')[0]);
const extra=body.split('branch_records = """')[1].split('"""')[0];
const tested=new Set(), L=new Set([3,5,7]);
const narrow=d=>[3,5,7].some(t=>d%t===0);
const bounded=4000000;
function power(d,p) {
    let b=1,a=2;
    for (;d;d>>>=1) {if (d&1) b=b*a%p; a=a*a%p;}
    return b;
}
for (let e=3;e<1549;e+=2) if(prime(e)){
    let good=false;
    for(let p=2*e+1;p<=bounded;p+=2*e) if(prime(p)&&narrow(p-1)&&power(4*e,p)===1){good=true;break;}
    if(!good) good=Array.from(certs).some(p=>gcd(p-1n,105n)>1n&&modpow(2n,BigInt(4*e),p)===1n);
    assert(good);
    tested.add(e);
}
for(const [e,p] of [[1549,1592062201],[1553,19846184569]]){
    for(let j=2;j*j<=p;j++) assert(p%j!==0);
    assert(prime(e) && p>3 && modpow(2n,BigInt(e),BigInt(p))===BigInt(p-1));
    assert(narrow(p-1)&&modpow(2n,BigInt(4*e),BigInt(p))===1n);
    tested.add(e);
}
function expand(S,F,jmax) {
    for (const t of S) for(let j=1;j<=jmax;j++) {
        const b=2**j,q=b*t+1;
        if(prime(q)&&power(b,q)!==1) {F.add(t);break;}
    }
}
expand(tested,L,3);
function tagged(x,F) {
    while(x>1){if(F.has(divisor[x]))return true;x/=divisor[x];}
    return false;
}
const rows=new Map();
for(let p=3119;p<=n;p+=2) if(prime(p)){
    let u=p-1;
    while(u>1 && divisor[u]>=1559){
        const e=divisor[u];while(u%e===0)u/=e;
        if(e>m) continue;
        if(power(32*e,p)!==1) continue;
        if(!rows.has(e))rows.set(e,[]);
        rows.get(e).push(p);
        if(e<=100000 && p<=bounded && power(4*e,p)===1 && tagged(p-1,L))tested.add(e);
    }
}
assert.equal(tested.size,4644);expand(tested,L,3);assert.equal(L.size,1466);
certify(extra);
const pairs=body.split("more = {")[1].split("}")[0].trim().split("\n");
for(const r of pairs){
    const [e,p]=r.trim().replace(",","").split(": ").map(BigInt);
    assert(certs.has(p)&&prime(Number(e))&&!tested.has(Number(e)));
    assert.equal(modpow(2n,4n*e,p),1n);
    assert([...L].some(t=>(p-1n)%BigInt(t)===0n));
    tested.add(Number(e));
}
const unit=1000000000000n;
const trial=[];
for(let d=2;d*d<=65536*m+1;d++) if(prime(d))trial.push(d);
function indexWitness(q) {
    if(q<=n)return prime(q);
    assert(q<=65536*m+1);
    for(const d of trial) {
        if(d*d>q)return true;
        if(q%d===0)return false;
    }
    return true;
}
let numerator=0n, denominator=1n;
for(let s=2;s<=5;s++){
    const S=new Set(tested),F=new Set([3,5,7]);
    let old=0;
    while(old!==S.size){
        old=S.size;
        for(const t of S) if(!F.has(t)) {
            for(let j=1;j<=[0,0,3,5,8,16][s];j++) {
                if(indexWitness((2**j)*t+1)) {F.add(t);break;}
            }
        }
        for(const [e,ps] of rows)if(!S.has(e)){
            if(ps.some(p=>power(e*2**s,p)===1 && (tagged(p-1,F) || (s<5&&(p-1)%(2**(2**s))===0))))S.add(e);
        }
    }
    let lo=3;
    while(S.has(lo)||!prime(lo))lo+=2;
    let a=unit, b=1n<<BigInt(s+1);
    for(const t of S){a*=BigInt(t-1); b*=BigInt(t);}
    const bound=(a+b-1n)/b;
    console.log(s,S.size,F.size,lo,1+lo*(2**s),String(bound));
    numerator=numerator*b+denominator*a;
    denominator*=b;
}
const total=(numerator+denominator-1n)/denominator;
assert.equal(total,24128898749n);
console.log(String(total));
