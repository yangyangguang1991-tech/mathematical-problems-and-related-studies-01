using System;
using System.Collections.Generic;
using System.IO;
using System.Numerics;
using System.Runtime.Intrinsics;
public sealed class LargePrimeIntervalProof{
    struct Bits{public Vector256<ulong> P,R;}
    struct Wide{public Bits low,high;}
    int N;long nodes,bounds,families;int wins;List<int> first=new List<int>();TextWriter w;
    static int Gcd(int x,int y){while(y!=0){int a=x%y;x=y;y=a;}return x;}
    static bool Prime(int x){if(x<2)return false;for(int d=2;d*d<=x;d++)if(x%d==0)return false;return true;}
    static int MaxPrime(int x){int p=1;for(int d=2;d*d<=x;d++)while(x%d==0){p=d;x/=d;}return Math.Max(p,x);}
    static Bits Or(Bits a,Bits b){return new Bits{P=a.P|b.P,R=a.R|b.R};}
    static Wide Or(Wide a,Wide b){return new Wide{low=Or(a.low,b.low),high=Or(a.high,b.high)};}
    static int Pop(Vector256<ulong> b){return BitOperations.PopCount(b.GetElement(0))+BitOperations.PopCount(b.GetElement(1))+BitOperations.PopCount(b.GetElement(2))+BitOperations.PopCount(b.GetElement(3));}
    static Vector256<ulong> Set(int id){if(id>=256)throw new Exception("output word overflow "+id);return Vector256<ulong>.Zero.WithElement(id/64,1UL<<(id%64));}
    static long Ratio(int x,int y){int g=Gcd(x,y);return ((long)(x/g)<<32)+(uint)(y/g);}
    static int Id(Dictionary<long,int> map,long v){int id;if(!map.TryGetValue(v,out id)){id=map.Count;map.Add(v,id);}return id;}
    readonly List<int> core=new List<int>();readonly List<int> large=new List<int>();readonly List<int[]> occupied=new List<int[]>();
    void Layers(int i){
        if(i==large.Count){Family();return;}
        int p=large[i],m=N/p;
        Layers(i+1);
        for(int mask=1;mask<(1<<m);mask++){
            int s=BitOperations.PopCount((uint)mask);if(s<4)continue;
            var elems=new int[s];int t=0;for(int j=0;j<m;j++)if((mask>>j&1)>0)elems[t++]=p*(j+1);
            occupied.Add(elems);Layers(i+1);occupied.RemoveAt(occupied.Count-1);
        }
    }
    int maxCe,problemCore;Bits[][] lo,hi;Wide[] forcedEdge;Wide[,] pair;Vector256<ulong>[] newCe;int[] chosen,indices;
    void Family(){
        var forced=new List<int>();foreach(var v in occupied)forced.AddRange(v);
        int n=core.Count;var all=new List<int>(core);all.AddRange(forced);
        // Stop if a four/five element layer already violates its best possible
        // upper bound for the whole set, or restrict C/E for its complement.
        int[] restricted=null;maxCe=int.MaxValue;
        foreach(var f in occupied){
            int s=f.Length;int alpha=2*s-(s+1)*(s+1)/4;if(alpha<=0)continue;
            var ee=new HashSet<int>();foreach(int a in f)foreach(int b in f)ee.Add(a*b);
            int cmax=(s*ee.Count-1)/alpha;
            if(forced.Count-s+s-1>=cmax+1)return;
            if(cmax<maxCe){maxCe=cmax;restricted=f;}
        }
        var pp=new Dictionary<long,int>();var qr=new Dictionary<long,int>();
        // The quotient orientation is numerical and independent of enumeration order.
        pair=new Wide[n,n];forcedEdge=new Wide[n];Wide fixedState=new Wide();
        for(int j=0;j<all.Count;j++)for(int i=0;i<=j;i++){
            int a=all[i],b=all[j],u=Id(pp,(long)a*b);var delta=new Wide();
            if(u<256)delta.low.P=Set(u);else delta.high.P=Set(u-256);
            if(i<j){int z=Id(qr,Ratio(Math.Max(a,b),Math.Min(a,b)));if(z<256)delta.low.R=Set(z);else delta.high.R=Set(z-256);}
            if(j<n){if(i<j)pair[j,i]=delta;else forcedEdge[j]=Or(forcedEdge[j],delta);}
            else if(i<n)forcedEdge[i]=Or(forcedEdge[i],delta);
            else fixedState=Or(fixedState,delta);
        }
        newCe=new Vector256<ulong>[n];var ce=Vector256<ulong>.Zero;
        if(restricted!=null){var cd=new Dictionary<long,int>();var fset=new HashSet<int>(restricted);
            foreach(int f in forced)if(!fset.Contains(f))foreach(int e in restricted)ce|=Set(Id(cd,Ratio(f,e)));
            for(int i=0;i<n;i++)foreach(int e in restricted)newCe[i]|=Set(Id(cd,Ratio(core[i],e)));
            if(Pop(ce)>maxCe)return;
        }
        families++;chosen=new int[n];indices=new int[n];
        CheckWide(fixedState,forced.Count,0);
        if(restricted!=null){Bounded(0,fixedState,ce,forced.Count,0);return;}
        if(occupied.Count>0||pp.Count>256||qr.Count>256){UnrestrictedWide(0,fixedState,forced.Count,0);return;}
        lo=new Bits[n][];hi=new Bits[n][];int splitter=n/2;this.problemCore=splitter;
        for(int i=0;i<n;i++){
            lo[i]=new Bits[1<<Math.Min(i,splitter)];hi[i]=new Bits[1<<Math.Max(0,i-splitter)];
            for(int x=1;x<lo[i].Length;x++)lo[i][x]=Or(lo[i][x&(x-1)],pair[i,BitOperations.TrailingZeroCount((uint)x)].low);
            for(int x=1;x<hi[i].Length;x++)hi[i][x]=Or(hi[i][x&(x-1)],pair[i,splitter+BitOperations.TrailingZeroCount((uint)x)].low);
        }
        Fast(0,0,fixedState.low,forced.Count,0);
        if(wins>0&&first.Count==0)throw new Exception("missing set");
    }
    void Check(Bits b,int k,int count){
        if(k<10||Pop(b.P)<=1+2*Pop(b.R))return;
        Record(count);
    }
    void CheckWide(Wide b,int k,int count){
        if(k>=10&&Pop(b.low.P)+Pop(b.high.P)>1+2*(Pop(b.low.R)+Pop(b.high.R)))Record(count);
    }
    void Record(int count){wins++;
        if(first.Count==0){for(int i=0;i<count;i++)first.Add(chosen[i]);foreach(var r in occupied)first.AddRange(r);first.Sort();w.WriteLine("WITNESS "+string.Join(",",first));w.Flush();}
    }
    void Fast(int pos,ulong mask,Bits b,int k,int count){
        int s=problemCore,m=(1<<s)-1;
        for(int i=pos;i<core.Count;i++){
            var t=Or(b,Or(forcedEdge[i].low,Or(lo[i][(int)(mask&(uint)m)],hi[i][(int)(mask>>s)])));
            nodes++;chosen[count]=core[i];Check(t,k+1,count+1);Fast(i+1,mask|(1UL<<i),t,k+1,count+1);
        }
    }
    Wide Add(Wide b,int i,int count){var t=Or(b,forcedEdge[i]);for(int j=0;j<count;j++)t=Or(t,pair[i,indices[j]]);indices[count]=i;chosen[count]=core[i];return t;}
    void UnrestrictedWide(int pos,Wide b,int k,int count){
        for(int i=pos;i<core.Count;i++){var t=Add(b,i,count);nodes++;CheckWide(t,k+1,count+1);UnrestrictedWide(i+1,t,k+1,count+1);}
    }
    void Bounded(int pos,Wide b,Vector256<ulong> ce,int k,int count){
        for(int i=pos;i<core.Count;i++){
            var e=ce|newCe[i];if(Pop(e)>maxCe){bounds++;continue;}
            var t=Add(b,i,count);nodes++;CheckWide(t,k+1,count+1);Bounded(i+1,t,e,k+1,count+1);
        }
    }
    public static void Run(int n,string output){
        if(n<36||n>100)throw new ArgumentException("supported range 36..100");
        using(var sw=File.CreateText(output)){var t=new LargePrimeIntervalProof();t.N=n;t.w=sw;
            for(int i=1;i<=n;i++)if(MaxPrime(i)<=7)t.core.Add(i);
            for(int p=11;p<=n/4;p++)if(Prime(p))t.large.Add(p);
            var timer=System.Diagnostics.Stopwatch.StartNew();t.Layers(0);
            sw.WriteLine("N="+n+" core="+t.core.Count+" extra_primes="+string.Join(",",t.large)+" families="+t.families+" nodes="+t.nodes+" pruned_CE="+t.bounds+" successful_sets="+t.wins+" seconds="+timer.Elapsed.TotalSeconds);
        }
    }
}
