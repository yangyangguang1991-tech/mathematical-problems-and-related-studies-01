using System;
using System.Collections.Generic;
using System.IO;
using System.Numerics;
public sealed class IntervalSmoothCheck{
    struct Bits{public ulong pl,ph,rl,rh;}
    readonly List<int> val=new List<int>();readonly List<uint> allWinners=new List<uint>();Bits[][] lo,hi;Bits[,] edge;Bits[] sq;long nodes,wins;int firstN=int.MaxValue,dmin=int.MaxValue;uint example,exampleD;
    static int Gcd(int a,int b){while(b!=0){int t=a%b;a=b;b=t;}return a;}
    static Bits Uni(Bits a,Bits b){a.pl|=b.pl;a.ph|=b.ph;a.rl|=b.rl;a.rh|=b.rh;return a;}
    static void Set(ref ulong l,ref ulong h,int i){if(i<64)l|=1UL<<i;else if(i<128)h|=1UL<<(i-64);else throw new Exception("bitset too narrow");}
    int Prepare(int n,int secondPrime){for(int i=1;i<=n;i++){int x=i;while(x%2==0)x/=2;while(x%secondPrime==0)x/=secondPrime;if(x==1)val.Add(i);}
        int len=val.Count;edge=new Bits[len,len];sq=new Bits[len];lo=new Bits[len][];hi=new Bits[len][];
        var pd=new Dictionary<long,int>();var rd=new Dictionary<long,int>();
        for(int i=0;i<len;i++)for(int j=0;j<=i;j++){
            long a=(long)val[i]*val[j];int id;if(!pd.TryGetValue(a,out id)){id=pd.Count;pd.Add(a,id);}
            Bits e=new Bits();Set(ref e.pl,ref e.ph,id);
            if(i>j){int g=Gcd(val[i],val[j]);long q=((long)(val[i]/g)<<32)+(uint)(val[j]/g);if(!rd.TryGetValue(q,out id)){id=rd.Count;rd.Add(q,id);}Set(ref e.rl,ref e.rh,id);}
            if(i==j)sq[i]=e;else edge[i,j]=e;
        }
        for(int i=0;i<len;i++){
            int l=1<<Math.Min(i,15),h=1<<Math.Max(0,i-15);lo[i]=new Bits[l];hi[i]=new Bits[h];
            for(int b=1;b<l;b++)lo[i][b]=Uni(lo[i][b&(b-1)],edge[i,BitOperations.TrailingZeroCount((uint)b)]);
            for(int b=1;b<h;b++)hi[i][b]=Uni(hi[i][b&(b-1)],edge[i,15+BitOperations.TrailingZeroCount((uint)b)]);
        }return len;
    }
    void Search(int i,uint mask,Bits bits,int first,int k){
        int len=val.Count;for(int j=i;j<len;j++){
            var now=Uni(sq[j],Uni(bits,Uni(lo[j][(int)(mask&32767U)],hi[j][(int)(mask>>15)])));
            nodes++;int low=(k==0?val[j]:first);uint flags=mask|(1U<<j);
            if(k>=7&&BitOperations.PopCount(now.pl)+BitOperations.PopCount(now.ph)>1+2*(BitOperations.PopCount(now.rl)+BitOperations.PopCount(now.rh))){
                wins++;allWinners.Add(flags);if(val[j]<firstN){firstN=val[j];example=flags;}if(val[j]-low<dmin){dmin=val[j]-low;exampleD=flags;}}
            Search(j+1,flags,now,low,k+1);
        }
    }
    string Items(uint flags){var l=new List<int>();for(int i=0;i<val.Count;i++)if((flags&(1U<<i))!=0)l.Add(val[i]);return string.Join(",",l);}
    public static void Run(int n,string output){
        RunWithSecondPrime(n,3,output);
    }
    public static void RunWithSecondPrime(int n,int secondPrime,string output){
        if(secondPrime!=3&&secondPrime!=5)throw new ArgumentOutOfRangeException(nameof(secondPrime));
        var t=new IntervalSmoothCheck();int k=t.Prepare(n,secondPrime);var sw=System.Diagnostics.Stopwatch.StartNew();t.Search(0,0,new Bits(),0,0);
        File.WriteAllText(output,"N="+n+" smooth="+k+" subsets="+(t.nodes+1)+" good="+t.wins+" minimum_bound="+t.firstN+" witness="+t.Items(t.example)+" shortest_inside_domain="+t.dmin+" witnessD="+t.Items(t.exampleD)+" seconds="+sw.Elapsed.TotalSeconds+Environment.NewLine);
        var rows=new List<string>();foreach(var win in t.allWinners)rows.Add("["+t.Items(win)+"]");File.WriteAllText(Path.ChangeExtension(output,"json"),"["+string.Join(","+Environment.NewLine,rows)+"]"+Environment.NewLine);
    }
}
