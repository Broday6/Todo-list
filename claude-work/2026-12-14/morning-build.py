import json,re,sys
from datetime import datetime,timezone
h=open(sys.argv[1]).read();m=re.search(r'<script id="state" type="application/json">(.*?)</script>',h,re.S)
s=json.loads(m.group(1).replace('<\\/','</'))
for t in s['tasks']:t.setdefault('done',False)
T={t['id']:t for t in s['tasks']}
TODAY='2026-12-14';NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
if s['today']==TODAY and s['days'].get(TODAY,{}).get('blocks'):print('ALREADY');sys.exit(0)
OW="https://outlook.office365.com/owa/?ItemID=%s&exvsurl=1&viewmodel=ReadMessageItem"
def mail(idd,subj,frm,on):
  return {"uri":"mail:///messages/"+idd.replace('%2B','_'),"link":OW%idd,"subject":subj,"from":frm,"on":on}
P8="AAMkADJhMDgxZWU2LTgyOWItNGQ1Yi04ODVlLWM2OWMzNjZiYmNjNwBGAAAAAABmwyNIACz2SpY5pr7g3vkZBwBCgVnAZCBUTa752dU%2BHcc2AAAAAAEMAABCgVnAZCBUTa752dU%2BHcc2AAJoyJ"
NM=json.load(open(sys.argv[3])) if len(sys.argv)>3 else {}
WHO=NM.get('new','the new hire')
PX="AAMkADJhMDgxZWU2LTgyOWItNGQ1Yi04ODVlLWM2OWMzNjZiYmNjNwBGAAAAAABmwyNIACz2SpY5pr7g3vkZBwBCgVnAZCBUTa752dU%2BHcc2AAAAAAEMAABCgVnAZCBUTa752dU%2BHcc2AA"
TRI=OW%(PX+"J7cA8CAAA%3D");PUL=OW%(PX+"J7cA7%2FAAA%3D")
REC=OW%"AAMkADJhMDgxZWU2LTgyOWItNGQ1Yi04ODVlLWM2OWMzNjZiYmNjNwBGAAAAAABmwyNIACz2SpY5pr7g3vkZBwBCgVnAZCBUTa752dU%2BHcc2AAAAAAEJAABCgVnAZCBUTa752dU%2BHcc2AAJ6WOJnAAA%3D"
archived={a['id'] for a in s.get('doneArchive',[])};new=[]
def add(t):
  if t['id'] not in T and t['id'] not in archived:s['tasks'].append(t);new.append(t['id'])
base=dict(group="inbox",done=False,draft=False,since=TODAY,source="triage "+TODAY,due=TODAY,link=TRI)
add(dict(base,id="in1214-1",title="Tell Tory %s's email exists so she can set up Miva"%WHO,note="Tory K. · email Re: Miva access. Her email was created Fri; she starts today. Your \"Thank you Tory!\" is already in that thread.",**{"from":"Tory K."}))
add(dict(base,id="in1214-2",title="Tell Hayden today's 10:00 1:1 is off, or move it",note="Hayden Clow · calendar. You're out sick today.",**{"from":"Hayden Clow"}))
add(dict(base,id="in1214-3",title="Update the KnowIt cards for the Review Gecko server/password move and tell the team",note="Daniel M. · FW: Reviews panels: new server and new password, Fri.",**{"from":"Daniel M."}))
add(dict(base,id="in1214-4",title="Define the submittal package download for product pages (one PDF per product)",note="Team Leads Weekly Meeting · recap Fri. Spec sheet, warranty, install guide, material data sheet. Jordan is bringing the list from Simon and Miguel. No due date.",source="recap: Team Leads Weekly Meeting",link=REC,due="2026-12-18",**{"from":"Team Leads Weekly Meeting"}))
T={t['id']:t for t in s['tasks']}
def note(i,txt):
  t=T.get(i)
  if t and not t.get('done') and txt not in (t.get('note') or ''):t['note']=(t.get('note') or '')+' '+txt
note('in1203-4',"Tory said Fri 5:19pm the overrides are set in NetSuite and sync Sat. Triage says closed Dec 14.")
note('in1211-2',"Claude compiled the list Fri (Andrew's and your G5 picks missing).")
# Brody is out sick today: carried work moves to Tuesday, not today.
for i in ('in1210-1','in1210-3','in1210-4','bq1208-2','bq1208-3','in1209-1','in1208-2','in1203-4','in1201-3','g5q1-11','g5q1-12','in1211-1','in1211-2','in1211-3','in1211-4','in1209-4','in1208-1'):
  t=T.get(i)
  if t and not t.get('done') and t.get('group')=='inbox':t['due']=TODAY
people=[{"name":"Daniel M.","taskIds":["in1214-3","in1201-3","in1119-2","in1118-4"]},{"name":"Ethan S.","taskIds":["in1211-1","in1211-2","in1208-1","in1210-3","in1103-2"]},{"name":"Rob S.","taskIds":["in1210-4"]},{"name":"Tory K.","taskIds":["in1214-1","in1211-4","in1203-4"]},{"name":"Sam P.","taskIds":[]}]
for p in people:p['taskIds']=[i for i in p['taskIds'] if i in T and not T[i].get('done')]
fyi=["You emailed Daniel and Ethan at 6:17 that you're out sick; Daniel is covering %s's training and you asked Zoe to help her log in."%WHO,
 "Programming set up %s's email; it has her temp password in plain text, so have her change it at first sign-in. HR still needs an ID document from her."%WHO,
 "A customer cancelled a PO because an item is discontinued; Lauren asked Justin, Cody and Procurement to confirm the discontinued list. No answer yet.",
 "Jill asks whether a vendor ships on our account (they keep billing us).",
 "Lauren is off Mon Dec 21 and Mon Dec 28. Hayden's item samples arrived.",
 "Search Console: new structured-data issues on millwork.com (product snippets, merchant listings).",
 "Drafts not sent: 11 older than a day (Ethan, Cody, Lauren, Hayden x2, Procurement, Junior, Pam, "+WHO+", Daniel, Cody).",
 "Closed since last digest: Ethan's Barron/Ekena codes sheet (sent Fri), Daniel's Barron pricing question, Ethan's speech ask."]
inbox={"found":True,"link":TRI,"subject":"Inbox triage — Monday, Dec 14","counts":{"people":25,"other":3,"waiting":1,"fyi":19,"low":40,"drafts":0},"people":people,
 "other":[i for i in ["in1208-2","in1211-3","in1210-3","in1214-2","in1210-1","in1209-1"] if i in T and not T[i].get("done")],
 "meetings":[{"title":"Team Leads Weekly Meeting","taskIds":["in1214-4"]}],"recap":{"found":True,"subject":"Meeting recap — Friday, Dec 11","link":REC},
 "waiting":[{"who":"Tory K.","what":"Set up %s's Miva accounts (waiting on her email, now created)"%WHO,"since":"2026-12-11"}],"fyi":fyi}
sites=[("AD",487,240146,0),("Ekena",61,45708,59),("Millwork.com",64,15317,60),("HomeOver",14,3292,-43)]
S=[{"name":n,"orders":o,"dollars":d,"pct":p} for n,o,d,p in sites]+[{"name":"FauxBeams","orders":1,"dollars":38,"note":"$87 last wk"}]
WS=[("AD",1565,835003.82),("Millwork.com",166,66234.24),("Ekena",188,113949.76),("HomeOver",35,10349.26),("FauxBeams",7,2375.12),("Other",0,0)]
pulse={"found":True,"link":PUL,"label":"Fri–Sun vs last Fri–Sun. Proxy from order confirmations; NetSuite is the source of truth.","orders":627,"dollars":round(sum(x['dollars'] for x in S),2),"ordersPrev":698,"dollarsPrev":284587,"ordersPct":-10,"dollarsPct":7,"sites":S,
 "flags":["Up 7% on the weekend; Ekena (+59%) and Millwork.com (+60%) carried it.","Largest: $16,058 True Fit PVC louver shutters, 19 pairs (Ekena).","Largest: $10,642 EverStone aged faux brick panels (Ekena).","Largest: $10,563 Timberthane rough sawn beams (AD).","3 confirmations for older orders ($3,509) may double count.","Pacific Columns, BuyManufacturers and MyHomeSupply: 0 order emails again."],
 "week":{"found":True,"label":"Last week","start":"2026-12-07","end":"2026-12-13","orders":sum(x[1] for x in WS),"dollars":round(sum(x[2] for x in WS),2),"cmpOrders":2367,"cmpDollars":1377380.66,"days":"7/7","partial":False,"sites":[{"name":n,"orders":o,"dollars":d} for n,o,d in WS]}}
s['suggestionsBuilt']=NOW;s.setdefault('cases',{})['refreshedAt']=NOW;s['bugherd']['refreshedAt']=NOW
def B(i,st,en,title,sub,**k):
  b={"id":"d1214-%d"%i,"start":st,"end":en,"title":title,"sub":sub,"done":False};b.update(k)
  b['taskIds']=[x for x in b.get('taskIds',[]) if x in T];return b
blocks=[
 B(1,"08:00","08:10","Out sick today: plan paused","You emailed at 6:17 (fever). Daniel is covering %s's first-day training; you asked Zoe to help her log in. Everything else moves to Tuesday's catch-up. Only the two quick ones below are worth doing if you feel up to it."%WHO,links=[{"label":"Email: Inbox triage, Dec 14","href":TRI}]),
 B(2,"08:10","08:20","If you're up to it: tell Tory %s's email exists"%WHO,"From the triage. She's waiting on it to set up Miva, and %s starts today. One line in the Miva access thread."%WHO,taskIds=["in1214-1"],top=True),
 B(3,"08:20","08:30","If you're up to it: tell Hayden the 1:1 is off","From the triage. Quick Teams note, or move it to later this week.",taskIds=["in1214-2"],top=True),
 B(4,"10:00","10:30","1:1 with Hayden Clow (new format: top 3 competitors)","Creative Lounge - Heath. You're out sick: skip or move it.",meeting=True),
 B(5,"16:30","16:40","Wrap","Rest. Tuesday is the catch-up day: %s's first week, unsent drafts, G5 launches (were due Fri), Barron ads. Tomorrow: PPC Ad Review 11:00, Andrew sync 2:00 (tentative). Power Hour Tue and Thu cancelled until you reschedule."%WHO),
]
# ---- WEEK PLAN (Monday setup; out sick today) ----
def ok(i):return i if i in T else None
def ids(l):return [i for i in l if i in T]
old={p['id']:p for p in s.get('weekPlan',{}).get('projects',[])}
def proj(pid,**k):
  p=dict(old.get(pid,{"id":pid}));p.update(k);p['taskIds']=ids(p.get('taskIds',[]));return p
wp={"weekOf":TODAY,"builtAt":NOW,"showOn":"2026-12-15","away":{"from":TODAY,"to":TODAY,"label":"Out sick"},
 "headline":"You're out sick Monday, so Tuesday is the catch-up day. %s started Monday with Daniel covering; her first week and the G5 launches that slipped past Friday matter most. Light meeting week: L-10 Thursday, AI Training and Team Leads Friday."%WHO,
 "top":["%s's first week: training plan, accounts, and your Thu Dec 17 answer"%WHO,"G5: launch Box Beams, White Oak, Quick Ship Real Wood and the Mantel pages (slipped past Fri)","Barron: ads account with Daniel, Junior's manufacturer question, Rob's January guess"],
 "catchup":[
  {"who":"Friday","text":"0 of 13 blocks ticked. Claude did the email list, the metrics read, Ethan's companies list (started) and sent the Barron BCC check to your PC.","tone":"warn"},
  {"who":"Sales","text":"Fri–Sun $304,501, +7%. Last week $1,027,912, -25% only because the week before had Cyber Monday.","view":"sales","viewLabel":"Sales"},
  {"who":"Tory","text":"Barron variant overrides are set in NetSuite (synced Sat); she's waiting to set up %s's Miva access."%WHO,"taskId":ok("in1214-1")},
  {"who":"Daniel","text":"Asked you to update the KnowIt cards for the Review Gecko server/password move.","taskId":ok("in1214-3")},
  {"who":"Team Leads","text":"Braintree is live on Barron Designs ($2,500 order). You own the submittal package download; Jordan brings the list.","taskId":ok("in1214-4")},
  {"who":"Carter","text":"%s's onboarding needs a better ID document; he asked you to reach out to her too."%WHO,"tone":"warn"},
  {"who":"Outlook","text":"11 drafts never sent, including Junior, Pam and the Barron design assets note to Ethan.","taskId":ok("in1210-1"),"tone":"warn"}],
 "timeSensitive":[
  {"when":"2026-12-14T10:00","text":"Hayden 1:1 (you're out: skip or move)","taskId":ok("in1214-2")},
  {"when":"2026-12-15","text":"Last chance for holiday delivery email","view":"promo","viewLabel":"Promotions","tone":"warn"},
  {"when":"2026-12-15T11:00","text":"PPC Ad Review"},
  {"when":"2026-12-15T14:00","text":"Andrew weekly sync (tentative)"},
  {"when":"2026-12-16T09:30","text":"Product Category Group Meetings (tentative, until 12:00)"},
  {"when":"2026-12-17","text":"Answer %s: her prior commitment Thu from 2:00"%WHO,"taskId":ok("in1209-2"),"tone":"warn"},
  {"when":"2026-12-17T11:00","text":"E-Commerce L-10 (you run it)"},
  {"when":"2026-12-18T11:00","text":"AI Training (you run it)"},
  {"when":"2026-12-18T14:00","text":"Team Leads (tentative)"},
  {"when":"2026-12-21","text":"Lauren off"}],
 "hiring":[
  {"text":"Hiring is closed; %s started Monday. Her first-week items are under the top 3."%WHO}],
 "cleanup":[
  {"text":"Old \"Send the daily check-in\" and \"Friday update\" tasks: the Teams auto-messages were turned off, so tick them as not needed.","taskId":ok("tc1207")},
  {"text":"Hiring summary tasks (hire1123 to hire1207) are stale now the role is filled.","taskId":ok("hire1207")},
  {"text":"Bing call with McKenzie (Dec 10) was held; tick it.","taskId":ok("in1210-2")},
  {"text":"Tory's Barron variant setup looks done (overrides set Fri).","taskId":ok("in1203-4")}],
 "projects":[
  proj("p-hire",name="%s's first week"%WHO,status="Started Mon; Daniel covering",tone="warn",why="Training, accounts and her Thu question. Hiring itself is closed.",
   next=["Plan her week and take training back from Daniel","Make sure Tory set up Miva","Answer her Thu Dec 17 question","Reach out about the ID document HR needs"],taskIds=["bq1208-3","in1214-1","in1209-2","in1210-1"],due="2026-12-17",view="tasks"),
  proj("p-g5",status="Launches slipped past Fri Dec 11",tone="bad",why="Box Beams, White Oak, Quick Ship Real Wood and Mantel pages before fireplace season ends.",
   next=["Launch Box Beams, White Oak Beams and Quick Ship Real Wood","Launch Mantel Corbels & Brackets and Mantel Shelves","Point ads at the new pages"],taskIds=["g5q1-11","g5q1-12"],due="2026-12-16"),
  proj("p-promo",name="December emails",status="Last chance email Tue Dec 15",tone="warn",why="Last chance for holiday delivery goes Tuesday; content was still TBD Friday.",
   next=["Check the Last chance email is ready","Year-end clearance email Dec 29"],due="2026-12-15",view="promo"),
  proj("p-barron",name="Barron: after launch",status="Live, taking orders",tone="acc",why="Braintree is live. Open: ads account, manufacturer vs brand (Junior), BCC on confirmations, Rob's January guess.",
   next=["Ads account with Daniel","Answer Junior on Manufacturer vs Brand","Check the BCC on order confirmations","Give Rob your January guess"],taskIds=["bq1208-2","in1201-3","in1210-3","in1211-1","in1210-4"],due=None),
  proj("p-asks",status="Open",tone="acc",why="Team asks waiting on you: KnowIt cards, submittal package, Ethan's companies list.",
   next=["Update the KnowIt cards","Finish Ethan's companies list (add Andrew's and your G5 picks)","Start the submittal package with Jordan's list"],taskIds=["in1214-3","in1211-2","in1214-4"],view="tasks"),
  proj("p-data"),proj("p-feeds"),proj("p-ads")],
 "days":[
  {"date":"2026-12-14","label":"Mon Dec 14","focus":"Out sick","meetings":["10:00 Hayden 1:1 (skip or move)"],"due":[],"note":["%s starts; Daniel covering"%WHO]},
  {"date":"2026-12-15","label":"Tue Dec 15","focus":"Catch-up: %s's week, drafts, Last chance email"%WHO,"meetings":["11:00 PPC Ad Review","2:00 Andrew weekly sync (tentative)"],"due":["Last chance email"],"note":["Power Hour cancelled"]},
  {"date":"2026-12-16","label":"Wed Dec 16","focus":"G5: Box Beams, White Oak, Quick Ship launches","meetings":["9:30–12:00 Product Category Group Meetings (tentative)"],"due":["G5 launches"]},
  {"date":"2026-12-17","label":"Thu Dec 17","focus":"G5 Mantel pages; Barron ads","meetings":["11:00 E-Commerce L-10 (you run it)"],"due":["Answer %s's Thu question"%WHO],"note":["Power Hour cancelled"]},
  {"date":"2026-12-18","label":"Fri Dec 18","focus":"Submittal package start; weekly review","meetings":["11:00 AI Training (you run it)","2:00 Team Leads (tentative)"],"due":["Weekly review"]}]}
wp['projects']=[p for p in wp['projects'] if p.get('name')]
s['weekPlan']=wp
used={b['id'] for d in s['days'].values() for b in d.get('blocks',[])}|{t['id'] for t in s['tasks']}
for b in blocks:assert b['id'] not in used,b['id']
s['today']=TODAY;s['days'][TODAY]={"blocks":blocks,"log":[],"inbox":inbox,"pulse":pulse};s['updated']=NOW
nj=json.dumps(s,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
open(sys.argv[2],'w').write(h[:m.start(1)]+nj+h[m.end(1):]);print('ok',new,pulse['dollars'],wp['week'] if 'week' in wp else '',[p['id'] for p in wp['projects']])
