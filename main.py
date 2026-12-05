import os,sys,json,http.client
from urllib.parse import urlparse
D=[]
for i in range(32):
 r,c=i//4,i%4;f=2*c+(r&1);t=[]
 for a,e in((-1,-1),(-1,1),(1,-1),(1,1)):
  x,y=r+a,f+e
  if 0<=x<8 and 0<=y<8:
   u,v=r+2*a,f+2*e
   t.append((a,x*4+(y>>1),u*4+(v>>1) if 0<=u<8 and 0<=v<8 else -1))
 D.append(t)
def E(b):
 s=0
 for i,p in enumerate(b):
  if p:
   r=i//4;f=2*(i%4)+(r&1)
   if p>2:r=7-r;f=7-f
   v=100+7*r+(4 if 2<=f<=5 else 0)+(3 if r==0 else 0) if p&1 else 175+6-abs(r-3.5)-abs(f-3.5)
   s+=v if p<3 else -v
 return s
def R(b,s,q,o,path,took,out,pv):
 man=pv&1;f=1 if s==0 else -1;g=7 if s==0 else 0;n=False
 for a,j,k in D[q]:
  if man and a!=f:continue
  if k>=0 and b[j] and (b[j]-1)//2!=s and b[k]==0:
   n=True;v=b[j];b[q]=0;b[j]=0
   if man and k//4==g:
    b[k]=pv+1;out.append((o,path+(k,),took+(j,),1));b[k]=0
   else:
    b[k]=pv;R(b,s,k,o,path+(k,),took+(j,),out,pv);b[k]=0
   b[j]=v;b[q]=pv
 if not n and path:out.append((o,path,took,0))
def G(b,s):
 c=[]
 for i,p in enumerate(b):
  if p and (p-1)//2==s:R(b,s,i,i,(),(),c,p)
 if c:return c
 m=[]
 for i,p in enumerate(b):
  if p and (p-1)//2==s:
   f=1 if s==0 else -1;g=7 if s==0 else 0
   for a,j,k in D[i]:
    if p&1 and a!=f:continue
    if b[j]==0:m.append((i,(j,),(),1 if p&1 and j//4==g else 0))
 return m
def A(b,m):
 o,q,t,w=m;n=b[:];v=n[o];n[o]=0
 for j in t:n[j]=0
 n[q[-1]]=v+1 if w else v
 return n
T={};K=[[0,0] for _ in range(64)];N=[0];L=16000
class X(Exception):pass
def S(b,s,d,al,be,pl):
 N[0]+=1
 if N[0]>L:raise X
 y=(bytes(b),s,d);e=T.get(y)
 if e:
  v,f,_=e
  if f==0 or f==1 and v>=be or f==2 and v<=al:return v
  if f==1 and v>al:al=v
  elif f==2 and v<be:be=v
 m=G(b,s)
 if not m:return -10000+pl
 if d<=0:
  c=[x for x in m if x[2]]
  if not c or pl>60:return E(b) if s==0 else -E(b)
  m=c
 t=e[2] if e else 0;z=K[pl] if pl<64 else (0,0)
 m.sort(key=lambda x:((0 if x==t else 1 if x==z[0] or x==z[1] else 2),-sum((0,100,175,100,175)[b[j]] for j in x[2]),-x[3]))
 w=-100000;bm=0;a=al
 for x in m:
  v=-S(A(b,x),1-s,d-1,-be,-a,pl+1)
  if v>w:w=v;bm=x
  if v>a:a=v
  if a>=be:
   if not x[2] and pl<64 and x!=K[pl][0]:K[pl][1]=K[pl][0];K[pl][0]=x
   break
 T[y]=(w,2 if w<=al else 1 if w>=be else 0,bm)
 return w
def C(b,s):
 m=G(b,s)
 if len(m)==1:return m[0]
 m.sort(key=lambda x:(-len(x[2]),-x[3]))
 z=m[0];N[0]=0
 for d in range(2,11):
  try:
   o=[];a=-100000
   for x in m:
    v=-S(A(b,x),1-s,d-1,-100000,-a,1);o.append((v,x))
    if v>a:a=v
   o.sort(key=lambda t:-t[0]);z=o[0][1];m=[x for _,x in o]
  except X:break
 return z
def Q(i):return chr(97+2*(i%4)+(i//4&1))+str(i//4+1)
def V(m):return Q(m[0])+"".join(Q(x) for x in m[1])
def P(c,p,o):
 c.request("POST",p,json.dumps(o).encode(),{"Content-Type":"application/json"});return json.loads(c.getresponse().read())
def main():
 u=os.environ.get("MAKEFUN_ENV_URL")
 if not u:print("no env");return 1
 q=urlparse(u);c=http.client.HTTPConnection(q.hostname,q.port or 80)
 while 1:
  g=P(c,"/game",{})
  if g.get("status")=="done":break
  T.clear()
  while g.get("status")=="your_move":
   b=[{".":0,"b":1,"B":2,"w":3,"W":4}[x] for x in g["position"].split()[0]]
   s=0 if g["position"].split()[1]=="b" else 1
   g=P(c,"/move",{"game":g["game"],"move":V(C(b,s))})
   if "error" in g:
    l=g.get("legal_moves") or []
    if not l:return 1
    g=P(c,"/move",{"game":g["game"],"move":l[0]})
 return 0
if __name__=="__main__":sys.exit(main())
