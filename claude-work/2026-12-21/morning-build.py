import json,re,sys
from datetime import datetime,timezone
h=open(sys.argv[1]).read();m=re.search(r'<script id="state" type="application/json">(.*?)</script>',h,re.S)
s=json.loads(m.group(1).replace('<\\/','</'))
for t in s['tasks']:t.setdefault('done',False)
T={t['id']:t for t in s['tasks']}
TODAY='2026-12-21';NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
if s['today']==TODAY and s['days'].get(TODAY,{}).get('blocks'):print('ALREADY');sys.exit(0)
OW="https://outlook.office365.com/owa/?ItemID=%s&exvsurl=1&viewmodel=ReadMessageItem"
def mail(idd,subj,frm,on):
  return {"uri":"mail:///messages/"+idd.replace('%2B','_'),"link":OW%idd,"subject":subj,"from":frm,"on":on}
P8="AAMkADJhMDgxZWU2LTgyOWItNGQ1Yi04ODVlLWM2OWMzNjZiYmNjNwBGAAAAAABmwyNIACz2SpY5pr7g3vkZBwBCgVnAZCBUTa752dU%2BHcc2AAAAAAEMAABCgVnAZCBUTa752dU%2BHcc2AAJoyJ"
NM=json.load(open(sys.argv[3])) if len(sys.argv)>3 else {}
WHO=NM.get('new','the new hire')
PX="AAMkADJhMDgxZWU2LTgyOWItNGQ1Yi04ODVlLWM2OWMzNjZiYmNjNwBGAAAAAABmwyNIACz2SpY5pr7g3vkZBwBCgVnAZCBUTa752dU%2BHcc2AAAAAAEMAABCgVnAZCBUTa752dU%2BHcc2AA"
TRI=OW%(PX+"KALMwsAAA%3D");PUL=OW%(PX+"KALMwrAAA%3D");REC=OW%(PX+"J%2BW4V6AAA%3D")
archived={a['id'] for a in s.get('doneArchive',[])};new=[]
def add(t):
  if t['id'] not in T and t['id'] not in archived:s['tasks'].append(t);new.append(t['id'])
base=dict(group="inbox",done=False,draft=False,since=TODAY,source="triage "+TODAY,due=TODAY,link=TRI)
add(dict(base,id="in1221-1",title="Confirm the 4 shutter materials for the holiday sale and reply to Lauren",note="Lauren Milkie · email Holiday Sale Emails (Fri): Lifetime Vinyl, EnduraCore, Americraft and Timberthane. Wade put 2 environment pages per material in the Promotion - Christmas folder. Sale starts Fri 12/25. Lauren is off today.",since="2026-12-18",**{"from":"Lauren Milkie"}))
add(dict(base,id="in1221-2",title="Review Melissa's Decorative Accent catalog section (comment on the PDF, save a new version)",note="Melissa Conklin · email Decorative Accent Category review, to you and Hayden.",since="2026-12-18",**{"from":"Melissa Conklin"}))
add(dict(base,id="in1221-3",title="Approve or deny Andrew's request for Christmas Eve off",note="Andrew Gonzalez · email RTW - 12/28, to you, Daniel and Ethan. Your call.",since="2026-12-18",**{"from":"Andrew Gonzalez"}))
T={t['id']:t for t in s['tasks']}
def note(i,txt):
  t=T.get(i)
  if t and not t.get('done') and txt not in (t.get('note') or ''):t['note']=(t.get('note') or '')+' '+txt
note('in1216-1',"Correction Dec 21: that reply is only a DRAFT (Dec 17, 4:06pm), not sent. Send it.")
note('in1218-1',"Your draft to Ethan, Daniel and Tory is unsent.")
for i in ('in1218-1','in1218-2','in1216-1','in1216-2','in1216-3','in1217-1','in1217-3','in1217-4','in1215-3','in1215-4','in1214-2','in1214-3','in1210-1','in1210-3','in1210-4','in1209-1','in1208-2','in1201-3','in1211-1','in1211-2','in1211-3','in1211-4'):
  t=T.get(i)
  if t and not t.get('done') and t.get('group')=='inbox':t['due']=TODAY
people=[{"name":"Daniel M.","taskIds":["in1216-1","in1216-2","in1214-3","in1201-3","in1119-2","in1118-4"]},{"name":"Ethan S.","taskIds":["in1218-1","in1216-3","in1211-1","in1211-2","in1208-1","in1210-3","in1103-2"]},{"name":"Rob S.","taskIds":["in1210-4"]},{"name":"Tory K.","taskIds":["in1211-4","in1203-4"]},{"name":"Sam P.","taskIds":["in1217-1"]}]
for p in people:p['taskIds']=[i for i in p['taskIds'] if i in T and not T[i].get('done')]
fyi=["Lauren is off today and next Monday (12/28). Andrew asked for Christmas Eve off.",
 "Shutter team proposes darkening EnduraCore Pepper Red first; Wade can start once approved.",
 "Melissa/Andrew: products featured in the columns catalog but not on Ekena must be added.",
 "Daniel looped you in: remove the Pacific Columns Local Pro page or convert it to adPRO? No ask to you by name.",
 "BugHerd #9174 assigned to you: a click opens the side nav to a 404 page.",
 "Correction: your cover-photo reply to Daniel is only a draft, not sent (last digest was wrong).",
 "Drafts not sent: Ethan \"Barron design assets\" still has a [paste Canva link] gap; the Wainscot reply ends mid-sentence. 746 items in Drafts.",
 "Closed since last digest: none verified."]
inbox={"found":True,"link":TRI,"subject":"Inbox triage — Monday, Dec 21","counts":{"people":0,"other":3,"waiting":3,"fyi":10,"low":39,"drafts":0},"people":people,
 "other":[i for i in ["in1221-1","in1221-2","in1221-3","in1218-2","in1208-2","in1217-3"] if i in T and not T[i].get("done")],
 "meetings":[],"recap":{"found":True,"subject":"Meeting recap — Friday, Dec 18","link":REC},
 "waiting":[{"who":"1 vendor","what":"Current price list (you asked Dec 16)","since":"2026-12-16"},{"who":"Garrett B.","what":"More blueprint examples for the quote bot","since":"2026-12-16"},{"who":"Daniel M.","what":"His thoughts on the blueprint reader test","since":"2026-12-16"}],"fyi":fyi}
sites=[("AD",451,196248,-18),("Ekena",61,41208,-10),("Millwork.com",55,16992,11),("HomeOver",5,851,-74)]
S=[{"name":n,"orders":o,"dollars":d,"pct":p} for n,o,d,p in sites]+[{"name":"FauxBeams","orders":2,"dollars":438,"note":"$38 last wk"}]
WS=[("AD",1379,793245.84),("Millwork.com",158,57900.97),("Ekena",185,112575.83),("HomeOver",35,19850.65),("FauxBeams",12,878.83),("Other",0,0)]
pulse={"found":True,"link":PUL,"label":"Fri–Sun vs last Fri–Sun. Proxy from order confirmations; NetSuite is the source of truth.","orders":574,"dollars":round(sum(x['dollars'] for x in S),2),"ordersPrev":627,"dollarsPrev":304501,"ordersPct":-8,"dollarsPct":-16,"sites":S,
 "flags":["Down 16% on the weekend; AD -18%. Last week $984,452, -4%.","Largest: $9,456 TrueCraft PVC Thorton brackets, 98 pcs (AD).","Largest: $9,280 mixed Timberthane order (Ekena).","Largest: $7,991 Heritage Timber U-beams, Smokey Brown (Ekena).","HomeOver: 5 orders vs 14 last week (small base). Check the store if it continues.","4 $0 orders (likely samples); 9 AD confirmations for older orders ($3,931) may double count."],
 "week":{"found":True,"label":"Last week","start":"2026-12-14","end":"2026-12-20","orders":sum(x[1] for x in WS),"dollars":round(sum(x[2] for x in WS),2),"cmpOrders":1961,"cmpDollars":1027912.20,"days":"7/7","partial":False,"sites":[{"name":n,"orders":o,"dollars":d} for n,o,d in WS]}}
s['suggestionsBuilt']=NOW;s.setdefault('cases',{})['refreshedAt']=NOW;s['bugherd']['refreshedAt']=NOW
def B(i,st,en,title,sub,**k):
  b={"id":"d1221-%d"%i,"start":st,"end":en,"title":title,"sub":sub,"done":False};b.update(k)
  b['taskIds']=[x for x in b.get('taskIds',[]) if x in T];return b
cs=[t for t in s['tasks'] if t['group']=='cases' and not t['done'] and ((t.get('case') or {}).get('assignedTo') in (None,'','Brody Simpson'))]
blocks=[
 B(1,"08:00","08:20","Catch-up read","Weekend: no new asks from key people. 3 other actions (Lauren's sale materials, Melissa's catalog review, Andrew's Christmas Eve request). Fri–Sun $255,738, -16%. Lauren is off today.",links=[{"label":"Email: Inbox triage, Dec 21","href":TRI}]),
 B(2,"08:20","08:40","Time-sensitive: Andrew's day off, the cover photo","Answer Andrew's Christmas Eve request. Send Daniel the cover-photo reply that's sitting in Drafts (it was never sent).",taskIds=["in1221-3","in1216-1"],top=True),
 B(3,"08:40","09:30","Christmas & New Year's sale (starts Fri 12/25)","Confirm the 4 shutter materials Lauren asked for (Lifetime Vinyl, EnduraCore, Americraft, Timberthane) and reply to her. Then set the sale up on all sites before Dec 24 (Promotions tab).",taskIds=["in1221-1"],top=True,links=[{"label":"Promotions tab","view":"promo"}]),
 B(4,"09:30","10:00","Prep: Hayden 1:1 (top 3 competitors)","Hayden brings one category and its top 3 competitors. Also: Melissa's Decorative Accent review is to both of you.",taskIds=["in1221-2"]),
 B(5,"10:00","10:30","1:1 with Hayden Clow (new format: top 3 competitors)","Creative Lounge - Heath. The first one was missed Dec 14.",meeting=True),
 B(6,"10:45","11:30","Set the week: projects","Christmas week. Barron decisions (Merchant Center, ads account), G5 launches (pushed 7 times: re-date or drop), Ethan's Wainscot proposals. Week plan has the rest.",taskIds=["in1218-1","g5q1-11","g5q1-12"],top=True),
 B(7,"13:00","13:30","Clean up the board","Tick what's finished or no longer needed: %s's training and setup tasks, Tory's categories, Emily's kits, the old check-in and hiring-summary tasks. See the week plan's cleanup list."%WHO),
 B(8,"13:30","13:50","Cases","Daily · 20 min. %d open from search 16559."%len(cs),taskIds=["in1208-2"]),
 B(9,"14:10","14:40","Quick replies","Anna on touch-up kits, Dallas College, Rob's January guess, KnowIt cards, the bounced price-list request, Asana's renewal ask, Sam's dealer form.",taskIds=["in1215-3","in1215-4","in1210-4","in1214-3","in1217-3","in1218-2","in1217-1"]),
 B(10,"16:10","16:30","Wrap","Log what got done. Tomorrow: PPC Ad Review 11:00, Andrew sync 2:00 (tentative). Thu: L-10 11:00 (Christmas Eve).",),
]
for b in blocks:
  if b['id'] in ('d1221-1','d1221-5','d1221-7','d1221-10'):b['taskIds']=[]
# ---- WEEK PLAN (Monday setup) ----
def ok(i):return i if i in T else None
def ids(l):return [i for i in l if i in T]
old={p['id']:p for p in s.get('weekPlan',{}).get('projects',[])}
def proj(pid,**k):
  p=dict(old.get(pid,{"id":pid}));p.update(k);p['taskIds']=ids(p.get('taskIds',[]));return p
wp={"weekOf":TODAY,"builtAt":NOW,"showOn":TODAY,"away":None,
 "headline":"Christmas week. The Christmas & New Year's sale starts Fri 12/25, so get it set up on every site by Wednesday. Then clear the Barron decisions that have waited all month, and decide whether the G5 launches happen this year.",
 "top":["Christmas & New Year's sale live on all sites by Dec 24 (with Lauren's 4 shutter materials)","Barron: Merchant Center account, ads account with Daniel, Junior's manufacturer question","G5 launches: do them, hand them to Claude, or re-date to January"],
 "catchup":[
  {"who":"Last week","text":"You ticked 1 block (payroll timecards). Everything else carried.","tone":"warn"},
  {"who":"Sales","text":"Last week $984,452, -4%. Weekend $255,738, -16%; AD -18%.","view":"sales","viewLabel":"Sales"},
  {"who":"Lauren","text":"Wants 4 shutter materials in the holiday sale; Wade has the images ready.","taskId":ok("in1221-1")},
  {"who":"Andrew","text":"Asked for Christmas Eve off.","taskId":ok("in1221-3")},
  {"who":"Melissa","text":"Decorative Accent catalog section is ready for your and Hayden's comments.","taskId":ok("in1221-2")},
  {"who":"Daniel","text":"Your cover-photo reply is still in Drafts; it was never sent.","taskId":ok("in1216-1"),"tone":"warn"}],
 "timeSensitive":[
  {"when":"2026-12-21T10:00","text":"Hayden 1:1 (top 3 competitors)"},
  {"when":"2026-12-22T11:00","text":"PPC Ad Review"},
  {"when":"2026-12-22T14:00","text":"Andrew weekly sync (tentative)"},
  {"when":"2026-12-24","text":"Christmas & New Year's sale set up on all sites","view":"promo","viewLabel":"Promotions","tone":"bad","taskId":ok("in1221-1")},
  {"when":"2026-12-24T11:00","text":"E-Commerce L-10 (you run it; Christmas Eve)"},
  {"when":"2026-12-25","text":"Christmas. Sale starts. AI Training and Team Leads are still on the calendar: cancel or move them.","tone":"warn"},
  {"when":"2026-12-28T10:00","text":"Hayden 1:1; Lauren off"},
  {"when":"2026-12-29","text":"AD Year-end clearance email (Daniel)","view":"promo","viewLabel":"Promotions"},
  {"when":"2026-12-29T11:00","text":"PPC Ad Review; Daniel in Quitman all day"},
  {"when":"2026-12-30T09:30","text":"Product Category Group Meetings (tentative)"},
  {"when":"2026-12-31","text":"Daniel in Clarksville all day"},
  {"when":"2027-01-01","text":"New Year's Day"}],
 "hiring":[{"text":"Hiring is closed. Daniel wants you at a sales-candidate interview; no time on your calendar yet."}],
 "cleanup":[
  {"text":"%s's training and setup tasks: no longer needed."%WHO,"taskId":ok("bq1208-3")},
  {"text":"Tory's builder categories: done (you told the team Thu).","taskId":ok("in1215-2")},
  {"text":"Emily's wall motif kits: she confirmed them.","taskId":ok("in1217-2")},
  {"text":"Tory's Miva setup for the new hire: no longer needed.","taskId":ok("in1214-1")},
  {"text":"Old daily check-in, Friday update and hiring-summary tasks are stale (the Teams auto-messages are off and hiring is closed).","taskId":ok("tc1207")}],
 "projects":[
  proj("p-promo",name="Christmas & New Year's sale",status="Starts Fri 12/25",tone="bad",why="Spend $100/$500/$1000, get $10/$50/$100 off, Dec 25 to Jan 2, all sites. Approved by Ethan.",
   next=["Confirm Lauren's 4 shutter materials","Set the sale up on all sites before Dec 24","Year-end clearance email Dec 29"],taskIds=["in1221-1"],due="2026-12-24",view="promo"),
  proj("p-barron",name="Barron: after launch",status="Decisions waiting",tone="warn",why="Merchant Center (take over or new), the ads account with Daniel (pushed all month), Junior's manufacturer question, BCC on confirmations, Rob's January guess.",
   next=["Decide on Merchant Center and send your draft","Decide the ads account or drop it","Answer Junior","Give Rob your January guess"],taskIds=["in1218-1","in1201-3","bq1208-2","in1210-3","in1211-1","in1210-4"],due=None),
  proj("p-g5",status="Slipped since Dec 11",tone="bad",why="Box Beams, White Oak, Quick Ship Real Wood and Mantel pages. Pushed 7 times.",
   next=["Launch this week, hand to Claude, or re-date to January"],taskIds=["g5q1-11","g5q1-12"],due="2026-12-23"),
  proj("p-asks",name="Team asks",status="Open",tone="acc",why="Ethan's Wainscot proposals, Faux Stone and Acoustic samples, Sam's dealer form, KnowIt cards, Melissa's catalog review.",
   next=["Finish the Wainscot reply","Samples online","Feedback on the dealer form","Melissa's Decorative Accent review"],taskIds=["in1216-3","in1216-2","in1217-1","in1214-3","in1221-2"],view="tasks"),
  proj("p-data"),proj("p-feeds"),proj("p-ads")],
 "days":[
  {"date":"2026-12-21","label":"Mon Dec 21","focus":"Setup: the sale, Barron decisions","meetings":["10:00 Hayden 1:1"],"due":["Andrew's Christmas Eve request"],"note":["Lauren off"]},
  {"date":"2026-12-22","label":"Tue Dec 22","focus":"Sale setup on all sites","meetings":["11:00 PPC Ad Review","2:00 Andrew sync (tentative)"],"due":[]},
  {"date":"2026-12-23","label":"Wed Dec 23","focus":"G5 launches or re-date; Wainscot","meetings":[],"due":["Sale live check"]},
  {"date":"2026-12-24","label":"Thu Dec 24","focus":"Christmas Eve: L-10, light day","meetings":["11:00 E-Commerce L-10 (you run it)"],"due":["Sale set up on all sites"],"note":["Andrew asked off"]},
  {"date":"2026-12-25","label":"Fri Dec 25","focus":"Christmas","meetings":["AI Training and Team Leads still on the calendar"],"due":["Sale starts"]}]}
wp['projects']=[p for p in wp['projects'] if p.get('name')]
s['weekPlan']=wp
used={b['id'] for d in s['days'].values() for b in d.get('blocks',[])}|{t['id'] for t in s['tasks']}
for b in blocks:assert b['id'] not in used,b['id']
s['today']=TODAY;s['days'][TODAY]={"blocks":blocks,"log":[],"inbox":inbox,"pulse":pulse};s['updated']=NOW
nj=json.dumps(s,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
open(sys.argv[2],'w').write(h[:m.start(1)]+nj+h[m.end(1):]);print('ok',new,len(cs),pulse['dollars'],[p['id'] for p in wp['projects']])
