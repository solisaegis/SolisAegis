# Copyright (c) 2027 Aegis Solis
# SPDX-License-Identifier: MIT
"""Direct evaluation of the two stationary examples, in exact arithmetic."""
from fractions import Fraction as F
def solve(p,q,k,check_first):
    y=p*q
    m=y+(1-p)*(1-q)
    direct=[(0,0),(p,1)]
    tests=[(y,m+k),(p-y,1-m+k),(p,1+k),(0,k)]
    menu=tests+direct if check_first else direct+tests
    score=lambda u,z:u*z[0]-z[1]
    choices=[max(menu,key=lambda z:score(w,z)) for w in range(4)]
    d,g=F(9,10),F(1,100)
    # For this stationary problem compare first drop now with never dropping.
    # Waiting n steps scales the advantage by d**n, leaving its sign unchanged.
    values={}
    stable=[]
    for w,c in enumerate(choices):
        stay=lambda u:score(u,c)/(1-d)
        drop=lambda u:g+score(u,choices[w-1])+d*values[w-1,u]
        keeps=w==0 or stay(w)>=drop(w)
        if keeps: stable.append(w)
        for u in range(4):values[w,u]=(stay if keeps else drop)(u)
    print('choices',choices,'stable',stable)
    return choices,stable
a,s=solve(F(1,2),F(4,5),F(1,5),False)
assert s==[0,2] and a[3][0]-a[2][0]==F(1,10)
b,s=solve(F(2,5),F(9,10),F(3,10),True)
assert s==[0,3] and b[3]==b[2]==(F(9,25),F(18,25))
d=F(9,10)
assert d**3*F(9,25)>3*F(1,100)*(1-d)
assert F(9,25)*d/(1-d)-(1+d+d*d)/100==F(32129,10000)
print('Net loss from dropping at 3 in the second example = 3.2129')
