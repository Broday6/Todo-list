import json,re,sys
from datetime import datetime,timezone
h=open(sys.argv[1]).read();m=re.search(r'<script id="state" type="application/json">(.*?)</script>',h,re.S)
s=json.loads(m.group(1).replace('<\\/','</'))
for t in s['tasks']:t.setdefault('done',False)
T={t['id']:t for t in s['tasks']}
TODAY='2026-12-16';NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
if s['today']==TODAY and s['days'].get(TODAY,{}).get('blocks'):print('ALREADY');sys.exit(0)
OW="https://outlook.office365.com/owa/?ItemID=%s&exvsurl=1&viewmodel=ReadMessageItem"
def mail(idd,subj,frm,on):
  return {"uri":"mail:///messages/"+idd.replace('%2B','_'),"link":OW%idd,"subject":subj,"from":frm,"on":on}
P8="AAMkADJhMDgxZWU2LTgyOWItNGQ1Yi04ODVlLWM2OWMzNjZiYmNjNwBGAAAAAABmwyNIACz2SpY5pr7g3vkZBwBCgVnAZCBUTa752dU%2BHcc2AAAAAAEMAABCgVnAZCBUTa752dU%2BHcc2AAJoyJ"
NM=json.load(open(sys.argv[3])) if len(sys.argv)>3 else {}
WHO=NM.get('new','the new hire')
PX="AAMkADJhMDgxZWU2LTgyOWItNGQ1Yi04ODVlLWM2OWMzNjZiYmNjNwBGAAAAAABmwyNIACz2SpY5pr7g3vkZBwBCgVnAZCBUTa752dU%2BHcc2AAAAAAEMAABCgVnAZCBUTa752dU%2BHcc2AA"
TRI=OW%(PX+"J7cA%2BUAAA%3D");PUL=OW%(PX+"J7cA%2BTAAA%3D");REC=OW%(PX+"J7cA%2BIAAA%3D")
archived={a['id'] for a in s.get('doneArchive',[])};new=[]
def add(t):
  if t['id'] not in T and t['id'] not in archived:s['tasks'].append(t);new.append(t['id'])
base=dict(group="inbox",done=False,draft=False,since=TODAY,source="triage "+TODAY,due=TODAY,link=TRI)
add(dict(base,id="in1216-1",title="Send Daniel your best Ekena catalog cover photo (lifestyle image)",note="Daniel M. · email The prettiest pictures, Tue. Reply to him only, keep Sam on.",since="2026-12-15",**{"from":"Daniel M."}))
add(dict(base,id="in1216-2",title="Get the Faux Stone and Acoustic panel samples live online",note="Daniel M. (Teams) and Ethan (email Barron rebrand cheat sheet). You replied Tue that images take 3-4 days.",since="2026-12-15",**{"from":"Daniel M."}))
add(dict(base,id="in1216-3",title="Review Ethan's Wainscot proposals and finish your reply",note="Ethan S. · email Wainscot Panels: nav categories, drop Modern Wainscot panels without top/bottom rails, TrueCraft kit descriptions. Your reply is an unsent draft that ends mid-sentence.",since="2026-12-15",draft=True,**{"from":"Ethan S."}))
T={t['id']:t for t in s['tasks']}
for i in ('in1215-1','in1215-2','in1215-3','in1215-4','in1214-1','in1214-2','in1214-3','in1210-1','in1210-3','in1210-4','in1209-1','in1208-2','in1203-4','in1201-3','in1211-1','in1211-2','in1211-3','in1211-4'):
  t=T.get(i)
  if t and not t.get('done') and t.get('group')=='inbox':t['due']=TODAY
people=[{"name":"Daniel M.","taskIds":["in1216-1","in1216-2","in1214-3","in1201-3","in1119-2","in1118-4"]},{"name":"Ethan S.","taskIds":["in1216-3","in1211-1","in1211-2","in1208-1","in1210-3","in1103-2"]},{"name":"Rob S.","taskIds":["in1210-4"]},{"name":"Tory K.","taskIds":["in1215-2","in1214-1","in1211-4","in1203-4"]},{"name":"Sam P.","taskIds":[]}]
for p in people:p['taskIds']=[i for i in p['taskIds'] if i in T and not T[i].get('done')]
fyi=["You told Daniel you'd stay home Wednesday too.",
 "Daniel and Ethan both approved Andrew's new EnduraStone titles.",
 "Daniel likes 8 cancelled domains from the old Barron agency (fauxbeam.com, fauxpanels.com and others); Ethan says pick them up.",
 "Zoro implemented MAP; catalog updates take a couple of days.",
 "Programming: a vendor's POs only show in the Vendor Portal with samples or files attached; they ask if that filter should stay.",
 "Matt Durham likes the FeatherStone sample images but says the vase gives little scale. Your reply is an unsent draft.",
 "Security: two Google codes and a 'Critical security alert' (sign-in blocked Dec 15, 9:09am) on esm.team. Confirm it was you.",
 "Drafts not sent: 20 over a day old (oldest Dec 4). The Ethan 'Barron design assets' draft still has a [paste Canva link] gap."]
inbox={"found":True,"link":TRI,"subject":"Inbox triage — Wednesday, Dec 16","counts":{"people":30,"other":4,"waiting":1,"fyi":31,"low":22,"drafts":0},"people":people,
 "other":[i for i in ["in1215-1","in1208-2","in1215-3","in1215-4","in1211-3","in1214-2","in1210-1","in1209-1"] if i in T and not T[i].get("done")],
 "meetings":[],"recap":{"found":True,"subject":"Meeting recap — Tuesday, Dec 15","link":REC},
 "waiting":[{"who":"Programming / HR","what":"%s's timeclock access (NetSuite set up Tue)"%WHO,"since":"2026-12-15"}],"fyi":fyi}
sites=[("AD",252,171620.40,23),("Ekena",34,27291.53,52),("Millwork.com",23,13319.30,-44)]
S=[{"name":n,"orders":o,"dollars":d,"pct":p} for n,o,d,p in sites]+[{"name":"HomeOver","orders":7,"dollars":1989.06,"note":"$181 last wk"},{"name":"FauxBeams","orders":3,"dollars":158.39,"note":"$769 last wk"}]
WS=[("AD",501,313033.18),("Millwork.com",55,26502.49),("Ekena",72,44830.00),("HomeOver",13,14238.39),("FauxBeams",6,244.03),("Other",0,0)]
pulse={"found":True,"link":PUL,"label":"Tue vs last Tue. Proxy from order confirmations; NetSuite is the source of truth.","orders":319,"dollars":round(sum(x['dollars'] for x in S),2),"ordersPrev":348,"dollarsPrev":181864,"ordersPct":-8,"dollarsPct":18,"sites":S,
 "flags":["Up 18% on fewer orders: bigger beam orders on AD (+23%) and Ekena (+52%).","Largest: $9,012 Heritage Timber U-beams with ForgeCraft hangers (Ekena, older order #).","Largest: $8,242 Heritage Timber Mena U-beams, Kona Brown (AD).","Largest: $7,251 Timberthane box beams, Hickory (AD).","11 confirmations for older orders ($18,208) may double count.","Pacific Columns, BuyManufacturers and MyHomeSupply: 0 order emails."],
 "week":{"found":True,"label":"Week to date","start":"2026-12-14","end":"2026-12-15","orders":sum(x[1] for x in WS),"dollars":round(sum(x[2] for x in WS),2),"cmpOrders":688,"cmpDollars":361468.14,"days":"2/2","partial":False,"sites":[{"name":n,"orders":o,"dollars":d} for n,o,d in WS]}}
s['suggestionsBuilt']=NOW;s.setdefault('cases',{})['refreshedAt']=NOW;s['bugherd']['refreshedAt']=NOW
def B(i,st,en,title,sub,**k):
  b={"id":"d1216-%d"%i,"start":st,"end":en,"title":title,"sub":sub,"done":False};b.update(k)
  b['taskIds']=[x for x in b.get('taskIds',[]) if x in T];return b
cs=[t for t in s['tasks'] if t['group']=='cases' and not t['done'] and ((t.get('case') or {}).get('assignedTo') in (None,'','Brody Simpson'))]
blocks=[
 B(1,"08:00","08:20","Check and respond to emails","Daily · 20 min. Working from home. 30 to-dos from key people (3 new), 4 other actions. Work them from the Inbox section.",links=[{"label":"Email: Inbox triage, Dec 16","href":TRI}]),
 B(2,"08:20","08:35","Payroll timecards, Tory, Hayden","Timecards for the 12/18 payroll first: approve and confirm in HR's thread. Then tell Tory %s's email exists, and move Hayden's 1:1."%WHO,taskIds=["in1215-1","in1214-1","in1214-2"],top=True),
 B(3,"08:35","08:50","Review daily metrics & KPIs","Daily · 15 min. Tue $214,379, +18% vs last Tue. Ekena +52%, Millwork.com -44%. Details in the Sales section."),
 B(4,"08:50","09:30","G5: launch Box Beams, White Oak and Quick Ship Real Wood","Pushed 4 times. Do it today, hand it to Claude, or drop it. Was due Dec 11.",taskIds=["g5q1-11","g5q1-12"],top=True),
 B(5,"09:30","12:00","Product Category Group Meetings","Creative Lounge - Heath. Tentative, not responded. You're home: join on Teams if there's a link, or skip. Leadership and Product Launch sessions are cancelled.",meeting=True),
 B(6,"13:00","13:40","%s's first week"%WHO,"Pushed 5 times. Do it today, hand it to Claude, or drop it. NetSuite is set up; timeclock not confirmed. Answer her question about tomorrow (Thu) from 2:00.",taskIds=["bq1208-3","in1209-2"],top=True),
 B(7,"14:00","14:45","Daniel and Ethan: cover photo, samples, Wainscot","From the triage. Send Daniel the Ekena catalog cover photo, plan the Faux Stone and Acoustic samples going live, and finish your half-written Wainscot reply to Ethan.",taskIds=["in1216-1","in1216-2","in1216-3"]),
 B(8,"14:45","15:15","Barron: Tory's categories, Junior, BCC","Tory asks if the new builder items are in the right Miva categories; Junior's draft is unsent; check the BCC on confirmations.",taskIds=["in1215-2","in1210-3","in1211-1"]),
 B(9,"15:15","15:35","Cases","Daily · 20 min. %d open from search 16559; 1 new Tue."%len(cs),taskIds=["in1208-2"]),
 B(10,"15:50","16:10","Quick replies","Anna on touch-up kits, Dallas College, Kody's zip, Rob's January guess, KnowIt cards.",taskIds=["in1215-3","in1215-4","in1211-3","in1210-4","in1214-3"]),
 B(11,"16:10","16:30","Wrap","Log what got done. Tomorrow: E-Commerce L-10 at 11:00 (you run it); Power Hour cancelled. If there's time: the Barron ads account with Daniel (pushed 10 times: decide or drop), the 20 unsent drafts."),
]
for b in blocks:
  if b['id'] in ('d1216-1','d1216-3','d1216-5'):b['taskIds']=[]
wp=s.get('weekPlan')
if wp and wp.get('weekOf')=='2026-12-14':
  for d in wp.get('days',[]):
    if d['date']==TODAY:d['note']=["Working from home"]
used={b['id'] for d in s['days'].values() for b in d.get('blocks',[])}|{t['id'] for t in s['tasks']}
for b in blocks:assert b['id'] not in used,b['id']
s['today']=TODAY;s['days'][TODAY]={"blocks":blocks,"log":[],"inbox":inbox,"pulse":pulse};s['updated']=NOW
nj=json.dumps(s,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
open(sys.argv[2],'w').write(h[:m.start(1)]+nj+h[m.end(1):]);print('ok',new,len(cs),pulse['dollars'])
