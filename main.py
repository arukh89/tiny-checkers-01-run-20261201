import os,json,urllib.request as U
E=os.environ["MAKEFUN_ENV_URL"]
D=((1,-1),(1,1),(-1,-1),(-1,1))
def Q(r,f):return r*4+(f-(r&1))//2 if 0<=r<8 and 0<=f<8 and(f-r)%2==0 else-1
ST=[];JP=[];MR=[];CN=[];VM=[];VK=[]
for q in range(32):
 r=q//4;f=(q%4)*2+(r&1);MR.append(Q(7-r,7-f));ST.append([Q(r+dr,f+df)for dr,df in D]);JP.append([(Q(r+dr,f+df),Q(r+2*dr,f+2*df))for dr,df in D]);CN.append(sum(1<<t for k in range(1,8-r)for f2 in range(f-k,f+k+1)for t in[Q(r+k,f2)]if t>=0));c=min(f,7-f)
 VM.append(100+r*4+c*2+6*(r==0)-2*(c==0));VK.append(200+min(r,7-r)*3+c*3)
CNW=[sum(1<<MR[t]for t in range(32)if CN[MR[q]]>>t&1)for q in range(32)]
RW=(0,0,3,8,16,30,50)
VL=[[VM,VK],[[-VM[MR[q]]for q in range(32)],[-VK[MR[q]]for q in range(32)]]]
TT={};ND=0;LM=0
def gn(B,W,K,sd):
 us=(B,W)[sd];ms=[];cs=[]
 md=((0,1),(2,3))[sd]
 def jm(fr,sq,kg,oc,tm,cp):
  got=0
  for d in range(4)if kg else md:
   mi,to=JP[sq][d]
   if to>=0 and tm>>mi&1 and not oc>>to&1:
    got=1;t=cp|1<<mi;cr=not kg and to//4==7-7*sd
    if cr:ms.append(fr|to<<5);cs.append(t)
    else:jm(fr,to,kg,oc&~(1<<mi),tm&~(1<<mi),t)
  if not got and cp:ms.append(fr|sq<<5);cs.append(cp)
 m=us
 while m:
  b=m&-m;q=b.bit_length()-1;m^=b;jm(q,q,K>>q&1,(B|W)&~b,(W,B)[sd],0)
 if ms:return ms,cs
 m=us
 while m:
  b=m&-m;q=b.bit_length()-1;m^=b
  for d in range(4)if K>>q&1 else md:
   t=ST[q][d]
   if t>=0 and not(B|W)>>t&1:ms.append(q|t<<5);cs.append(0)
 return ms,cs
def mk(B,W,K,sd,sc,m,cp):
 fr=m&31;to=m>>5&31;fb=1<<fr;tb=1<<to;kg=K>>fr&1
 ds=-VL[sd][kg][fr];c=cp
 while c:
  b=c&-c;q=b.bit_length()-1;c^=b;ds-=VL[1-sd][K>>q&1][q]
 B,W=(B&~fb|tb,W&~cp)if sd==0 else(B&~cp,W&~fb|tb);K=K&~(fb|cp)|(tb if kg or to//4==7-7*sd else 0)
 return B,W,K,sc+ds+VL[sd][K>>to&1][to]
def ev(B,W,K,sc):
 e=24-(B|W).bit_count();s=sc+sc*e//128+((B&K).bit_count()-(W&K).bit_count())*e*5
 for m,cn,en,sg in((B&~K,CN,W,1),(W&~K,CNW,B,-1)):
  while m:
   b=m&-m;q=b.bit_length()-1;m^=b
   if not cn[q]&en:s+=sg*RW[q//4*sg+7*(sg<0)]
 return s
def nm(B,W,K,sd,qt,sc,dp,al,be,pl):
 global ND;ND+=1
 if ND>LM:raise Exception
 if qt>=40:return 0
 ky=(B,W,K,sd,qt);e=TT.get(ky);tm=e[2]if e else-1
 if e and e[0]//4>=dp and pl:
  fl=e[0]&3
  if fl==0:return e[1]
  if fl==1 and e[1]>=be:return e[1]
  if fl==2 and e[1]<=al:return e[1]
 ms,cs=gn(B,W,K,sd)
 if not ms:return pl-10**5
 if dp<1 and not cs[0]:return ev(B,W,K,sc)*(1-2*sd)
 od=sorted(range(len(ms)),key=lambda i:(-(ms[i]==tm),-(cs[i]and 100+cs[i].bit_count()*10)));a=al;bs=-9**9;bm=ms[od[0]]
 for oi,i in enumerate(od):
  m=ms[i];cp=cs[i]
  B2,W2,K2,s2=mk(B,W,K,sd,sc,m,cp)
  nq=0 if cp else qt+1
  if oi==0:s=-nm(B2,W2,K2,1-sd,nq,s2,dp-1,-be,-a,pl+1)
  else:
   rd=dp>2 and not cp and oi>2
   s=-nm(B2,W2,K2,1-sd,nq,s2,dp-1-rd,-a-1,-a,pl+1)
   if s>a and(rd or s<be):s=-nm(B2,W2,K2,1-sd,nq,s2,dp-1,-be,-a,pl+1)
  if s>bs:bs=s;bm=m
  if s>a:a=s
  if a>=be:break
 TT[ky]=(dp*4+(bs>=be)+2*(bs<=al),bs,bm);return bs
def rt(B,W,K,sd,qt,sc,bd):
 global ND,LM;ms,cs=gn(B,W,K,sd);ND=0;LM=bd
 for dp in range(39):
  try:nm(B,W,K,sd,qt,sc,dp+1,-9**9,9**9,0)
  except Exception:break
 bm=TT.get((B,W,K,sd,qt),(0,0,ms[0]))[2];return bm,cs[ms.index(bm)]
def P(p,b):return json.load(U.urlopen(U.Request(E+p,json.dumps(b).encode(),{"content-type":"application/json"})))
SP=0
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  ps=g["position"].split();B=W=K=0
  for i,ch in enumerate(ps[0]):
   B|=(ch in"bB")<<i;W|=(ch in"wW")<<i;K|=(ch in"BW")<<i
  sd=ps[1]=="w";qt=int(ps[2]);sc=sum(VL[0][K>>i&1][i]for i in range(32)if B>>i&1)+sum(VL[1][K>>i&1][i]for i in range(32)if W>>i&1)
  lm={}
  for z in g["legal_moves"]:
   sq=[Q(int(z[i+1])-1,ord(z[i])-97) for i in range(0,len(z),2)]
   cp=0
   for x,y in zip(sq,sq[1:]):
    if abs(y-x)>6:cp|=1<<Q((x//4+y//4)//2,((x%4)*2+(x//4&1)+(y%4)*2+(y//4&1))//2)
   lm[sq[0]|sq[-1]<<5|cp<<10]=z
  b=min((7,7,9,14,21,28,35,40)[min(g["level"],7)]*1000,5000 if SP>14000 else 9000 if SP>12000 else 16000 if SP>10000 else 99000);bm,cp=rt(B,W,K,sd,qt,sc,b);SP+=ND//1000;g=P("/move",{"game":g["game"],"move":lm[bm|cp<<10]})
