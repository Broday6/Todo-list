import json,re,sys
from datetime import datetime,timezone
h=open(sys.argv[1]).read();m=re.search(r'<script id="state" type="application/json">(.*?)</script>',h,re.S)
s=json.loads(m.group(1).replace('<\\/','</'))
for t in s['tasks']:t.setdefault('done',False)
T={t['id']:t for t in s['tasks']}
TODAY='2026-12-04';NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
if s['today']==TODAY and s['days'].get(TODAY,{}).get('blocks'):print('ALREADY');sys.exit(0)
OW="https://outlook.office365.com/owa/?ItemID=%s&exvsurl=1&viewmodel=ReadMessageItem"
def mail(idd,subj,frm,on):
  return {"uri":"mail:///messages/"+idd.replace('%2B','_'),"link":OW%idd,"subject":subj,"from":frm,"on":on}
P8="AAMkADJhMDgxZWU2LTgyOWItNGQ1Yi04ODVlLWM2OWMzNjZiYmNjNwBGAAAAAABmwyNIACz2SpY5pr7g3vkZBwBCgVnAZCBUTa752dU%2BHcc2AAAAAAEMAABCgVnAZCBUTa752dU%2BHcc2AAJoyJ"
PX="AAMkADJhMDgxZWU2LTgyOWItNGQ1Yi04ODVlLWM2OWMzNjZiYmNjNwBGAAAAAABmwyNIACz2SpY5pr7g3vkZBwBCgVnAZCBUTa752dU%2BHcc2AAAAAAEMAABCgVnAZCBUTa752dU%2BHcc2AA"
TRI=OW%(PX+"JzsSgUAAA%3D");PUL=OW%(PX+"JzsSgTAAA%3D")
archived={a['id'] for a in s.get('doneArchive',[])};new=[]
def add(t):
  if t['id'] not in T and t['id'] not in archived:s['tasks'].append(t);new.append(t['id'])
base=dict(group="inbox",done=False,draft=False,since=TODAY,source="triage "+TODAY,due=TODAY,link=TRI)
add(dict(base,id="in1204-1",title="Tell Ethan if you'll give the ~3 minute speech for Lauren's 20 years (party Sat 12/12)",note="Ethan S. · email · Christmas Party - Anniversaries. With Daniel; he asks you to say asap if you don't want to.",**{"from":"Ethan S."}))
add(dict(base,id="in1204-2",title="Decide on adding a Center Thickness dimension for ceiling medallions (Sam)",note="Sam P. · email · FW: Item - 227261. A retail buyer asked; Sam says it comes up often. Also asked Ryan and Kody.",**{"from":"Sam P."}))
add(dict(base,id="in1204-3",title="Answer Thursday's phone-screen applicant: will you call him or should he call you?",note="Indeed · reply Thu. Details on the Hiring page.",**{"from":"Indeed"}))
add(dict(base,id="in1204-4",title="BugHerd #9083: add noindex to search results pages (you were mentioned)",note="BugHerd · mention Thu.",**{"from":"BugHerd"}))
T={t['id']:t for t in s['tasks']}
for i in ('in1203-4','in1201-3','in1201-5','in1202-2','g5q1-10'):
  if i in T and not T[i].get('done') and T[i]['group']=='inbox':T[i]['due']=TODAY
people=[{"name":"Daniel M.","taskIds":["in1201-3","in1119-2","in1118-4"]},{"name":"Ethan S.","taskIds":["in1204-1","in1103-2"]},{"name":"Rob S.","taskIds":[]},{"name":"Tory K.","taskIds":["in1203-4"]},{"name":"Sam P.","taskIds":["in1204-2"]}]
for p in people:p['taskIds']=[i for i in p['taskIds'] if i in T and not T[i].get('done')]
fyi=["Barron domain transfer: 5 of 6 domains arrived; fauxpanels.com has not (the registrar contact is on vacation).",
 "Andrew proposed AD mobile UX changes (sticky thumbnail, price and lead time, strikethrough) and asked Ethan and Daniel whether to send it to WebDev.",
 "Tory re-added the 36\"-47\" Heritage beam sizes in NetSuite; sites sync within 24 hours.",
 "Lauren is out today and Monday, back Tue Dec 8.",
 "No meeting recap email for Thursday."]
inbox={"found":True,"link":TRI,"subject":"Inbox triage — Friday, Dec 4","counts":{"people":20,"other":6,"waiting":0,"fyi":14,"low":50,"drafts":0},"people":people,"other":[i for i in ["in1204-3","in1204-4","in1202-2","in1201-5","in1202-1","in1130-2"] if i in T and not T[i].get("done")],"meetings":[],"recap":{"found":False},"waiting":[],"fyi":fyi}
sites=[("AD",269,163418.85,121),("Ekena",38,10186.00,510),("Millwork.com",32,7231.86,100)]
S=[{"name":n,"orders":o,"dollars":d,"pct":p} for n,o,d,p in sites]+[{"name":"HomeOver","orders":9,"dollars":2191.49,"note":"$0 last wk"},{"name":"FauxBeams","orders":2,"dollars":147.06,"note":"$447 last wk"}]
WS=[("AD",1353,977378.40),("Millwork.com",149,51082.66),("Ekena",136,54851.59),("HomeOver",23,9128.47),("FauxBeams",8,352.62),("Other",0,0)]
pulse={"found":True,"link":PUL,"label":"Thu vs last Thu (Thanksgiving Day, so % is inflated). Proxy from order confirmations; NetSuite is the source of truth.","orders":350,"dollars":round(sum(x[2] for x in sites)+2191.49+147.06,2),"ordersPrev":115,"dollarsPrev":79769,"ordersPct":204,"dollarsPct":130,"sites":S,
 "flags":["Last Thursday was Thanksgiving, so the % vs last week is inflated.","Largest: $15,411 Endura columns, balustrade kits and newel posts (AD).","Largest: $10,449 Fiberthane Bradford balusters and rails (AD).","Largest: $8,476 newel post and Providence rail kits (AD).","Pacific Columns, BuyManufacturers and MyHomeSupply: 0 order emails again."],
 "week":{"found":True,"label":"Week to date","start":"2026-11-30","end":"2026-12-03","orders":sum(x[1] for x in WS),"dollars":round(sum(x[2] for x in WS),2),"cmpOrders":999,"cmpDollars":578703.13,"days":"4/4","partial":False,"sites":[{"name":n,"orders":o,"dollars":d} for n,o,d in WS]}}
H=s['hiring'];H['refreshedAt']=NOW;H['refreshNote']="Mon Dec 7, 9:00: in-person interview (Conference Room - Heath). Thursday's phone-screen applicant asked whether you'll call him. 4 new Indeed applicants Thu plus about 8 more."
s['suggestionsBuilt']=NOW;s.setdefault('cases',{})['refreshedAt']=NOW;s['bugherd']['refreshedAt']=NOW
def B(i,st,en,title,sub,**k):
  b={"id":"d1204-%d"%i,"start":st,"end":en,"title":title,"sub":sub,"done":False};b.update(k)
  b['taskIds']=[x for x in b.get('taskIds',[]) if x in T];return b
cs=[t for t in s['tasks'] if t['group']=='cases' and not t['done'] and ((t.get('case') or {}).get('assignedTo') in (None,'','Brody Simpson'))]
bh=[t for t in s['tasks'] if t['group']=='bugherd' and not t['done']]
blocks=[
 B(1,"08:00","08:20","Check and respond to emails","Daily · 20 min. 20 to-dos from key people (2 new: Ethan, Sam), 6 other actions, 0 drafts. Work them from the Inbox page.",links=[{"label":"Email: Inbox triage, Dec 4","href":TRI}]),
 B(2,"08:20","08:40","Review daily metrics & KPIs","Daily · 20 min. Thu $183,175 (350 orders), +130% vs Thanksgiving Day. Week to date $1,092,794, +89%.",links=[{"label":"Email: Sales pulse, Dec 4","href":PUL}]),
 B(3,"08:40","09:00","Quick decisions","Ethan wants to know asap if you'll give the speech for Lauren's 20 years. Sam's Center Thickness question. Tell Thursday's applicant who calls whom.",taskIds=["in1204-1","in1204-2","in1204-3"],top=True),
 B(4,"09:00","10:30","G5: fill the Accessories box (due today)","Beam and mantel pages. Then re-date or finish the overdue November G5 items.",taskIds=["g5q1-10","g5q1-08","g5q1-09"],top=True),
 B(5,"10:30","11:00","AI Training prep","You run it at 11:00: skills, when to make one, mods and daily AI uses."),
 B(6,"11:00","12:00","AI Training","Creative Lounge - Heath. You run it. Lauren is out today.",meeting=True),
 B(7,"13:00","13:30","Barron: variant setup and the ads account","Tory's variant question (since Wed) and the Barron/AZ Faux ads account with Daniel (overdue since Wed).",taskIds=["in1203-4","in1201-3"],top=True),
 B(8,"13:30","14:00","Cases","Daily · 30 min. %d open; 5 new pending-case alerts this week. Delegate to category leaders and set status."%len(cs),taskIds=["in1202-2"]),
 B(9,"14:00","15:00","Team Leads Weekly Meeting","Teams. Tentative.",meeting=True),
 B(10,"15:00","15:30","Hiring: Indeed picks and Monday prep","About 12 new applicants. Prep for Monday's 9:00 in-person interview.",taskIds=["in1201-5","hire1203"],view="hiring"),
 B(11,"15:30","16:00","Bug Herds — complete 3 (Rock: under 10)","Rock time · 30 min. %d open. Start with #9083 (noindex on search results pages, you were mentioned)."%len(bh),taskIds=["in1204-4"]),
 B(12,"16:00","16:40","Weekly review","Re-date or drop overdue tasks, check Waiting on, and pick next week's Top 3. Monday is a setup day."),
 B(13,"16:40","17:00","Wrap","Daily · 20 min. Log what got done. Monday: in-person interview at 9:00 (Conference Room), Hayden 1:1 at 10:00. Lauren back Tuesday."),
]
used={b['id'] for d in s['days'].values() for b in d.get('blocks',[])}|{t['id'] for t in s['tasks']}
for b in blocks:assert b['id'] not in used,b['id']
s['today']=TODAY;s['days'][TODAY]={"blocks":blocks,"log":[],"inbox":inbox,"pulse":pulse};s['updated']=NOW
nj=json.dumps(s,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
open(sys.argv[2],'w').write(h[:m.start(1)]+nj+h[m.end(1):]);print('ok',new,'cs',len(cs),'bh',len(bh),pulse['dollars'])
