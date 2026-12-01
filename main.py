import json,os,sys,urllib.request,urllib.error
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("no env")
F="abcdefgh"
NB=[];JP=[]
for s in range(32):
 r=s//4;f=(s%4)*2+r%2;st=[];jm=[]
 for dr,df in((1,1),(1,-1),(-1,1),(-1,-1)):
  r1,f1=r+dr,f+df;r2,f2=r+2*dr,f+2*df
  st.append(r1*4+f1//2 if 0<=r1<8 and 0<=f1<8 else -1)
  jm.append((st[-1],r2*4+f2//2 if 0<=r2<8 and 0<=f2<8 else -1))
 NB.append(st);JP.append(jm)
VAL=[[0]*32 for _ in range(5)]
for s in range(32):
 r=s//4;f=(s%4)*2+r%2;cen=3-abs(f*2-7)//2
 VAL[2][s]=295+8*cen;VAL[4][s]=-VAL[2][s]
 VAL[1][s]=100+6*r+(7 if 1<f<6 else 0)+(9 if r==6 else 0)
 VAL[3][s]=-100-6*(7-r)-(7 if 1<f<6 else 0)-(9 if r==1 else 0)
def nm(s):
 r=s//4;return F[(s%4)*2+r%2]+str(r+1)
def dfs(bb,pos,pc,ds,foe,sd,cap,path):
 found=False;kg=pc%2==0
 for d in ds:
  mid,land=JP[pos][d]
  if mid<0 or land<0 or bb[mid]not in foe or bb[land]:continue
  nb=bb[:];nb[pos]=0;nb[mid]=0;vv=300 if bb[mid]%2==0 else 100
  pr=not kg and land//4==(7 if sd==0 else 0)
  nb[land]=pc+1 if pr else pc;found=True
  if pr:cap.append((nb,path+(land,),vv))
  else:dfs(nb,land,pc,ds,foe,sd,cap,path+(land,))
 if not found and len(path)>1:cap.append((bb,path,10))
def gen(b,sd):
 cap=[];qui=[];own=(1,2)if sd==0 else(3,4);foe=(3,4)if sd==0 else(1,2)
 for s,p in enumerate(b):
  if p not in own:continue
  kg=p%2==0;ds=range(4)if kg else((0,1)if sd==0 else(2,3))
  dfs(b,s,p,ds,foe,sd,cap,(s,))
  for d in ds:
   t=NB[s][d]
   if t>=0 and not b[t]:
    nb=b[:];nb[s]=0;pr=not kg and t//4==(7 if sd==0 else 0)
    nb[t]=p+1 if pr else p;qui.append((nb,(s,t),50 if pr else 0))
 return cap if cap else qui
def ev(b):
 sc=0
 for s,p in enumerate(b):
  if p:sc+=VAL[p][s]
 return sc
TT={};ND=[0];LIM=8000;KL={}
class Ab(Exception):pass
def sr(b,sd,d,al,be,ply):
 ND[0]+=1
 if ND[0]>LIM:raise Ab
 ms=gen(b,sd)
 if not ms:return -100000+ply*10
 sg=1 if sd==0 else -1
 if d<=0:
  if len(ms[0][1])>1 and abs(ms[0][1][1]//4-ms[0][1][0]//4)==2:d=1
  else:return sg*ev(b)
 key=(bytes(b),sd);hit=TT.get(key);tm=None
 if hit:
  hd,hv,hf,tm=hit
  if hd>=d:
   if hf==0:return hv
   if hf==1 and hv>=be:return hv
   if hf==2 and hv<=al:return hv
 al0=al;best=-10**9;bm=None
 if len(ms)>1:ms.sort(key=lambda m:(m[0]!=tm,m[1]not in KL.get(ply,()),-m[2]))
 for nb,path,vv in ms:
  val=-sr(nb,1-sd,d-1,-be,-al,ply+1)
  if val>best:best=val;bm=nb
  if best>al:al=best
  if al>=be:
   if vv==0:KL.setdefault(ply,[]).append(path);KL[ply]=KL[ply][-2:]
   break
 TT[key]=(d,best,1 if best>=be else 2 if best<=al0 else 0,bm)
 return best
def choose(pos,legal):
 f=pos.split();b=[{".":0,"b":1,"B":2,"w":3,"W":4}[c] for c in f[0]]
 sd=0 if f[1]=="b" else 1
 ms=gen(b,sd)
 if len(ms)==1:return "".join(nm(x)for x in ms[0][1])
 by={"".join(nm(x)for x in m[1]):m for m in ms}
 cand=[by[x]for x in legal if x in by]or ms
 best=cand[0]
 if len(TT)>150000:TT.clear()
 for d in range(1,40):
  ND[0]=0;cur=None;ca=-10**9
  try:
   al=-10**9
   for nb,path,vv in sorted(cand,key=lambda m:m is not best):
    val=-sr(nb,1-sd,d-1,-10**9,-al,1)
    if cur is None or val>ca:ca=val;cur=(nb,path,vv)
    if val>al:al=val
  except Ab:break
  if cur is not None:best=cur
  if ND[0]<LIM//4 and d>=14:break
 return "".join(nm(x)for x in best[1])
def post(pth,body):
 rq=urllib.request.Request(U+pth,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(rq)as rs:return json.load(rs)
 except urllib.error.HTTPError as e:sys.exit(f"{pth}: HTTP {e.code}")
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
