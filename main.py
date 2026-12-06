import json,os,re
W=lambda s:re.findall('[^\W_]+',s)
N=lambda u:[w for w in u if w!='I'and w[0].isupper()]
f,=os.listdir('/input')
n,v,h,m=json.load(open('/input/'+f)).values()
mw={w.lower()for w in W(m)if w[2:]}
rec=[];pv=''
for x in h:
 if x[0]>'c':
  if mw&{*map(str.lower,u:=W(x[6:]))}:rec+=N(u)
 else:pv=x[11:]
r=' '.join([n,'yay x nap calm hug alone game rant x hype'.split()[(ord(v[1])^3*len(v))%10],*dict.fromkeys(rec)])
r+=' too'*(W(pv.lower())==W(r.lower()))
open('/output/'+f[:-3]+'.out','w').write(json.dumps({'reply':r,'remember':[*dict.fromkeys(N(W(m)))][:10]}))