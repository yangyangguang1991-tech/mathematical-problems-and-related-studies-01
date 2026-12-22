"""Direct, algebraic and path checks for the bias at fixed perimeter."""
from collections import Counter
from math import comb, exp, log, pi, sqrt


def table(N):
    # All distinct partitions via the paired-step denominator.
    r = [Counter() for _ in range(N+1)]
    r[1][1] = r[2][-1] = r[3][0] = 1
    for n in range(1,N+1):
        for cost,step in ((2,0),(4,0),(3,1),(3,-1)):
            if n>=cost:
                for k,total in r[n-cost].items():
                    r[n][k+step] += total
    return r


def direct(N):
    r = [Counter() for _ in range(N+1)]
    def extend(last,size,k):
        for j in range(last+1,N-size+1):
            delta = k+(1 if j%2 else -1)
            r[j+size][delta] += 1
            extend(j,size+1,delta)
    extend(0,0,0)
    return r


def dyck(N):
    counts = Counter()
    def path(s,y,k):
        if not y:
            counts[len(s)//2,k] += 1
        if len(s)+y < 2*N and not s.endswith('UU'):
            path(s+'U',y+1,k)
        if y and not s.endswith('DD'):
            t = s+'D'
            path(t,y-1,k+(y==1 and t.endswith('UUDUDD')))
    path('',0,0)
    return counts


def main():
    r = table(960)
    assert r[:25] == direct(24)
    H = [1,1,2]
    for i in range(3,61):
        H.append(H[-1]+H[-2]+sum(H[t]*H[i-3-t] for t in range(i-2)))
    marked = dyck(11)
    power = [1]+[0]*60
    cells = paths = 0
    for m in range(1,121):
        power = [sum(power[t]*H[j-t] for t in range(j+1)) for j in range(61)]
        for n in range(1,121):
            extra = n-3*m+2
            target = 0 if extra<0 else (-1)**extra*power[extra//2]
            assert r[n][m]-r[n][-m]==target
            cells += 1
        for N in range(3*m-3,12):
            assert power[N-3*m+3] == sum(comb(k,m-1)*marked[N,k] for k in range(N//3+1))
            paths += 1
    for n in range(1,121):
        total = ties = 0
        for k in range(1,n+1):
            b = (n-k)//2
            total += (-1)**(n-k)*comb(b,(k-1)//2)*comb(b,k//2)
            if k%2 == 0:
                ties += comb((n-k+1)//2,k//2)*comb(b,k//2-1)
        assert sum(r[n][m]-r[n][-m] for m in range(1,n+1)) == total
        assert r[n][0] == ties
    print('Direct partitions through perimeter 24:',sum(sum(a.values()) for a in r[:25]))
    print('Column checks, marked Dyck checks, sum and tie checks:',cells,paths,240)
    rho = (3-sqrt(5))/2
    A = 5**0.25/sqrt(rho)
    print('Perimeter, one maximizing column, location ratio and size ratio (rounded)')
    for n in (60,240,960):
        val,m = max((abs(r[n][k]-r[n][-k]),k) for k in range(1,n+1))
        ratio = exp(log(val)+(n+2)*log(rho)/2+log(n))*sqrt(pi*exp(1)/2)
        print(n,m,format(m*A/sqrt(n),'.5f'),format(ratio,'.5f'))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    main()
