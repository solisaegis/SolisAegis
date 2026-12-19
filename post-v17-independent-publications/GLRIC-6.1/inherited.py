"""GL3 tile and public waiting tests. Exact arithmetic, no random draws."""
from math import ceil
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations,product,combinations_with_replacement
tile=[0]+[1<<j for j in range(10)]+[3<<(2*j) for j in range(5)]
req=[sum(1<<j for j in s) for s in combinations(range(10),5)]
hist=Counter(tuple(sorted(Counter(x&m for x in tile).values(),reverse=True)) for m in req)
assert sorted(hist.values())==[32,60,160]
def ln(n):
 t=Q(n-1,n+1)
 v=2*sum(t**k/k for k in range(1,151,2))
 return v,v+2*t**151/151/(1-t*t)
def ent(cell):
 a,b=ln(2)
 return (4-sum(n*ln(n)[1] for n in cell)/(16*a),4-sum(n*ln(n)[0] for n in cell)/(16*b))
def show(label,l,h):print(label,'in billionths',int(l*10**9),ceil(h*10**9))
for c,n in hist.items():show((n,c),*ent(c))
lo,hi=[sum(n*ent(c)[i] for c,n in hist.items())/252 for i in range(2)]
show('mean',lo,hi)
a,b=[max(ent(c)[i] for c in hist) for i in range(2)]
show('maximum',a,b)
assert Q(239265,100000)<lo<hi<Q(239275,100000)
assert Q(2405635,10**6)<a<b<Q(2405645,10**6)
# P5H. Discount 1/2. Two dates with one public fair coin at each node.
zero=(Q(0),Q(0));total=0
for values in product(product((-1,0,1),repeat=2),repeat=2):
 for p in product((Q(0),Q(1,2),Q(1)),repeat=2):
    sets=[{zero},{zero}];top=[zero,zero]
    for _ in range(2):
        out=[];best=[]
        for x in (0,1):
            def wait(u,v):
                return tuple(values[x][i]+(p[x]*u[i]+(1-p[x])*v[i])/2 for i in (0,1))
            y=wait(*top)
            best.append(y if min(y)>=0 else zero)
            branches={zero}
            for u,v in product(*sets):
                w=wait(u,v)
                if min(w)>=0:branches.add(w)
            out.append({tuple((a+b)/2 for a,b in zip(u,v)) for u,v in combinations_with_replacement(branches,2)})
            assert best[-1] in out[-1]
            assert all(a<=best[-1][0] and b<=best[-1][1] for a,b in out[-1])
        sets,top=out,best
    total+=1
print('two-state public lottery cases PASS',total)
