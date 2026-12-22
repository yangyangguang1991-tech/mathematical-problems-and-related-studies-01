"""Check the credited upper witness for A205535 using the defining ring."""
from pathlib import Path
from json import loads
def symbol(a,n):
    sign=1
    a%=n
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5):sign=-sign
        if n%4==3 and a%4==3:sign=-sign
        a,n=n%a,a
    return sign if n==1 else 0
def case14():
    p=Path(__file__).resolve().parent.parent/"code/transition/witness.json"
    data=loads(p.read_text(encoding="utf-8-sig"))
    n,y=int(data["N"]),int(data["y"])
    if not (n%2==1 and 1<data["factor"]<n and n%data["factor"]==0 and y>10**150):
        raise ValueError("data")
    if symbol(y*y-4,n)!=-1:
        raise ArithmeticError("symbol")
    for t in (y,-y):
        a,b=1,0
        for digit in bin(n+1)[2:]:
            a,b=(a*a-b*b)%n,(2*a*b+t*b*b)%n
            if digit=='1':
                a,b=(2*a-b)%n,(a+(2+t)*b)%n
        if (a,b)!=((5+2*t)%n,0):
            raise ArithmeticError("identity")
    print("014: the supplied factor and symbol and both quotient-ring identities hold.")
    print("This tests the particular upper witness only.")
if __name__=="__main__":
    case14()
