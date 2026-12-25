"""Exact near-convex windmill certificate. Coordinates are multiplied by 6.
The small parameter is d>0, with longitudinal length 4+d and t=d**8.
Sparse integer polynomial arithmetic, no floating point.
"""
from itertools import product,combinations
from fractions import Fraction
from functools import lru_cache
K=8
A=((0,0),(4,0),(4,6),(0,6),(0,0),(0,4),(-6,4),(-6,0),(0,0),(-4,0),(-4,-6),(0,-6),(0,0),(0,-4),(6,-4),(6,0))
B=((60,0),(7,3),(-18,-64),(21,-38),(0,60),(-21,15),(-70,-39),(7,-15),(-60,0),(9,-45),(38,65),(-12,-68),(0,-60),(27,-31),(80,-4),(62,-48))
C=[(0,0)]*16;C[1]=(0,-7);C[3]=(-152,0)
N=16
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
bound=1000
def sign(a):
 if not a:return 0
 # leading coefficient dominance for 0<d<=1/bound
 lead=a[0][0]; degree=a[-1][0]-lead
 assert abs(a[0][1])*bound**degree>sum(abs(c)*bound**(degree-(i-lead)) for i,c in a[1:]),a
 return 1 if a[0][1]>0 else -1

def point(i):
 out=[]
 for j in range(2):
  a=A[i][j];b=B[i][j];c=C[i][j];d={0:6*a if abs(a)!=6 else 24*(1 if a>0 else -1),2*K:6*c}
  if abs(a)==6:d[1]=6*(1 if a>0 else -1)
  if i%4==3 and a==0:d[K]=4*b;d[K+1]=b
  elif i%4==2 and abs(a)==4:
   bp=B[i-1][j];d[K]=6*bp+4*(b-bp);d[K+1]=b-bp
  else:d[K]=6*b
  out.append(poly(d))
 return tuple(out)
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
def check_squares():
 total=singular=feasible=collapsed=micros=0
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
   junctions={tuple(mul(p,den) for p in P[i]) for i in range(0,N,4)}
   if set(Q)!=junctions:
    print('OTHER',tuple(e+1 for e in es),'side order',[(s[0][0]-den[0][0] if s else None) for s in vvsub(Q[1],Q[0])],flush=True)
    continue
   micros+=1
 print('Assignments',total,'singular',singular,'feasible',feasible,'collapsed',collapsed,'junction squares',micros,flush=True)
 assert total==16200 and singular==0 and feasible==collapsed+micros and micros==16
def check_disk():
 # Actual coordinates in this script are scaled by 6.
 # Center (12,12) = (2,2) unscaled.  The limiting distance is >=12.
 center=(12,12); lim=[tuple(dict(p).get(0,0) for p in v) for v in P];wind=0
 for a,b in zip(lim,lim[1:]+lim[:1]):
  a=tuple(x-y for x,y in zip(a,center)); b=tuple(x-y for x,y in zip(b,center)); d=tuple(y-x for x,y in zip(a,b)); dd=sum(x*x for x in d); ad=sum(x*y for x,y in zip(a,d)); aa=sum(x*x for x in a)
  if dd==0 or ad>=0:assert aa>=144
  elif ad<=-dd:assert sum(x*x for x in b)>=144
  else:assert aa*dd-ad*ad>=144*dd
  c=a[0]*b[1]-a[1]*b[0]
  if a[1]<=0<b[1] and c>0:wind+=1
  elif b[1]<=0<a[1] and c<0:wind-=1
 assert wind==1
 # L1 displacement of every moving vertex < 6 on the explicit interval.
 assert all(sum(Fraction(abs(c),bound**i) for a in v for i,c in a if i)<6 for v in P)
 print('Fixed disk of radius 1 (unscaled) centered at (2,2)',flush=True)
if __name__=='__main__':
 check_simple();check_disk();check_squares();print('PASS on 0 < delta <= 1/'+str(bound))
