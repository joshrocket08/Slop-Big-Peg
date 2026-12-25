"""Exact certificate for two 17-vertex and one 16-vertex zero Big Peg families.

Requires Python 3 and NumPy. Integer polynomial coefficients are stored
in int64. For these fixed data, all input coefficients are at most 128
in absolute value. Determinants have degree at most 4 and coefficient
bound 24*16*128**4; products with a linear polynomial and sums of at
most 8 such terms remain far below 2**63.
"""
import numpy as np
import itertools
from functools import lru_cache

J=np.array([[0,-1],[1,0]],dtype=np.int64)
Id=np.eye(2,dtype=np.int64)
F=np.array([np.vstack([J,J-Id]),np.vstack([-Id-J,-J]),
            np.vstack([Id,np.zeros((2,2),dtype=np.int64)]),
            np.vstack([np.zeros((2,2),dtype=np.int64),Id])])
@lru_cache(None)
def tuples(n):
 return np.array([v for v in itertools.product(range(n),repeat=4) if v[0]==min(v) and v==min(v[k:]+v[:k] for k in range(4)) and max(v.count(j) for j in set(v))<=2])


@lru_cache(None)
def perms(r):
 return [(p,(-1)**sum(p[i]>p[j] for i in range(r) for j in range(i+1,r))) for p in itertools.permutations(range(r))]


def mul(a,b):
 out=np.zeros(np.broadcast_shapes(a.shape[:-1],b.shape[:-1])+(a.shape[-1]+b.shape[-1]-1,),dtype=np.int64)
 for i in range(a.shape[-1]):
  out[...,i:i+b.shape[-1]]+=a[...,i,None]*b
 return out


def detpoly(m):
 n,r,_,deg=m.shape
 out=np.zeros((n,r*(deg-1)+1),dtype=np.int64)
 for p,sign in perms(r):
  z=m[:,0,p[0]]
  for i in range(1,r):z=mul(z,m[:,i,p[i]])
  out+=sign*z
 return out


def leading(p):
 nz=p!=0
 k=np.argmax(nz,axis=-1)
 return np.take_along_axis(p,k[...,None],axis=-1)[...,0],k


def exact(A,B,verbose=True):
 # inputs integer A,B
 A=np.asarray(A,dtype=np.int64); B=np.asarray(B,dtype=np.int64)
 P=np.stack([A,B],-1); D=np.roll(P,-1,axis=0)-P; I=tuples(len(A))
 C=np.einsum('kij,njd->knid',F.astype(np.int64),P);E=np.einsum('kij,njd->knid',F.astype(np.int64),D)
 h=-C[np.arange(4),I].sum(1); M=E[np.arange(4),I].transpose(0,2,1,3)
 assert max(np.abs(M).max(),np.abs(h).max(),np.abs(P).max(),np.abs(D).max())<=128
 n=len(I); counts=[]; large=[]; feasible=0; nonzero=[]
 def process(ids,cols,rows,den,fix):
  nonlocal feasible
  if not len(ids):return
  m=M[ids]; rhs=h[ids].copy()
  for j,v in fix.items():
   if v:rhs-=m[:,:,j]
  sub=m[:,rows][:,:,cols]; r=len(cols)
  nums=np.zeros((len(ids),4,r+1),dtype=np.int64)
  for j,v in fix.items():
   if v:nums[:,j]=den
  for j,col in enumerate(cols):
   copy=sub.copy();copy[:,:,j]=rhs[:,rows]
   nums[:,col]=detpoly(copy)
  sign,k=leading(den)
  a0,_=leading(nums);a1,_=leading(den[:,None,:]-nums)
  ok=np.all((a0*sign[:,None]>=0)&(a1*sign[:,None]>=0),axis=1)
  if r<4:
   res=mul(m,nums[:,None,:,:]).sum(2)-mul(h[ids],den[:,None,:])
   ok &= np.all(res==0,axis=(1,2))
  if not np.any(ok):return
  ids=ids[ok];nums=nums[ok];den=den[ok];k=k[ok];feasible+=len(ids)
  es=I[ids]
  side=mul(P[es[:,1]]-P[es[:,0]],den[:,None,:])+mul(D[es[:,1]],nums[:,1,None,:])-mul(D[es[:,0]],nums[:,0,None,:])
  assert np.all(np.where(np.arange(side.shape[-1])[None,None,:]<k[:,None,None],side,0)==0)
  val=np.take_along_axis(side,k[:,None,None],axis=-1)[...,0]
  big=np.any(val!=0,axis=1)
  for idx in range(len(ids)):
   if np.any(side[idx]!=0):
    ks=np.where(np.any(side[idx]!=0,axis=0))[0][0]
    lead=side[idx,:,ks]/den[idx,k[idx]]
    nonzero.append((tuple(int(i)+1 for i in I[ids[idx]]), int(ks-k[idx]), tuple(int(v) for v in side[idx,:,ks]), int(den[idx,k[idx]]), r))
    print('nonzero square',I[ids[idx]]+1,'power',ks-k[idx],'side vector coefficient',lead,'rank',r)
  if np.any(big):
   large.extend(zip(I[ids[big]].tolist(),(val[big]/np.take_along_axis(den[big],k[big,None],axis=-1)).tolist()))
 # determine rank via minors, for each set columns choose one row subset
 rem=np.arange(n)
 for r in range(4,0,-1):
  has_rank=np.zeros(len(rem),dtype=bool)
  for cols0 in itertools.combinations(range(4),r):
   cols=list(cols0); notcols=[j for j in range(4) if j not in cols]
   pending=np.arange(len(rem))
   for rows0 in itertools.combinations(range(4),r):
    rows=list(rows0);ids=rem[pending]
    den=detpoly(M[ids][:,rows][:,:,cols])
    good=np.any(den!=0,axis=1)
    if np.any(good):
     has_rank[pending[good]]=True
     for bits in itertools.product([0,1],repeat=4-r):
      process(ids[good],cols,rows,den[good],dict(zip(notcols,bits)))
    pending=pending[~good]
    if not len(pending):break
  counts.append(int(has_rank.sum()));rem=rem[~has_rank]
  if not len(rem):break
 if verbose:print('tuples',n,'ranks 4..1',counts,'feasible extreme points',feasible,'large',len(large),'remaining',len(rem))
 assert not len(rem)
 return large,nonzero


def crosspoly(a,b):
 return mul(a[0],b[1])-mul(a[1],b[0])


def sgn(p):
 return int(np.sign(leading(p)[0]))


def sep_cert(X,V):
 P=np.stack([X,V],-1);n=len(P);uns=[]
 for i,j in itertools.combinations(range(n),2):
  if (j-i)%n in [1,n-1]:continue
  a,b=P[i],P[(i+1)%n];c,d=P[j],P[(j+1)%n]
  z=[sgn(crosspoly(b-a,c-a)),sgn(crosspoly(b-a,d-a)),sgn(crosspoly(d-c,a-c)),sgn(crosspoly(d-c,b-c))]
  if z[0]*z[1]>0 or z[2]*z[3]>0:continue
  # projections along horizontal or vertical; if all 4 comparisons strictly same sign
  if any(abs(sum(sgn(p[k]-q[k]) for p in [a,b] for q in [c,d]))==4 for k in range(2)):continue
  uns.append((i,j,z))
 # adjacent overlap? consecutive edges not collinear or opposite directions from shared vertex
 adjacent=[]
 for i in range(n):
  u=P[(i-1)%n]-P[i];v=P[(i+1)%n]-P[i]
  if not sgn(crosspoly(u,v)) and sgn(mul(u[0],v[0])+mul(u[1],v[1]))>=0:adjacent.append(i)
 print('unseparated',uns,'bad adjacent',adjacent)
 assert not uns and not adjacent


X=np.array([[0, 0], [0, 4], [-8, 4], [-8, 0], [0, 0], [-4, 0], [-5, -3], [-2, -6], [0, -4], [0, 0], [0, -4], [1, -7], [0, -12], [4, -8], [4, -4], [5, -3], [4, 0]],dtype=np.int64)
V=np.array([[9, 0], [0, 0], [0, -3], [0, 0], [-4, 2], [0, -1], [5, 0], [0, 0], [0, 0], [7, -23], [2, 0], [0, 0], [0, 0], [0, 0], [0, -20], [0, 0], [0, 0]],dtype=np.int64)
V_ALT=np.array([[20, 0], [1, 0], [0, 0], [0, 9], [0, 8], [8, 0], [38, 0], [0, 0], [0, 0], [12, -13], [6, 0], [0, 0], [0, 0], [0, 0], [0, -7], [0, 0], [0, 0]],dtype=np.int64)
X_ALT=np.array([[0, 0], [0, 0], [0, 4], [-8, 4], [-8, 0], [0, 0], [-4, 0], [-5, -3], [-2, -6], [0, -4], [0, 0], [0, -4], [0, -12], [4, -8], [4, -4], [5, -3], [4, 0]],dtype=np.int64)
V_ALT2=np.array([[12, 0], [13, 0], [0, 0], [0, -14], [-16, 0], [-41, 13], [0, 0], [0, 0], [0, 0], [-2, 0], [0, -11], [0, 0], [0, 0], [0, 1], [0, 0], [0, 0], [0, -1]],dtype=np.int64)

def disk_cert(X):
    # O=(2,-2); show distance >=2 from each limiting segment,
    # and winding number 1. All calculations are exact integers.
    O=np.array([2,-2],dtype=np.int64)
    winding=0
    for p,q in zip(X,np.roll(X,-1,axis=0)):
        a=p-O; b=q-O; d=b-a
        dd=int(d@d); ad=int(a@d)
        if dd==0 or ad>=0:
            assert a@a>=4
        elif ad<=-dd:
            assert b@b>=4
        else:
            assert int(a@a)*dd-ad*ad>=4*dd
        cross=int(a[0]*b[1]-a[1]*b[0])
        if a[1]<=0<b[1] and cross>0:
            winding+=1
        elif b[1]<=0<a[1] and cross<0:
            winding-=1
    assert winding==1
    print("Limiting distance >=2; winding number 1")

if __name__=="__main__":
    for name,A,B in [("A: no collapsed edges",X,V),
                     ("B: same graph, other velocities",X,V_ALT),
                     ("C: 16 vertices, removed inner bend and redundant subdivision",np.delete(X_ALT,11,axis=0),np.delete(V_ALT2,11,axis=0))]:
        print("\n"+name)
        n=len(A)
        assert n in (16,17)
        P=np.stack([A,B],-1)
        D=np.roll(P,-1,axis=0)-P
        assert np.all(np.any(D!=0,axis=(1,2)))
        # A nonzero cross-product polynomial at every vertex ensures
        # that all corners are genuine for sufficiently small t.
        for i in range(n):
            assert sgn(crosspoly(D[i-1],D[i])) != 0
        large,nonzero=exact(A,B)
        assert not large
        assert len(nonzero)==1 and nonzero[0][1]==1 and nonzero[0][4]==4
        sep_cert(A,B)
        disk_cert(A)
        print("Certificate passed.")
