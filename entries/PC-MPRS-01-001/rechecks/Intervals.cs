using System;
using System.Collections.Generic;
using System.IO;
public sealed class RationalAffineReview {
    readonly int d,side,cutoff;
    int[] theShift,num,den,visits,collisions,used,indices;
    long sets,mstd,possible,tests,both;
    int bestMutual=int.MinValue; int bestU,bestV;ulong bestMask;
    readonly TextWriter log;
    public RationalAffineReview(int width,int threshold,TextWriter writer) {d=width;side=1+d;cutoff=threshold;log=writer;}
    static int Gcd(int a,int b) {while(b!=0){int n=a%b;a=b;b=n;}return a;}
    int Key(int i,int j,int k,int l){return ((i*side+j)*side+k)*side+l;}
    void Precompute() {
        var shifts=new Dictionary<long,int>();var n=new List<int>();var v=new List<int>();
        n.Add(0);v.Add(0);theShift=new int[side*side*side*side];
        for(int i=0;i<d;i++)for(int j=i+1;j<d;j++)for(int k=j;k<d;k++)for(int l=k+1;l<=d;l++){
            int a=j*k-i*l,b=i+l-j-k; if(a*b<=0)continue;
            if(b<0){a=-a;b=-b;}int g=Gcd(a,b);a/=g;b/=g;
            long key=((long)a<<32)+(uint)b;int id;
            if(!shifts.TryGetValue(key,out id)){id=n.Count;shifts[key]=id;n.Add(a);v.Add(b);}
            theShift[Key(i,j,k,l)]=id;
        }
        num=n.ToArray();den=v.ToArray();visits=new int[n.Count];collisions=new int[n.Count];used=new int[n.Count];indices=new int[side];indices[0]=0;
    }
    static int Pop(ulong x) {
        x-=(x>>1)&0x5555555555555555UL;x=(x&0x3333333333333333UL)+((x>>2)&0x3333333333333333UL);
        return (int)((((x+(x>>4))&0x0f0f0f0f0f0f0f0fUL)*0x0101010101010101UL)>>56);
    }
    void Check(ulong mask,int n,int asurplus) {
        mstd++;int stamp=(int)mstd,nused=0;
        for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)for(int k=j;k<n;k++)
            for(int l=k+1;l<n;l++){
                int id=theShift[Key(indices[i],indices[j],indices[k],indices[l])];if(id==0)continue;
                if(visits[id]!=stamp){visits[id]=stamp;collisions[id]=0;used[nused++]=id;}collisions[id]++;
            }
        for(int e=0;e<nused;e++) {
            int id=used[e]; if(8L*collisions[id]<(n-1)*(n-2)+2L*cutoff)continue;
            possible++;int a=num[id],b=den[id];var ps=new HashSet<int>();var qs=new HashSet<long>();
            for(int i=0;i<n;i++)for(int j=i;j<n;j++){
                int x=a+b*indices[i],y=a+b*indices[j];ps.Add(x*y);
                if(i<j){int g=Gcd(x,y);qs.Add(((long)(x/g)<<32)+(uint)(y/g));}
            }
            int margin=ps.Count-(2*qs.Count+1);
            tests++;if(margin>bestMutual){bestMutual=margin;bestMask=mask;bestU=a;bestV=b;}
            if(margin>0) {
                both++;log.WriteLine("witness "+mask+" "+a+" "+b+" "+asurplus+" "+margin);log.Flush();
            }
        }
    }
    void Extend(int last,int n,ulong mask,ulong reflection,ulong sums,ulong absdif) {
        for(int i=last+1;i<=d;i++) {
            ulong m=mask|(1UL<<i),refNext=reflection|(1UL<<(d-i));
            ulong s=sums|(m<<i),diff=absdif|(reflection>>(d-i));int n1=n+1;
            indices[n]=i;sets++;
            if(n1>=8){int margin=Pop(s)-(2*Pop(diff)+1);if(margin>0)Check(m,n1,margin);}
            Extend(i,n1,m,refNext,s,diff);
        }
    }
    public static void Run(int d,int threshold) {
        if(d<1||d>31)throw new ArgumentException("width 1 to 31");
        var writer=Console.Out;{var t=new RationalAffineReview(d,threshold,writer);t.Precompute();
            t.Extend(0,1,1,1UL<<d,1,0);
            writer.WriteLine("D="+d+" cutoff="+threshold+" candidateshifts="+(t.num.Length-1)+" masks="+(t.sets+1)+" additive="+t.mstd+" translations_tested="+t.tests+" both="+t.both+" max_tested_product_margin="+t.bestMutual+" mask="+t.bestMask+" shift="+t.bestU+"/"+t.bestV+"");
        }
    }
}
