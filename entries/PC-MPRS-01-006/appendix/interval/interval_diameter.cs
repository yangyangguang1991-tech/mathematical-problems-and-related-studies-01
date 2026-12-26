using System;
using System.Collections.Generic;
using System.IO;
using System.Numerics;
using System.Runtime.Intrinsics;

public sealed class PositiveDiameterProof {
    readonly int[] a;
    readonly int n;
    readonly int[,] prod, quot;
    readonly List<ulong[]> levels = new List<ulong[]>();
    readonly List<List<ulong>> ratios = new List<List<ulong>>();
    readonly int[] countP, countR, members, optional, epochR;
    int version, pCount, qCount;
    static int Pop(ulong x){return BitOperations.PopCount(x);}
    static int Ix(ulong x){return BitOperations.TrailingZeroCount(x);}
    static int Gcd(int x,int y){while(y!=0){int z=x%y;x=y;y=z;}return x;}
    static int Id(Dictionary<long,int> o,long key){int v;if(!o.TryGetValue(key,out v)){v=o.Count;o.Add(key,v);}return v;}
    static ulong Take(ref ulong x){ulong b=x&(~x+1);x^=b;return b;}
    static ulong Mask(int s){return s==64?ulong.MaxValue:(1UL<<s)-1;}
    static IEnumerable<int> Primes(int x){for(int i=2;i<=x/i;i++){if(x%i!=0)continue;yield return i;while(x%i==0)x/=i;}if(x>1)yield return x;}
    long states,leaves,nodes,tightPrunes;int[] winner;bool accelerated,tight,audit;int leafLimit=25;
    static int[] Range(int first,int last,bool prefix){var v=new List<int>();for(int t=first;t<=last;t++){bool omit=false;if(prefix)foreach(int p in Primes(t))if(4*p>last){omit=true;break;}if(!omit)v.Add(t);}return v.ToArray();}
    PositiveDiameterProof(int first,int last,bool prefix=false):this(Range(first,last,prefix)){}
    PositiveDiameterProof(int[] input){
        a=input;n=a.Length;if(n>64)throw new ArgumentException("more than 64 survivors");members=new int[n];optional=new int[n];prod=new int[n,n];quot=new int[n,n];
        var ps=new SortedSet<int>();var products=new Dictionary<long,int>();var fractions=new Dictionary<long,int>();
        for(int i=0;i<n;i++)foreach(int p in Primes(a[i]))ps.Add(p);
        foreach(int p in ps){var g=new ulong[18];int hi=0;for(int i=0;i<n;i++){int z=a[i],e=0;while(z%p==0){z/=p;e++;}g[e]|=1UL<<i;hi=Math.Max(hi,e);}Array.Resize(ref g,hi+1);levels.Add(g);}
        for(int i=0;i<n;i++)for(int j=0;j<=i;j++){
            prod[i,j]=prod[j,i]=Id(products,(long)a[i]*a[j]);if(i==j)continue;
            int d=Gcd(a[i],a[j]);int r=Id(fractions,((long)(a[i]/d)<<32)+(uint)(a[j]/d));quot[i,j]=quot[j,i]=r;
            if(r==ratios.Count)ratios.Add(new List<ulong>());ratios[r].Add((1UL<<i)|(1UL<<j));
        }
        countP=new int[products.Count];countR=new int[ratios.Count];epochR=new int[ratios.Count];
    }
    void Increment(int idx,int k,int delta){
        int p=prod[idx,idx];if(delta==1){if(countP[p]++==0)pCount++;}else if(--countP[p]==0)pCount--;
        for(int i=0;i<k;i++){int j=members[i];p=prod[j,idx];int r=quot[j,idx];
            if(delta==1){if(countP[p]++==0)pCount++;if(countR[r]++==0)qCount++;}
            else {if(--countP[p]==0)pCount--;if(--countR[r]==0)qCount--;}}
    }
    void Exact(int start,int nk,int k,int cap){
        if(winner!=null)return;nodes++;
        if(k>=10&&pCount>2*qCount+1){winner=new int[k];for(int i=0;i<k;i++)winner[i]=a[members[i]];Array.Sort(winner);return;}
        if(k==cap||k+nk-start<10)return;
        for(int i=start;i<nk;i++){int j=optional[i];Increment(j,k,1);members[k]=j;Exact(i+1,nk,k+1,cap);Increment(j,k,-1);}
    }
    int Ce(ulong c,ulong e){version++;int value=0;while(c!=0){int i=Ix(Take(ref c));ulong z=e;while(z!=0){int r=quot[i,Ix(Take(ref z))];if(epochR[r]!=version){epochR[r]=version;value++;}}}return value;}
    int Products(ulong e){var v=new HashSet<int>();ulong z=e;while(z!=0){int i=Ix(Take(ref z));ulong w=e;while(w!=0)v.Add(prod[i,Ix(Take(ref w))]);}return v.Count;}
    static int[] Indices(ulong x){var v=new int[Pop(x)];for(int j=0;x!=0;j++)v[j]=Ix(Take(ref x));return v;}
    bool Relax(ulong u,ulong f,ref int cap){
        const int scale=420;var ff=Indices(f);var oo=Indices(u^f);int nf=ff.Length,no=oo.Length;
        if(no<10)return true;var multiplicity=new int[countR.Length];var pr=new bool[countP.Length];var qr=new bool[countR.Length];
        foreach(var ls in ratios){foreach(ulong e in ls)if((e&u)==e){ulong b=e;int i=Ix(Take(ref b)),j=Ix(b);multiplicity[quot[i,j]]++;}}
        int fixedp=0,fixedr=0;for(int i=0;i<nf;i++)for(int j=0;j<=i;j++){
            int p=prod[ff[i],ff[j]];if(!pr[p]){pr[p]=true;fixedp++;}if(i==j)continue;
            int r=quot[ff[i],ff[j]];if(!qr[r]){qr[r]=true;fixedr++;}}
        var charged=new int[no];var cost=new int[no,no];var prefix=new int[no,no+1];
        for(int i=0;i<no;i++){int x=oo[i];charged[i]=pr[prod[x,x]]?scale:0;
            foreach(int j in ff){int r=quot[x,j];charged[i]+=(qr[r]?0:2*(scale/multiplicity[r]))+(pr[prod[x,j]]?scale:0);}
            for(int j=0;j<i;j++){int y=oo[j],r=quot[x,y];cost[i,j]=cost[j,i]=(qr[r]?0:2*(scale/multiplicity[r]))+(pr[prod[x,y]]?scale:0);}}
        for(int i=0;i<no;i++){var vals=new int[no-1];for(int j=0,k=0;j<no;j++)if(i!=j)vals[k++]=cost[i,j];Array.Sort(vals);for(int j=0;j<vals.Length;j++)prefix[i,j+1]=prefix[i,j]+vals[j];}
        var row=new int[no];int lower=2*scale*(1+2*fixedr+nf*(nf+1)/2-fixedp),valid=-1;
        for(int k=Math.Max(10,nf);k<=cap;k++){
            int m=k-nf,tmp=lower;if(m!=0){for(int i=0;i<no;i++)row[i]=2*charged[i]+prefix[i,m-1];Array.Sort(row);for(int i=0;i<m;i++)tmp+=row[i];}
            if(scale*k*(k+1)>tmp)valid=k;
        }
        if(valid<0){tightPrunes++;return false;}cap=valid;return true;
    }
    struct Word{public Vector256<ulong> p,q,ph,qh;}
    static Word Join(Word x,Word y){return new Word{p=x.p|y.p,q=x.q|y.q,ph=x.ph|y.ph,qh=x.qh|y.qh};}
    static Vector256<ulong> One(int n){return Vector256<ulong>.Zero.WithElement(n>>6,1UL<<(n&63));}
    static int Count(Vector256<ulong> b){return Pop(b.GetElement(0))+Pop(b.GetElement(1))+Pop(b.GetElement(2))+Pop(b.GetElement(3));}
    Word[][] low,high;Word[] frame;int half,lowmask,possible,fixedNumber,limit;ulong fixedMask;bool wide;
    bool FastLeaf(ulong u,ulong f,int cap){
        int k=Pop(u^f);if(k<12)return false;
        int[] pm=new int[countP.Length],qm=new int[countR.Length];int np=0,nq=0;
        var map=new int[n];ulong z=u^f;int size=0;while(z!=0){int i=Ix(Take(ref z));map[i]=size;optional[size++]=i;}
        var edges=new Word[size,size];frame=new Word[size];Word baseline=new Word();
        z=u;while(z!=0){int i=Ix(Take(ref z));ulong w=z|(1UL<<i);while(w!=0){int j=Ix(Take(ref w));int p=prod[i,j];if(pm[p]==0)pm[p]=++np;if(np>512)return false;
            Word col=new Word();int pi=pm[p]-1;if(pi<256)col.p=One(pi);else col.ph=One(pi-256);
            if(i!=j){int r=quot[i,j];if(qm[r]==0)qm[r]=++nq;if(nq>512)return false;int qi=qm[r]-1;if(qi<256)col.q=One(qi);else col.qh=One(qi-256);}
            bool fi=((f>>i)&1)!=0,fj=((f>>j)&1)!=0;
            if(fi&&fj)baseline=Join(baseline,col);else if(i==j||fi||fj){int b=map[fi?j:i];frame[b]=Join(frame[b],col);}else edges[map[j],map[i]]=col;
        }}
        half=k/2;lowmask=(1<<half)-1;low=new Word[k][];high=new Word[k][];
        for(int i=0;i<k;i++){
            low[i]=new Word[1<<Math.Min(i,half)];high[i]=new Word[1<<Math.Max(i-half,0)];
            for(int j=1;j<low[i].Length;j++)low[i][j]=Join(low[i][j&(j-1)],edges[i,BitOperations.TrailingZeroCount((uint)j)]);
            for(int j=1;j<high[i].Length;j++)high[i][j]=Join(high[i][j&(j-1)],edges[i,half+BitOperations.TrailingZeroCount((uint)j)]);
        }
        fixedMask=f;fixedNumber=Pop(f);possible=k;limit=cap;wide=Math.Max(np,nq)>256;LoopFast(0,0,fixedNumber,baseline);return true;
    }
    void LoopFast(int pos,int mask,int k,Word w){
        if(winner!=null)return;nodes++;
        int pc=Count(w.p)+(wide?Count(w.ph):0),qc=Count(w.q)+(wide?Count(w.qh):0);
        if(audit){var vals=new List<int>(Indices(fixedMask));for(int i=0;i<possible;i++)if((mask&(1<<i))!=0)vals.Add(optional[i]);
            var ps=new HashSet<long>();var qs=new HashSet<long>();foreach(int i in vals)foreach(int j in vals){ps.Add((long)a[i]*a[j]);if(a[i]>a[j]){int z=Gcd(a[i],a[j]);qs.Add(((long)(a[i]/z)<<32)+(uint)(a[j]/z));}}
            if(ps.Count!=pc||qs.Count!=qc)throw new Exception("wide-bitset/direct arithmetic mismatch");}
        if(!audit&&k>=10&&pc>1+2*qc){
            var a1=new List<int>();ulong z=fixedMask;while(z!=0)a1.Add(a[Ix(Take(ref z))]);for(int j=0;j<possible;j++)if((mask&(1<<j))!=0)a1.Add(a[optional[j]]);a1.Sort();winner=a1.ToArray();return;}
        if(k==limit||k+possible-pos<10)return;
        for(int i=pos;i<possible;i++){var v=Join(w,Join(frame[i],Join(low[i][mask&lowmask],high[i][mask>>half])));LoopFast(i+1,mask|(1<<i),k+1,v);}
    }
    // The allowed set, together with a forced subset, contains every descendant under consideration.
    void Branch(ulong u,ulong f){
        if(winner!=null)return;states++;ulong cut=0,binary=0;int cutScore=int.MaxValue;int cap=Pop(u);
        while(true){
            if((f&u)!=f||Pop(u)<10)return;
            ulong remove=0;cut=0;cutScore=int.MaxValue;int minimum=Math.Max(10,Pop(f));cap=Pop(u);
            foreach(var row in levels){int l=0,h=row.Length-1;while((row[l]&u)==0)l++;while((row[h]&u)==0)h--;if(l==h)continue;
                for(int side=0;side<2;side++){
                    ulong c=u&row[side==0?l:h],e=u^c;int s=Pop(e);if(s<=3){remove|=e;continue;}if(s>7)continue;
                    ulong ef=e&f;if(ef==e){
                        if(s>5)continue;int g=2*s-(s+1)*(s+1)/4;int limit=(s*Products(e)-1)/g;
                        if(minimum-1>limit||Ce(f&c,e)>limit)return;
                        cap=Math.Min(cap,limit+1);
                        ulong un=c&~f;while(un!=0){ulong b=Take(ref un);if(Ce((c&f)|b,e)>limit)remove|=b;}
                    }else{
                        int q=s*16+Pop(e&~f);if(q<cutScore){cutScore=q;cut=e;}
                    }
                }
            }
            if((f&remove)!=0)return;if(remove!=0){u&=~remove;continue;}
            // Each element of a minimal k-set is incident to at least floor(k/2) repeated quotient edges.
            var adj=new ulong[n];foreach(var ls in ratios){if(ls.Count<2)continue;ulong one=0;int ct=0;
                foreach(ulong edge in ls)if((u&edge)==edge){if(++ct==1)one=edge;else{AddEdge(adj,edge);if(ct==2)AddEdge(adj,one);}}}
            if(tight){ulong t=f;while(t!=0){ulong b=Take(ref t);minimum=Math.Max(minimum,2*Pop(f&~adj[Ix(b)]&~b)+1);}}
            int best=int.MaxValue;ulong all=u;while(all!=0){ulong b=Take(ref all);int degree=Pop(adj[Ix(b)]&u);if(degree<minimum/2)remove|=b;if((f&b)!=0)cap=Math.Min(cap,2*degree+1);else{int score=2*degree-Pop(f&~adj[Ix(b)]);if(score<=best){best=score;binary=b;}}}
            if(cap<minimum||(f&remove)!=0)return;if(remove!=0){u&=~remove;continue;}
            break;
        }
        int remaining=Pop(u^f);
        if(tight&&!Relax(u,f,ref cap))return;
        if(remaining<=Math.Min(17,leafLimit)||cut==0){
            int k=0,nk=0;if(remaining>leafLimit&&cut==0){ulong b=leafLimit<25?binary:(u^f)&(~(u^f)+1);Branch(u^b,f);Branch(u,f|b);return;}
            if(accelerated&&FastLeaf(u,f,cap)){leaves++;return;}
            ulong z=f;while(z!=0){int i=Ix(Take(ref z));Increment(i,k,1);members[k++]=i;}
            z=u^f;while(z!=0)optional[nk++]=Ix(Take(ref z));leaves++;Exact(0,nk,k,cap);
            while(k>0){k--;Increment(members[k],k,-1);}return;
        }
        ulong fixedCut=cut&f,free=cut^fixedCut;ulong sub=free;
        while(true){ulong keep=fixedCut|sub;if(keep==0||Pop(keep)>=4)Branch((u^cut)|keep,f|keep);
            if(sub==0||winner!=null)break;sub=(sub-1)&free;}
    }
    static void AddEdge(ulong[] adj,ulong edge){ulong s=edge;int i=Ix(Take(ref s)),j=Ix(s);adj[i]|=s;adj[j]|=1UL<<i;}
    public static void Run(int d,bool translated,string log){Driver(d,translated,log,false,false);}
    public static string CheckPool(int[] set,bool tight){var t=new PositiveDiameterProof(set);t.accelerated=true;t.tight=tight;t.Branch(Mask(t.n),0);return (t.winner==null?"none":string.Join(",",t.winner))+" states="+t.states+" nodes="+t.nodes;}
    public static string AuditWide(int[] set,ulong forced){var t=new PositiveDiameterProof(set);t.audit=true;if(!t.FastLeaf(Mask(t.n),forced,t.n)||!t.wide)throw new Exception("test did not enter a 512-bit leaf");return "members="+t.n+" forced="+Pop(forced)+" direct_comparisons="+t.nodes+" passed";}
    public static void RunBoundary(int d,int lowWidth,bool translated,string path,int leafLimit=25,int maxWidth=0){
        var timer=System.Diagnostics.Stopwatch.StartNew();long candidates=0,checkedWindows=0,nodes=0,states=0,leaves=0;
        using(var writer=File.CreateText(path)){
            for(int width=lowWidth;width<=(maxWidth>0?maxWidth:d);width++){
                int last=translated?(width-1)*(width-1)/4:d+1-width;
                for(int a=1;a<=last;a++){
                    int b=a+width,firstDegree=0,lastDegree=0;for(int j=1;j<=width;j++){
                        if(a+j<=(width-j)*Gcd(a,j))firstDegree++;if(b-j<=(width-j)*Gcd(b,j))lastDegree++;}
                    if(firstDegree<5||lastDegree<5)continue;candidates++;
                    var values=new List<int>();for(int v=a;v<=b;v++){bool exclude=false;
                        foreach(int p in Primes(v))if(b/p-(a-1)/p<=3){exclude=true;break;}if(!exclude)values.Add(v);}
                    if(values.Count<10||values[0]!=a||values[values.Count-1]!=b)continue;
                    var t=new PositiveDiameterProof(values.ToArray());t.tight=true;t.accelerated=true;t.leafLimit=leafLimit;checkedWindows++;
                    t.Branch(Mask(t.n),1UL|(1UL<<(t.n-1)));nodes+=t.nodes;states+=t.states;leaves+=t.leaves;
                    if(t.winner!=null){writer.WriteLine("MPTQ "+string.Join(",",t.winner));return;}
                }
                writer.WriteLine("through_width="+width+" eligible="+candidates+" windows="+checkedWindows+" states="+states+" leaves="+leaves+" exact_nodes="+nodes+" seconds="+timer.Elapsed.TotalSeconds);writer.Flush();
            }
            writer.WriteLine("D="+d+" translated="+translated+" low_width="+lowWidth+" through_width="+(maxWidth>0?maxWidth:d)+" leaf_limit="+leafLimit+" MPTQ=0");
        }
    }
    public static void RunFast(int d,bool translated,string log){Driver(d,translated,log,true,false);}
    public static void RunTight(int d,bool translated,string log){Driver(d,translated,log,true,true);}
    static void Driver(int d,bool translated,string log,bool fast,bool tight){
        if(d<10||d>(translated?63:84))throw new ArgumentException("diameter limit 63 for translates, 84 for prefix");
        int end=translated?(d-1)*(d-1)/4:1;
        var tm=System.Diagnostics.Stopwatch.StartNew();long st=0,lf=0,nd=0,pruned=0;int nonempty=0;
        using(var w=File.CreateText(log)){
            for(int a=1;a<=end;a++){
                var t=new PositiveDiameterProof(a,a+d,!translated&&d>63);t.accelerated=fast;t.tight=tight;t.Branch(Mask(t.n),translated?1UL:0UL);st+=t.states;lf+=t.leaves;nd+=t.nodes;pruned+=t.tightPrunes;if(t.leaves>0)nonempty++;
                if(t.winner!=null){w.WriteLine("WITNESS "+string.Join(",",t.winner));w.Flush();return;}
                if(a%100==0){w.WriteLine("through="+a+" states="+st+" exact_nodes="+nd);w.Flush();}
            }
            w.WriteLine("D="+d+" translated="+translated+" accelerated="+fast+" tight="+tight+" max_minimum="+end+" starts_with_leaf="+nonempty+" states="+st+" relaxed_prunes="+pruned+" exact_leaves="+lf+" exact_nodes="+nd+" MPTQ=0 seconds="+tm.Elapsed.TotalSeconds);
        }
    }
}
