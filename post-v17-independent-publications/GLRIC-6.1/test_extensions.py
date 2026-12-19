"""Author review 4, independent finite checks for I through K."""
from fractions import Fraction as F
from itertools import combinations,product
assert __debug__
assert F(1,100)*(F(3,5)-F(1,5))*1000-1==3
assert 1-F(1,400)*400==0
for n in range(21):
 a=F(1,4)*F(1,2)**n
 assert a/(a+a+F(1,2))==F(1,2*(1+2**n))
print("I: deterrence, tie and 21 posteriors passed")
N=0
for masses in product(range(4),repeat=5):
 if not sum(masses):continue
 for k in range(1,6):
  assert max(map(sum,combinations(masses,k)))==sum(sorted(masses,reverse=True)[:k])
  N+=1
assert F(10,1000)==F(1,100)
print("J:",N,"ranked-list checks passed")
def W(p,v,d,c=0): return p*max(v,d)+(1-p)*d-c
N=0
for i,j,k,l in product(range(11),range(11),range(21),range(4)):
 p,d,v,c=F(i,10),F(j,10),F(k,4),F(l,10)
 w=W(p,v,d,c)
 assert (w>=1)==(p*max(0,v-d)>=1-d+c)
 assert w>=max(p*v,d)-c
 N+=1
p=F(3,20)
assert [W(p,v,d) for v,d in [(5,F(19,20)),(5,F(1,5)),(5,F(4,5)),(F(3,2),F(4,5)),(F(3,2)+F(19,30),F(4,5))]]==[F(623,400),F(23,25),F(143,100),F(181,200),1]
print("K:",N,"delay and information comparisons passed, including costs. Five worked values checked separately.")
