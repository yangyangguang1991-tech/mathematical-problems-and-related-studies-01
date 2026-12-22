using System;
using System.Collections.Generic;
using System.Linq;
public static class TernaryKernels {
    static void Require(bool v) { if(!v) throw new InvalidOperationException("failed certificate"); }
    static int Pow(int m,int n) { int a=1; for(int i=0;i<n;++i) a=checked(a*m);return a; }
    public class Group {
        public int E;
        public int[] D;
    }
    public static Group[] Letters(int m,int n,int q) {
        var list = new List<Group>();
        Action<int,int,int,int[]> visit = null;
        visit = (int j,int r,int e,int[] x) => {
            if (r==0) {list.Add(new Group{E=e,D=x});return;}
            for(int i=j;i<=n-r;i++) {
                int w = checked(Pow(3,i)*Pow(m,r-1));
                int[] a=new int[x.Length*2];
                for(int k=0;k<x.Length;k++) {
                    a[k]=checked(x[k]+w);a[k+x.Length]=checked(x[k]+2*w);
                }
                visit(i+1,r-1,checked(e+w),a);
            }
        };
        visit(0,q,0,new int[]{0});
        return list.ToArray();
    }
    public static List<int> Kernel(int m,int n,int q,int b,int t,int cutoff,int need,int radius,int rounds) {
        var A=Letters(m,n,q);
        int H=Pow(3,n), max=A.Max(g=>g.E), min=A.Min(g=>g.E);
        Require((long)(3*b+3)*max<=(long)int.MaxValue*2);
        int limit=Math.Min(cutoff,checked(2*max-min+3*(b-1)*((max-min)/2)));
        Require(limit>=radius);
        byte[] at=new byte[limit+1];at[0]=1;
        int layer=1, missing=int.MaxValue, Dmax=-1,R=0;
        List<int> left=new List<int>();
        for(;;) {
            int active=0;
            for(int i=0;i<A.Length;i++) {
                Group g=A[i];int[] x=g.D;
                for(int j=0;j<=i;j++) {
                    Group h=A[j];
                    int e=(g.E-h.E)/2;
                    long key=(long)t*Math.Abs(e);
                    if(key>limit || at[(int)key]!=layer)continue;
                    ++active;
                    int bias=checked(3*(b-1)*e);
                    int[] y=h.D;
                    for(int a=0;a<x.Length;++a){
                        int u=x[a]+bias;
                        for(int v=0;v<y.Length;++v) {
                            int d=Math.Abs(u-y[v]);
                            if(d<=limit && at[d]==0)at[d]=(byte)(layer+1);
                        }
                    }
                }
            }
            if(active==0)break;
            while(R<limit && at[R+1]>0)R++;
            missing=0; Dmax=0;
            int scan=need>0 ? Math.Min(limit,need) : limit;
            for(int r=1;r<=H/2;r++) {
                int best=-1;
                for(int i=r;i<=scan;i+=H){
                    if(at[i]>0){best=i;break;}
                    int j=i+H-2*r;
                    if(j<=scan&&at[j]>0){best=j;break;}
                }
                if(best<0)missing++;else if(best>Dmax)Dmax=best;
            }
            Console.WriteLine("m={0} n={1} q={2} b={3} t={4} layer={5} active={6} radius={7} misses={8} D={9}",m,n,q,b,t,layer,active,R,missing,Dmax);
            if((need>=0&&missing==0&&R>=radius)||layer==rounds)break;
            layer++;Require(layer<250);
        }
        if(missing>0){
            for(int r=1;r<=H/2;r++) {
                bool ok=false;
                for(int i=r;i<=limit;i+=H) if(at[i]>0||(i+H-2*r<=limit&&at[i+H-2*r]>0)){ok=true;break;}
                if(!ok)left.Add(r);
            }
        }
        if(need>=0)Require(missing==0&&R>=radius);
        return left;
    }
    public static void Large(){
        var l=Kernel(4,16,5,1,1,67834631,-1,0,4);
        Console.WriteLine("uncovered positive classes "+String.Join(",",l));
    }
}
