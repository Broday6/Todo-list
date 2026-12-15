import json,re,sys
from datetime import datetime,timezone
h=open(sys.argv[1]).read();m=re.search(r'<script id="state" type="application/json">(.*?)</script>',h,re.S)
s=json.loads(m.group(1).replace('<\\/','</'))
for t in s['tasks']:t.setdefault('done',False)
T={t['id']:t for t in s['tasks']}
TODAY='2026-12-15';NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
if s['today']==TODAY and s['days'].get(TODAY,{}).get('blocks'):print('ALREADY');sys.exit(0)
OW="https://outlook.office365.com/owa/?ItemID=%s&exvsurl=1&viewmodel=ReadMessageItem"
def mail(idd,subj,frm,on):
  return {"uri":"mail:///messages/"+idd.replace('%2B','_'),"link":OW%idd,"subject":subj,"from":frm,"on":on}
P8="AAMkADJhMDgxZWU2LTgyOWItNGQ1Yi04ODVlLWM2OWMzNjZiYmNjNwBGAAAAAABmwyNIACz2SpY5pr7g3vkZBwBCgVnAZCBUTa752dU%2BHcc2AAAAAAEMAABCgVnAZCBUTa752dU%2BHcc2AAJoyJ"
NM=json.load(open(sys.argv[3])) if len(sys.argv)>3 else {}
WHO=NM.get('new','the new hire')
PX="AAMkADJhMDgxZWU2LTgyOWItNGQ1Yi04ODVlLWM2OWMzNjZiYmNjNwBGAAAAAABmwyNIACz2SpY5pr7g3vkZBwBCgVnAZCBUTa752dU%2BHcc2AAAAAAEMAABCgVnAZCBUTa752dU%2BHcc2AA"
TRI=OW%(PX+"J7cA9RAAA%3D");PUL=OW%(PX+"J7cA9PAAA%3D");REC=OW%(PX+"J7cA85AAA%3D")
archived={a['id'] for a in s.get('doneArchive',[])};new=[]
def add(t):
  if t['id'] not in T and t['id'] not in archived:s['tasks'].append(t);new.append(t['id'])
base=dict(group="inbox",done=False,draft=False,since=TODAY,source="triage "+TODAY,due=TODAY,link=TRI)
add(dict(base,id="in1215-1",title="Approve your team's timecards for the 12/18 payroll and confirm in HR's thread",note="HR · email Urgent Timecard Approvals. Only you can confirm this.",**{"from":"HR"}))
add(dict(base,id="in1215-2",title="Tell Tory if the new Barron beam and mantel builder items are in the right Miva categories",note="Tory K. · email Re: Barron Design & AZ Faux - Game Plan, Mon 5:51pm. Your call.",**{"from":"Tory K."}))
add(dict(base,id="in1215-3",title="Answer Anna: do we have touch-up kits for those?",note="Anna Thompson · Teams. Your call.",**{"from":"Anna Thompson"}))
add(dict(base,id="in1215-4",title="Reply to Dallas College's follow-up (anything they can do?)",note="Dallas College · email Re: Our today's conversation. Hiring is closed; a short thank-you likely closes it.",**{"from":"Dallas College"}))
T={t['id']:t for t in s['tasks']}
def note(i,txt):
  t=T.get(i)
  if t and not t.get('done') and txt not in (t.get('note') or ''):t['note']=(t.get('note') or '')+' '+txt
note('in1214-3',"Andrew asked Mon in Teams how to get ReviewGecko approval access (his login fails).")
note('in1214-2',"The 1:1 was Mon while you were out; no notes exist. Move it.")
for i in ('in1214-1','in1214-2','in1214-3','in1210-1','in1210-3','in1210-4','in1209-1','in1208-2','in1203-4','in1201-3','in1211-1','in1211-2','in1211-3','in1211-4'):
  t=T.get(i)
  if t and not t.get('done') and t.get('group')=='inbox':t['due']=TODAY
people=[{"name":"Daniel M.","taskIds":["in1214-3","in1201-3","in1119-2","in1118-4"]},{"name":"Ethan S.","taskIds":["in1211-1","in1211-2","in1208-1","in1210-3","in1103-2"]},{"name":"Rob S.","taskIds":["in1210-4"]},{"name":"Tory K.","taskIds":["in1215-2","in1214-1","in1211-4","in1203-4"]},{"name":"Sam P.","taskIds":[]}]
for p in people:p['taskIds']=[i for i in p['taskIds'] if i in T and not T[i].get('done')]
fyi=["Daniel said Mon not to come in Tuesday so the office doesn't get sick; he OK'd you working from home.",
 "Andrew wants Ethan and Daniel to approve new titles on all EnduraStone columns; Daniel likes them. May come up at your 2:00 sync.",
 "Ethan left Barron/AZ Faux texture grouping with you, but Tory says you two already decided to keep them grouped. Likely settled.",
 "Waiting: Programming/HR to finish %s's NetSuite and timeclock access; Carter is following up."%WHO,
 "Google flagged a new sign-in on the esm.team account (Mac) after a forwarded ChatGPT login code. Confirm it was you.",
 "Vendor billing: Programming is looking at why a vendor's orders since 2022 aren't in the Vendor Portal.",
 "Drafts not sent: 10 older than a day (Ethan x2, Cody, Lauren x2, Hayden, Procurement, Junior, Pam, %s)."%WHO,
 "Closed since last digest: none (nothing in Sent beyond your sick-day emails)."]
inbox={"found":True,"link":TRI,"subject":"Inbox triage — Tuesday, Dec 15","counts":{"people":26,"other":5,"waiting":1,"fyi":23,"low":43,"drafts":0},"people":people,
 "other":[i for i in ["in1215-1","in1208-2","in1215-3","in1215-4","in1211-3","in1214-2","in1210-1","in1209-1"] if i in T and not T[i].get("done")],
 "meetings":[],"recap":{"found":True,"subject":"Meeting recap — Monday, Dec 14","link":REC},
 "waiting":[{"who":"Tory K.","what":"Set up %s's Miva accounts (her email now exists)"%WHO,"since":"2026-12-11"},{"who":"Programming / HR","what":"Finish %s's NetSuite and timeclock access"%WHO,"since":TODAY}],"fyi":fyi}
sites=[("AD",249,141412.78,-1),("Ekena",38,17538.47,-23),("Millwork.com",32,13183.19,49),("HomeOver",6,12249.33,230)]
S=[{"name":n,"orders":o,"dollars":d,"pct":p} for n,o,d,p in sites]+[{"name":"FauxBeams","orders":3,"dollars":85.64,"note":"$1,511 last wk"}]
WS=[("AD",249,141412.78),("Millwork.com",32,13183.19),("Ekena",38,17538.47),("HomeOver",6,12249.33),("FauxBeams",3,85.64),("Other",0,0)]
pulse={"found":True,"link":PUL,"label":"Mon vs last Mon. Proxy from order confirmations; NetSuite is the source of truth.","orders":328,"dollars":round(sum(x['dollars'] for x in S),2),"ordersPrev":340,"dollarsPrev":179604,"ordersPct":-4,"dollarsPct":3,"sites":S,
 "flags":["HomeOver +230% on one big beam order.","Largest: $12,600 AmeriCraft white oak U-beams (AD).","Largest: $8,097 PVC casing, chair rail, crown and onlays (AD).","Largest: $7,592 Heritage Timber Mena U-beams, Kona Brown (HomeOver).","9 confirmations for older orders ($11,812) may double count; 1 $0 order (likely samples)."],
 "week":{"found":True,"label":"Week to date","start":"2026-12-14","end":"2026-12-14","orders":sum(x[1] for x in WS),"dollars":round(sum(x[2] for x in WS),2),"cmpOrders":340,"cmpDollars":179604.01,"days":"1/1","partial":False,"sites":[{"name":n,"orders":o,"dollars":d} for n,o,d in WS]}}
s['suggestionsBuilt']=NOW;s.setdefault('cases',{})['refreshedAt']=NOW;s['bugherd']['refreshedAt']=NOW
def B(i,st,en,title,sub,**k):
  b={"id":"d1215-%d"%i,"start":st,"end":en,"title":title,"sub":sub,"done":False};b.update(k)
  b['taskIds']=[x for x in b.get('taskIds',[]) if x in T];return b
cs=[t for t in s['tasks'] if t['group']=='cases' and not t['done'] and ((t.get('case') or {}).get('assignedTo') in (None,'','Brody Simpson'))]
blocks=[
 B(1,"08:00","08:20","Catch-up read (working from home)","Daniel asked you to stay home today. Monday: Lauren and Daniel covered %s's training, Andrew asked about ReviewGecko access, 2 new cases went to the PC. 26 to-dos from key people, 5 other actions."%WHO,links=[{"label":"Email: Inbox triage, Dec 15","href":TRI}]),
 B(2,"08:20","08:40","Time-sensitive: payroll timecards, Tory, Hayden","Approve timecards for the 12/18 payroll and confirm in HR's thread. Tell Tory %s's email exists so she can set up Miva. Move Hayden's missed 1:1."%WHO,taskIds=["in1215-1","in1214-1","in1214-2"],top=True),
 B(3,"08:40","08:55","Review daily metrics & KPIs","Daily · 15 min. Mon $184,469, +3% vs last Mon. HomeOver +230% (one beam order), Millwork.com +49%. Details in the Sales section."),
 B(4,"08:55","09:40","%s's first week"%WHO,"Pushed 4 times. Do it today, hand it to Claude, or drop it. Take training back from Lauren and Daniel, check her accounts (Miva, NetSuite, timeclock), answer her Thu Dec 17 question, and reach out about the ID document HR needs.",taskIds=["bq1208-3","in1209-2"],top=True),
 B(5,"09:40","10:00","Set the week","Last chance email goes today: check it's out. Then re-date what slipped Mon; weekPlan has the rest."),
 B(6,"10:00","10:50","G5: launch Box Beams, White Oak and Quick Ship Real Wood","Pushed 3 times. Do it today, hand it to Claude, or drop it. Due last Friday; Mantel pages next.",taskIds=["g5q1-11","g5q1-12"],top=True),
 B(7,"11:00","12:00","PPC Ad Review","Creative Lounge - Heath, with Lauren's team. You're working from home: join on Teams if there's a link, or skip."),
 B(8,"13:00","13:40","Barron: Tory's categories, Junior, ads account","Tory asks if the new beam and mantel builder items are in the right Miva categories. Junior's manufacturer vs brand draft is unsent. Ads account with Daniel (pushed 9 times: decide or drop). BCC on confirmations.",taskIds=["in1215-2","in1210-3","in1201-3","in1211-1","bq1208-2"]),
 B(9,"14:00","14:30","Andrew X Brody Weekly Sync","Teams. Tentative, not responded. EnduraStone titles and his ReviewGecko access may come up."),
 B(10,"14:30","14:50","KnowIt cards for ReviewGecko","Daniel's ask from Fri; Andrew can't log in. Update the cards and tell the team.",taskIds=["in1214-3"]),
 B(11,"14:50","15:10","Cases","Daily · 20 min. %d open from search 16559; 2 new while you were out (PC reading them)."%len(cs),taskIds=["in1208-2"]),
 B(12,"15:30","15:50","Quick replies","Anna on touch-up kits, Dallas College follow-up, Kody's zip, Rob's January guess.",taskIds=["in1215-3","in1215-4","in1211-3","in1210-4"]),
 B(13,"16:10","16:30","Wrap","Log what got done. Tomorrow: Product Category Group Meetings 9:30–12:00 (tentative). If there's time: the unsent drafts (in1210-1), the Barron Gmail email with the password (in1209-1), Ethan's companies list."),
]
for b in blocks:
  if b['id'] in ('d1215-1','d1215-3','d1215-5','d1215-7','d1215-9'):b['taskIds']=[]
for b in blocks:
  if b['id'] in ('d1215-7','d1215-9'):b['meeting']=True
wp=s.get('weekPlan')
if wp and wp.get('weekOf')=='2026-12-14':
  wp['showOn']=TODAY
  for d in wp.get('days',[]):
    if d['date']==TODAY:d['note']=["Working from home (Daniel's ask)","Power Hour cancelled"]
used={b['id'] for d in s['days'].values() for b in d.get('blocks',[])}|{t['id'] for t in s['tasks']}
for b in blocks:assert b['id'] not in used,b['id']
s['today']=TODAY;s['days'][TODAY]={"blocks":blocks,"log":[],"inbox":inbox,"pulse":pulse};s['updated']=NOW
nj=json.dumps(s,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
open(sys.argv[2],'w').write(h[:m.start(1)]+nj+h[m.end(1):]);print('ok',new,len(cs),pulse['dollars'])
