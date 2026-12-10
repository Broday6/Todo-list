import json,re,sys
from datetime import datetime,timezone
h=open(sys.argv[1]).read();m=re.search(r'<script id="state" type="application/json">(.*?)</script>',h,re.S)
s=json.loads(m.group(1).replace('<\\/','</'))
for t in s['tasks']:t.setdefault('done',False)
T={t['id']:t for t in s['tasks']}
TODAY='2026-12-10';NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
if s['today']==TODAY and s['days'].get(TODAY,{}).get('blocks'):print('ALREADY');sys.exit(0)
OW="https://outlook.office365.com/owa/?ItemID=%s&exvsurl=1&viewmodel=ReadMessageItem"
def mail(idd,subj,frm,on):
  return {"uri":"mail:///messages/"+idd.replace('%2B','_'),"link":OW%idd,"subject":subj,"from":frm,"on":on}
P8="AAMkADJhMDgxZWU2LTgyOWItNGQ1Yi04ODVlLWM2OWMzNjZiYmNjNwBGAAAAAABmwyNIACz2SpY5pr7g3vkZBwBCgVnAZCBUTa752dU%2BHcc2AAAAAAEMAABCgVnAZCBUTa752dU%2BHcc2AAJoyJ"
NM=json.load(open(sys.argv[3])) if len(sys.argv)>3 else {}
WHO=NM.get('new','the new hire')
PX="AAMkADJhMDgxZWU2LTgyOWItNGQ1Yi04ODVlLWM2OWMzNjZiYmNjNwBGAAAAAABmwyNIACz2SpY5pr7g3vkZBwBCgVnAZCBUTa752dU%2BHcc2AAAAAAEMAABCgVnAZCBUTa752dU%2BHcc2AA"
TRI=OW%(PX+"J4Bez9AAA%3D");PUL=OW%(PX+"J4Bez6AAA%3D")
archived={a['id'] for a in s.get('doneArchive',[])};new=[]
def add(t):
  if t['id'] not in T and t['id'] not in archived:s['tasks'].append(t);new.append(t['id'])
base=dict(group="inbox",done=False,draft=False,since=TODAY,source="triage "+TODAY,due=TODAY,link=TRI)
add(dict(base,id="in1210-1",title="Send (or fix) the 9 unsent drafts in Outlook, starting with %s's setup emails"%WHO,note="Triage · Drafts folder. New-employee note to Programming (has a [fill in] gap), Miva and BugHerd access for %s to Tory, Lauren (Shutter calculator), Pam (BigCommerce), Daniel (marketing board questions), Ethan (Barron design assets, has a [paste Canva link] gap), Hayden, the reply to %s, and one with no subject."%(WHO,WHO),draft=True,**{"from":"Drafts"}))
add(dict(base,id="in1210-2",title="Bing call with McKenzie: 4:00 PM today works for them; text Daniel when they reply",note="Daniel M. · FW: Bing. Daniel is at Clarksville interviews. Not on your calendar yet.",**{"from":"Daniel M."}))
add(dict(base,id="in1210-3",title="Junior's voicemail: change the Barron manufacturer from \"Ekena Millwork\" to the brand",note="Voicemail · your call.",**{"from":"Junior S."}))
add(dict(base,id="in1210-4",title="Give Rob your guess for January orders on BarronDesigns.com",note="Rob S. · Barron announcement thread. Guesses so far run 111 to 300 (Ethan said 300).",**{"from":"Rob S."}))
T={t['id']:t for t in s['tasks']}
for i in ('bq1208-2','bq1208-3','in1209-1','in1209-2','in1209-3','in1209-4','in1208-1','in1208-2','in1203-4','in1201-3','in1207-7'):
  if i in T and not T[i].get('done'):T[i]['due']=TODAY
people=[{"name":"Daniel M.","taskIds":["in1210-2","in1201-3","in1207-7","in1119-2","in1118-4"]},{"name":"Ethan S.","taskIds":["in1208-1","in1103-2"]},{"name":"Rob S.","taskIds":["in1210-4"]},{"name":"Tory K.","taskIds":["in1203-4","in1209-3"]},{"name":"Sam P.","taskIds":[]}]
for p in people:p['taskIds']=[i for i in p['taskIds'] if i in T and not T[i].get('done')]
waiting=[{"who":"Justin Cave","what":"Barron phone port (stalled: Zoom needs a PIN from the current provider)","since":"2026-12-09"}]
fyi=["First Barron Designs order came in: $2,148 (Rob: \"a nice first order\").",
 "Correction: yesterday's digest said your marketing board questions to Daniel were sent; they are still an unsent draft.",
 "Ethan is fixing the MAP violations on Ethan's Walls by Thursday; Daniel wants Sam to warn BuyMBS.",
 "Algolia asked if early 2027 is still on for pricing.",
 "Barron domain removal is still processing on McKenzie's side.",
 "Lauren added new Shutter catalog items (live in about 24 hours). Ethan likes the AI training materials."]
inbox={"found":True,"link":TRI,"subject":"Inbox triage — Thursday, Dec 10","counts":{"people":24,"other":4,"waiting":len(waiting),"fyi":18,"low":45,"drafts":0},"people":people,"other":[i for i in ["in1210-1","in1210-3","in1208-2","in1209-1"] if i in T and not T[i].get("done")],"meetings":[],"recap":{"found":False},"waiting":waiting,"fyi":fyi}
sites=[("AD",267,153534.36,-5),("Ekena",21,21312.09,43),("Millwork.com",25,6651.03,32),("HomeOver",4,2149.20,-61)]
S=[{"name":n,"orders":o,"dollars":d,"pct":p} for n,o,d,p in sites]+[{"name":"FauxBeams","orders":0,"dollars":0,"note":"$70 last wk"}]
WS=[("AD",817,435558.21),("Millwork.com",75,39239.60),("Ekena",94,61998.85),("HomeOver",14,6038.33),("FauxBeams",5,2279.83),("Other",0,0)]
pulse={"found":True,"link":PUL,"label":"Wed vs last Wed. Proxy from order confirmations; NetSuite is the source of truth.","orders":317,"dollars":round(sum(x['dollars'] for x in S),2),"ordersPrev":329,"dollarsPrev":187673,"ordersPct":-4,"dollarsPct":-2,"sites":S,
 "flags":["Back to a normal week: Wed about flat (-2%).","Ekena: half the orders of last week but dollars +43% (big Heritage Timber order, $11,598).","Largest: $9,667 Heritage Timber rustic sawn U-beams (AD).","Largest: $8,492 Endura-Stone round columns (AD).","Pacific Columns, BuyManufacturers and MyHomeSupply: 0 order emails again."],
 "week":{"found":True,"label":"Week to date","start":"2026-12-07","end":"2026-12-09","orders":sum(x[1] for x in WS),"dollars":round(sum(x[2] for x in WS),2),"cmpOrders":1319,"cmpDollars":909618.48,"days":"3/3","partial":False,"sites":[{"name":n,"orders":o,"dollars":d} for n,o,d in WS]}}
s['suggestionsBuilt']=NOW;s.setdefault('cases',{})['refreshedAt']=NOW;s['bugherd']['refreshedAt']=NOW
def B(i,st,en,title,sub,**k):
  b={"id":"d1210-%d"%i,"start":st,"end":en,"title":title,"sub":sub,"done":False};b.update(k)
  b['taskIds']=[x for x in b.get('taskIds',[]) if x in T];return b
cs=[t for t in s['tasks'] if t['group']=='cases' and not t['done'] and ((t.get('case') or {}).get('assignedTo') in (None,'','Brody Simpson'))]
blocks=[
 B(1,"08:00","08:20","Check and respond to emails","Daily · 20 min. 24 to-dos from key people (3 new), 4 other actions. Still open: delete the Barron Gmail email with the plaintext password and change the password.",taskIds=["in1209-1"],links=[{"label":"Email: Inbox triage, Dec 10","href":TRI}]),
 B(2,"08:20","08:50","Send the drafts you already wrote","9 drafts are sitting unsent in Outlook: %s's setup notes to Programming and Tory, the reply to %s, Lauren, Pam (BigCommerce), Daniel (board questions), Ethan and Hayden. Fill the two gaps first."%(WHO,WHO),taskIds=["in1210-1","in1209-2","in1209-3","in1207-7"],top=True),
 B(3,"08:50","09:00","Review daily metrics & KPIs","Wed $183,647 (317 orders), -2% vs last Wed. First Barron order: $2,148.",links=[{"label":"Email: Sales pulse, Dec 10","href":PUL}]),
 B(4,"09:00","10:30","G5: launches due tomorrow","Box Beams, White Oak Beams, Quick Ship Real Wood, Mantel Corbels & Brackets and Mantel Shelves are all due Fri Dec 11.",taskIds=["g5q1-11","g5q1-12"],top=True),
 B(5,"10:30","11:00","L-10 prep","You run it at 11:00."),
 B(6,"11:00","12:00","E-Commerce L-10","Creative Lounge - Heath. You run it. Power Hour is canceled.",meeting=True),
 B(7,"13:00","14:30","Barron ads","Carried two days. The Barron/AZ Faux ads account with Daniel, Tory's variant question, and Junior's voicemail about the Barron manufacturer name.",taskIds=["bq1208-2","in1201-3","in1203-4","in1210-3"],top=True),
 B(8,"14:30","15:30","Training for %s"%WHO,"She starts Monday. Plan the first week (tools, logins, the board, product pages, ads basics).",taskIds=["bq1208-3"]),
 B(9,"15:30","16:00","Cases","Daily · 30 min. %d open; 2 more new-case alerts Wed."%len(cs),taskIds=["in1208-2"]),
 B(10,"16:00","16:40","Bing call with McKenzie (if confirmed)","McKenzie said 4:00 works; text Daniel when they reply. If it doesn't happen: the Forgecraft section and the Pacific Columns Google Ads users check.",taskIds=["in1210-2","in1208-1","in1209-4"]),
 B(11,"16:40","17:00","Wrap","Daily · 20 min. Log what got done; give Rob your January Barron orders guess. Tomorrow: AI Training 11:00 (you run it), Team Leads 2:00 (tentative), Render Jam 4:30 (tentative), G5 launches due, weekly review.",taskIds=["in1210-4"]),
]
used={b['id'] for d in s['days'].values() for b in d.get('blocks',[])}|{t['id'] for t in s['tasks']}
for b in blocks:assert b['id'] not in used,b['id']
s['today']=TODAY;s['days'][TODAY]={"blocks":blocks,"log":[],"inbox":inbox,"pulse":pulse};s['updated']=NOW
nj=json.dumps(s,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
open(sys.argv[2],'w').write(h[:m.start(1)]+nj+h[m.end(1):]);print('ok',new,'cs',len(cs),pulse['dollars'])
