# Copyright (c) 2027 Aegis Solis
# SPDX-License-Identifier: MIT
"""Checks for 0.3. Integer cents, exact discounted totals, no external dependencies."""
from itertools import product
from fractions import Fraction as F
from functools import lru_cache
import csv
def task(k,w):
    return max([(0,0),(40,100),(36,42+k)],key=lambda x:w*x[0]-x[1])
# Numerators share one implicit power of the denominator per remaining date.
def game(prices,bonuses,d,up=None,myopic=False,top=3):
    num,den=d.numerator,d.denominator
    routes=[(0,0,'')]*(top+1);unit=1
    hist=[]
    for t in reversed(range(len(prices))):
        new=[]
        for s in range(top+1):
            opts=[s]+([s-1] if s else [])+([s+1] if up is not None and s<top else [])
            cand=[]
            for v in opts:
                h,c=task(prices[t],v)
                if v<s:c-=bonuses[t][s-1]
                if v>s:c+=(up[t][s] if isinstance(up[t],tuple) else up[t])
                H,C,path=routes[v]
                a=h*unit+num*H;b=c*unit+num*C
                cand.append((s*h-c if myopic else s*a-b,(a,b,str(v)+path)))
            new.append(max(cand,key=lambda x:x[0])[1])
        routes=new;hist.append(routes);unit*=den
    return hist[::-1]
def finite():
    n=0
    for env in product([1,10,30,40,45,60],repeat=3):
      for gs in product([(0,0,0),(1,1,1),(25,25,25),(0,5,40)],repeat=3):
       for d in map(F,['0','1/5','1/2','1']):
        a,b=[game(env,gs,d,myopic=m) for m in [False,True]]
        for A,B in zip(a,b):
         for s,((h,c,r),(j,k,t)) in enumerate(zip(A,B)):
            assert all(i>=u for i,u in zip(r,t)) and h>=j and s*h-c>=s*j-k
            if s:
                x,y,_=A[s-1];assert h>=x and s*h-c>=s*x-y
        n+=1
    print('T1 finite games',n)
    for m,path in [(True,'22'),(False,'10')]:
        assert game([10,40],[(0,0,0),(100,0,0)],F(1),myopic=m)[0][2][2]==path
    print('T1 adverse schedule verified')
    for d,r in [(100,'210'),(200,'332'),(215,'222'),(250,'332')]:
        assert game([1,45,1],[(5,5,5)]*3,F(d,1000))[0][3][2]==r
    for j in range(1001):
        d=F(j,1000)
        assert game([10,40,10],[(1,1,1)]*3,d)[0][3][2]==('332' if 56*d*d+25*d>=1 else '210')
    print('Reference discounts 1001 and four nonmonotone probes agree')
def restore():
    n=0
    for env in product([10,30,40,60],repeat=3):
     for G in product([0,1,30,70],repeat=3):
      for d in map(F,['0','1/3','4/5','1']):
       costs=[max([0]+[G[j]*d**(j-t) for j in range(t+1,3)]) for t in range(3)]
       for z in (0,1):
        hist=game(env,[(g,)*3 for g in G],d,up=[c+z for c in costs])
        assert all(int(r[0])<=w for stage in hist for w,(_,_,r) in enumerate(stage))
        n+=1
    print('T3 games with raises available including at zero',n)
    assert game([10,10],[(0,)*3,(10,)*3],F(1),up=[1,100])[0][2][2]=='32'
    print('T3 cheap cycle verified')
# Exhaust all deterministic, period-two Markov strategies of a level,
# conditioning only on lower-level equilibria, solve the implied continuation exactly.
def periodic(K,g,d):
    rows=[]
    for w in range(4):
        compatible=[]
        for drops in product([0,1] if w else [0],repeat=2):
            def value(i,u):
                if drops[i]:
                    H,C=task(K[i],w-1)
                    return u*H-C+g+d*rows[w-1][1-i][u]
                H,C=task(K[i],w);a=u*H-C
                if drops[1-i]:return a+d*value(1-i,u)
                h,c=task(K[1-i],w)
                return (a+d*(u*h-c))/(1-d*d)
            V=[[value(i,u) for u in range(4)] for i in range(2)]
            if w:
                best=[]
                for i in range(2):
                    H,C=task(K[i],w);h,c=task(K[i],w-1)
                    best.append(int(w*h-c+g+d*rows[w-1][1-i][w]>w*H-C+d*V[1-i][w]))
                if tuple(best)!=drops:continue
            compatible.append((drops,V))
        assert len(compatible)==1
        drops,V=compatible[0];rows.append(V)
        yield drops
def limits():
    n=0
    with open('periodic.csv','w',newline='') as f:
      out=csv.writer(f);out.writerow(['k1_cents','k2_cents','gain_cents','stable','first_certified_grid_discount'])
      for K in product([0,1,10,30,40,45,46,60],repeat=2):
       for g in (1,10,25,70):
        stable=[0];loss=[]
        for w in range(1,4):
            def val(k,v):
                h,c=task(k,v);return w*h-c
            x=sum(val(k,w)-val(k,stable[-1]) for k in K)
            if x:stable.append(w);loss.append(x)
        for d in map(F,['1/2','9/10','99/100','999/1000','9999/10000','99999/100000']):
            if not loss or min(loss)*d**4>3*g*(1-d*d):break
        else:raise AssertionError
        out.writerow([*K,g,'/'.join(map(str,stable)),str(d)])
        for delta in (d,(1+d)/2):
            got=list(periodic(K,g,delta))
            assert got==[(0,0) if w in stable else (1,1) for w in range(4)]
            n+=1
    print('T2 periodic games at certified discounts',n)
    def pick(w):return max([(0,0),(50,100),(40,70)],key=lambda z:w*z[0]-z[1])
    assert pick(2)==(40,70) and pick(3)==(50,100)
    assert {3*h-c for h,c in (pick(2),pick(3))}=={50}
    print('T2 counterexample to identical conduct verified')
def sweep():
    n=b=0
    for L,R,g in product(range(30),range(31,46),range(1,30)):
        if L+g>=30:continue
        assert game([L,R,L],[(g,)*3]*3,F(0))[0][3][2]=='210'
        if L:n+=1
        else:b+=1
    assert (n,b)==(6090,435)
    print('Old strict region',n,'boundary',b)
if __name__=='__main__':finite();limits();restore();sweep()
def edge_checks():
 n=0
 for prices in product([10,40],repeat=3):
  for gs in product([(1,5,20),(10,0,30),(20,5,1),(0,0,0)],repeat=3):
   for d in [F(1,3),F(3,4),F(1)]:
    costs=[tuple(max([0]+[gs[j][e]*d**(j-t) for j in range(t+1,3)]) for e in range(3)) for t in range(3)]
    hist=game(prices,gs,d,up=costs)
    assert all(int(r[0])<=w for stage in hist for w,(_,_,r) in enumerate(stage))
    n+=1
 print('T3 additional games with edge-specific costs',n)
if __name__=='__main__':edge_checks()
