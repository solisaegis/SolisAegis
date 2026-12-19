"""Exact illustrative checks, standard Python 3. Run without -O."""
from fractions import Fraction as F
from collections import defaultdict
if not __debug__: raise RuntimeError("Enable assertions")
groups=defaultdict(set)
v=F(1); e=F(3,10); d=F(1,5); g=min(v/2,e)
count=0
for i in range(21):
 for j in range(21-i):
  for k in range(21-i-j):
   h,miss,both,only=[F(x,20) for x in (i,j,k,20-i-j-k)]
   q=both+only
   b=h+both
   net=q*v+h*max(v-e,v/2)+miss*v/2-d-max(v-e,v/2)
   assert net==g-d-(1-q)*v/2+(v/2-g)*h
   groups[q,b].add(h)
   count+=1
for (q,b),values in groups.items():
 assert (min(values),max(values))==(max(0,b-q),min(1-q,b))
print(count,'tables,',len(groups),'margin pairs')
def gain(h):return -F(1,40)+h/5
q=F(3,4);b=F(3,5)
hs=groups[q,b]
assert (gain(min(hs)),gain((1-q)*b),gain(max(hs)))==(-F(1,40),F(1,200),F(1,40))
assert gain(F(7,8)-q)==gain(F(1,8))==0
print('H worst, independent, best:',gain(min(hs)),gain((1-q)*b),gain(max(hs)))
beta=F(9,10);p=F(1,5);K=10;a=F(1,2)
for r in (1,10):
 keep=beta*p*K-a
 reopen=beta*p*max(K-r,0)
 assert keep-reopen==beta*p*min(K,r)-a
 print('reopening cost, keep, reopen, premium:',r,keep,reopen,keep-reopen)
beta=F(1,2)
for f,D in [(0,1),(F(1,10),F(4,5))]:
 w=v/2-d
 W=w/(1-beta+beta*f)
 limit=beta*v/2*(D-f)/(1-beta+beta*D)
 assert (beta*(D-f)*W>=d)==(d<=limit)
 print('alarm rates, cost ceiling, passes:',f,D,limit,d<=limit)
