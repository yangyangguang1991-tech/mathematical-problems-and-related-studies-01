"""Independent reconstruction using coefficient recursion and a degree bound."""
from pathlib import Path
import json


def multiply(series,h):
    for i in range(len(series)-1,h-1,-1):
        series[i] -= series[i-h]


def divide(series,h):
    for i in range(h,len(series)):
        series[i] += series[i-h]


def polynomial():
    # A common denominator (1-q)(1-q^2)(1-q^3)(1-q^5)*b_3^2
    # has degree 35. After clearing, both sides have degree <=213.
    size = 214
    F = [0]*size
    for j in (1,2,3):
        a = [0]*size
        v = 2*j*j
        a[v],a[v+j],a[v+3*j] = 2,-3,1
        for i in range(2,2*j+1,2):
            divide(a,i)
            divide(a,i)
        F = [u+v for u,v in zip(F,a)]
    divide(F,3)
    divide(F,5)
    for index,value in [(3,3),(5,3),(7,1),(9,2),(11,1),(13,1)]:
        F[index] += value
        for j in range(index+7,size,2):
            F[j] -= value
    for j in range(16,size):
        F[j] -= 1
    for h in [20]*2+[30]*4:
        multiply(F,h)
    file = Path(__file__).resolve().parents[1]/'support'/'set-01'/'certificate.json'
    expected = json.loads(file.read_text(encoding='utf-8'))['W']
    assert F[:179]==expected and len(expected)==179 and not any(F[179:])
    assert min(expected)==0 and sum(x>0 for x in expected)==166
    assert sum(expected)==253125 and max(expected)==7837
    print('Coefficients through degree 213 agree after padding by zeros.')
    print('Minima and maxima by block of 20:')
    for i in range(0,179,20):
        print(i,min(expected[i:i+20]),max(expected[i:i+20]))


def injection():
    # Generate each partition once and test injectivity on each domain.
    def generate(rem,lo=2):
        if not rem:
            yield ()
        for j in range(lo,rem+1):
            for tail in generate(rem-j,j):
                yield (j,)+tail
    count = 0
    for n in range(2,21):
        parts = list(generate(n))
        for m in range(3,10):
            for C in range(2,m+1):
                for D in range(C+2,m+2):
                    d = D-C
                    seen = set()
                    for row in parts:
                        h = sum(int((k-D)%m==0)-int((k-C)%m==0) for k in row)
                        if h<=0:
                            continue
                        v = [k+d if (k-C)%m==0 else k-d if (k-D)%m==0 else k for k in row]
                        image = tuple(sorted(v+[d]*h))
                        assert min(image)>=2 and sum(image)==n and image not in seen
                        excess = sum(int((k-C)%m==0)-int((k-D)%m==0) for k in image)
                        assert excess == h*(1+(C==d))
                        seen.add(image)
                        count += 1
                    assert (n,) not in seen if (n-C)%m==0 else True
    print('Images checked:',count)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    polynomial()
    injection()
