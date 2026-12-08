# Brody, Dec 8 ~8:36: today's tasks are check updates from yesterday, Barron ads (most of the day), training for the new hire.
# The new hire's name comes from an optional JSON file (3rd arg) so it stays out of the repo.
import json,re,sys
from datetime import datetime,timezone
h=open(sys.argv[1]).read();m=re.search(r'<script id="state" type="application/json">(.*?)</script>',h,re.S)
s=json.loads(m.group(1).replace('<\\/','</'))
NM=json.load(open(sys.argv[3])) if len(sys.argv)>3 else {}
WHO=NM.get('new','the new E-Com hire')
TODAY='2026-12-08';NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
assert s['today']==TODAY
T={t['id']:t for t in s['tasks']}
src="Brody asked in chat, Dec 8"
def add(i,title,note,rel):
  if i in T:return
  t={"id":i,"title":title,"note":note,"group":"now","due":TODAY,"done":False,"since":TODAY,"source":src,"from":"Brody","relatedTaskIds":[r for r in rel if r in T]}
  s['tasks'].append(t);T[i]=t
add("bq1208-1","Check updates from yesterday","Brody, Dec 8: go through what changed Monday (interviews, replies, Teams, the board log) before the day's work.",["in1208-3"])
add("bq1208-2","Barron ads (most of today)","Brody, Dec 8: most of the day. Includes the Barron/AZ Faux ads account with Daniel and Tory's variant question.",["in1201-3","in1203-4"])
add("bq1208-3","Training for %s"%WHO,"Brody, Dec 8. Plan and start the training for the new E-Com hire (start date Mon Dec 14).",[])
def B(i,st,en,title,sub,**k):
  b={"id":"r1208-%d"%i,"start":st,"end":en,"title":title,"sub":sub,"done":False};b.update(k)
  b['taskIds']=[x for x in b.get('taskIds',[]) if x in T];return b
old=s['days'][TODAY]['blocks']
keep=[b for b in old if b['start']<"08:40" or b.get('done')]
new=[
 B(1,"08:40","09:20","Check updates from yesterday","Monday's interviews and replies, Teams, the board log and anything that moved overnight.",taskIds=["bq1208-1"],top=True),
 B(2,"09:20","11:00","Barron ads","Most of today (your call, Dec 8). Start with the Barron/AZ Faux ads account with Daniel.",taskIds=["bq1208-2","in1201-3"],top=True),
 B(3,"11:00","12:00","PPC Ad Review","Creative Lounge - Heath, with Lauren and the team.",meeting=True),
 B(4,"13:00","14:00","Barron ads: continue","Campaign setup and Tory's variant question.",taskIds=["bq1208-2","in1203-4"]),
 B(5,"14:00","14:30","Andrew X Brody Weekly Sync","Teams. Tentative.",meeting=True),
 B(6,"14:30","15:30","Training for %s"%WHO,"Plan the first week: tools and logins, the board, product pages, ads basics. Start date Mon Dec 14.",taskIds=["bq1208-3"],top=True),
 B(7,"15:30","16:40","Barron ads: finish","Wrap up what's left and note next steps for tomorrow.",taskIds=["bq1208-2"]),
 B(8,"16:40","17:00","Wrap","Log what got done. Moved off today: December emails, Forgecraft section, drawing cases, board cleanup, Bug Herds. Tomorrow: Product Category Group Meetings - Leadership 9:30–12:00 (tentative)."),
]
used={b['id'] for d in s['days'].values() for b in d.get('blocks',[])}
for b in new:assert b['id'] not in used,b['id']
s['days'][TODAY]['blocks']=sorted(keep+new,key=lambda b:b['start'])
s['days'][TODAY].setdefault('log',[]).append({"t":"08:40","text":"Re-planned at your ask: check yesterday's updates 8:40, Barron ads 9:20–11:00, 1:00–2:00 and 3:30–4:40, training for the new hire 2:30–3:30. Moved off today: December emails, Forgecraft section, drawing cases, promo prep, board cleanup, Bug Herds and small asks (still open on the board).","kind":"claude","by":"Claude"})
wp=s.get('weekPlan') or {}
for d in wp.get('days',[]):
  if d.get('date')==TODAY:d['focus']="Barron ads (most of the day), training for the new hire";d['due']=["Barron ads","Training plan"]
s['updated']=NOW
nj=json.dumps(s,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
open(sys.argv[2],'w').write(h[:m.start(1)]+nj+h[m.end(1):]);print('ok',len(old),'->',len(keep)+len(new),[b['title'][:25] for b in keep])
