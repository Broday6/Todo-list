# Brody, Nov 30 ~7:45: today's major tasks. Wall Accents page first this morning, Barron upload + error check 2-3 h, find people to interview.
import json,re,sys
from datetime import datetime,timezone
h=open(sys.argv[1]).read();m=re.search(r'<script id="state" type="application/json">(.*?)</script>',h,re.S)
s=json.loads(m.group(1).replace('<\\/','</'))
TODAY='2026-11-30';NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
assert s['today']==TODAY
T={t['id']:t for t in s['tasks']}
src="Brody asked in chat, Nov 30"
def add(i,title,note,rel):
  if i in T:return
  t={"id":i,"title":title,"note":note,"group":"now","due":TODAY,"done":False,"since":TODAY,"source":src,"from":"Brody","relatedTaskIds":[r for r in rel if r in T]}
  s['tasks'].append(t);T[i]=t
add("bq1130-1","Fix the Wall Accents page","Brody, Nov 30: first priority this morning. Melissa's Wall Accent URL ask (in1124-2) is related.",["in1124-2"])
add("bq1130-2","Barron: upload the Barron products and find every error on them","Brody, Nov 30: 2–3 hours this afternoon. Includes the manufacturer switch to Barron promised to Ethan. Launch is Wed Dec 2.",["in1126-1","br1117-2","br1117-6"])
add("bq1130-3","Find people to interview","Brody, Nov 30. Send the 4 phone screen invites, answer the applicant who's fine with on-site, and pick the next people to screen from new applicants.",["in1126-2","in1130-2","hire1127"])
def B(i,st,en,title,sub,**k):
  b={"id":"n30r-%d"%i,"start":st,"end":en,"title":title,"sub":sub,"done":False};b.update(k)
  b['taskIds']=[x for x in b.get('taskIds',[]) if x in T];return b
old=s['days'][TODAY]['blocks']
blocks=[
 B(1,"08:00","08:15","Check emails (quick)","15 min only. 14 carried to-dos, 2 new actions; nothing urgent beyond today's three big tasks."),
 B(2,"08:15","10:00","Fix the Wall Accents page","First priority this morning (your call, Nov 30).",taskIds=["bq1130-1","in1124-2"],top=True),
 B(3,"10:00","10:30","1:1 with Hayden","Creative Lounge - Heath. New format: top 3 competitors.",meeting=True),
 B(4,"10:30","11:30","Wall Accents page: finish","Keep going until it's fixed.",taskIds=["bq1130-1"]),
 B(5,"11:30","12:00","In-person interview","Teams, tentative.",meeting=True),
 B(6,"13:00","15:30","Barron: upload products and find every error","2.5 hours. Switch the manufacturer to Barron (promised Ethan), upload the products, then go through each one for errors (specs, prices, images, links). Launch Wed Dec 2.",taskIds=["bq1130-2","in1126-1","br1117-2","br1117-6"],top=True),
 B(7,"15:30","16:40","Find people to interview","Send the Teams invites for the 4 confirmed phone screens (Tue 9:30 and 3:00, Wed 1:00, Thu 3:00), answer the applicant fine with on-site, then pick the next people to screen.",taskIds=["bq1130-3","in1126-2","in1130-2","hire1127"],view="hiring",top=True),
 B(8,"16:40","17:00","Wrap","Log what got done. Tomorrow: PPC Ad Review 11:00, phone screens 9:30 / 1:00 / 3:00, Andrew sync 2:00. Last day of the sale. Cases, Bug Herds and small asks moved off today."),
]
used={b['id'] for d in s['days'].values() for b in d.get('blocks',[])}
for b in blocks:assert b['id'] not in used,b['id']
keep=[b for b in old if b['id'].startswith('pp1130')]  # hourly's promo prep (12:00) fits in the lunch gap
blocks=sorted(blocks+keep,key=lambda b:b['start'])
s['days'][TODAY]['blocks']=blocks
s['days'][TODAY].setdefault('log',[]).append({"t":datetime.now().strftime('%H:%M'),"text":"Re-planned at your ask: Wall Accents page first (8:15–11:30 around Hayden's 1:1), Barron upload and error check 1:00–3:30, find people to interview 3:30–4:40. Dropped from today: metrics, check-in, Cyber Monday watch, overdue asks, cases, Bug Herds, small asks, board cleanup.","kind":"claude","by":"Claude"})
wp=s.get('weekPlan') or {}
if wp.get('weekOf')==TODAY:
  wp['top']=["Fix the Wall Accents page (first priority Monday morning)","Barron: upload the products and find every error before the Wed Dec 2 launch","Hiring: find people to interview and run this week's phone screens"]
  for d in wp.get('days',[]):
    if d['date']==TODAY:d['focus']="Wall Accents page (morning), Barron upload + error check (afternoon), find people to interview";d['due']=["Wall Accents page fixed","Barron products uploaded and checked","4 Teams invites"]
s['updated']=NOW
nj=json.dumps(s,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
open(sys.argv[2],'w').write(h[:m.start(1)]+nj+h[m.end(1):]);print('ok',len(old),'->',len(blocks))
