import json,re,sys
from datetime import datetime,timezone
h=open(sys.argv[1]).read();m=re.search(r'<script id="state" type="application/json">(.*?)</script>',h,re.S)
s=json.loads(m.group(1).replace('<\\/','</'))
for t in s['tasks']:t.setdefault('done',False)
T={t['id']:t for t in s['tasks']}
TODAY='2026-12-09';NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
if s['today']==TODAY and s['days'].get(TODAY,{}).get('blocks'):print('ALREADY');sys.exit(0)
OW="https://outlook.office365.com/owa/?ItemID=%s&exvsurl=1&viewmodel=ReadMessageItem"
def mail(idd,subj,frm,on):
  return {"uri":"mail:///messages/"+idd.replace('%2B','_'),"link":OW%idd,"subject":subj,"from":frm,"on":on}
P8="AAMkADJhMDgxZWU2LTgyOWItNGQ1Yi04ODVlLWM2OWMzNjZiYmNjNwBGAAAAAABmwyNIACz2SpY5pr7g3vkZBwBCgVnAZCBUTa752dU%2BHcc2AAAAAAEMAABCgVnAZCBUTa752dU%2BHcc2AAJoyJ"
NM=json.load(open(sys.argv[3])) if len(sys.argv)>3 else {}
WHO=NM.get('new','the new hire')
PX="AAMkADJhMDgxZWU2LTgyOWItNGQ1Yi04ODVlLWM2OWMzNjZiYmNjNwBGAAAAAABmwyNIACz2SpY5pr7g3vkZBwBCgVnAZCBUTa752dU%2BHcc2AAAAAAEMAABCgVnAZCBUTa752dU%2BHcc2AA"
TRI=OW%(PX+"J4BeyfAAA%3D");PUL=OW%(PX+"J4BeyeAAA%3D")
archived={a['id'] for a in s.get('doneArchive',[])};new=[]
def add(t):
  if t['id'] not in T and t['id'] not in archived:s['tasks'].append(t);new.append(t['id'])
base=dict(group="inbox",done=False,draft=False,since=TODAY,source="triage "+TODAY,due=TODAY,link=TRI)
add(dict(base,id="in1209-1",title="Delete the forwarded Barron Gmail email that has the password in plain text, and change the password",note="Triage · suspicious section. Daniel forwarded the new Barron Designs Gmail account with the password in the body.",**{"from":"Daniel M."}))
add(dict(base,id="in1209-2",title="Answer %s: is her prior commitment Thu Dec 17 from 2:00 PM OK?"%WHO,note="New hire · via Indeed. Your call.",**{"from":"Indeed"}))
add(dict(base,id="in1209-3",title="Reply to BigCommerce (Pam and Chris): Tory and Ethan don't want to move forward",note="Tory asked someone to reply. McKenzie asked for $11,208 prorated.",**{"from":"Tory K."}))
add(dict(base,id="in1209-4",title="Confirm the new users added to the Pacific Columns Google Ads account Tue were expected",note="Triage · added from Daniel's account.",**{"from":"Google Ads"}))
T={t['id']:t for t in s['tasks']}
for i in ('bq1208-2','bq1208-3','in1208-1','in1208-2','in1203-4','in1201-3','in1207-7'):
  if i in T and not T[i].get('done'):T[i]['due']=TODAY
people=[{"name":"Daniel M.","taskIds":["in1201-3","in1207-7","in1119-2","in1118-4"]},{"name":"Ethan S.","taskIds":["in1208-1","in1103-2"]},{"name":"Rob S.","taskIds":[]},{"name":"Tory K.","taskIds":["in1203-4","in1209-3"]},{"name":"Sam P.","taskIds":[]}]
for p in people:p['taskIds']=[i for i in p['taskIds'] if i in T and not T[i].get('done')]
waiting=[{"who":"Daniel M.","what":"Answers to your e-commerce marketing board questions","since":"2026-12-08"},
 {"who":"Paul Hernandez","what":"New navigation dropdowns (after the reviews migration, no date)","since":"2026-12-08"},
 {"who":"Tory K.","what":"Related item issues fix (1 to 2 days)","since":"2026-12-08"},
 {"who":"Braintree","what":"New Barron merchant account live (1 to 2 days)","since":"2026-12-08"}]
fyi=["Justin's Barron phone number came in Tue; the Barron AZ phone flow is set up to receive calls.",
 "Barron domain transfer: McKenzie removed the domains from their tenant Tue night.",
 "Rustic Shutter images: Lauren is fine with \"joined\"; Ethan leans to merging listings.",
 "Hayden is putting the AmeriCraft bases online (Ekena and AD).",
 "Rob and Ryan: Smooth Signature floating shelf/mantel idea (\"if Brody can sell them, we can make them\").",
 "INTEX price increase effective 12/5; Andrew is working it.",
 "Kody suggests reaching out to a creator (1.7M followers) who used our panel moulding."]
inbox={"found":True,"link":TRI,"subject":"Inbox triage — Wednesday, Dec 9","counts":{"people":22,"other":6,"waiting":len(waiting),"fyi":14,"low":45,"drafts":0},"people":people,"other":[i for i in ["in1209-1","in1209-2","in1209-3","in1209-4","in1208-2"] if i in T and not T[i].get("done")],"meetings":[],"recap":{"found":False},"waiting":waiting,"fyi":fyi}
sites=[("AD",276,139254.00,-57),("Millwork.com",27,23734.44,-9),("Ekena",41,17925.54,-12)]
S=[{"name":n,"orders":o,"dollars":d,"pct":p} for n,o,d,p in sites]+[{"name":"HomeOver","orders":3,"dollars":180.86,"note":"$368 last wk"},{"name":"FauxBeams","orders":1,"dollars":769.29,"note":"$83 last wk"}]
WS=[("AD",550,282023.85),("Millwork.com",50,32588.57),("Ekena",73,40686.76),("HomeOver",10,3889.13),("FauxBeams",5,2279.83),("Other",0,0)]
pulse={"found":True,"link":PUL,"label":"Tue vs last Tue (last day of the sale, so % is skewed). Proxy from order confirmations; NetSuite is the source of truth.","orders":348,"dollars":round(sum(x['dollars'] for x in S),2),"ordersPrev":480,"dollarsPrev":367298,"ordersPct":-28,"dollarsPct":-50,"sites":S,
 "flags":["Last Tuesday was the last day of the 15% sale, so the drop is expected.","Largest: $12,204 PVC gable vents and outlookers (AD).","Largest: $9,622 Vulcan continuous soffit vents (AD).","Largest: $8,604 AmeriCraft pine U-beams (Millwork.com).","Pacific Columns, BuyManufacturers and MyHomeSupply: 0 order emails."],
 "week":{"found":True,"label":"Week to date","start":"2026-12-07","end":"2026-12-08","orders":sum(x[1] for x in WS),"dollars":round(sum(x[2] for x in WS),2),"cmpOrders":990,"cmpDollars":721945.69,"days":"2/2","partial":False,"sites":[{"name":n,"orders":o,"dollars":d} for n,o,d in WS]}}
s['suggestionsBuilt']=NOW;s.setdefault('cases',{})['refreshedAt']=NOW;s['bugherd']['refreshedAt']=NOW
def B(i,st,en,title,sub,**k):
  b={"id":"d1209-%d"%i,"start":st,"end":en,"title":title,"sub":sub,"done":False};b.update(k)
  b['taskIds']=[x for x in b.get('taskIds',[]) if x in T];return b
cs=[t for t in s['tasks'] if t['group']=='cases' and not t['done'] and ((t.get('case') or {}).get('assignedTo') in (None,'','Brody Simpson'))]
blocks=[
 B(1,"08:00","08:20","Check and respond to emails","Daily · 20 min. 22 to-dos from key people (0 new), 6 other actions. First: delete the forwarded Barron Gmail email with the password in it and change the password.",taskIds=["in1209-1"],links=[{"label":"Email: Inbox triage, Dec 9","href":TRI}]),
 B(2,"08:20","08:40","Review daily metrics & KPIs","Daily · 20 min. Tue $181,864 (348 orders), -50% vs the last sale day. Week to date $361,468.",links=[{"label":"Email: Sales pulse, Dec 9","href":PUL}]),
 B(3,"08:40","09:30","Barron ads","Carried from yesterday. The Barron/AZ Faux ads account with Daniel (he re-sent the Barron Gmail details Tue).",taskIds=["bq1208-2","in1201-3"],top=True),
 B(4,"09:30","12:00","Product Category Group Meetings - Leadership","Creative Lounge - Heath. Tentative.",meeting=True),
 B(5,"13:00","14:00","Barron ads: continue","Campaign setup and Tory's variant question.",taskIds=["bq1208-2","in1203-4"]),
 B(6,"14:00","15:00","G5: launch prep for Friday","Week focus for Wednesday. Box Beams, White Oak Beams and Quick Ship Real Wood, then the Mantel pages (all due Fri Dec 11).",taskIds=["g5q1-11","g5q1-12"],top=True),
 B(7,"15:00","16:00","Training for %s"%WHO,"Carried from yesterday. Plan her first week (start Mon Dec 14), and answer her question about Thu Dec 17 from 2:00.",taskIds=["bq1208-3","in1209-2"],top=True),
 B(8,"16:00","16:20","Cases","Daily · 20 min. %d open. 2 new case alerts Tue on top of Monday's drawing cases."%len(cs),taskIds=["in1208-2"]),
 B(9,"16:20","16:40","Quick replies","BigCommerce: tell Pam and Chris you're not moving forward (Tory asked). Confirm the new Pacific Columns Google Ads users were expected.",taskIds=["in1209-3","in1209-4"]),
 B(10,"16:40","17:00","Wrap","Daily · 20 min. Log what got done. Tomorrow: E-Commerce L-10 at 11:00 (you run it). G5 launches due Friday."),
]
used={b['id'] for d in s['days'].values() for b in d.get('blocks',[])}|{t['id'] for t in s['tasks']}
for b in blocks:assert b['id'] not in used,b['id']
s['today']=TODAY;s['days'][TODAY]={"blocks":blocks,"log":[],"inbox":inbox,"pulse":pulse};s['updated']=NOW
nj=json.dumps(s,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
open(sys.argv[2],'w').write(h[:m.start(1)]+nj+h[m.end(1):]);print('ok',new,'cs',len(cs),pulse['dollars'])
