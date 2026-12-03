import json
import os
import re
W=lambda s:re.findall(r'\w+',s)
N=lambda s:[w for w in W(s)if w!='I'and w[0].isupper()]
M='yay hug nap safe vent hype alone game'.split()
I=os.environ.get('MAKEFUN_INPUT_DIR','/input')
O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
for f in os.listdir(I):
 if f[-3:]!='.in':continue
 a,b,H,S=json.load(open(I+'/'+f,encoding='utf-8')).values()
 m={w.lower()for w in W(S)if len(w)>2}
 R=list(dict.fromkeys(n for h in H if h[0]=='u'and m&{w.lower()for w in W(h[6:])}for n in N(h[6:])))
 r=' '.join([a,M['hysdtdasayedlybd'.find((b:=b.lower())[0]+b[-1])//2]]+R)
 C=[W(h[11:].lower())for h in H if h[0]=='c']
 if C and W(r.lower())==C[-1]:r+=' x'
 e=[];s=''
 for n in dict.fromkeys(N(S)):
  if s and len(s)+len(n)>99:e.append(s);s=''
  s+=n+' '
 if s:e.append(s)
 open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':r,'remember':e}))