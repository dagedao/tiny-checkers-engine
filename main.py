import os,json,urllib.request as R
N=[];A=[];B=[];C=[];D=[];E=[];F=[]
for i in range(32):
 r=i//4;f=2*(i%4)+(r&1);N.append(chr(97+f)+str(r+1))
 a=[];b=[];c=[];d=[];e=[];g=[]
 for dr,df in((1,1),(1,-1),(-1,1),(-1,-1)):
  x=r+dr;y=f+df
  if 0<=x<8 and 0<=y<8:
   j=x*4+(y//2 if x%2==0 else (y-1)//2);e.append(j)
   (a if dr>0 else b).append(j)
   x+=dr;y+=df
   if 0<=x<8 and 0<=y<8:
    k=x*4+(y//2 if x%2==0 else (y-1)//2);g.append((j,k))
    (c if dr>0 else d).append((j,k))
 A.append(a);B.append(b);C.append(c);D.append(d);E.append(e);F.append(g)
P=[];Q=[]
for i in range(32):
 r=i//4;f=2*(i%4)+(r&1)
 P.append([3,2,4,7,11,17,26,40][r]+(4 if 2<=f<=5 and 2<=r<=5 else 2 if 1<=f<=6 and 1<=r<=6 else 0))
 Q.append(8 if 2<=f<=5 and 2<=r<=5 else 4 if 1<=f<=6 and 1<=r<=6 else 0)
def V(b,s):
 v=sum((100+P[i] if p=='b' else 300+Q[i] if p=='B' else -100-P[31-i] if p=='w' else -300-Q[31-i] if p=='W' else 0) for i,p in enumerate(b))
 return v if s=='b' else -v
def H(b,s,i,ec,pa,tk,sc,out):
 p=b[i];J=F[i] if p.isupper() else (C[i] if s=='b' else D[i]);an=0
 for m,k in J:
  if b[m] in ec and b[k]=='.':
   an=1;v=b[m];w=100+200*v.isupper();b[k]=p;b[i]='.';b[m]='.'
   if (p=='b' and k//4==7)or(p=='w' and k//4==0):
    b[k]=p.upper();out.append((pa+(k,),tk+(m,),1000*(len(tk)+1)+sc+w+300))
   else:H(b,s,k,ec,pa+(k,),tk+(m,),sc+w,out)
   b[i]=p;b[k]='.';b[m]=v
 if not an and tk:out.append((pa,tk,1000*len(tk)+sc))
def G(b,s):
 cp=[];qu=[];oc='bB' if s=='b' else 'wW';ec='wW' if s=='b' else 'bB'
 for i,p in enumerate(b):
  if p not in oc:continue
  S=E[i] if p.isupper() else (A[i] if s=='b' else B[i]);t=Q if p.isupper() else P
  for j in S:
   if b[j]=='.':qu.append(((i,j),(),t[j]-t[i]+(200 if j//4==(7 if p=='b' else 0) else 0)))
  H(b,s,i,ec,(i,),(),0,cp)
 if cp:cp.sort(key=lambda m:-m[2]);return cp
 qu.sort(key=lambda m:-m[2]);return qu
def ap(b,m):
 pa,tk,_=m;st,en=pa[0],pa[-1];pc=b[st];sv=[b[t] for t in tk]
 b[en]=pc;b[st]='.'
 for t in tk:b[t]='.'
 if en//4==(7 if pc=='b' else 0):b[en]=pc.upper()
 return pc,sv
def un(b,m,pc,sv):
 pa,tk,_=m;st,en=pa[0],pa[-1]
 b[st]=pc;b[en]='.'
 for t,c in zip(tk,sv):b[t]=c
class Z(Exception):pass
NN=0;BL=0;T={}
def S(b,s,d,al,be,pl):
 global NN
 NN+=1
 if NN>BL:raise Z
 a0=al;bm=0;e=0;k=0
 if d>0:
  k=''.join(b)+s;e=T.get(k)
  if e and e[0]>=d and(e[2]==0 or(e[2]==1 and e[1]>=be)or(e[2]==2 and e[1]<=al)):return e[1]
 ms=G(b,s)
 if not ms:return -99999+pl
 if d<=0:
  bs=V(b,s)
  if not ms[0][1]or pl>36:return bs
  al=max(al,bs)
 else:bs=-10**9
 if e and e[3]:ms.sort(key=lambda m:m!=e[3])
 o='w' if s=='b' else 'b'
 for m in ms:
  pc,sv=ap(b,m)
  try:v=-S(b,o,d-1,-be,-al,pl+1)
  finally:un(b,m,pc,sv)
  if v>bs:bs=v;bm=m
  if bs>al:al=bs
  if al>=be:break
 if d>0:
  if len(T)>400000:T.clear()
  T[k]=(d,bs,2 if bs<=a0 else 1 if bs>=be else 0,bm)
 return bs
def K(b,s,ms):
 global BL
 if len(ms)==1:return ms[0]
 BM=24000+240000//(32-b.count('.'))
 if NN>9000000:BM//=2
 if NN>15000000:BM//=4
 BL=NN+BM;bs=ms[0];o='w' if s=='b' else 'b'
 for d in range(1,13):
  al=-10**9;bv=-10**9;bm=ms[0]
  try:
   for m in ms:
    pc,sv=ap(b,m)
    try:v=-S(b,o,d-1,-10**9,-al,1)
    finally:un(b,m,pc,sv)
    if v>bv:bv=v;bm=m
    if bv>al:al=bv
  except Z:break
  bs=bm
 return bs
U=os.environ.get('MAKEFUN_ENV_URL','')
def Pt(p,o):
 with R.urlopen(R.Request(U+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'}),timeout=9) as r:return json.load(r)
def M():
 g=Pt('/game',{})
 while 1:
  if g['status']=='done':
   print('done',g['games'],g['wins'],g['draws'],g['losses'],flush=True);return
  if g['status']=='over':
   print('game',g['game'],g['level'],g['outcome'],g['plies'],flush=True)
   g=Pt('/game',{});continue
  b=list(g['position'][:32]);s=g['position'][33]
  ms=G(b,s);em=g.get('legal_moves')or[]
  m=K(b,s,ms);mv=''.join(N[i] for i in m[0])
  if em and mv not in em:
   mv=em[0]
   for mm in ms:
    s2=''.join(N[i] for i in mm[0])
    if s2 in em:mv=s2;break
  try:g=Pt('/move',{'game':g['game'],'move':mv})
  except Exception as e:
   print('err',e,flush=True);g=Pt('/game',{})
M()
