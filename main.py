import json,os,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
M=100000
NB=12000
F="abcdefgh"
A=[0,0,2,4,7,11,16,0]
D=((1,-1),(1,1),(-1,-1),(-1,1))
I=lambda r,f:r*4+(f>>1)if 0<=r<8 and 0<=f<8 else -1
S=[];J=[];P=[];Q=[]
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 S.append([I(r+a,f+b)for a,b in D])
 J.append([I(r+2*a,f+2*b)for a,b in D])
 v=A[r]+3*(2<=r<=5 and 2<=f<=5)-(f in(0,7))+[0,0,8,0,4,0,8,0][f]*(r==0)
 P.append(v)
 Q.append(3*(min(f,7-f)+min(r,7-r))-6)
Y=lambda s,q:q>=28 if s==0 else q<4
def jp(t,q,k,a,b,o,e,c,O,s):
 h=0
 for d in range(a,b+1):
  l=J[q][d]
  if l<0 or o>>l&1:continue
  m=S[q][d]
  if not e>>m&1:continue
  h=1;v=c|1<<m
  if not k and Y(s,l):O.append((t,l,v))
  else:jp(t,l,k,a,b,o^1<<m,e^1<<m,v,O,s)
 if not h and c:O.append((t,q,c))
def gn(B,W,K,s):
 u=B if s==0 else W;e=W if s==0 else B;o=B|W;O=[]
 m=u
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;k=K>>q&1
  a,b=(0,3)if k else((0,1)if s==0 else(2,3))
  jp(q,q,k,a,b,o^l,e,0,O,s)
 if O:return O
 m=u
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;k=K>>q&1
  a,b=(0,3)if k else((0,1)if s==0 else(2,3))
  for d in range(a,b+1):
   t=S[q][d]
   if t>=0 and not o>>t&1:O.append((q,t,0))
 return O
def ap(B,W,K,s,f,t,c):
 if s==0:B=B^1<<f|1<<t;W&=~c
 else:W=W^1<<f|1<<t;B&=~c
 K&=~c
 if K>>f&1:K=K^1<<f|1<<t
 elif Y(s,t):K|=1<<t
 return B,W,K
def ev1(B,K,r):
 m=0;p=0
 while B:
  l=B&-B;q=l.bit_length()-1;B^=l;t=q if r==0 else 31-q
  if K>>q&1:m+=130;p+=Q[t]
  else:m+=100;p+=P[t]
 return m,p
def ev(B,W,K,s):
 a,b=ev1(B,K,0);c,d=ev1(W,K,1);m=a-c;p=b-d;n=(B|W).bit_count()
 z=m+p+int(m*(24-n)/96)
 return z if s==0 else -z
T={};KL=[[0,0]for _ in range(128)];H=[0]*2048;NN=[0,0]
class Ab(Exception):pass
def ok(m,t,K,s,p):
 f,w,c=m;u=Y(s,w)and not K>>f&1
 if t and f==t[0] and c==t[1]:return 1<<30
 if c:return(1<<28)+(c.bit_count()*4+(c&K).bit_count())*8+u
 if u:return 1<<27
 k=f*32+w
 if k==KL[p][0]:return(1<<26)+1
 if k==KL[p][1]:return 1<<26
 return min(H[s*1024+k],(1<<26)-1)
def sr(B,W,K,s,d,a,b,p,q,y):
 NN[0]+=1
 if NN[0]>=NN[1]>0:raise Ab
 if q>=40:return 0
 z=gn(B,W,K,s)
 if not z:return -M+p
 if y>=400:return 0
 if p>=128:return ev(B,W,K,s)
 c=z[0][2]!=0
 if d<=0 and not c:return ev(B,W,K,s)
 if d<0:d=0
 k=B|W<<32|K<<64|s<<96|q<<97;e=T.get(k);t=None
 if e:
  if e[1]>=d:
   r=e[2]
   if r>M-128:r-=p
   elif r<-M+128:r+=p
   if e[0]==1:return r
   if e[0]==2 and r>=b:return r
   if e[0]==3 and r<=a:return r
  t=(e[3],e[4])
 z.sort(key=lambda m:ok(m,t,K,s,p),reverse=True)
 a0=a;bs=-M-1;bm=z[0]
 for m in z:
  f,w,c=m;B2,W2,K2=ap(B,W,K,s,f,w,c)
  r=-sr(B2,W2,K2,1-s,d-1,-b,-a,p+1,0 if c else q+1,y+1)
  if r>bs:bs=r;bm=m
  if r>a:a=r
  if a>=b:
   if not c and not Y(s,w):
    u=f*32+w
    if KL[p][0]!=u:KL[p][1]=KL[p][0];KL[p][0]=u
    H[s*1024+u]+=d*d+1
   break
 r=bs
 if r>M-128:r+=p
 elif r<-M+128:r-=p
 T[k]=(3 if bs<=a0 else 2 if bs>=b else 1,d,r,bm[0],bm[2])
 return bs
def rt(B,W,K,s,q,y):
 z=gn(B,W,K,s)
 if len(z)==1:return z[0]
 o=list(z);b=z[0];NN[0]=0
 for d in range(1,65):
  NN[1]=0 if d==1 else NB;a=-M-1;SC=[]
  try:
   for m in o:
    f,w,c=m;B2,W2,K2=ap(B,W,K,s,f,w,c)
    r=-sr(B2,W2,K2,1-s,d-1,-M-1,-a,1,0 if c else q+1,y+1);SC.append(r)
    if r>a:a=r
  except Ab:break
  PR=sorted(zip(SC,o),key=lambda t:t[0],reverse=True);o=[m for _,m in PR];b=o[0]
  if PR[0][0]>=M-128:break
 return b
def rq(p,b):
 r=u.Request(U+p,data=json.dumps(b).encode());return json.load(u.urlopen(r))
def ps(t):
 z=t.split();B=W=K=0
 for i,c in enumerate(z[0]):
  v=1<<i
  if c in 'bB':B|=v
  elif c in 'wW':W|=v
  if c in 'BW':K|=v
 return B,W,K,0 if z[1]=='b' else 1,int(z[2])
def cp(p):
 c=0
 for a,b in zip(p,p[1:]):
  if abs((b>>2)-(a>>2))==2:
   for d in range(4):
    if J[a][d]==b:c|=1<<S[a][d]
 return c
while 1:
 t=rq("/game",{})
 if t["status"]=="done":break
 while t["status"]=="your_move":
  B,W,K,s,q=ps(t["position"]);T.clear();m=rt(B,W,K,s,q,t["plies"]);mv=t["legal_moves"][0]
  for y in t["legal_moves"]:
   z=[(int(b)-1)*4+(F.index(a)>>1)for a,b in zip(y[::2],y[1::2])]
   if z[0]==m[0] and z[-1]==m[1] and cp(z)==m[2]:mv=y;break
  t=rq("/move",{"game":t["game"],"move":mv})
