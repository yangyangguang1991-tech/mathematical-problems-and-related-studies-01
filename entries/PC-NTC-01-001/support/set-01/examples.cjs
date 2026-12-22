"use strict";
const assert = require("node:assert/strict");
const models = {
    3: [
        [[0,0,0],[1,0,0],[2,1,1],[2,2,1],[2,2,2],[0,1,0],[0,2,1],[0,0,1]],
        [[0,0,0],[1,0,0],[1,1,0],[1,2,1],[1,2,2],[2,2,1],[0,1,0],[0,1,1],[0,0,1]],
        [[0,0,0],[1,0,0],[1,2,2],[1,0,1],[2,1,2],[0,1,0],[0,1,1],[0,0,1],[0,0,2]],
        [[0,0,0],[1,0,0],[1,1,0],[1,0,1],[2,2,0],[2,2,2],[2,0,2],[0,1,0],[0,0,1]],
    ],
    5: [
        [[0,0],[1,0],[1,1],[3,4],[4,3],[4,4],[0,1],[0,3]],
        [[0,0],[1,0],[1,1],[1,2],[2,1],[3,2],[4,1],[4,4],[0,1]],
        [[0,0],[1,0],[2,0],[2,1],[2,3],[3,1],[3,4],[0,1],[0,2]],
        [[0,0],[1,0],[1,3],[3,2],[4,0],[4,3],[0,1],[0,2],[0,4]],
        [[0,0],[1,0],[1,4],[3,1],[4,0],[4,3],[4,4],[0,1],[0,3]],
        [[0,0],[1,0],[1,2],[1,4],[3,3],[4,1],[4,3],[0,1],[0,2]],
    ],
    7: [
        [[0,0],[1,0],[1,2],[1,3],[0,1],[0,2],[0,4]],
        [[0,0],[1,0],[1,5],[2,4],[2,5],[2,6],[3,6],[6,6],[0,1]],
    ],
    11: [
        [[0,0],[1,0],[2,9],[3,8],[3,9],[4,7],[5,7],[9,2],[0,1]],
    ],
};
function field(p,d) {
    const q=p**d, base=q/p;
    function coeffs(x) {
        const a=[];
        for(let i=0;i<d;i++){a.push(x%p);x=Math.floor(x/p);}
        return a;
    }
    function addRaw(a,b) {
        let r=0, pow=1;
        for(let i=0;i<d;i++){
            r+=(a%p+b%p)%p*pow;
            a=Math.floor(a/p); b=Math.floor(b/p); pow*=p;
        }
        return r;
    }
    const log=new Int32Array(q), exp=new Int32Array(2*(q-1));
    let relation=null;
    // x^d is the vector "candidate"; if x visits all nonzero vectors, this
    // quotient of F_p[X] is a field and x is a primitive generator.
    outer:for(let candidate=1;candidate<q;candidate++) {
        if(candidate%p===0)continue;
        log.fill(-1); let x=1;
        const red=Array(p).fill(0);
        for(let j=1;j<p;j++)red[j]=addRaw(red[j-1],candidate);
        for(let e=0;e<q-1;e++){
            if(log[x]>=0||x===0)continue outer;
            log[x]=e; exp[e]=x; exp[e+q-1]=x;
            x=addRaw((x%base)*p,red[Math.floor(x/base)]);
        }
        if(x===1){relation=coeffs(candidate);break;}
    }
    assert(relation);
    const neg=Int32Array.from({length:q},(_,a)=>coeffs(a).reduce((s,c,i)=>s+(p-c)%p*p**i,0));
    const addTable=q<=2500?new Uint16Array(q*q):null;
    if(addTable)for(let a=0;a<q;a++)for(let b=0;b<q;b++) addTable[a*q+b]=addRaw(a,b);
    const add=addTable?(a,b)=>addTable[a*q+b]:addRaw;
    const mul=(a,b)=>a===0||b===0?0:exp[log[a]+log[b]];
    const div=(a,b)=>{assert(b!==0);return a===0?0:exp[log[a]-log[b]+q-1];};
    const frob=a=>a===0?0:exp[(log[a]*p)%(q-1)];
    return {p,d,q,relation,add,neg,mul,div,frob};
}
function pairs(k) {
    const ps=[], edges=[];
    for(let i=0;i<k;i++)for(let j=i;j<k;j++)ps.push([i,j]);
    for(let a=0;a<ps.length;a++)for(let b=0;b<a;b++) {
        if(ps[a].every(i=>!ps[b].includes(i)))edges.push([a,b]);
    }
    return {ps,edges};
}
function solveModel(F,model,genericOnly,stopAtWitness=true) {
    const {p,d,q,add,neg,mul,div,frob}=F;
    const k=model.length,rank=model[0].length;
    const {ps,edges}=pairs(k);
    const needed=Math.floor((k-1)*(k-2)/8)+1;
    const counts=new Uint16Array(q);
    let inputs=0,witness=null;
    function evaluate(z,w) {
        inputs++;
        const E=model.map(([a,b,c])=>add(add(a,mul(b,z)),mul(c??0,w)));
        assert.equal(new Set(E).size,k);
        const sums=ps.map(([i,j])=>add(E[i],E[j]));
        const prods=ps.map(([i,j])=>mul(E[i],E[j]));
        const touched=[];
        for(const [i,j] of edges){
            const den=add(sums[i],neg[sums[j]]);
            if(den===0)continue;
            const t=div(add(prods[j],neg[prods[i]]),den);
            if(!counts[t])touched.push(t);
            counts[t]++;
        }
        for(const t of touched){
            if(counts[t]<needed)continue;
            const a=E.map(u=>add(u,t));
            if(a.includes(0))continue;
            const P=new Set(),Q=new Set();
            for(const x of a)for(const y of a){P.add(mul(x,y));Q.add(div(x,y));}
            if(P.size>Q.size){
                const S=new Set(),D=new Set();
                for(const x of a)for(const y of a){S.add(add(x,y));D.add(add(x,neg[y]));}
                assert(S.size>D.size);
                witness??={z,w,t,a,sizes:[S.size,D.size,P.size,Q.size]};
                break;
            }
        }
        for(const t of touched)counts[t]=0;
        return witness!==null&&stopAtWitness;
    }
    if(genericOnly) {assert.equal(rank,2);evaluate(p,0);return{inputs,witness};}
    const seen=new Uint8Array(q);
    for(let z=p;z<q;z++) {
        if(seen[z])continue;
        let conjugate=z, degree=0;
        do {seen[conjugate]=1;degree++;conjugate=frob(conjugate);}while(conjugate!==z);
        if(rank===2) {
            if(degree===d&&evaluate(z,0))break;
        } else {
            const span=new Set();
            for(let i=0;i<p;i++)for(let j=0;j<p;j++)span.add(add(i,mul(j,z)));
            for(let w=0;w<q;w++)if(!span.has(w) && evaluate(z,w))return{inputs,witness};
        }
    }
    return{inputs,witness};
}
if(require.main===module){
    const saved=[];
    const quick=process.argv.includes("--quick");
    for(const [p,e] of [[17,[0,1,2,3,5,6,14]],[19,[0,1,2,3,8,10,13]]]){
        const f=field(p,1),gaps=[];
        for(let t=0;t<p;t++){
            const a=e.map(x=>(x+t)%p);
            if(a.includes(0))continue;
            const P=new Set(),Q=new Set();
            for(const x of a)for(const y of a){P.add(f.mul(x,y));Q.add(f.div(x,y));}
            gaps.push(P.size-Q.size);
        }
        assert(Math.max(...gaps)<=0);
        const record={p,d:1,k:7,model:e,inputs:gaps.length,maxGap:Math.max(...gaps)};
        saved.push(record);console.log(JSON.stringify(record));
    }
    const successful=new Set(["5/2/1","5/2/2","5/2/3","5/2/4","3/3/2","3/4/0","3/4/1"]);
    for(const p of [5,7,11,3]){
        for(const d of p===3?(quick?[3,4,5]:[3,4,5,6,7]):[2,3,4]){
            const F=field(p,d);
            for(const [i,m] of models[p].entries()){
                if(p===3&&d===6&&m.length===9)continue; // F27 already provides a witness.
                const {inputs,witness}=solveModel(F,m,p!==3&&d===4);
                assert.equal(witness!==null,successful.has([p,d,i].join("/")));
                const record={p,d,relation:F.relation,model:i,k:m.length,inputs,witness};
                saved.push(record);console.log(JSON.stringify(record));
            }
        }
    }
    if(process.argv[2]&&process.argv[2]!=="--quick")require("node:fs").writeFileSync(process.argv[2],JSON.stringify(saved,null,2)+"\n");
}
module.exports={models,field,solveModel};
