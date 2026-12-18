import json,re,sys
from datetime import datetime,timezone
h=open(sys.argv[1]).read();m=re.search(r'<script id="state" type="application/json">(.*?)</script>',h,re.S)
s=json.loads(m.group(1).replace('<\\/','</'))
for t in s['tasks']:t.setdefault('done',False)
T={t['id']:t for t in s['tasks']}
TODAY='2026-12-18';NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
if s['today']==TODAY and s['days'].get(TODAY,{}).get('blocks'):print('ALREADY');sys.exit(0)
OW="https://outlook.office365.com/owa/?ItemID=%s&exvsurl=1&viewmodel=ReadMessageItem"
def mail(idd,subj,frm,on):
  return {"uri":"mail:///messages/"+idd.replace('%2B','_'),"link":OW%idd,"subject":subj,"from":frm,"on":on}
P8="AAMkADJhMDgxZWU2LTgyOWItNGQ1Yi04ODVlLWM2OWMzNjZiYmNjNwBGAAAAAABmwyNIACz2SpY5pr7g3vkZBwBCgVnAZCBUTa752dU%2BHcc2AAAAAAEMAABCgVnAZCBUTa752dU%2BHcc2AAJoyJ"
NM=json.load(open(sys.argv[3])) if len(sys.argv)>3 else {}
WHO=NM.get('new','the new hire')
PX="AAMkADJhMDgxZWU2LTgyOWItNGQ1Yi04ODVlLWM2OWMzNjZiYmNjNwBGAAAAAABmwyNIACz2SpY5pr7g3vkZBwBCgVnAZCBUTa752dU%2BHcc2AAAAAAEMAABCgVnAZCBUTa752dU%2BHcc2AA"
TRI=OW%(PX+"J%2BW4VbAAA%3D");PUL=OW%(PX+"J%2BW4VaAAA%3D");REC=OW%(PX+"J%2BW4VPAAA%3D")
archived={a['id'] for a in s.get('doneArchive',[])};new=[]
def add(t):
  if t['id'] not in T and t['id'] not in archived:s['tasks'].append(t);new.append(t['id'])
base=dict(group="inbox",done=False,draft=False,since=TODAY,source="triage "+TODAY,due=TODAY,link=TRI)
add(dict(base,id="in1218-1",title="Decide on Barron Merchant Center: take over their account or create a new one",note="Ethan S. · email Barron Design & AZ Faux - Game Plan. Ethan says the takeover was in the agreement; Daniel has no access. Ethan also wants a new card for Barron/AZ billing. Your call.",since="2026-12-17",**{"from":"Ethan S."}))
add(dict(base,id="in1218-2",title="Answer Asana's renewal sync ask (connect this week, later, or someone else)",note="Asana sales rep · email Quick sync before renewal? Looks like a sales sequence. Your call.",since="2026-12-17",**{"from":"Asana"}))
T={t['id']:t for t in s['tasks']}
def note(i,txt):
  t=T.get(i)
  if t and not t.get('done') and txt not in (t.get('note') or ''):t['note']=(t.get('note') or '')+' '+txt
note('in1216-1',"Your reply to Daniel and Sam is in Sent Items Thu 4:06pm. Looks done; tick it if so.")
note('in1217-2',"Triage says closed Dec 18 (Emily confirmed the kits).")
note('in1215-2',"Triage says closed Dec 18: you told Tory, Ethan and Daniel Thu both builders are assigned and show Fri 3pm.")
for i in ('in1216-2','in1216-3','in1217-1','in1217-3','in1217-4','in1215-1','in1215-3','in1215-4','in1214-2','in1214-3','in1210-1','in1210-3','in1210-4','in1209-1','in1208-2','in1201-3','in1211-1','in1211-2','in1211-3','in1211-4'):
  t=T.get(i)
  if t and not t.get('done') and t.get('group')=='inbox':t['due']=TODAY
people=[{"name":"Daniel M.","taskIds":["in1216-1","in1216-2","in1214-3","in1201-3","in1119-2","in1118-4"]},{"name":"Ethan S.","taskIds":["in1218-1","in1216-3","in1211-1","in1211-2","in1208-1","in1210-3","in1103-2"]},{"name":"Rob S.","taskIds":["in1210-4"]},{"name":"Tory K.","taskIds":["in1211-4","in1203-4"]},{"name":"Sam P.","taskIds":["in1217-1"]}]
for p in people:p['taskIds']=[i for i in p['taskIds'] if i in T and not T[i].get('done')]
fyi=["Ethan approved your Christmas & New Year's sale (12/25 to 1/2).",
 "Daniel wants you at next week's interview with the sales candidate (Teams, Thu).",
 "Tory fixed the Item Group List Prices alert so it only sends when items need updating.",
 "Lauren finished her shutter catalog review, with suggestions marked. Lauren is off Mon 12/21.",
 "Shutter team starts EnduraCore color samples with Pepper Red.",
 "Higgsfield new-device sign-in Thu 3:34pm, probably yours; confirm. Your Higgsfield 1-month test proposal to Daniel is still a draft.",
 "Drafts not sent: 20 over a day old. The Ethan \"Barron design assets\" draft still has a [paste Canva link] gap; the Wainscot reply ends mid-sentence.",
 "Closed since last digest: Tory's builder categories (assigned, show Fri 3pm), the domain question (point to Barron), one vendor price list arrived, Emily confirmed the Maeve kits."]
inbox={"found":True,"link":TRI,"subject":"Inbox triage — Friday, Dec 18","counts":{"people":1,"other":3,"waiting":3,"fyi":12,"low":40,"drafts":0},"people":people,
 "other":[i for i in ["in1215-1","in1218-2","in1208-2","in1217-3","in1215-3","in1215-4"] if i in T and not T[i].get("done")],
 "meetings":[],"recap":{"found":True,"subject":"Meeting recap — Thursday, Dec 17","link":REC},
 "waiting":[{"who":"1 vendor","what":"Current price list (you asked Wed)","since":"2026-12-16"},{"who":"Garrett B.","what":"More blueprint examples for the quote bot","since":"2026-12-16"},{"who":"Daniel M.","what":"His thoughts on the blueprint reader test","since":"2026-12-16"}],"fyi":fyi}
sites=[("AD",207,151780.94,-5),("Ekena",25,16793.74,169),("Millwork.com",28,10572.51,-9),("HomeOver",10,1676.14,64)]
S=[{"name":n,"orders":o,"dollars":d,"pct":p} for n,o,d,p in sites]+[{"name":"FauxBeams","orders":1,"dollars":13.95,"note":"$57 last wk"}]
WS=[("AD",928,596997.91),("Millwork.com",103,40908.52),("Ekena",124,71367.43),("HomeOver",30,18999.35),("FauxBeams",10,440.43),("Other",0,0)]
pulse={"found":True,"link":PUL,"label":"Thu vs last Thu. Proxy from order confirmations; NetSuite is the source of truth.","orders":271,"dollars":round(sum(x['dollars'] for x in S),2),"ordersPrev":329,"dollarsPrev":178296,"ordersPct":-18,"dollarsPct":1,"sites":S,
 "flags":["Flat on dollars with 18% fewer orders; Ekena +169%.","Largest: $8,854 EnduraCraft PVC raised-panel column wraps (AD).","Largest: $8,402 Heritage Timber U-beams, Warm Caramel (AD).","Largest: $8,118 Endura-Stone columns (AD).","4 $0 orders (likely samples); 6 confirmations for older orders ($8,312) may double count.","Week to date $728,714, +1%."],
 "week":{"found":True,"label":"Week to date","start":"2026-12-14","end":"2026-12-17","orders":sum(x[1] for x in WS),"dollars":round(sum(x[2] for x in WS),2),"cmpOrders":1334,"cmpDollars":723410.72,"days":"4/4","partial":False,"sites":[{"name":n,"orders":o,"dollars":d} for n,o,d in WS]}}
s['suggestionsBuilt']=NOW;s.setdefault('cases',{})['refreshedAt']=NOW;s['bugherd']['refreshedAt']=NOW
def B(i,st,en,title,sub,**k):
  b={"id":"d1218-%d"%i,"start":st,"end":en,"title":title,"sub":sub,"done":False};b.update(k)
  b['taskIds']=[x for x in b.get('taskIds',[]) if x in T];return b
cs=[t for t in s['tasks'] if t['group']=='cases' and not t['done'] and ((t.get('case') or {}).get('assignedTo') in (None,'','Brody Simpson'))]
blocks=[
 B(1,"08:00","08:20","Check and respond to emails","Daily · 20 min. 1 new to-do (Ethan's Merchant Center question), 3 other actions, 3 waiting. Work them from the Inbox section.",links=[{"label":"Email: Inbox triage, Dec 18","href":TRI}]),
 B(2,"08:20","08:35","Review daily metrics & KPIs","Daily · 15 min. Thu $180,837, +1% vs last Thu. Ekena +169%, AD -5%. Week to date $728,714, +1%. Details in the Sales section."),
 B(3,"08:35","08:50","Payroll timecards: payroll is today","Pushed 3 times. Approve your team's timecards and confirm in HR's thread before payroll runs.",taskIds=["in1215-1"],top=True),
 B(4,"08:50","09:30","Barron decisions: Merchant Center, ads account, Junior","Ethan asks: take over Barron's Merchant Center or start new? Plus the ads account with Daniel (pushed 11 times: decide or drop), Junior's manufacturer draft and the BCC on confirmations.",taskIds=["in1218-1","in1201-3","bq1208-2","in1210-3","in1211-1"],top=True),
 B(5,"09:30","10:30","G5: launch Box Beams, White Oak and Quick Ship Real Wood","Pushed 6 times. Do it today, hand it to Claude, or drop it in the weekly review.",taskIds=["g5q1-11","g5q1-12"],top=True),
 B(6,"11:00","12:00","AI Training","Creative Lounge - Heath. You run it.",meeting=True),
 B(7,"13:00","13:40","Ethan's Wainscot proposals and the samples","Finish the half-written Wainscot reply (nav categories, panels without rails, TrueCraft kit descriptions). Plan the Faux Stone and Acoustic samples going live.",taskIds=["in1216-3","in1216-2"]),
 B(8,"13:40","14:00","Sam's dealer form and the sales tools","Feedback on the Become a Dealer form (live near Jan 1). Decide on the 2 Claude sales tools.",taskIds=["in1217-1","in1217-4"]),
 B(9,"14:00","15:00","Team Leads Weekly Meeting","Teams. Tentative, not answered.",meeting=True),
 B(10,"15:00","15:20","Cases","Daily · 20 min. %d open from search 16559."%len(cs),taskIds=["in1208-2"]),
 B(11,"15:20","15:40","Quick replies","Anna on touch-up kits, Dallas College, Kody's zip, Rob's January guess, KnowIt cards, the bounced price-list request, Asana's renewal ask.",taskIds=["in1215-3","in1215-4","in1211-3","in1210-4","in1214-3","in1217-3","in1218-2"]),
 B(12,"15:40","16:10","Weekly review","Re-date or drop overdue tasks, check Waiting on, and pick next week's Top 3. Tick what's finished: %s's training and setup tasks, the cover photo, Tory's categories, Emily's kits."%WHO),
 B(13,"16:10","16:30","Wrap","Log what got done. Monday: Hayden 1:1 at 10:00; Lauren off. Next week: the sales-candidate interview with Daniel; Christmas & New Year's sale starts 12/25."),
]
for b in blocks:
  if b['id'] in ('d1218-1','d1218-2','d1218-6','d1218-9'):b['taskIds']=[]
used={b['id'] for d in s['days'].values() for b in d.get('blocks',[])}|{t['id'] for t in s['tasks']}
for b in blocks:assert b['id'] not in used,b['id']
s['today']=TODAY;s['days'][TODAY]={"blocks":blocks,"log":[],"inbox":inbox,"pulse":pulse};s['updated']=NOW
nj=json.dumps(s,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
open(sys.argv[2],'w').write(h[:m.start(1)]+nj+h[m.end(1):]);print('ok',new,len(cs),pulse['dollars'])
