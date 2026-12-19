"""Enumerate the constructed model in Appendix L. Python 3 standard library."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
import csv
assert __debug__
records=[]
for a,b,c,d in product(range(2),repeat=4):
    s=a+b!=c+d
    m=a+c!=b+d
    records.append((a,b,c,d,int(s),int(m),int(s or m),1+int(not s)))
with open('reports.csv','w',newline='') as f:
    w=csv.writer(f)
    w.writerow('day1 day2 night1 night2 shift machine either checks_shift_first'.split())
    w.writerows(records)
pairs=[x[4:6] for x in records]
counts=Counter(pairs)
assert counts=={(1,1):8,(1,0):2,(0,1):2,(0,0):4}
assert F(sum(x[-1] for x in records),16)==F(11,8)
print('L1',dict(counts),'early checks',F(11,8))
for a,b,c,d in product(range(9),repeat=4):
    # masses in order 00,01,10,11
    assert b+c+d-max(b+d,c+d)==min(b,c)
print('L2: 6560 nonzero weight grids plus zero identity')
plans=[p for k in range(3) for p in product(range(2),repeat=k)]
def hit(x,p):return int(any(x[i] for i in p))
def gross(p):return F(sum(hit(x,p) for x in pairs),16)
for i in range(2):
    outside=max(gross(p)-sum(F(4 if j==i else 14,100) for j in p) for p in plans)
    team=gross((0,1))-F(7,100)
    assert (outside,team,team-outside)==(F('0.585'),F('0.68'),F('0.095'))
    for cents in range(101):
        gain=team-max(outside,gross((0,1))-F(cents,100))
        assert (gain>0)==(cents>7) and (gain==0)==(cents==7)
print('L3: 7 plans per party, 101 substitute prices each. Outside, team, gain:',outside,team,team-outside)
for p,q in product(plans,repeat=2):
    net=F(sum(hit(x,p)*(1-hit(x,q))-hit(x,q)*(1-hit(x,p)) for x in pairs),16)
    assert net==gross(p)-gross(q)
print('L4: 49 ordered comparisons')
for j in range(101):
    r=F(j,100)
    combined=sum(1-r if s and m else int(s or m) for s,m in pairs)/F(16)
    assert combined-gross((0,))==(2-8*r)/16
    assert (combined>gross((0,)))==(j<25)
print('L5: 101 displacement probabilities. Break-even 1/4')
