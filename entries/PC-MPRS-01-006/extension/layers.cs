using System;
using System.Collections.Generic;
using System.Numerics;
using System.Linq;
// Exact interval search for a minimal product-dominant subset.
// See Widths.md for the reduction and the proof of the pruning bound.
public sealed class LayerEnumeration {
    static int Pop(UInt128 mask) => (int)UInt128.PopCount(mask);
    static int Pos(UInt128 mask) => (int)UInt128.TrailingZeroCount(mask);
    static int Gcd(int a,int b){ while(b!=0){ int t=a%b; a=b; b=t; } return a; }
    static int Top(int n){
        int p=1;
        for(int d=2;d<=n/d;++d) while(n%d==0){p=d; n/=d;}
        return Math.Max(p,n);
    }
    static int Products(int[] v){
        var seen=new HashSet<int>();
        foreach(int x in v)foreach(int y in v)seen.Add(x*y);
        return seen.Count;
    }
    static int Ratios(int[] v){
        var seen=new HashSet<int>();
        foreach(int x in v)foreach(int y in v)if(x>y){int g=Gcd(x,y);seen.Add(65536*(x/g)+y/g);}
        return 1+2*seen.Count;
    }
    int m,n,h;
    int[] e,c,order,bound;
    UInt128[] pro,rat,need,prime;
    long nodes,leaves,tests,tables;
    bool audit;
    readonly HashSet<UInt128> reached = new HashSet<UInt128>();
    static UInt128 Low(int u) => u==128?~UInt128.Zero:(UInt128.One<<u)-1;
    // Change of 2|C/E| - |CE| when c[i] is included.
    int Delta(int i,UInt128 chosen){
        int t=m;
        for(int j=m*i;j<m*(i+1);j++){
            if((rat[j]&chosen)!=0)t-=2;
            if((pro[j]&chosen)!=0)t++;
        }
        return t;
    }
    // Map a product collision mask to the union of the corresponding
    // quotient masks. Propagation includes all its submasks.
    int Lower(int i,UInt128 earlier,UInt128 fixedSet){
        int[] masks=new int[1<<m]; int known=0;
        for(UInt128 z=earlier;z!=0;z&=z-1){
            UInt128 k=z&(~z+1); int x=0,y=0;
            for(int j=0;j<m;j++){
                if((pro[m*i+j]&k)!=0)x|=1<<j;
                if((rat[m*i+j]&k)!=0)y|=1<<j;
            }
            if((fixedSet&k)!=0)known|=x;
            if(y!=0)masks[x]|=y;
        }
        for(int j=1;j<masks.Length;j*=2){
            for(int start=j;start<masks.Length;start+=2*j)
                for(int k=start;k<start+j;++k)masks[k]|=masks[k-j];
        }
        int w=m;
        for(int s=0;s<masks.Length;s++)if((s&known)==known)
            w=Math.Min(w,m+Pop((uint)s)-2*Pop((uint)masks[s]));
        return w;
    }
    void Table(UInt128 forced){
        tables++; h=Products(e);
        rat=new UInt128[n*m];pro=new UInt128[n*m];
        for(int i=0;i<n;i++)for(int k=0;k<n;k++)if(i!=k)
            for(int j=0;j<m;j++)for(int l=0;l<m;l++)
                if(c[i]*e[j]==c[k]*e[l]){
                    pro[i*m+j]|=UInt128.One<<k;
                    rat[i*m+l]|=UInt128.One<<k;
                }
        // Choose the last remaining optional row first. The order affects
        // running time but does not change which leaves pass the tests.
        int q=n-Pop(forced);
        order=new int[q];bound=new int[q+1];
        UInt128 prev=Low(n);
        for(int t=q-1;t>=0;t--){
            int ix=-1,best=int.MinValue;
            for(UInt128 z=prev&~forced;z!=0;z&=z-1){
                int i=Pos(z),v=0;
                for(int j=0;j<m;j++){
                    UInt128 d=rat[m*i+j]&prev;
                    if(d==0)v+=60;
                    else v-=Pop(d);
                    if((pro[m*i+j]&forced)!=0)v+=30;
                }
                if(v>best){ix=i;best=v;}
            }
            order[t]=ix;prev^=UInt128.One<<ix;
            int w=Lower(ix,prev,forced);
            bound[t]=bound[t+1]+Math.Min(0,w);
            if(audit)for(UInt128 z=prev&~forced;;z=(z-1)&prev&~forced){
                if(Delta(ix,z|forced)<w)throw new Exception("Increment bound");
                if(z==0)break;
            }
        }
        int score=0; UInt128 start=0;
        for(UInt128 z=forced;z!=0;z&=z-1){
            score+=Delta(Pos(z),start);
            start|=z&(~z+1);
        }
        var a=new List<UInt128>();var b=new List<UInt128>();
        foreach(int p in Primes(25)){
            int b0=e.Count(x=>x%p==0); if(b0>=5)continue;
            UInt128 v=0;for(int i=0;i<n;i++)if(c[i]%p==0)v|=UInt128.One<<i;
            if(v!=0||b0>0){a.Add(v);b.Add((UInt128)b0);}
        }
        prime=a.ToArray();need=b.ToArray();
        Walk(0,start,score);
    }
    void Walk(int t,UInt128 chosen,int score){
        nodes++;
        if(audit){
            var x=new HashSet<int>();var y=new HashSet<int>();
            for(UInt128 z=chosen;z!=0;z&=z-1){
                int v=c[Pos(z)];
                foreach(int u in e){
                    x.Add(v*u);int g=Gcd(u,v);y.Add((v/g)*65536+u/g);
                }
            }
            if(2*y.Count-x.Count!=score)throw new Exception("Coverage");
        }
        if(score+bound[t]>=h)return;
        if(Pop(chosen)+m+order.Length-t<10)return;
        if(t==order.Length){
            leaves++;
            if(audit && !reached.Add(chosen))throw new Exception("Duplicate subset");
            for(int i=0;i<prime.Length;i++){
                int u=Pop(chosen&prime[i])+(int)need[i]; if(u>0&&u<5)return;
            }
            tests++;
            Inspect(chosen);
            return;
        }
        int j=order[t];
        Walk(t+1,chosen,score);
        Walk(t+1,chosen|(UInt128.One<<j),score+Delta(j,chosen));
    }
    static UInt128 EndMask(int[] arr,int a,int b){
        UInt128 v=0;
        for(int j=0;j<arr.Length;j++)if(arr[j]==a||arr[j]==b)v|=UInt128.One<<j;
        return v;
    }

    readonly int[,] pi=new int[101,101],ri=new int[101,101];
    readonly int[] usedP=new int[10300],usedR=new int[10300],numbers=new int[101];
    int stamp;
    int[] values;
    void Prepare(int[] vals){
        values=vals;
        pos=new int[vals.Max()+1];
        for(int i=0;i<vals.Length;i++)pos[vals[i]]=i;
        var pmap=new Dictionary<int,int>();
        var rmap=new Dictionary<int,int>();
        for(int i=0;i<vals.Length;i++)for(int j=0;j<=i;j++){
            int x=vals[i],y=vals[j],g=Gcd(x,y);
            int pk=x*y,rk=65536*(x/g)+y/g;
            if(!pmap.ContainsKey(pk))pmap.Add(pk,pmap.Count);
            if(!rmap.ContainsKey(rk))rmap.Add(rk,rmap.Count);
            pi[i,j]=pi[j,i]=pmap[pk];
            ri[i,j]=ri[j,i]=rmap[rk];
        }
    }
    int[] pos;
    void Inspect(UInt128 chosen){
        int expectedP=0,expectedR=0;
        if(audit){
            var xs=e.ToList();
            for(UInt128 z=chosen;z!=0;z&=z-1)xs.Add(c[Pos(z)]);
            var a=xs.ToArray();
            expectedP=Products(a);
            expectedR=Ratios(a);
        }
        if(stamp==int.MaxValue){
            Array.Clear(usedP,0,usedP.Length); Array.Clear(usedR,0,usedR.Length); stamp=0;
        }
        stamp++;
        int size=0;
        foreach(int x in e)numbers[size++]=pos[x];
        for(UInt128 z=chosen;z!=0;z&=z-1)numbers[size++]=pos[c[Pos(z)]];
        int pc=0,rc=1;
        for(int i=0;i<size;i++)for(int j=0;j<=i;j++){
            int a=numbers[i],b=numbers[j];
            int p=pi[a,b];
            if(usedP[p]!=stamp){usedP[p]=stamp;pc++;}
            if(i==j)continue;
            int r=ri[a,b];
            if(usedR[r]!=stamp){usedR[r]=stamp;rc+=2;}
        }
        if(audit && (pc!=expectedP||rc!=expectedR))
            throw new Exception("Product or quotient count");
        if(pc>rc)throw new Exception("Witness "+string.Join(",",numbers.Take(size).Select(i=>values[i])));
    }
    static IEnumerable<int> Primes(int max){
        for(int p=2;p<=max;p++)if(Top(p)==p)yield return p;
    }
    void Block(int lo,int hi,int p){
        var vals=Enumerable.Range(lo,hi-lo+1).Where(u=>Top(u)<=p).ToArray();
        if(!vals.Contains(lo)||!vals.Contains(hi))return;
        int oldSize;
        do{
            oldSize=vals.Length;
            foreach(int q in Primes(p)){
                if(vals.Count(x=>x%q==0)<5)vals=vals.Where(x=>x%q!=0).ToArray();
            }
        }while(oldSize!=vals.Length);
        if(vals.Length<10||!vals.Contains(lo)||!vals.Contains(hi))return;
        if(vals.Count(x=>x%p==0)<5)return;
        Prepare(vals);
        c=vals.Where(x=>x%p!=0).ToArray();n=c.Length;
        int[] pool=vals.Where(x=>x%p==0).ToArray();
        if(n>127||pool.Length>15)throw new Exception("Table capacity");
        UInt128 fm=EndMask(c,lo,hi),em=EndMask(pool,lo,hi);
        for(UInt128 s=em;s<Low(pool.Length)+1;s++){
            if((s&em)!=em||Pop(s)<5)continue;
            e=Enumerable.Range(0,pool.Length).Where(j=>(s&(UInt128.One<<j))!=0).Select(j=>pool[j]).ToArray();
            m=e.Length;
            if(m+n<10)continue;
            Table(fm);
        }
    }
    public static void Range(int from,int last,string log){
        if(from<1||from>last||last>100)throw new ArgumentException("Use widths 1 through 100");
        using(var file=new System.IO.StreamWriter(System.IO.File.Open(log,System.IO.FileMode.CreateNew))){
            for(int w=from;w<=last;w++){
                var job=new LayerEnumeration();
                int endpoints=0;
                for(int a=1;a<=(w-1)*(w-1)/4;a++){
                    int b=a+w,up=0,down=0;
                    for(int j=1;j<=w;j++){
                        if(a+j<=(w-j)*Gcd(a,j))up++;
                        if(b-j<=(w-j)*Gcd(b,j))down++;
                    }
                    if(up<5||down<5)continue;
                    endpoints++;
                    foreach(int p in Primes(w/4))job.Block(a,b,p);
                }
                string row=string.Join(" ",w,endpoints,job.tables,job.nodes,job.leaves,job.tests);
                file.WriteLine(row);file.Flush();Console.WriteLine(row);
            }
        }
    }
    public static void Check(){
        var job=new LayerEnumeration();
        job.audit=true;
        foreach(int p in new[]{5,7,11}){
            job.c=Enumerable.Range(1,18).Where(x=>x%p!=0).Take(10).ToArray();
            job.n=job.c.Length;
            for(int d=5;d<=8;d++){
                job.e=Enumerable.Range(1,d).Select(x=>x*p).ToArray();
                job.m=d;
                foreach(UInt128 f in new UInt128[]{0,1,33,175}){
                    job.Prepare(job.c.Concat(job.e).OrderBy(x=>x).ToArray());
                    job.reached.Clear();
                    job.Table(f);
                    // Compare with every subset using reduced pairs.
                    for(UInt128 s=0;s<=Low(job.n);s++){
                        if((s&f)!=f)continue;
                        var products=new HashSet<int>();
                        var ratios=new HashSet<(int,int)>();
                        int count=0;
                        for(int i=0;i<job.n;i++)if((s&(UInt128.One<<i))!=0){
                            count++;
                            foreach(int v in job.e){
                                int u=job.c[i],g=Gcd(u,v);
                                products.Add(u*v);
                                ratios.Add((u/g,v/g));
                            }
                        }
                        bool ok=d+count>=10 && 2*ratios.Count-products.Count<Products(job.e);
                        if(job.reached.Contains(s)!=ok)throw new Exception("Subset comparison");
                        job.Inspect(s);
                    }
                }
            }
        }
        Console.WriteLine("Small tables checked");
    }
}
