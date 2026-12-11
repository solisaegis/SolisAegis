"""Exact strategic witnesses with an independent binomial log-tail calculation."""
from fractions import Fraction as F
from itertools import product
from math import log, sqrt
import json
from scipy.stats import binom,norm
from scipy.special import expit
import numpy as np

def at_zero(r,s):
    P=(r,1-r,F(0));Q=(1-r-s,r,s)
    assert min(Q)>=0 and sum(Q)==1
    # Dual Bayes lower bound at the likelihood elbow; also test equal errors directly.
    assert Q[0]*P[1]>=Q[1]*P[0]
    assert P[0]==1-Q[0]-Q[2]==r
    return str(sum(q for p,q in zip(P,Q) if p==0))

def interval(w):
    lo,hi=F(0),F(1)
    for W,k,a,b,g in [(w,1000,F(1,20),F(9,20),F(1)),(F(8101,3500)-w,F(1,4),F(1,4),F(1,4),F(491,3500))]:
        A=k*W*a-g; B=k*(W*b-g/2)
        if B>0:lo=max(lo,-A/B)
        elif B<0:hi=min(hi,-A/B)
        elif A<0:return None
    return [str(lo),str(hi),lo<=hi]

def critical(n,s):
    # Avoid underflow in the rare P tail by log mass and reverse log-add.
    p,q=.25,.75
    j=np.arange(n+1)
    lf=np.logaddexp.accumulate(binom.logpmf(j,n,p)[::-1])[::-1]
    d=binom.sf(j-1,n,q)
    klog=n*.5*log(3)+s*sqrt(n*.75)*log(3)
    scores=(d-np.exp(lf))*expit(-lf-klog)
    return [n,s,round(float(max(scores)),8),round(float(norm.sf(s)),8)]

def main():
    zero=[at_zero(r,m*(1-2*r)/(1-r)) for r,m in product([F(1,10),F(1,4),F(2,5),F(1,2)],[F(0),F(1,4),F(1,2),F(1)])]
    mid=[interval(w) for w in [F(1,20),F(1,2),F(1)]]
    assert [x[-1] for x in mid]==[True,False,True]
    clt=[critical(n,s) for n,s in product([200,2000,20000],[-1,0,1])]
    assert all(abs(v-target)<.035 for n,s,v,target in clt if n==20000)
    print(json.dumps(dict(zero_cap=zero,T8=mid,critical_normal=clt),indent=2))
if __name__=='__main__':main()
