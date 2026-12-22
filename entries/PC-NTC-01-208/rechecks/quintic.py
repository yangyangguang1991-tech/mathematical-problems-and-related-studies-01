"""Small exact certificate for the quintic proof in entry 208."""
from math import comb


def multiply(f,g,N):
    w = [0]*(N+1)
    for t,a in enumerate(f[:N+1]):
        if a:
            for j,b in enumerate(g[:N-t+1]):
                w[t+j] += a*b
    return w


def product(N,powers):
    f = [1]+[0]*N
    for step,exponent in powers:
        for d in range(step,N+1,step):
            for _ in range(abs(exponent)):
                if exponent>0:
                    for j in range(N,d-1,-1):
                        f[j] -= f[j-d]
                else:
                    for j in range(d,N+1):
                        f[j] += f[j-d]
    return f


def divide(x,y):
    assert y[0]==1
    res = []
    for i,v in enumerate(x):
        res.append(v-sum(res[j]*y[i-j] for j in range(i)))
    return res


def main():
    g = product(1354,[(2,3),(1,-2)])
    H = [0]+product(103,[(2,1),(10,3),(1,-3),(5,-1)])
    assert H[:4]==[0,1,3,8]
    assert g[104]==2683725
    high = [g[i] for i in (104,729,1354)]
    f = divide(high,g)
    base = [f[0],f[1],f[2]-3*f[1]]
    assert [x%256 for x in f]==[77,168,88]
    assert [x%256 for x in base]==[77,168,96]
    convolution = multiply(g,H,104)[104]
    assert convolution%256==10
    print('g[104], g[729], g[1354] modulo 256:',*[x%256 for x in high])
    print('S(1) in H, modulo 256:',*[x%256 for x in base])
    print('Coefficient of q^104 in gH, modulo 256:',convolution%256)
    # q^4 xi = g(q)/g(q^25).
    den = [1]+[0]*24
    u = divide(g[:25],den)
    diag = [[],[]]
    for j in range(5):
        a = [1]+[0]*24
        for _ in range(j):
            a = multiply(a,H,24)
        for k,y in enumerate((a,multiply(a,u,24))):
            row = [y[5*i+4*k] for i in range(5)]
            for h in range(j+1):
                c = row[h]
                power = [1]+[0]*4
                for _ in range(h):
                    power = multiply(power,H,4)
                row = [t-c*v for t,v in zip(row,power)]
            diag[k].append(c%2)
    assert diag==[[1]*5,[1]*5]
    print('Starting diagonals:',diag)
    # Expand Chern's monic quintic modulo 2 after translation.
    terms = [(5,0),(4,1),(4,3),(4,5),(3,2),(3,4),(2,1),(2,3),(1,2),(0,1)]
    v = [(i,j) for i in range(6) for j in range(6)
         if sum(comb(a,i)*comb(b,j) for a,b in terms)%2]
    assert [(i,j) for i,j in v if i+j<=5] == [(i,5-i) for i in range(6)]
    print('Number of translated monomials:',len(v))
    odd = [(sum(g[i//5]*H[j-i] for i in range(0,j+1,5)))%2 for j in [1,2,8,4]]
    assert odd==[1]*4
    print('Next bits for the four off-axis witnesses:',odd)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    main()
