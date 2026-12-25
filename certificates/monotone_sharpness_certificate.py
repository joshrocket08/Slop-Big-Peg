"""Exact monotone sharpness family P(t)=A+tB for 0<t<=1/10000.
Only Python standard library. Polynomial sign checks via integer leading-term
 dominance. Contact equations and determinant routines adapted from the supplied
 near-convex windmill certificate; A,B from directional_monotonicity_search.zip
 best10.npz. Each square is enumerated in counterclockwise order, up to cyclic
 rotation; no edge can contain three distinct square vertices.
"""
from itertools import product,combinations
from fractions import Fraction
from functools import lru_cache
A=((0,0),(8,0),(8,2),(8,-2),(16,-2),(16,6),(8,6),(8,2),(8,4),(0,4))
B=((4,-33),(-34,-34),(25,-38),(36,-19),(-2,34),(35,21),(38,-23),(25,24),(-13,-38),(-23,-33))
N=len(A)
Z=();ONE=((0,1),)
def poly(d):return tuple(sorted((i,c) for i,c in d.items() if c))
@lru_cache(maxsize=100000)
def add(a,b):
 d=dict(a)
 for i,c in b:d[i]=d.get(i,0)+c
 return poly(d)
@lru_cache(maxsize=100000)
def neg(a):return tuple((i,-c) for i,c in a)
def sub(a,b):return add(a,neg(b))
@lru_cache(maxsize=100000)
def mul(a,b):
 d={}
 for i,c in a:
  for j,e in b:d[i+j]=d.get(i+j,0)+c*e
 return poly(d)
def times(a,k):return tuple((i,c*k) for i,c in a if c*k)
def summ(xs):
 a=Z
 for x in xs:a=add(a,x)
 return a
bound=10000
def sign(a):
 if not a:return 0
 # leading coefficient dominance for 0<d<=1/bound
 lead=a[0][0]; degree=a[-1][0]-lead
 assert abs(a[0][1])*bound**degree>sum(abs(c)*bound**(degree-(i-lead)) for i,c in a[1:]),a
 return 1 if a[0][1]>0 else -1

def point(i):
 return tuple(poly({0:a,1:b}) for a,b in zip(A[i],B[i]))
P=tuple(point(i) for i in range(N))
def vvsub(a,b):return tuple(sub(x,y) for x,y in zip(a,b))
def cross(a,b):return sub(mul(a[0],b[1]),mul(a[1],b[0]))
D=tuple(vvsub(P[(i+1)%N],P[i]) for i in range(N))
# Square equations: q2-(I+J)q1+Jq0=0; q3-Jq1+(J-I)q0=0.
F=(((0,-1),(1,0),(-1,-1),(1,-1)),((-1,1),(-1,-1),(0,1),(-1,0)),((1,0),(0,1),(0,0),(0,0)),((0,0),(0,0),(1,0),(0,1)))
def apply(f,p):return tuple(summ(times(v,k) for k,v in zip(row,p)) for row in f)
ED=tuple(tuple(apply(f,p) for p in D) for f in F)
EP=tuple(tuple(apply(f,p) for p in P) for f in F)
def pair(a,b,i,j):return sub(mul(a[i],b[j]),mul(a[j],b[i]))
def det(cols):
 a,b,c,d=cols
 return summ(times(mul(pair(a,b,i,j),pair(c,d,k,l)),s) for i,j,k,l,s in ((0,1,2,3,1),(0,2,1,3,-1),(0,3,1,2,1),(1,2,0,3,1),(1,3,0,2,-1),(2,3,0,1,1)))
def check_simple():
 for i in range(N):
  assert any(D[i]);assert sign(cross(D[i-1],D[i]))
 for i,j in combinations(range(N),2):
  if j-i in (1,N-1):continue
  a,b=P[i],P[(i+1)%N];c,d=P[j],P[(j+1)%N]
  x=[sign(cross(vvsub(b,a),vvsub(p,a))) for p in (c,d)];y=[sign(cross(vvsub(d,c),vvsub(p,c))) for p in (a,b)]
  assert x[0]*x[1]>0 or y[0]*y[1]>0 or any(abs(sum(sign(sub(p[k],q[k])) for p in (a,b) for q in (c,d)))==4 for k in (0,1)),(i,j,x,y)
 print('Simple and genuine corners',flush=True)
def check_geometry():
 # Unique horizontal extrema p10 and p6. Two strictly monotone chains.
 assert [sign(d[0]) for d in D]==[1,1,1,1,1,-1,-1,-1,-1,1]
 area2=summ(cross(P[i],P[(i+1)%N]) for i in range(N))
 assert sign(area2)==1
 assert any(sign(cross(D[i-1],D[i]))<0 for i in range(N))
 # The center (12,2) lies strictly between edges 4 and 6 (1-based).
 center=(poly({0:12}),poly({0:2}))
 for i in (3,5):
  j=(i+1)%N
  assert sign(sub(P[i][0],center[0]))*sign(sub(P[j][0],center[0]))==-1
  assert sign(cross(D[i],vvsub(center,P[i])))==1
 # Every limit edge stays >=4 away from (12,2); vertex displacement <=70t
 # by L1 norm, so every moving segment stays >=4-70t away.
 for i in range(N):
  a=tuple(x-y for x,y in zip(A[i],(12,2)))
  b=tuple(x-y for x,y in zip(A[(i+1)%N],(12,2)))
  d=tuple(y-x for x,y in zip(a,b));dd=sum(x*x for x in d)
  ad=sum(x*y for x,y in zip(a,d));aa=sum(x*x for x in a)
  if dd==0 or ad>=0:assert aa>=16
  elif ad<=-dd:assert sum(x*x for x in b)>=16
  else:assert aa*dd-ad*ad>=16*dd
 assert max(sum(map(abs,b)) for b in B)<=70
 assert 4*bound>70
 # All vertices between -2-19t and 6+21t, hence r<=4+20t.
 for p in P:
  assert sign(sub(p[1],poly({0:-2,1:-19})))>=0
  assert sign(sub(poly({0:6,1:21}),p[1]))>=0
 print('Strict horizontal monotonicity, nonconvexity, 4-70t <= r <= 4+20t',flush=True)

def limit(a,b):
 if not a:return Fraction(0)
 assert a[0][0]>=b[0][0],(a,b)
 return Fraction(a[0][1],b[0][1]) if a[0][0]==b[0][0] else Fraction(0)

def check_squares():
 total=singular=feasible=collapsed=0; limits={}; nonzero=[]; centers=[]
 for es in product(range(N),repeat=4):
  if es!=min(es[k:]+es[:k] for k in range(4)) or max(es.count(e) for e in set(es))>2:continue
  total+=1; cols=tuple(ED[k][e] for k,e in enumerate(es)); den=det(cols)
  if not den:singular+=1;print('SINGULAR',es,flush=True);continue
  sg=sign(den);rhs=tuple(neg(summ(EP[k][e][j] for k,e in enumerate(es))) for j in range(4)); nums=[]
  for k in range(4):
   num=det(cols[:k]+(rhs,)+cols[k+1:]);nums.append(num)
   if sg*sign(num)<0 or sg*sign(sub(den,num))<0:break
  else:
   feasible+=1
   Q=[tuple(add(mul(p,den),mul(d,u)) for p,d in zip(P[e],D[e])) for e,u in zip(es,nums)]
   if Q[0]==Q[1]:collapsed+=1;continue
   S=summ(mul(v,v) for v in vvsub(Q[1],Q[0])); R=mul(den,den)
   assert sign(S)==1
   # Compare four times each square center, with denominator den.
   c=tuple(summ(q[k] for q in Q) for k in range(2))
   for z,d0 in centers:
    assert any(sign(sub(mul(c[k],d0),mul(z[k],den)))!=0 for k in range(2))
   centers.append((c,den))
   v=limit(S,R);limits[v]=limits.get(v,0)+1
   print('square',tuple(e+1 for e in es),'limit squared',v, 'Q limit',[[str(limit(z,den)) for z in q] for q in Q],flush=True)
   nonzero.append((es,S,R))
 print('total',total,'singular',singular,'feasible',feasible,'collapsed',collapsed,'limits',limits)
 assert total==2430 and singular==0 and feasible==23 and collapsed==20
 assert limits=={Fraction(16):2,Fraction(32):1}
 # The square contacting edges 4,5,6,8 is maximal on the entire interval.
 es,S,R=nonzero[-1];assert es==(3,4,5,7)
 for _,s,r in nonzero[:-1]:assert sign(sub(mul(S,r),mul(s,R)))==1
 # Exact first-order coefficient of maximum side squared: -68.
 assert limit(sub(S,times(R,32)),mul(R,poly({1:1})))==-68
 print('M^2=32-68t+O(t^2); M/r -> sqrt(2). PASS on 0<t<=1/'+str(bound))
 return nonzero
if __name__=='__main__':
 check_simple();check_geometry();check_squares()
