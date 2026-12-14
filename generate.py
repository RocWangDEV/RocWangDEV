import os,json,urllib.request,random,math
from PIL import Image,ImageDraw
from pathlib import Path
random.seed(42)
query='query { user(login:"RocWangDEV") { contributionsCollection { contributionCalendar { weeks { contributionDays { contributionCount } } } } } }'
if os.getenv('GH_TOKEN'):
 req=urllib.request.Request('https://api.github.com/graphql',data=json.dumps({'query':query}).encode(),headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Content-Type':'application/json'})
 weeks=json.load(urllib.request.urlopen(req))['data']['user']['contributionsCollection']['contributionCalendar']['weeks'][-52:]
 blocks=[dict(x=25+i*15.2,y=65+j*19,l=min(4,1+int(math.log2(d['contributionCount'])))) for i,w in enumerate(weeks) for j,d in enumerate(w['contributionDays']) if d['contributionCount']]
else:
 blocks=[dict(x=25+i*15.2,y=65+j*19,l=random.randint(1,4)) for i in range(52) for j in range(7) if random.random()<(.65 if 9<i<26 else .18)]
Path('contributions.json').write_text(json.dumps(blocks))
colors=['#161b22','#0e4429','#006d32','#26a641','#39d353']; stars=[(random.randrange(840),random.randrange(440)) for _ in range(85)]; frames=[]; targets=list(blocks); shots=[]; sparks=[];score=0
for t in range(150):
 im=Image.new('RGB',(840,440),'#101318');d=ImageDraw.Draw(im)
 for a,b in stars:d.point((a,b),fill='#697580')
 x=int(420+310*math.sin(t*.055));
 if t%5==0:shots.append([x,380])
 for s in shots:
  s[1]-=12
  for b in targets[:]:
   if b['x']<=s[0]<=b['x']+13 and b['y']<=s[1]<=b['y']+17:
    targets.remove(b);score+=b['l']*10;s[1]=-20;sparks.extend([[b['x']+6,b['y']+8,math.cos(k)*3,math.sin(k)*3,9] for k in range(8)]);break
 shots=[s for s in shots if s[1]>0]
 for b in targets:d.rounded_rectangle((b['x'],b['y'],b['x']+13,b['y']+16),radius=2,fill=colors[b['l']])
 for a,b in shots:d.rectangle((a-1,b,a+1,b+12),fill='#f2cc60')
 for p in sparks:p[0]+=p[2];p[1]+=p[3];p[4]-=1;d.rectangle((p[0],p[1],p[0]+3,p[1]+3),fill='#f2cc60')
 sparks=[p for p in sparks if p[4]>0]
 d.rectangle((x-3,380,x+3,404),fill='#58a6ff');d.rectangle((x-13,394,x+13,400),fill='#58a6ff');d.rectangle((x-13,389,x-9,404),fill='#58a6ff');d.rectangle((x+9,389,x+13,404),fill='#58a6ff');d.rectangle((x-2,388,x+2,394),fill='#a5d6ff');d.text((25,23),f'SCORE {score:05d}',fill='#8b949e');d.text((650,23),'ROC // SIGNAL',fill='#8b949e');d.text((25,420),'CONTRIBUTION INVADERS'+(' / DEMO' if not os.getenv('GH_TOKEN') else ''),fill='#8b949e');frames.append(im)
frames[0].save('space.gif',save_all=True,append_images=frames[1:],duration=65,loop=0,optimize=True)
