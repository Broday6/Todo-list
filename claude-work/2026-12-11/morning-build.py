import json,re,sys
from datetime import datetime,timezone
h=open(sys.argv[1]).read();m=re.search(r'<script id="state" type="application/json">(.*?)</script>',h,re.S)
s=json.loads(m.group(1).replace('<\\/','</'))
for t in s['tasks']:t.setdefault('done',False)
T={t['id']:t for t in s['tasks']}
TODAY='2026-12-11';NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
if s['today']==TODAY and s['days'].get(TODAY,{}).get('blocks'):print('ALREADY');sys.exit(0)
OW="https://outlook.office365.com/owa/?ItemID=%s&exvsurl=1&viewmodel=ReadMessageItem"
def mail(idd,subj,frm,on):
  return {"uri":"mail:///messages/"+idd.replace('%2B','_'),"link":OW%idd,"subject":subj,"from":frm,"on":on}
P8="AAMkADJhMDgxZWU2LTgyOWItNGQ1Yi04ODVlLWM2OWMzNjZiYmNjNwBGAAAAAABmwyNIACz2SpY5pr7g3vkZBwBCgVnAZCBUTa752dU%2BHcc2AAAAAAEMAABCgVnAZCBUTa752dU%2BHcc2AAJoyJ"
NM=json.load(open(sys.argv[3])) if len(sys.argv)>3 else {}
WHO=NM.get('new','the new hire')
PX="AAMkADJhMDgxZWU2LTgyOWItNGQ1Yi04ODVlLWM2OWMzNjZiYmNjNwBGAAAAAABmwyNIACz2SpY5pr7g3vkZBwBCgVnAZCBUTa752dU%2BHcc2AAAAAAEMAABCgVnAZCBUTa752dU%2BHcc2AA"
TRI=OW%(PX+"J4Be1EAAA%3D");PUL=OW%(PX+"J4Be1DAAA%3D")
archived={a['id'] for a in s.get('doneArchive',[])};new=[]
def add(t):
  if t['id'] not in T and t['id'] not in archived:s['tasks'].append(t);new.append(t['id'])
base=dict(group="inbox",done=False,draft=False,since=TODAY,source="triage "+TODAY,due=TODAY,link=TRI)
add(dict(base,id="in1211-1",title="Set up BCC to Ethan and Rob on all Barron order confirmations",note="Ethan S. · RE: Your Barron Designs Order. You replied \"Yes I can\" Thu; setup not verified.",**{"from":"Ethan S."}))
add(dict(base,id="in1211-2",title="Gather a list of companies the E-com team wants to go after next year",note="Ethan S. · Teams Thu.",**{"from":"Ethan S."}))
add(dict(base,id="in1211-3",title="Kody can't open the Barron TailorGrain samples zip: grant access or send another way",note="Kody Goss · access request.",**{"from":"Kody Goss"}))
add(dict(base,id="in1211-4",title="Tory has a quick question (\"we can chat tomorrow\")",note="Tory K. · Teams Thu. She's in Team Leads at 2:00.",**{"from":"Tory K."}))
T={t['id']:t for t in s['tasks']}
for i in ('in1210-1','in1210-3','in1210-4','bq1208-2','bq1208-3','in1209-1','in1208-2','in1203-4','in1201-3','g5q1-11','g5q1-12'):
  if i in T and not T[i].get('done'):T[i]['due']=TODAY
if 'in1210-2' in T and not T['in1210-2'].get('done'):T['in1210-2']['note']=(T['in1210-2'].get('note') or '')+" Looks done: the call was on your calendar Thu at 3:00. Tick it if so."
people=[{"name":"Daniel M.","taskIds":["in1201-3","in1207-7","in1119-2","in1118-4"]},{"name":"Ethan S.","taskIds":["in1211-1","in1211-2","in1208-1","in1103-2"]},{"name":"Rob S.","taskIds":["in1210-4"]},{"name":"Tory K.","taskIds":["in1211-4","in1203-4"]},{"name":"Sam P.","taskIds":[]}]
for p in people:p['taskIds']=[i for i in p['taskIds'] if i in T and not T[i].get('done')]
fyi=["Closed Thu: you approved Andrew's AD UX idea; Sam's medallion Center Thickness went on the future-projects list.",
 "McKenzie: Bing call set; Microsoft Ads invites for Barron arrived (verify before accepting).",
 "Daniel forwarded the Barron/AZ Faux announcement: \"cool functionality we should make sure we have\".",
 "Ethan asked Thu in Teams for news on the Hilton Buffalo Thunder job.",
 "Ignore the \"AI Advantage LIVE\" mastermind emails (promo pressure, fake voicemail)."]
inbox={"found":True,"link":TRI,"subject":"Inbox triage — Friday, Dec 11","counts":{"people":25,"other":3,"waiting":0,"fyi":10,"low":35,"drafts":0},"people":people,"other":[i for i in ["in1210-1","in1211-3","in1210-3","in1208-2","in1209-1"] if i in T and not T[i].get("done")],"meetings":[],"recap":{"found":False},"waiting":[],"fyi":fyi}
sites=[("AD",261,159299.16,-3),("Millwork.com",27,11677.15,61),("Ekena",33,6243.41,-39),("HomeOver",7,1019.06,-53)]
S=[{"name":n,"orders":o,"dollars":d,"pct":p} for n,o,d,p in sites]+[{"name":"FauxBeams","orders":1,"dollars":57.12,"note":"$147 last wk"}]
WS=[("AD",1078,594857.37),("Millwork.com",102,50916.75),("Ekena",127,68242.26),("HomeOver",21,7057.39),("FauxBeams",6,2336.95),("Other",0,0)]
pulse={"found":True,"link":PUL,"label":"Thu vs last Thu. Proxy from order confirmations; NetSuite is the source of truth.","orders":329,"dollars":round(sum(x['dollars'] for x in S),2),"ordersPrev":350,"dollarsPrev":183175,"ordersPct":-6,"dollarsPct":-3,"sites":S,
 "flags":["About flat (-3%). Week to date is -34% only because last week had Cyber Monday.","Largest: $11,260 Endura-Lite square Tuscan columns (AD).","Largest: $6,747 Series 200 rail and post kits (AD).","Largest: $6,712 TrueCraft PVC brick mould and corbels (AD).","Pacific Columns, BuyManufacturers and MyHomeSupply: 0 order emails again."],
 "week":{"found":True,"label":"Week to date","start":"2026-12-07","end":"2026-12-10","orders":sum(x[1] for x in WS),"dollars":round(sum(x[2] for x in WS),2),"cmpOrders":1669,"cmpDollars":1092793.74,"days":"4/4","partial":False,"sites":[{"name":n,"orders":o,"dollars":d} for n,o,d in WS]}}
s['suggestionsBuilt']=NOW;s.setdefault('cases',{})['refreshedAt']=NOW;s['bugherd']['refreshedAt']=NOW
def B(i,st,en,title,sub,**k):
  b={"id":"d1211-%d"%i,"start":st,"end":en,"title":title,"sub":sub,"done":False};b.update(k)
  b['taskIds']=[x for x in b.get('taskIds',[]) if x in T];return b
cs=[t for t in s['tasks'] if t['group']=='cases' and not t['done'] and ((t.get('case') or {}).get('assignedTo') in (None,'','Brody Simpson'))]
blocks=[
 B(1,"08:00","08:20","Check and respond to emails","Daily · 20 min. 25 to-dos from key people (2 new from Ethan), 3 other actions. Still open: the Barron Gmail email with the plaintext password.",taskIds=["in1209-1"],links=[{"label":"Email: Inbox triage, Dec 11","href":TRI}]),
 B(2,"08:20","08:50","Send %s's setup emails (she starts Monday)"%WHO,"Fill the gap and send the Programming new-employee note and the Miva/BugHerd access request to Tory today. Then the other unsent drafts: Pam (BigCommerce), Daniel (board questions), Lauren, Hayden, Junior, Ethan.",taskIds=["in1210-1","in1210-3"],top=True),
 B(3,"08:50","09:00","Review daily metrics & KPIs","Thu $178,296 (329 orders), -3%. Week to date $723,411.",links=[{"label":"Email: Sales pulse, Dec 11","href":PUL}]),
 B(4,"09:00","10:30","G5: launches due today","Box Beams, White Oak Beams, Quick Ship Real Wood, Mantel Corbels & Brackets and Mantel Shelves. Finish what you can; re-date the rest.",taskIds=["g5q1-11","g5q1-12"],top=True),
 B(5,"10:30","11:00","Quick ones before AI Training","BCC Ethan and Rob on Barron order confirmations, Kody's zip access, and decide on tomorrow's speech for Lauren.",taskIds=["in1211-1","in1211-3"]),
 B(6,"11:00","12:00","AI Training","Creative Lounge - Heath. You run it.",meeting=True),
 B(7,"13:00","14:00","Barron ads + Tory's quick question","Barron/AZ Faux ads account with Daniel (carried all week), Tory's variant question and her quick question.",taskIds=["bq1208-2","in1201-3","in1203-4","in1211-4"],top=True),
 B(8,"14:00","15:00","Team Leads Weekly Meeting","Teams. Tentative. Sam, Ethan and Tory attend: good time for their items.",meeting=True),
 B(9,"15:00","15:30","%s's first week"%WHO,"She starts Monday. Plan Monday morning: logins, the board, product pages.",taskIds=["bq1208-3"]),
 B(10,"15:30","15:50","Cases","Daily · 20 min. %d open; 3 new-case alerts Thu."%len(cs),taskIds=["in1208-2"]),
 B(11,"15:50","16:15","Weekly review","Re-date or drop overdue tasks (G5 launches, Barron ads), check Waiting on, start Ethan's list of companies to go after next year, and pick next week's Top 3.",taskIds=["in1211-2"]),
 B(12,"16:15","16:30","Wrap","Log what got done; give Rob your January Barron guess. Monday: %s starts; Hayden 1:1 at 10:00. Christmas party tomorrow."%WHO,taskIds=["in1210-4"]),
 B(13,"16:30","20:00","PCI Afterwork Render Jam","Teams. Tentative, optional.",meeting=True),
]
used={b['id'] for d in s['days'].values() for b in d.get('blocks',[])}|{t['id'] for t in s['tasks']}
for b in blocks:assert b['id'] not in used,b['id']
s['today']=TODAY;s['days'][TODAY]={"blocks":blocks,"log":[],"inbox":inbox,"pulse":pulse};s['updated']=NOW
nj=json.dumps(s,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
open(sys.argv[2],'w').write(h[:m.start(1)]+nj+h[m.end(1):]);print('ok',new,'cs',len(cs),pulse['dollars'])
