// Independent finite-certificate extension to all elementary 2-torsion ranks.
// Compile this file with VerifyFlats.cs and call [VerifyLabels]::Run().
using System;
using System.Collections.Generic;
using System.Linq;

public class VerifyLabels {
    sealed class Space {
        public ulong K;
        public ulong[] Coset;
    }
    sealed class Family {
        public List<Space> Spaces=new List<Space>();
        readonly Dictionary<ulong,byte[]> cardinalities=new Dictionary<ulong,byte[]>();
        public long Shapes,Bounded,Tested;
        public int Highest=int.MinValue;
        static ulong Translate(ulong s,int v) {
            ulong u=0;
            for(int j=0;j<64;j++) if(((s>>j)&1UL)!=0) u|=1UL<<(j^v);
            return u;
        }
        public Family(int n) {
            int dim=n-1, order=1<<dim;
            var seen=new HashSet<ulong>(); var queue=new Queue<ulong>();
            queue.Enqueue(1);seen.Add(1);
            while(queue.Count!=0) {
                ulong k=queue.Dequeue();
                var rep=new ulong[order];
                for(int j=0;j<order;j++) {
                    ulong coset=Translate(k,j);
                    rep[j]=coset & unchecked(0UL-coset);
                    if((k & (1UL<<j))==0 && seen.Add(k|coset)) queue.Enqueue(k|coset);
                }
                Spaces.Add(new Space {K=k,Coset=rep});
            }
        }
        public byte[] Sizes(ulong t) {
            byte[] c;
            if(cardinalities.TryGetValue(t,out c)) return c;
            c=new byte[Spaces.Count];
            var ids=Enumerable.Range(0,64).Where(j=>((t>>j)&1UL)!=0).ToArray();
            for(int i=0;i<Spaces.Count;i++) {
                ulong s=0; foreach(int j in ids)s|=Spaces[i].Coset[j];
                c[i]=(byte)Pop(s);
            }
            cardinalities.Add(t,c); return c;
        }
    }
    static int Pop(ulong s) {
        int c=0;
        while(s!=0) { s&=s-1;c++; }
        return c;
    }
    readonly Family[] families=new Family[8];
    VerifyLabels() { for(int n=1;n<=7;n++) families[n]=new Family(n); }
    static void AddToBlock(Dictionary<ulong,ulong> blocks,ulong id,ulong bit) {
        ulong current; blocks.TryGetValue(id,out current); blocks[id]=current|bit;
    }
    static void Weight(Dictionary<ulong,int> weights,ulong set,int delta) {
        int v; weights.TryGetValue(set,out v); weights[set]=v+delta;
    }
    void Inspect(int m,ulong[,] sums,ulong[,] diffs) {
        // Increasing sites with an arbitrary positive multiplicity at each
        // site. A boundary bit chooses whether consecutive atoms have distinct
        // log-coordinates. Equal sites are allowed distinct torsion labels.
        for(int n=m;n<=7;n++) for(int splits=0;splits<(1<<(n-1));splits++) {
            if(Pop((ulong)splits)!=m-1)continue;
            var f=families[n]; f.Shapes++;
            int[] site=new int[n]; int[] label=new int[n];
            for(int i=1;i<n;i++) { site[i]=site[i-1]+((splits>>(i-1))&1); label[i]=1<<(i-1); }
            var p=new Dictionary<ulong,ulong>(); var d=new Dictionary<ulong,ulong>();
            ulong invalid=0;
            for(int i=0;i<n;i++) for(int j=0;j<n;j++) {
                ulong bit=1UL<<(label[i]^label[j]);
                AddToBlock(p,sums[site[i],site[j]],bit);
                AddToBlock(d,diffs[site[i],site[j]],bit);
                if(i!=j && site[i]==site[j])invalid|=bit;
            }
            // Each block contributes exactly the number of distinct cosets
            // represented in it. Identical blocks cancel before evaluation.
            var weights=new Dictionary<ulong,int>();
            foreach(ulong t in p.Values) Weight(weights,t,1);
            foreach(ulong t in d.Values) Weight(weights,t,-1);
            int upper=0;
            foreach(var w in weights) upper+=w.Value*(w.Value>0 ? Pop(w.Key) : 1);
            if(upper<0) { f.Bounded++; continue; }
            var terms=weights.Where(t=>t.Value!=0)
                             .Select(t=>new KeyValuePair<int,byte[]>(t.Value,f.Sizes(t.Key))).ToArray();
            for(int k=0;k<f.Spaces.Count;k++) {
                if((f.Spaces[k].K&invalid)!=0)continue;
                int v=0;foreach(var t in terms)v+=t.Key*t.Value[k];
                f.Tested++; f.Highest=Math.Max(f.Highest,v);
                if(v>0)throw new Exception("MSTD set with at most seven elements.");
            }
        }
    }
    public static void Run() {
        var v=new VerifyLabels();
        VerifyFlats.Run(v.Inspect);
        for(int n=1;n<=7;n++) {
            var f=v.families[n];
            Console.WriteLine("torsion n={0} subspaces={1} weighted-types={2} strictly-negative-bound={3} tested={4} max={5}",
                n,f.Spaces.Count,f.Shapes,f.Bounded,f.Tested,f.Highest);
        }
    }
}
