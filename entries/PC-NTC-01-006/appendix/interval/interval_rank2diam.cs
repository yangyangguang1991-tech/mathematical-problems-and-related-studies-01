using System;
using System.Collections.Generic;
using System.IO;
using System.Numerics;

public sealed class RankTwoIntegerDiameter {
    const int P=65521;
    struct V {public int x,y,z;public V(int a,int b,int c){x=a;y=b;z=c;}}
    readonly int[] inv=new int[P]; V[] hom;
    readonly Dictionary<long,V> normals=new Dictionary<long,V>();
    readonly Dictionary<long,int> weights=new Dictionary<long,int>();
    readonly Dictionary<long,List<int>> directions=new Dictionary<long,List<int>>();
    int diam;long eligible,planes,lines,largePlanes,exactPools,subsets,hits;int largestPool;
    int[] pool,chosen;int[,] products,quotients;int[] cm,cr;int sp,sq;TextWriter output;
    static int Gcd(int x,int y){while(y!=0){int z=x%y;x=y;y=z;}return x;}
    static int Mod(long x){int t=(int)(x%P);return t<0?t+P:t;}
    static V Sub(V u,V v){return new V(Mod(u.x-v.x),Mod(u.y-v.y),Mod(u.z-v.z));}
    static V Cross(V a,V b){return new V(Mod((long)a.y*b.z-(long)a.z*b.y),Mod((long)a.z*b.x-(long)a.x*b.z),Mod((long)a.x*b.y-(long)a.y*b.x));}
    static int Dot(V a,V b){return Mod((long)a.x*b.x+(long)a.y*b.y+(long)a.z*b.z);}
    long Key(V a){int first=a.x!=0?a.x:(a.y!=0?a.y:a.z);if(first==0)return 0;int k=inv[first];return ((long)Mod((long)a.x*k)*P+Mod((long)a.y*k))*P+Mod((long)a.z*k);}
    static uint Next(ref uint t){t^=t<<13;t^=t>>17;t^=t<<5;return t;}
    void Setup(int high){
        inv[1]=1;for(int a=2;a<P;a++)inv[a]=Mod(-(long)(P/a)*inv[P%a]);
        int[] least=new int[high+1];for(int p=2;p<=high;p++)if(least[p]==0)for(int k=p;k<=high;k+=p)if(least[k]==0)least[k]=p;
        hom=new V[high+1];uint seed=20261130;var seen=new HashSet<long>();seen.Add(0);
        for(int n=2;n<=high;n++){
            int p=least[n];if(p==n)hom[n]=new V((int)(Next(ref seed)%P),(int)(Next(ref seed)%P),(int)(Next(ref seed)%P));
            else{V a=hom[p],b=hom[n/p];hom[n]=new V(Mod(a.x+b.x),Mod(a.y+b.y),Mod(a.z+b.z));}
            V u=hom[n];long k=((long)u.x*P+u.y)*P+u.z;if(!seen.Add(k))throw new Exception("projection has duplicate integer images");
        }
    }
    void Register(V a,V b,int increment){V y=Cross(a,b);long key=Key(y);if(key==0)return;int old;if(weights.TryGetValue(key,out old))weights[key]=old+increment;else{normals.Add(key,y);weights.Add(key,increment);}}
    void At(int a){
        var amb=new List<int>();var q=new V[diam+1];directions.Clear();normals.Clear();weights.Clear();
        for(int k=1;k<=diam;k++){
            q[k]=Sub(hom[a+k],hom[a]);int g=Gcd(a,k);
            if(a+k>(long)(diam-k)*g)continue;
            amb.Add(k);long dir=Key(q[k]);List<int> row;if(!directions.TryGetValue(dir,out row)){row=new List<int>();directions.Add(dir,row);}row.Add(k);
        }
        if(amb.Count<5)return;eligible++;
        for(int i=0;i<amb.Count;i++)for(int j=0;j<i;j++)Register(q[amb[i]],q[amb[j]],1);
        foreach(var g in directions){if(g.Value.Count<5)continue;
            int first=g.Value[0];var members=new List<int>();members.Add(a);
            for(int k=1;k<=diam;k++){if(Key(q[k])==g.Key)members.Add(a+k);else Register(q[first],q[k],4);}
            if(members.Count>=10){lines++;Scan(members);}
        }
        foreach(var e in weights){if(e.Value<4)continue;V normal=normals[e.Key];planes++;
            int good=0;foreach(int k in amb)if(Dot(normal,q[k])==0)good++;if(good<5)continue;
            var members=new List<int>();members.Add(a);for(int k=1;k<=diam;k++)if(Dot(normal,q[k])==0)members.Add(a+k);
            if(members.Count<10)continue;largePlanes++;Scan(members);
        }
    }
    static int Id(Dictionary<long,int> h,long k){int v;if(!h.TryGetValue(k,out v)){v=h.Count;h.Add(k,v);}return v;}
    void Scan(List<int> data){
        // Iterated necessary local condition within this pool. Its least integer must survive.
        int anchor=data[0];while(data.Count>=10){int k=data.Count;var mult=new Dictionary<long,int>();var key=new long[k,k];
            for(int i=1;i<k;i++)for(int j=0;j<i;j++){int g=Gcd(data[i],data[j]);long r=((long)(data[i]/g)<<32)+(uint)(data[j]/g);key[i,j]=key[j,i]=r;int h;mult.TryGetValue(r,out h);mult[r]=h+1;}
            var next=new List<int>();for(int i=0;i<k;i++){int d=0;for(int j=0;j<k;j++)if(i!=j&&mult[key[i,j]]>1)d++;if(d>=5)next.Add(data[i]);}
            if(next.Count<10||next[0]!=anchor)return;if(next.Count==k)break;data=next;
        }
        if(data.Count<10)return;exactPools++;int size=data.Count;largestPool=Math.Max(largestPool,size);
        pool=data.ToArray();chosen=new int[size];products=new int[size,size];quotients=new int[size,size];
        var pp=new Dictionary<long,int>();var rr=new Dictionary<long,int>();for(int i=0;i<size;i++)for(int j=0;j<=i;j++){
            products[i,j]=Id(pp,(long)pool[i]*pool[j]);if(i>j){int g=Gcd(pool[i],pool[j]);quotients[i,j]=Id(rr,((long)(pool[i]/g)<<32)+(uint)(pool[j]/g));}}
        cm=new int[pp.Count];cr=new int[rr.Count];sp=1;sq=0;cm[products[0,0]]=1;chosen[0]=0;Exact(1,1);
    }
    void Exact(int ix,int k){
        if(k+pool.Length-ix<10)return;subsets++;
        if(k>=10&&sp>1+2*sq){hits++;var s=new List<int>();for(int i=0;i<k;i++)s.Add(pool[chosen[i]]);output.WriteLine("MPTQ "+sp+"/"+(1+2*sq)+" set="+string.Join(",",s));output.Flush();}
        for(int z=ix;z<pool.Length;z++){
            int self=products[z,z];if(cm[self]++==0)sp++;
            for(int i=0;i<k;i++){int j=chosen[i];if(cm[products[z,j]]++==0)sp++;if(cr[quotients[z,j]]++==0)sq++;}
            chosen[k]=z;Exact(z+1,k+1);
            for(int i=0;i<k;i++){int j=chosen[i];if(--cm[products[z,j]]==0)sp--;if(--cr[quotients[z,j]]==0)sq--;}
            if(--cm[self]==0)sp--;
        }
    }
    public static void Run(int d,string path){
        int high=(d-1)*(d-1)/4;var t=new RankTwoIntegerDiameter();t.diam=d;t.Setup(high+d);
        var timer=System.Diagnostics.Stopwatch.StartNew();using(var w=File.CreateText(path)){t.output=w;
            for(int a=1;a<=high;a++){t.At(a);if(a%500==0){w.WriteLine("through="+a+" pools="+t.exactPools+" exact_nodes="+t.subsets+" hits="+t.hits);w.Flush();}}
            w.WriteLine("D="+d+" max_anchor="+high+" eligible_anchors="+t.eligible+" plane_candidates="+t.planes+" large_planes="+t.largePlanes+" large_lines="+t.lines+" exact_pools="+t.exactPools+" largest_pool="+t.largestPool+" exact_nodes="+t.subsets+" hits="+t.hits+" seconds="+timer.Elapsed.TotalSeconds);
        }
    }
}
