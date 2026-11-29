import json,math,os
W1=10;QF=.85;FL=.8;DE=.12;BI=.3
def q(a,f):
 a=sorted(a);return a[min(len(a)-1,int(f*len(a)))]
def m(a):
 a=sorted(a);n=len(a);return a[n//2]if n%2 else(a[n//2-1]+a[n//2])/2
def S(t,v):
 n=len(t);y=[math.log(x) for x in v]
 fl=[0]*n
 for i in range(n):
  r=[]
  lo=y[max(0,i-W1):i];hi=y[i+1:i+1+W1]
  if lo:r.append(q(lo,QF))
  if hi:r.append(q(hi,QF))
  if r and y[i]<sum(r)/len(r)-FL:fl[i]=1
 if any(fl):
  L=m([y[i] for i in range(n) if fl[i]])
  for i in range(n):
   if y[i]<L+.5:fl[i]=1
 a=[i for i in range(n) if not fl[i]];M=len(a)
 if M<15:return"insufficient_data",None
 at=[t[i] for i in a];ay=[y[i] for i in a]
 if at[-1]-at[0]<14:return"insufficient_data",None
 c=max(1,int(M*.6));b0=m(ay[:c]);k=0
 while k<M and ay[M-1-k]>b0+BI:k+=1
 if 2<=k<=5:
  p=ay[:M-k]
  if p and m(p[-max(1,len(p)//4):])<b0+BI:
   d=(at[M-k-1]+at[M-k])/2
   if at[-1]-d<7:return"insufficient_data",None
 B=min(48,max(12,M//3));t0=at[0];t1=at[-1];sp=t1-t0
 bn=[[]for _ in range(B)]
 for j in range(M):
  bn[min(int((at[j]-t0)/sp*B),B-1)].append(ay[j])
 bt=[];bl=[]
 for b in range(B):
  if bn[b]:bt.append(t0+(b+.5)*sp/B);bl.append(m(bn[b]))
 nb=len(bl)
 if nb<4:return"no_change",None
 e3=max(2,nb//3);e=m(bl[:e3]);la=m(bl[-max(1,nb//4):]);pk=max(bl)
 th=e+max(DE,min(.3,.15*(pk-e)))
 oi=None
 for i in range(nb):
  if bl[i]>th:
   nx=bl[i+1:i+4]
   if nx and m(nx)>th:oi=i;break
   if not nx:oi=i;break
 if oi is None:
  ht=e+max(.5,2*DE);j=0;best=None
  while j<M:
   if ay[j]>ht:
    k=j
    while k+1<M and ay[k+1]>ht:k+=1
    cn=k-j+1;s=at[k]-at[j]
    if cn>=3 and s>=3 and(best is None or s>best[0]):best=(s,j,k)
    j=k+1
   else:j+=1
  if best:
   s,j,k=best;af=ay[k+1:]
   if af:
    lm=m(af[-max(1,len(af)//4):]);p2=q(ay[j:k+1],.9)
    if lm<e+.4*(p2-e):
     return"spike_recovery",at[j]if j==0 else(at[j-1]+at[j])/2
  return"no_change",None
 on=bt[oi-1]if oi else bt[oi]
 ee=la-e;pr=q(ay,.95);pe=pr-e
 if pe>DE and ee<.4*pe:return"spike_recovery",R(at,ay,e,on,th)
 if ee>DE:
  g=max(1,nb//8);ls=m(bl[-g:]);ps=m(bl[-2*g:-g])if nb>=2*g else e
  if ls>ps+.75*DE:return"sustained_rise",R(at,ay,e,on,th)
  return"step_stable",R(at,ay,e,on,th)
 if pe>DE:return"spike_recovery",R(at,ay,e,on,th)
 return"no_change",None
def R(at,ay,b,ap,th):
 rt=b+max(.06,.4*(th-b))
 for j in range(len(at)):
  if at[j]>=ap and ay[j]>rt:
   nx=ay[j:j+3]
   if len(nx)>=2 and m(nx)>rt:
    return at[0]if j==0 else(at[j-1]+at[j])/2
 for j in range(len(at)):
  if at[j]>=ap and ay[j]>th:
   return at[0]if j==0 else(at[j-1]+at[j])/2
 return at[-1]
def main():
 ip=os.environ.get("MAKEFUN_INPUT_DIR","/input");op=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
 os.makedirs(op,exist_ok=True)
 for nm in sorted(os.listdir(ip)):
  if not nm.endswith(".in"):continue
  d=json.load(open(os.path.join(ip,nm)))
  t=d["timestamps"];v=d["values"];lb,on=S(t,v)
  if lb in("sustained_rise","step_stable","spike_recovery"):
   on=t[0]if on is None else min(max(on,t[0]),t[-1])
  else:on=None
  open(os.path.join(op,nm[:-3]+".out"),"w").write(json.dumps({"label":lb,"onset_time":on})+"\n")
if __name__=="__main__":main()
