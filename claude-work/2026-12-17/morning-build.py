import json,re,sys
from datetime import datetime,timezone
h=open(sys.argv[1]).read();m=re.search(r'<script id="state" type="application/json">(.*?)</script>',h,re.S)
s=json.loads(m.group(1).replace('<\\/','</'))
for t in s['tasks']:t.setdefault('done',False)
T={t['id']:t for t in s['tasks']}
TODAY='2026-12-17';NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
if s['today']==TODAY and s['days'].get(TODAY,{}).get('blocks'):print('ALREADY');sys.exit(0)
OW="https://outlook.office365.com/owa/?ItemID=%s&exvsurl=1&viewmodel=ReadMessageItem"
def mail(idd,subj,frm,on):
  return {"uri":"mail:///messages/"+idd.replace('%2B','_'),"link":OW%idd,"subject":subj,"from":frm,"on":on}
P8="AAMkADJhMDgxZWU2LTgyOWItNGQ1Yi04ODVlLWM2OWMzNjZiYmNjNwBGAAAAAABmwyNIACz2SpY5pr7g3vkZBwBCgVnAZCBUTa752dU%2BHcc2AAAAAAEMAABCgVnAZCBUTa752dU%2BHcc2AAJoyJ"
NM=json.load(open(sys.argv[3])) if len(sys.argv)>3 else {}
WHO=NM.get('new','the new hire')
PX="AAMkADJhMDgxZWU2LTgyOWItNGQ1Yi04ODVlLWM2OWMzNjZiYmNjNwBGAAAAAABmwyNIACz2SpY5pr7g3vkZBwBCgVnAZCBUTa752dU%2BHcc2AAAAAAEMAABCgVnAZCBUTa752dU%2BHcc2AA"
TRI=OW%(PX+"J%2BCR7MAAA%3D");PUL=OW%(PX+"J%2BCR7LAAA%3D")
REC=OW%"AAMkADJhMDgxZWU2LTgyOWItNGQ1Yi04ODVlLWM2OWMzNjZiYmNjNwBGAAAAAABmwyNIACz2SpY5pr7g3vkZBwBCgVnAZCBUTa752dU%2BHcc2AAAAAAEJAABCgVnAZCBUTa752dU%2BHcc2AAJ7cen2AAA%3D"
archived={a['id'] for a in s.get('doneArchive',[])};new=[]
def add(t):
  if t['id'] not in T and t['id'] not in archived:s['tasks'].append(t);new.append(t['id'])
base=dict(group="inbox",done=False,draft=False,since=TODAY,source="triage "+TODAY,due=TODAY,link=TRI)
add(dict(base,id="in1217-1",title="Give Sam feedback on the Ekena \"Become a Dealer\" lead form",note="Sam P. · email Become a Dealer lead form. Rough mockup; he wants it live near Jan 1. Your call.",since="2026-12-16",**{"from":"Sam P."}))
add(dict(base,id="in1217-2",title="Fix Luca Ornate to \"8 corners, 6 centers\" (Emily's answer on Kit Includes)",note="Emily Gonzalez · email RE: Changes Wall Motif \"Kit Includes\". You set 3 centers. Melissa reviews the Maeve kits today.",since="2026-12-16",**{"from":"Emily Gonzalez"}))
add(dict(base,id="in1217-3",title="Find the right address for the price-list request that bounced",note="Undeliverable · your Wed price-list request to one shutter vendor bounced.",since="2026-12-16",**{"from":"Undeliverable"}))
add(dict(base,id="in1217-4",title="Decide on the 2 Claude sales tools: keep in backlog, fix and send to reps, or drop",note="Your 9:00 calendar reminder · email Backlog: 2 Claude sales tools we could hand to the reps (Wed).",**{"from":"Calendar reminder"}))
T={t['id']:t for t in s['tasks']}
def note(i,txt):
  t=T.get(i)
  if t and not t.get('done') and txt not in (t.get('note') or ''):t['note']=(t.get('note') or '')+' '+txt
note('in1214-1',"Triage says closed Dec 17 (no longer needed). Tick it.")
note('in1215-2',"Your Wed reply answered Ethan, not this.")
for i in ('in1216-1','in1216-2','in1216-3','in1215-1','in1215-2','in1215-3','in1215-4','in1214-2','in1214-3','in1210-1','in1210-3','in1210-4','in1209-1','in1208-2','in1201-3','in1211-1','in1211-2','in1211-3','in1211-4'):
  t=T.get(i)
  if t and not t.get('done') and t.get('group')=='inbox':t['due']=TODAY
people=[{"name":"Daniel M.","taskIds":["in1216-1","in1216-2","in1214-3","in1201-3","in1119-2","in1118-4"]},{"name":"Ethan S.","taskIds":["in1216-3","in1211-1","in1211-2","in1208-1","in1210-3","in1103-2"]},{"name":"Rob S.","taskIds":["in1210-4"]},{"name":"Tory K.","taskIds":["in1215-2","in1211-4","in1203-4"]},{"name":"Sam P.","taskIds":["in1217-1"]}]
for p in people:p['taskIds']=[i for i in p['taskIds'] if i in T and not T[i].get('done')]
fyi=["%s is no longer with the team as of Wed; HR is handling it. Her training and setup tasks can be ticked."%WHO,
 "The old Barron agency sent the domain transfers to our GoDaddy account; three of the faux domains were already ours.",
 "Ryan shared moulding photos to borrow for wainscot assets; Daniel likes them.",
 "Emily asked Procurement to change \"Corner\" to \"Center\" on Endurathane panel moulding items.",
 "Drafts not sent: 23 over a day old (oldest Dec 4). Ethan's \"Barron design assets\" draft still has a [paste Canva link] gap.",
 "Closed since last digest: Tory's Miva setup and the timeclock access (no longer needed)."]
inbox={"found":True,"link":TRI,"subject":"Inbox triage — Thursday, Dec 17","counts":{"people":29,"other":5,"waiting":4,"fyi":24,"low":25,"drafts":0},"people":people,
 "other":[i for i in ["in1217-2","in1208-2","in1217-3","in1217-4","in1215-1","in1215-3","in1215-4"] if i in T and not T[i].get("done")],
 "meetings":[],"recap":{"found":True,"subject":"Meeting recap — Wednesday, Dec 16","link":REC},
 "waiting":[{"who":"2 vendors","what":"Current price lists (you asked Wed)","since":"2026-12-16"},{"who":"Garrett B.","what":"More blueprint examples for the quote bot","since":"2026-12-16"},{"who":"Daniel M.","what":"His thoughts on the blueprint reader test","since":"2026-12-16"},{"who":"Emily / Melissa","what":"7 more Maeve kits","since":"2026-12-16"}],"fyi":fyi}
sites=[("AD",220,132183.79,-14),("Ekena",27,9743.69,-54),("Millwork.com",20,3833.52,-42)]
S=[{"name":n,"orders":o,"dollars":d,"pct":p} for n,o,d,p in sites]+[{"name":"HomeOver","orders":7,"dollars":3084.82,"note":"$2,149 last wk"},{"name":"FauxBeams","orders":3,"dollars":182.45,"note":"$0 last wk"}]
WS=[("AD",721,445216.97),("Millwork.com",75,30336.01),("Ekena",99,54573.69),("HomeOver",20,17323.21),("FauxBeams",9,426.48),("Other",0,0)]
pulse={"found":True,"link":PUL,"label":"Wed vs last Wed. Proxy from order confirmations; NetSuite is the source of truth.","orders":277,"dollars":round(sum(x['dollars'] for x in S),2),"ordersPrev":317,"dollarsPrev":183647,"ordersPct":-13,"dollarsPct":-19,"sites":S,
 "flags":["Down 19%: Ekena -54% only because last Wed had an $11,598 order (orders were up, 27 vs 21).","Largest: $16,885 Atlantic louver shutters with hinges (AD).","Largest: $5,125 AmeriCraft knotty alder U-beams (AD).","Largest: $4,720 chair rail, ogee and cove moulding (AD).","Week to date $547,876, +1%."],
 "week":{"found":True,"label":"Week to date","start":"2026-12-14","end":"2026-12-16","orders":sum(x[1] for x in WS),"dollars":round(sum(x[2] for x in WS),2),"cmpOrders":1005,"cmpDollars":545114.82,"days":"3/3","partial":False,"sites":[{"name":n,"orders":o,"dollars":d} for n,o,d in WS]}}
s['suggestionsBuilt']=NOW;s.setdefault('cases',{})['refreshedAt']=NOW;s['bugherd']['refreshedAt']=NOW
def B(i,st,en,title,sub,**k):
  b={"id":"d1217-%d"%i,"start":st,"end":en,"title":title,"sub":sub,"done":False};b.update(k)
  b['taskIds']=[x for x in b.get('taskIds',[]) if x in T];return b
cs=[t for t in s['tasks'] if t['group']=='cases' and not t['done'] and ((t.get('case') or {}).get('assignedTo') in (None,'','Brody Simpson'))]
blocks=[
 B(1,"08:00","08:20","Check and respond to emails","Daily · 20 min. 29 to-dos from key people (1 new), 5 other actions, 4 waiting. Work them from the Inbox section.",links=[{"label":"Email: Inbox triage, Dec 17","href":TRI}]),
 B(2,"08:20","08:35","Review daily metrics & KPIs","Daily · 15 min. Wed $149,028, -19% vs last Wed (Ekena -54% on one big order last week). Week to date +1%. Details in the Sales section."),
 B(3,"08:35","08:55","Payroll timecards (due for tomorrow's payroll)","Approve your team's timecards and confirm in HR's thread. Payroll runs 12/18.",taskIds=["in1215-1"],top=True),
 B(4,"09:00","09:15","Decide on the Claude sales tools","Your 9:00 reminder. Keep in backlog, fix and send to the reps, or drop.",taskIds=["in1217-4"]),
 B(5,"09:15","10:00","G5: launch Box Beams, White Oak and Quick Ship Real Wood","Pushed 5 times. Do it today, hand it to Claude, or drop it. Was due Dec 11.",taskIds=["g5q1-11","g5q1-12"],top=True),
 B(6,"10:00","10:40","Daniel and Ethan: cover photo, samples, Wainscot","Pushed once. Send Daniel the Ekena catalog cover photo, plan the Faux Stone and Acoustic samples going live, finish your two half-written Wainscot replies to Ethan.",taskIds=["in1216-1","in1216-2","in1216-3"],top=True),
 B(7,"11:00","12:00","E-Commerce L-10","Creative Lounge - Heath. You run it.",meeting=True),
 B(8,"13:00","13:30","Emily's kit fix and Sam's dealer form","From the triage. Set Luca Ornate to 8 corners, 6 centers. Give Sam feedback on the Become a Dealer form (live near Jan 1).",taskIds=["in1217-2","in1217-1"]),
 B(9,"13:30","14:00","Barron: Tory's categories, Junior, BCC","Tory still needs an answer on the Miva categories for the new builder items. Junior's draft is unsent. Check the BCC on confirmations.",taskIds=["in1215-2","in1210-3","in1211-1"]),
 B(10,"14:20","14:40","Cases","Daily · 20 min. %d open from search 16559; 2 new Wed."%len(cs),taskIds=["in1208-2"]),
 B(11,"14:40","15:05","Quick replies","Anna on touch-up kits, Dallas College, Kody's zip, Rob's January guess, KnowIt cards, the bounced price-list request.",taskIds=["in1215-3","in1215-4","in1211-3","in1210-4","in1214-3","in1217-3"]),
 B(12,"15:30","15:50","Wrap","Log what got done. Tomorrow: AI Training 11:00 (you run it), Team Leads 2:00 (tentative), Friday weekly review. Tick %s's training and setup tasks (no longer needed). If there's time: the Barron ads account with Daniel (pushed 10 times), the unsent drafts."%WHO),
]
for b in blocks:
  if b['id'] in ('d1217-1','d1217-2','d1217-7'):b['taskIds']=[]
used={b['id'] for d in s['days'].values() for b in d.get('blocks',[])}|{t['id'] for t in s['tasks']}
for b in blocks:assert b['id'] not in used,b['id']
s['today']=TODAY;s['days'][TODAY]={"blocks":blocks,"log":[],"inbox":inbox,"pulse":pulse};s['updated']=NOW
nj=json.dumps(s,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
open(sys.argv[2],'w').write(h[:m.start(1)]+nj+h[m.end(1):]);print('ok',new,len(cs),pulse['dollars'])
