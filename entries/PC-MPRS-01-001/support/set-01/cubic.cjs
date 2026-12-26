"use strict";
const {models}=require("./examples.cjs");
const assert=require("node:assert/strict");
const p3=[1,3,9,27,81,243,729,2187,6561,19683,59049];
const powers=Array.from({length:4},(_,d)=>{
    const l=[];for(let j=0;j<=d;j++)for(let k=0;k<=d-j;k++) l.push([d-j-k,j,k]);
    return l;
});
const decode=(s,k)=>Array.from({length:k},(_,i)=>Math.floor(s/p3[i])%3);
const encode=v=>v.reduce((s,a,i)=>s+p3[i]*a,0);
const normalize=v=>{const leading=v.find(x=>x);return leading===2?v.map(x=>2*x%3):v;};
const proj=v=>encode(normalize(v));
const add=(a,b,scale=1)=>a.map((x,i)=>(x+scale*b[i])%3);
const prodIndices={};
for(const [d,e] of [[1,1],[2,1]]){
    prodIndices[d+"_"+e]=powers[d].map(u=>powers[e].map(v=>powers[d+e].findIndex(w=>u.every((c,i)=>w[i]===c+v[i]))));
}
function mul(x,y,d,e){
    const dest=Array(powers[d+e].length).fill(0),idx=prodIndices[d+"_"+e];
    for(let i=0;i<x.length;i++)if(x[i])for(let j=0;j<y.length;j++)if(y[j])
        dest[idx[i][j]]=(dest[idx[i][j]]+x[i]*y[j])%3;
    return dest;
}
const lines=[],conics=[];
for(let i=1;i<27;i++)if(proj(decode(i,3))===i)lines.push(decode(i,3));
for(let i=1;i<729;i++)if(proj(decode(i,6))===i)conics.push(decode(i,6));
const reducibleConics=new Set();
for(const l of lines)for(const m of lines)reducibleConics.add(proj(mul(l,m,1,1)));
const tag=new Int32Array(59049);
for(let i=1;i<59049;i++)tag[i]=i;
for(const l of lines)for(const h of conics) {
    const c=proj(h),cubic=proj(mul(h,l,2,1));
    tag[cubic]=reducibleConics.has(c)?-1:60000+c;
}
const basis=Array.from({length:59049},(_,i)=>decode(i,10));
const combine=(x,y,c)=>proj(add(basis[x],basis[y],c));
function review(model,index) {
    const k=model.length,K=k*(k+1)/2, needed=Math.floor((k-1)*(k-2)/8)+1;
    const ps=[],edges=[],roots=[];
    // powers[1] is [a,c,b], whereas Herrmann lists [a,b,c].
    const e=model.map(([a,b,c])=>[a,c,b]);
    for(let i=0;i<k;i++)for(let j=i;j<k;j++)
        ps.push({ij:[i,j],s:add(e[i],e[j]),n:mul(e[i],e[j],1,1)});
    const determinant=(r,s)=>add(mul(r.n,s.l,2,1),mul(s.n,r.l,2,1),2);
    for(let i=0;i<ps.length;i++)for(let j=0;j<i;j++){
        const left=ps[i],right=ps[j];
        if(left.ij.some(v=>right.ij.includes(v)))continue;
        const l=add(left.s,right.s,2),n=add(right.n,left.n,2);
        if(!l.some(v=>v))continue;
        const candidate={l,n};
        let r=roots.find(x=>determinant(x,candidate).every(c=>c===0));
        if(!r){r={l,n,edges:[],zero:[]};roots.push(r);}
        const [u,v]=left.ij,[w,x]=right.ij;
        r.edges.push({prod:[i,j],quot:[[k*u+w,k*x+v],[k*u+x,k*w+v],[k*v+w,k*x+u],[k*v+x,k*w+u]]});
        edges.push([i,j]);
    }
    function sizes(rootList){
        const pos=Array.from({length:K},(_,i)=>i),quo=Array.from({length:k*k},(_,i)=>i);
        for(let i=0;i<k;i++)quo[k*i+i]=0;
        let np=K,nq=k*(k-1)+1;
        function join(a,u,v){while(a[u]!==u)u=a[u];while(a[v]!==v)v=a[v];if(u===v)return 0;a[u]=v;return 1;}
        for(const r of rootList)for(const c of r.edges){
            np-=join(pos,...c.prod);for(const [u,v]of c.quot)nq-=join(quo,u,v);
        }
        return[np,nq];
    }
    const colorTable=roots.map(r=>roots.map(s=>tag[proj(determinant(r,s))]));
    const positive=[], checks={generic:0,curve:0,pencil:0};
    const positiveSignatures=new Set();
    for(let ri=0;ri<roots.length;ri++) {
        const r=roots[ri],rc=r.edges.length;
        const zero=e.map(s=>proj(add(r.n,mul(s,r.l,1,1))));
        if(zero.includes(0))continue;
        const byColor=new Map(),counts=new Map();
        for(let j=0;j<roots.length;j++)if(j!==ri) {
            const c=colorTable[ri][j];
            if(c<0)continue;
            assert(c!==0);
            if(!byColor.has(c))byColor.set(c,[]);
            byColor.get(c).push(j);counts.set(c,(counts.get(c)??0)+roots[j].edges.length);
        }
        function test(colors,kind){
            checks[kind]++;
            if(colors.some(c=>c>=60000&&zero.includes(c-60000)))return;
            const possible=colors.reduce((s,c)=>s+(counts.get(c)??0),rc);
            if(possible<needed)return;
            const indices=[ri,...colors.flatMap(c=>byColor.get(c)??[])].sort((a,b)=>a-b);
            const [np,nq]=sizes(indices.map(j=>roots[j]));
            if(np<=nq)return;
            const cols=[...colors].sort((a,b)=>a-b);
            const key=[kind,...cols,indices.join(".")].join("/");
            if(!positiveSignatures.has(key)) {
                positiveSignatures.add(key);
                positive.push({kind,colors:cols,indices,sizes:[np,nq]});
            }
        }
        test([],"generic");
        const cs=[...byColor.keys()].sort((a,b)=>a-b);
        for(const c of cs)test([c],"curve");
        if(k!==8)continue; // Degrees 8 and 9 already contain a nine-element witness.
        const cub=cs.filter(c=>c<60000);
        for(let i=0;i<cub.length;i++)for(let j=0;j<i;j++){
            const x=cub[j],y=cub[i];
            // The dimension-two cubic pencil has four projective classes.
            const a=combine(x,y,1),b=combine(x,y,2);
            // A reducible cubic through a point of degree >=8 would give a
            // lower-degree curve through that point, incompatible with a coprime cubic.
            if(tag[a]!==a||tag[b]!==b)continue;
            if(byColor.has(a)&&a<y||byColor.has(b)&&b<y)continue;
            test([x,y,a,b],"pencil");
        }
    }
    return {index,k,roots:roots.length,edges:edges.length,checks,positive};
}
for(let i=0;i<4;i++){
    const r=review(models[3][i],i);
    assert.equal(r.positive.length,0);
    console.log(JSON.stringify({index:r.index,k:r.k,roots:r.roots,edges:r.edges,checks:r.checks,positive:r.positive.length,first:r.positive.slice(0,2)}));
    if(process.argv[2])require("node:fs").writeFileSync(process.argv[2]+"_"+i+".json",JSON.stringify(r)+"\n");
}
