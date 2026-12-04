import json,os,re
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda u:[w for w in u if w!='I'and w[0].isupper()]
f=os.listdir('/input')[0]
n,v,h,m=json.load(open('/input/'+f,'rb')).values()
mw={w.lower()for w in W(m)if len(w)>2}
rec={};pv=''
for x in h:
 if x[0]>'c':
  if mw&{*map(str.lower,u:=W(x[6:]))}:rec|=dict.fromkeys(N(u))
 else:pv=x[11:]
r=' '.join([n,'hug nap safe game yay x hype vent visit'.split()[(ord(v[0])+5*ord(v[-2]))%10],*rec])
if W(pv.lower())==W(r.lower()):r+=' too'
open('/output/'+f[:-3]+'.out','w').write(json.dumps({'reply':r,'remember':[*dict.fromkeys(N(W(m)))][:10]}))