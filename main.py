import json,os,re
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'woohoo','lonely':'company','bored':'game'}
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda s:[w for w in W(s)if w[0].isupper()and w!='I']
f=[x for x in os.listdir('/input')if x[-3:]=='.in'][0]
d=json.load(open('/input/'+f,encoding='utf-8'))
m=d['message']
w=set(x.lower()for x in W(m)if len(x)>2)
r=[]
for h in d['history']:
 if h[:6]=='user: 'and any(len(x)>2and x.lower()in w for x in W(h[6:])):r+=N(h[6:])
p=d['name']+', '+M[d['mood']]+'! '
if r:p+='I remember '+' '.join(r)+'. '
p+='tell me more.'
c=[h[11:]for h in d['history']if h[:11]=='companion: ']
if c and[x.lower()for x in W(p)]==[x.lower()for x in W(c[-1])]:p+=' please.'
os.makedirs('/output',exist_ok=True)
open('/output/'+f[:-2]+'out','w').write(json.dumps({'reply':p,'remember':N(m)[:10]})+'\n')
