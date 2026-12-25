"""Conservative explicit t interval for the exact TL1-10 certificate.
Record every nonzero polynomial tested for sign/zero or used as determinant,
then prove its leading coefficient dominates all higher terms on 0<t<=T.
"""
from fractions import Fraction as F
import tl1_escape10_certificate as c
P=set()
def record(p):
 if p!=c.Z:P.add(p)
 return p
for name in ('det','cross','dot'):
 fn=getattr(c,name)
 def wrap(*args,fn=fn):return record(fn(*args))
 setattr(c,name,wrap)
old=c.sign
def sign(p):return old(record(p))
c.sign=sign
c.check_simple();c.check_disk();s=c.check_squares();assert s==[((1,4,7,10),2,(F(-691,2),F(-665,2)))]
def dominance(T):
 for p in P:
  k=c.order(p)
  if sum(abs(v)*T**i for i,v in enumerate(p[k+1:],1))>=abs(p[k]):return False
 return True
print('Distinct polynomials recorded:',len(P))
for k in range(2,9):
 T=F(1,10**k);ok=dominance(T);print('T=',T,'dominance:',ok)
 if ok:break
assert ok
