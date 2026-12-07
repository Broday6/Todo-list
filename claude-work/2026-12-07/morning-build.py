import json,re,sys
from datetime import datetime,timezone
h=open(sys.argv[1]).read();m=re.search(r'<script id="state" type="application/json">(.*?)</script>',h,re.S)
s=json.loads(m.group(1).replace('<\\/','</'))
for t in s['tasks']:t.setdefault('done',False)
T={t['id']:t for t in s['tasks']}
TODAY='2026-12-07';NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
if s['today']==TODAY and s['days'].get(TODAY,{}).get('blocks'):print('ALREADY');sys.exit(0)
OW="https://outlook.office365.com/owa/?ItemID=%s&exvsurl=1&viewmodel=ReadMessageItem"
def mail(idd,subj,frm,on):
  return {"uri":"mail:///messages/"+idd.replace('%2B','_'),"link":OW%idd,"subject":subj,"from":frm,"on":on}
P8="AAMkADJhMDgxZWU2LTgyOWItNGQ1Yi04ODVlLWM2OWMzNjZiYmNjNwBGAAAAAABmwyNIACz2SpY5pr7g3vkZBwBCgVnAZCBUTa752dU%2BHcc2AAAAAAEMAABCgVnAZCBUTa752dU%2BHcc2AAJoyJ"
NM=json.load(open(sys.argv[3])) if len(sys.argv)>3 else {}
PX="AAMkADJhMDgxZWU2LTgyOWItNGQ1Yi04ODVlLWM2OWMzNjZiYmNjNwBGAAAAAABmwyNIACz2SpY5pr7g3vkZBwBCgVnAZCBUTa752dU%2BHcc2AAAAAAEMAABCgVnAZCBUTa752dU%2BHcc2AA"
TRI=OW%(PX+"J2lzn4AAA%3D");PUL=OW%(PX+"J2lzn3AAA%3D")
archived={a['id'] for a in s.get('doneArchive',[])};new=[]
def add(t):
  if t['id'] not in T and t['id'] not in archived:s['tasks'].append(t);new.append(t['id'])
base=dict(group="inbox",done=False,draft=False,since=TODAY,source="triage "+TODAY,due=TODAY,link=TRI)
add(dict(base,id="in1207-1",title="Give Melissa an ETA on the Wall Accent catalog URLs",note="Melissa C. · email · Wall Accent Catalog Category. Asked Nov 23, chased Fri (to you and Hayden).",**{"from":"Melissa C."}))
add(dict(base,id="in1207-2",title="Reply to an Indeed applicant who followed up Saturday",note="Indeed · E-Com Marketing role. Details on the Hiring page.",**{"from":"Indeed"}))
add(dict(base,id="in1207-3",title="Microsoft Advertising: keyword review for AD (Nov 4 to Dec 3), they want a quick sync",note="Microsoft Advertising rep · email. Your call.",**{"from":"Microsoft Advertising"}))
add(dict(base,id="in1207-4",title="Athos: the architecturaldepot.com feed failed again Sunday (\"data feed doesn't appear valid\")",note="Athos Commerce · email Sun Dec 6. Tory handles feed errors; check she has it.",**{"from":"Athos Commerce"}))
add(dict(base,id="in1207-5",title="Asana renewal check: reply or it auto-renews",note="Asana · email. Your call.",**{"from":"Asana"}))
add(dict(base,id="in1207-6",title="Give your opinion on Andrew's AD UX proposal (sticky mobile thumbnail, price, lead time)",note="Daniel M. · email · RE: Opportunity to Improve AD UX. Andrew asks Brody and Ethan what you think.",**{"from":"Daniel M."}))
add(dict(base,id="in1207-7",title="Shutter Hardware Calculator: talk to Lauren and make clearer what's included",note="Daniel M. · Strety comments Fri. Lauren is back Tue.",due="2026-12-08",**{"from":"Daniel M."}))
T={t['id']:t for t in s['tasks']}
for i in ('in1203-4','in1201-3'):
  if i in T and not T[i].get('done') and T[i]['group']=='inbox':T[i]['due']=TODAY
people=[{"name":"Daniel M.","taskIds":["in1207-6","in1207-7","in1201-3","in1119-2","in1118-4"]},{"name":"Ethan S.","taskIds":["in1103-2"]},{"name":"Rob S.","taskIds":[]},{"name":"Tory K.","taskIds":["in1203-4"]},{"name":"Sam P.","taskIds":[]}]
for p in people:p['taskIds']=[i for i in p['taskIds'] if i in T and not T[i].get('done')]
fyi=["Barron domain transfer: the last domain (fauxpanels.com) transfer has started; Tory is on it.",
 "Daniel forwarded 3 Indeed applicants to Garrett as maybe sales.",
 "Brett told Divisions 13 and 14 about the new Heritage finishes.",
 "Ethan approved Andrew's Gable Vent gallery plan.",
 "Handshake is still signed out on the PC; the Chrome shift skipped Sat and Sun.",
 "Pulse: a new store sender appeared (a Moldings.com order from the HomeOver address); not counted."]
inbox={"found":True,"link":TRI,"subject":"Inbox triage — Monday, Dec 7","counts":{"people":22,"other":6,"waiting":0,"fyi":12,"low":55,"drafts":0},"people":people,"other":[i for i in ["in1207-1","in1207-2","in1207-3","in1207-4","in1207-5"] if i in T and not T[i].get("done")],"meetings":[],"recap":{"found":False},"waiting":[],"fyi":fyi}
sites=[("AD",552,240391.65,-31),("Ekena",69,28810.17,43),("Millwork.com",63,9554.07,-26),("HomeOver",11,5744.37,88)]
S=[{"name":n,"orders":o,"dollars":d,"pct":p} for n,o,d,p in sites]+[{"name":"FauxBeams","orders":3,"dollars":86.66,"note":"$1,203 last wk"}]
WS=[("AD",1905,1217770.05),("Millwork.com",212,60636.73),("Ekena",205,83661.76),("HomeOver",34,14872.84),("FauxBeams",11,439.28),("Other",0,0)]
pulse={"found":True,"link":PUL,"label":"Fri–Sun vs last Fri–Sun (Black Friday weekend). Proxy from order confirmations; NetSuite is the source of truth.","orders":698,"dollars":round(sum(x['dollars'] for x in S),2),"ordersPrev":729,"dollarsPrev":385160,"ordersPct":-4,"dollarsPct":-26,"sites":S,
 "flags":["Down vs last weekend because last weekend was Black Friday.","Last week $1,377,381 (2,367 orders), +43% (Cyber Monday vs Thanksgiving week).","Largest: $5,470 Heritage Timber rustic sawn U-beams (AD).","Largest: $5,469 Endura-Stone square columns (AD).","Pacific Columns, BuyManufacturers and MyHomeSupply: 0 order emails."],
 "week":{"found":True,"label":"Last week","start":"2026-11-30","end":"2026-12-06","orders":sum(x[1] for x in WS),"dollars":round(sum(x[2] for x in WS),2),"cmpOrders":1728,"cmpDollars":963862.90,"days":"7/7","partial":False,"sites":[{"name":n,"orders":o,"dollars":d} for n,o,d in WS]}}
H=s['hiring'];H['refreshedAt']=NOW;H['refreshNote']="Two interviews today: 9:00 in person (Conference Room) and 2:00 (Conference Room). One Indeed applicant followed up Saturday. Handshake is still signed out on the PC."
s['suggestionsBuilt']=NOW;s.setdefault('cases',{})['refreshedAt']=NOW;s['bugherd']['refreshedAt']=NOW
def B(i,st,en,title,sub,**k):
  b={"id":"d1207-%d"%i,"start":st,"end":en,"title":title,"sub":sub,"done":False};b.update(k)
  b['taskIds']=[x for x in b.get('taskIds',[]) if x in T];return b
cs=[t for t in s['tasks'] if t['group']=='cases' and not t['done'] and ((t.get('case') or {}).get('assignedTo') in (None,'','Brody Simpson'))]
HOB=len([t for t in s['tasks'] if t['id'].startswith('ho-blk') and not t.get('done')])
stale_hire=[t['id'] for t in s['tasks'] if re.match(r'hire1[12]\d\d$',t['id']) and t['id']!='hire1204' and not t.get('done')]
stale_wd=[t['id'] for t in s['tasks'] if t['id'].startswith('wd-') and t['id']!='wd-2026-12-04' and not t.get('done')]
stale_tc=[t['id'] for t in s['tasks'] if t['id'].startswith('tc1') and not t.get('done')]
blocks=[
 B(1,"08:00","08:20","Catch-up read","Setup day. Read the week plan on This week, then the triage: 22 to-dos from key people (3 new from Daniel), 6 other actions. You ticked 11 of Friday's 13 blocks.",links=[{"label":"Email: Inbox triage, Dec 7","href":TRI}],view="setup"),
 B(2,"08:20","08:40","Time-sensitive replies","Melissa's Wall Accent URL ETA (chased Fri), the applicant who followed up Saturday, and whether Tory has Sunday's failed Athos feed.",taskIds=["in1207-1","in1207-2","in1207-4"],top=True),
 B(3,"08:40","09:00","Interview prep","Read the notes on the Hiring page before 9:00.",view="hiring"),
 B(4,"09:00","10:00",NM.get("am","In-person interview"),"Conference Room - Heath, with Daniel, Ethan and Alejandra. Lauren is out today.",meeting=True),
 B(5,"10:00","10:30","1:1 with Hayden","Creative Lounge - Heath. Top 3 competitors format.",meeting=True),
 B(6,"10:30","11:15","Set the week: projects","Open This week: 8 projects, the Top 3 and each day's focus. G5 launches are due Fri Dec 11; Free Shipping Day is Mon Dec 14.",view="setup"),
 B(7,"11:15","11:30","Review daily metrics & KPIs","Fri–Sun $284,587, -26% vs Black Friday weekend. Last week $1,377,381, +43%.",links=[{"label":"Email: Sales pulse, Dec 7","href":PUL}]),
 B(8,"11:30","12:00","Barron: variant setup and the ads account","Both carried from last week: Tory's variant question and the Barron/AZ Faux ads account with Daniel.",taskIds=["in1203-4","in1201-3","br1117-1"]),
 B(9,"13:00","13:30","Promotion prep: Free Shipping Day and Last chance emails","Free Shipping Day is Mon Dec 14; the Last chance for holiday delivery email is Tue Dec 15. Check both on the Promotions page.",view="promo",top=True),
 B(10,"13:30","14:00","Interview prep and hiring notes","Write up the morning interview, then read the 2:00 candidate's notes.",view="hiring"),
 B(11,"14:00","15:00",NM.get("pm","Interview"),"Conference Room - Heath, with Daniel, Andrew, Cody and Ethan.",meeting=True),
 B(12,"15:00","15:30","Approvals and opinions","Andrew's AD UX proposal, the Microsoft Ads keyword review, the Asana renewal and the item group price alert.",taskIds=["in1207-6","in1207-3","in1207-5","pr1113-1"]),
 B(13,"15:30","15:50","Cases","Daily · 20 min. %d open in search 16559."%len(cs)),
 B(14,"15:50","16:40","Clean up the board","%d old plan-block tasks: Tasks › Now › \"Mark all not needed\". Then %d old hiring summaries, %d stale \"Scheduled tasks need you\" items and %d unsent check-ins (list on This week)."%(HOB,len(stale_hire),len(stale_wd),len(stale_tc)),view="tasks"),
 B(15,"16:40","17:00","Wrap","Daily · 20 min. Log what got done. Tomorrow: PPC Ad Review 11:00, Andrew sync 2:00 (tentative). Lauren is back: talk shutter hardware calculator."),
]
# ---- WEEK PLAN (Monday setup) ----
def ok(i):return i if i in T else None
def ids(l):return [i for i in l if i in T]
old={p['id']:p for p in s.get('weekPlan',{}).get('projects',[])}
def proj(pid,**k):
  p=dict(old.get(pid,{"id":pid}));p.update(k);p['taskIds']=ids(p.get('taskIds',[]));return p
wp={"weekOf":TODAY,"builtAt":NOW,"showOn":TODAY,"away":None,
 "headline":"Barron launched last week; this week is hiring and G5. Two interviews today, and the Box Beams, White Oak, Quick Ship and Mantel launches are due Friday. Free Shipping Day (Dec 14) and the Last chance email (Dec 15) need to be ready by Friday too.",
 "top":["Hiring: run today's two interviews and decide next steps by Wednesday","G5: launch Box Beams, White Oak Beams, Quick Ship Real Wood and the Mantel pages by Fri Dec 11","December emails: Free Shipping Day (Dec 14) and Last chance (Dec 15) ready by Friday"],
 "catchup":[
  {"who":"Friday","text":"You ticked 11 of 13 blocks: the G5 Accessories box, AI Training and quick decisions are done. Barron variants and the ads account carried over.","tone":"acc"},
  {"who":"Sales","text":"Fri–Sun $284,587, -26% vs Black Friday weekend. Last week $1,377,381, +43%.","view":"sales","viewLabel":"Sales"},
  {"who":"Melissa","text":"Chased Friday for an ETA on the Wall Accent catalog URLs (asked Nov 23).","taskId":ok("in1207-1"),"tone":"warn"},
  {"who":"Daniel","text":"Asked your opinion on Andrew's AD UX proposal, and to talk to Lauren about the Shutter Hardware Calculator.","taskId":ok("in1207-6")},
  {"who":"Athos","text":"The architecturaldepot.com feed failed again Sunday (\"data feed doesn't appear valid\").","taskId":ok("in1207-4"),"tone":"bad"},
  {"who":"PC","text":"Handshake has been signed out since last week, so the weekend checks skipped.","tone":"warn"},
  {"who":"Microsoft Ads","text":"The rep sent an AD keyword review (Nov 4 to Dec 3) and wants a quick sync.","taskId":ok("in1207-3")},
  {"who":"Asana","text":"Renewal check; it auto-renews if no reply.","taskId":ok("in1207-5")}],
 "timeSensitive":[
  {"when":"2026-12-07T09:00","text":"In-person interview (Conference Room - Heath)","tone":"warn"},
  {"when":"2026-12-07T10:00","text":"1:1 with Hayden"},
  {"when":"2026-12-07T14:00","text":"Interview (Conference Room - Heath)","tone":"warn"},
  {"when":"2026-12-08","text":"Lauren back: talk about the Shutter Hardware Calculator","taskId":ok("in1207-7")},
  {"when":"2026-12-08T11:00","text":"PPC Ad Review"},
  {"when":"2026-12-08T14:00","text":"Andrew weekly sync (tentative)"},
  {"when":"2026-12-09T09:30","text":"Product Category Group Meetings - Leadership (tentative, until 12:00)"},
  {"when":"2026-12-10T11:00","text":"E-Commerce L-10 (you run it)"},
  {"when":"2026-12-11","text":"G5: Box Beams, White Oak Beams, Quick Ship Real Wood and Mantel pages launch","taskId":ok("g5q1-11"),"tone":"bad"},
  {"when":"2026-12-11T11:00","text":"AI Training (you run it)"},
  {"when":"2026-12-11T14:00","text":"Team Leads (tentative)"},
  {"when":"2026-12-11T16:30","text":"Render Jam, after work (tentative)"},
  {"when":"2026-12-12","text":"Christmas party (Lauren's 20-year speech)"},
  {"when":"2026-12-14","text":"Free Shipping Day","view":"promo","viewLabel":"Promotions","tone":"warn"},
  {"when":"2026-12-15","text":"Last chance for holiday delivery email","view":"promo","viewLabel":"Promotions"}],
 "hiring":[
  {"text":"Two interviews today: 9:00 in person and 2:00, both in the Conference Room.","tone":"warn"},
  {"text":"An Indeed applicant followed up Saturday asking if you got his message.","taskId":ok("in1207-2")},
  {"text":"Daniel asked (since Nov 4) if you want a call with two Indeed applicants he forwarded.","view":"hiring","viewLabel":"Hiring"},
  {"text":"Handshake is signed out on the PC; sign in once so the daily check can run.","tone":"warn"}],
 "cleanup":[
  {"text":"%d old plan-block tasks are still open. Tasks › Now has a \"Mark all not needed\" button."%HOB},
  {"text":"%d old hiring summary copies (keep the newest)."%len(stale_hire),"taskId":ok("hire1202")},
  {"text":"%d \"Scheduled tasks need you\" items from Nov 5 to Dec 3 are stale."%len(stale_wd),"taskId":ok("wd-2026-12-03")},
  {"text":"%d daily check-ins from November were never sent; tick them as not needed."%len(stale_tc),"taskId":ok("tc1127")},
  {"text":"The BigCommerce Dec 2 invite task is past (the demo was Wed).","taskId":ok("in1125-6")}],
 "projects":[
  proj("p-hire",status="2 interviews Monday",tone="warn",why="Still need the E-Commerce specialist. Two candidates interview today.",
   next=["Run the 9:00 and 2:00 interviews","Decide next steps with Daniel by Wednesday","Reply to Indeed follow-ups","Sign in to Handshake on the PC"],taskIds=["in1207-2","in1202-1","in1130-2","hire1204"],due="2026-12-09",view="hiring"),
  proj("p-g5",status="Launches due Fri Dec 11",tone="warn",why="Box Beams, White Oak, Quick Ship Real Wood and Mantel pages ship before fireplace season ends.",
   next=["Launch Box Beams, White Oak Beams and Quick Ship Real Wood","Launch Mantel Corbels & Brackets and Mantel Shelves","Next: point ads at the new pages (Dec 18)"],due="2026-12-11"),
  proj("p-promo",name="December emails",status="Free Shipping Day Dec 14",tone="warn",why="Free Shipping Day (Dec 14) and Last chance for holiday delivery (Dec 15) are the next sends.",
   next=["Plan the Free Shipping Day email","Plan the Last chance email","Year-end clearance email Dec 29"],due="2026-12-14",view="promo"),
  proj("p-barron",name="Barron: after launch",status="Launched; variants and ads account open",tone="acc",why="Launched by Dec 2. Tidy-up: Tory's variant question, the ads account with Daniel and the new Miva store plan.",
   next=["Answer Tory on the variant setup","Set up the Barron/AZ Faux ads account with Daniel","Plan the new Barron Miva store"],taskIds=["in1203-4","in1201-3","br1117-1"],due=None),
  proj("p-data",status="Waiting on your OK",tone="acc",why="Inaccurate-item fixes and item group price updates are built and held for you.",
   next=["Say go to preview the AD, Miva and Ekena inaccurate-item fixes","Item group list prices (alert 11921)"]),
  proj("p-feeds",status="AD feed failed again Sunday",tone="bad",why="Athos says the architecturaldepot.com feed isn't valid; the Ekena feed is still unconfirmed.",
   next=["Check Tory has the AD feed error","Confirm the Ekena feed in Athos","Merchant Center beam test checks"],taskIds=["in1207-4","in1117-4","abt-02","abt-03","mcf-06"],view="tasks"),
  proj("p-asks",status="Not started",tone="acc",why="Your Nov 17 asks. Microsoft Ads also sent a keyword review and wants a sync.",
   next=["Answer Microsoft Ads on the keyword review","Look over Criteo and find a solution","Help Daniel with an e-commerce marketing board"],taskIds=["in1207-3","bq1117-1","bq1117-2","bq1117-3"],view="tasks"),
  proj("p-ads")],
 "days":[
  {"date":"2026-12-07","label":"Mon Dec 7","focus":"Setup day: two interviews, set the week","meetings":["9:00 In-person interview","10:00 Hayden 1:1","2:00 Interview"],"due":["Melissa's Wall Accent ETA"],"note":["Lauren out"]},
  {"date":"2026-12-08","label":"Tue Dec 8","focus":"December emails: Free Shipping Day and Last chance","meetings":["11:00 PPC Ad Review","2:00 Andrew weekly sync (tentative)"],"due":["Talk to Lauren: shutter hardware calculator"],"note":["Lauren back"]},
  {"date":"2026-12-09","label":"Wed Dec 9","focus":"G5: Box Beams, White Oak and Quick Ship launch prep","meetings":["9:30–12:00 Product Category Group Meetings - Leadership (tentative)"],"due":["Hiring decision with Daniel"]},
  {"date":"2026-12-10","label":"Thu Dec 10","focus":"G5: Mantel pages; Criteo and Microsoft Ads","meetings":["11:00 E-Commerce L-10 (you run it)"],"due":[]},
  {"date":"2026-12-11","label":"Fri Dec 11","focus":"G5 launches due; weekly review","meetings":["11:00 AI Training (you run it)","2:00 Team Leads (tentative)","4:30 Render Jam (tentative)"],"due":["G5 launches","December emails ready","Weekly review"],"note":["Christmas party Sat"]}]}
wp['projects']=[p for p in wp['projects'] if p.get('name')]
s['weekPlan']=wp
used={b['id'] for d in s['days'].values() for b in d.get('blocks',[])}|{t['id'] for t in s['tasks']}
for b in blocks:assert b['id'] not in used,b['id']
s['today']=TODAY;s['days'][TODAY]={"blocks":blocks,"log":[],"inbox":inbox,"pulse":pulse};s['updated']=NOW
nj=json.dumps(s,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
open(sys.argv[2],'w').write(h[:m.start(1)]+nj+h[m.end(1):]);print('ok',new,'cs',len(cs),HOB,len(stale_hire),len(stale_wd),len(stale_tc),[p['id'] for p in wp['projects']])
