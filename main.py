import json,os,re
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda s:[w for w in W(s)if w!='I'and w[0].isupper()]
L=lambda s:[w.lower()for w in W(s)]
M=dict(zip('happy sad tired anxious angry excited lonely bored'.split(),'yay hug nap safe vent hype visit game'.split()))
f=os.listdir('/input')[0]
d=json.load(open('/input/'+f))
mw={w.lower()for w in W(d['message'])if len(w)>2}
rec=[];pv=''
for h in d['history']:
 if h.startswith('user: ')and any(len(w)>2 and w.lower()in mw for w in W(h[6:])):rec+=N(h[6:])
 if h.startswith('companion: '):pv=h[11:]
r=' '.join([d['name']+',',M[d['mood']]]+list(dict.fromkeys(rec)))+'!'
if L(pv)==L(r):r+=' again'
mn=list(dict.fromkeys(N(d['message'])))
rem=mn
open('/output/'+f[:-3]+'.out','w').write(json.dumps({'reply':r,'remember':rem[:10]}))
