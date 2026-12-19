from fractions import Fraction as Q
from itertools import product
from math import prod
rates=[]
for probs in [(5,5,5,5),(8,8,2,2),(8,2,8,2)]:
    s=m=mass=0
    for row in product(range(2),repeat=4):
        a,b,c,d=row
        weight=prod(Q(p if x else 10-p,10) for p,x in zip(probs,row))
        mass+=weight
        s+=weight*(a+b!=c+d)
        m+=weight*(a+c!=b+d)
    assert mass==1
    rates.append((s,m))
print('shift, machine',rates)
u,v=Q('.8464'),Q('.4864')
assert rates==[(Q(5,8),)*2,(u,v),(v,u)]
for p,w in zip(map(Q,['0','.1','.3']),map(Q,['-.07','.05464','.11'])):
    a=u*p
    solo=max(0,a-Q('.04'),2*a-Q('.18'))
    assert 2*a-Q('.07')-solo==w
    print('prior, posterior for flag, premium',p,a/(a+p*v+(1-2*p)*Q(5,8)),w)
for J,budgets in [(12,[8,9]),(20,[10,14,15]),(60,[43,44])]:
    j=J//12
    q=Q(12,J)
    r=Q(J,12)-j
    mix=[(0,0,1-q),(J,j,q*(1-r)),(J,j+1,q*r)]
    assert sum(w*x for x,y,w in mix)==12 and sum(w*y for x,y,w in mix)==1
    for B in budgets:
        def g(x,y):return min(x,Q(x*B,x+y or 1))
        def h(x,y):return Q(B*((J+2*j+1)*x-J*y),(J+j)*(J+j+1))
        assert all(g(x,y)>=h(x,y) for x in range(J+1) for y in range(81))
        val=sum(w*g(x,y) for x,y,w in mix)
        assert val==h(12,1) and (val>8)==(B==budgets[-1])
        print('cap, budget, sharp minimum',J,B,val)
for m in [3,4]:
    gross=max(sum(k==x for k,x in enumerate(rule)) for rule in product(range(m),repeat=4))
    net=[Q(gross-1,4)-c for c in [Q('.55'),Q('.85')]]
    assert [x>0 for x in net]==[m==4,False]
    print('responses, net gains',m,net)
