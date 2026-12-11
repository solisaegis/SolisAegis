"""Independent targeted checks; not a human review or proof of originality."""
from fractions import Fraction as F
from itertools import product
from math import log,sqrt
from scipy.stats import binom,norm
import numpy as np
from scipy.special import expit

def minimax_binary_test(P,Q):
    # Exhaust cube vertices and intersections of f + d = 1 with cube edges.
    # Any minimax optimum can be taken at one of these vertices of the split cube.
    N=len(P); vertices=set(product([F(0),F(1)],repeat=N))
    for i in range(N):
        for other in product([F(0),F(1)],repeat=N-1):
            u=list(other); u.insert(i,F(0)); z=P[i]+Q[i]
            if z:
                v=(1-sum((p+q)*x for p,q,x in zip(P,Q,u)))/z
                if 0<=v<=1: u[i]=v; vertices.add(tuple(u))
    return min(max(sum(p*x for p,x in zip(P,u)),1-sum(q*x for q,x in zip(Q,u))) for u in vertices)

count=0
for j in range(1,16):
    r=F(j,30)
    for m in range(21):
        s=F(m,20)*(1-2*r)/(1-r)
        P=(r,1-r,F(0));Q=(1-r-s,r,s)
        assert min(Q)>=0 and sum(Q)==1
        assert minimax_binary_test(P,Q)==r
        for k in [F(1,9),F(4),F(1000)]:
            rho=max((sum((q-p)*x for p,q,x in zip(P,Q,u)))/(1+k*sum(p*x for p,x in zip(P,u))) for u in product([F(0),F(1)],repeat=3) if sum(p*x for p,x in zip(P,u))==0)
            assert rho==s
            count+=1
print('T3 independent split-cube minimax and zero-cap capacity:', count,'exact comparisons')
# T8: directly derive constraints with fractions, no imported verifier.
W=F(8101,3500)
for w in [F(1,20),F(1,2),F(1)]:
    lower,upper=F(0),F(1)
    for wi,k,g,q0,q1 in [(w,F(1000),F(1),F(1,20),F(19,20)),(W-w,F(1,4),F(491,3500),F(1,4),F(3,4))]:
        a=k*wi*q0-g; b=k*wi*(q1-F(1,2))-g*k/2
        if b>0:lower=max(lower,-a/b)
        elif b<0:upper=min(upper,-a/b)
        else:assert a>=0
    expected=w!=F(1,2)
    assert (lower<=upper)==expected
    print('T8 w1',w,'interval',lower,upper,'feasible',expected)
# T5: fresh parameters; directly sum log mass under P and Q using scipy logpmf.
# For Q>P the optimal alarm is an upper tail; the linear-fractional objective
# admits a deterministic threshold at a vertex, including all and no alarm.
for p,q in [(.2,.6),(.45,.85)]:
    z1=log(q/p);z0=log((1-q)/(1-p));D=q*z1+(1-q)*z0;V=q*(1-q)*(z1-z0)**2
    for n in [500,5000,50000]:
        j=np.arange(n+1)
        lp=np.logaddexp.accumulate(binom.logpmf(j,n,p)[::-1])[::-1]
        lq=np.logaddexp.accumulate(binom.logpmf(j,n,q)[::-1])[::-1]
        for s in [-1.,0.,1.]:
            logk=n*D+s*sqrt(n*V)
            rho=float(max(0,np.max((np.exp(lq)-np.exp(lp))*expit(-logk-lp))))
            goal=float(norm.sf(s))
            print('T5',p,q,n,s,'rho',round(rho,8),'normal',round(goal,8))
            if n==50000:assert abs(rho-goal)<.02
# Zero variance conditioning on support A; optimize through all binary vertices.
for p in [F(1,5),F(1,2),F(4,5)]:
 for n in range(1,9):
  for k in [F(1,7),F(1),1/(p**n),3/(p**n)]:
   P=(p**n,1-p**n); Q=(F(1),F(0));
   opt=max(sum((q-a)*x for a,q,x in zip(P,Q,u))/(1+k*sum(a*x for a,x in zip(P,u))) for u in product([F(0),F(1)],repeat=2))
   assert opt==(1-p**n)/(1+k*p**n)
print('T5 zero variance:',3*8*4,'exact comparisons')
print('PASS')
