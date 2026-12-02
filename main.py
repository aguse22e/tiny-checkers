import json,os,sys
from urllib.request import Request,urlopen
from urllib.error import HTTPError
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit()
def P(p,b):
 r=Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:return json.load(urlopen(r))
 except HTTPError as e:sys.exit(e.code)
N=[];ST=[-1]*128;JU=[-1]*128;M=[0]*32;K=[0]*32;AV=[0,0,2,4,7,11,16,0]
for q in range(32):
 r=q>>2;f=(q&3)*2+(q>>2&1)
 N.append("abcdefgh"[f]+str(r+1))
 for d,(a,c) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+c
  if 0<=x<8 and 0<=y<8:ST[q*4+d]=x*4+(y>>1)
  x,y=x+a,y+c
  if 0<=x<8 and 0<=y<8:JU[q*4+d]=x*4+(y>>1)
 m=AV[r]
 if 2<=r<=5 and 2<=f<=5:m+=3
 if f==0 or f==7:m-=1
 if r==0:m+=8 if f in(2,6)else(4 if f==4 else 0)
 M[q]=m;K[q]=3*(min(f,7-f)+min(r,7-r))-6
T={};KI=[0]*256;HI=[0]*2048
ND=0;LM=9**9;AB=0;NL=15000;MA=100000
def G(b,w,k,s):
 u=b if s==0 else w;t=w if s==0 else b;o=b|w;mv=[];qv=[]
 m=u
 while m:
  x=m&-m;q=x.bit_length()-1;m^=x
  g=(k>>q)&1;f=0 if g or s<1 else 2;l=3 if g else f+1
  jm(q,g,f,l,o&~x,t,0,(q,),mv,s)
  for d in range(f,l+1):
   y=ST[q*4+d]
   if y>=0 and not(o>>y)&1:
    qv.append((q,y,0,not g and(y>=28 if s==0 else y<4),(q,y)))
 return mv if mv else qv
def jm(q,g,f,l,o,t,tk,ph,mv,s):
 an=0
 for d in range(f,l+1):
  ln=JU[q*4+d]
  if ln<0 or(o>>ln)&1:continue
  md=ST[q*4+d]
  if not(t>>md)&1:continue
  an=1;nt=tk|(1<<md);np=ph+(ln,)
  cr=not g and(ln>=28 if s==0 else ln<4)
  if cr:mv.append((ph[0],ln,nt,1,np))
  else:jm(ln,g,f,l,o&~(1<<md),t&~(1<<md),nt,np,mv,s)
 if not an and tk:mv.append((ph[0],q,tk,0,ph))
def V(b,w,k,s):
 mt=0;ps=0
 m=b
 while m:
  x=m&-m;q=x.bit_length()-1;m^=x
  if(k>>q)&1:mt+=130;ps+=K[q]
  else:mt+=100;ps+=M[q]
 m=w
 while m:
  x=m&-m;q=x.bit_length()-1;m^=x
  if(k>>q)&1:mt-=130;ps-=K[31-q]
  else:mt-=100;ps-=M[31-q]
 n=b.bit_count()+w.bit_count()
 z=mt+ps+mt*(24-n)//96
 return z if s==0 else -z
def AP(b,w,k,s,f,t,cp,cr):
 a=1<<f;z=1<<t
 if s==0:nb=b^a|z;nw=w&~cp
 else:nw=w^a|z;nb=b&~cp
 nk=k&~cp
 if(k>>f)&1:nk^=a|z
 elif cr:nk|=z
 return nb,nw,nk
def SR(b,w,k,s,q,d,al,be,pl):
 global ND,AB
 ND+=1
 if ND>=LM:AB=1;return 0
 if q>=40:return 0
 mv=G(b,w,k,s)
 if not mv:return-MA+pl
 cp=mv[0][2]
 if d<=0 and not cp:return V(b,w,k,s)+len(mv)*2
 ky=b|w<<32|k<<64|s<<96|q<<97
 e=T.get(ky)
 tm=-1;tc=0
 if e:
  tm,tc,ts,td,tf=e
  if td>=d:
   z=ts-pl if ts>MA-200 else ts+pl if ts<-MA+200 else ts
   if tf==1 or(tf==2 and z>=be)or(tf==3 and z<=al):return z
 O(mv,tm,tc,pl,s,k)
 bs=-MA-1;bm=mv[0];a0=al
 for f,t,cp,cr,ph in mv:
  nb,nw,nk=AP(b,w,k,s,f,t,cp,cr)
  z=-SR(nb,nw,nk,s^1,0 if cp else q+1,d-1,-be,-al,pl+1)
  if AB:return 0
  if z>bs:bs=z;bm=(f,t,cp,cr,ph)
  if z>al:al=z
  if al>=be:
   if cp==0 and not cr:
    pk=f|t<<5
    if KI[pl]!=pk:KI[pl]=pk
    HI[s*1024+f+t*32]+=d*d+1
   break
 ts=bs+pl if bs>MA-200 else bs-pl if bs<-MA+200 else bs
 T[ky]=(bm[0]|bm[1]<<5,bm[2],ts,d,3 if bs<=a0 else(2 if bs>=be else 1))
 return bs
def O(mv,tm,tc,pl,s,k):
 def z(m):
  f,t,cp,cr,ph=m;pk=f|t<<5
  if pk==tm and cp==tc:return 6000000
  if cp:return 5000000+(cp.bit_count()*4+(cp&k).bit_count())*2+(1 if cr else 0)
  if cr:return 4000000
  if pk==KI[pl]:return 3000000
  return min(HI[s*1024+f+t*32],1<<20)
 mv.sort(key=z,reverse=True)
def R(b,w,k,s,q):
 global ND,AB,LM
 mv=G(b,w,k,s)
 if len(mv)==1:return mv[0]
 ND=0;best=mv[0];od=[(m,0)for m in mv];d=1
 while d<=64:
  AB=0;LM=10**9 if d==1 else NL;al=-MA-1
  for i,(m,_)in enumerate(od):
   f,t,cp,cr,ph=m
   nb,nw,nk=AP(b,w,k,s,f,t,cp,cr)
   z=-SR(nb,nw,nk,s^1,0 if cp else q+1,d-1,-MA-1,-al,1)
   if AB:break
   od[i]=(m,z)
   if z>al:al=z
  if AB:break
  od.sort(key=lambda x:-x[1])
  best=od[0][0]
  if od[0][1]>=MA-200:break
  d+=1
 return best
def Q(p):
 f=p.split();b=w=k=0
 for i,c in enumerate(f[0]):
  v='bBwW'.find(c)
  if v>=0:
   if v<2:b|=1<<i
   else:w|=1<<i
   if v&1:k|=1<<i
 return b,w,k,f[1]=='w',int(f[2])
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b,w,k,s,q=Q(g["position"])
  mv=R(b,w,k,s,q)
  g=P("/move",{"game":g["game"],"move":''.join(N[x]for x in mv[4])})
