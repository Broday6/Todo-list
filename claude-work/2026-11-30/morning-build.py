import json,re,sys
from datetime import datetime,timezone
h=open(sys.argv[1]).read();m=re.search(r'<script id="state" type="application/json">(.*?)</script>',h,re.S)
s=json.loads(m.group(1).replace('<\\/','</'))
for t in s['tasks']:t.setdefault('done',False)
T={t['id']:t for t in s['tasks']}
TODAY='2026-11-30';NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
if s['today']==TODAY and s['days'].get(TODAY,{}).get('blocks'):print('ALREADY');sys.exit(0)
OW="https://outlook.office365.com/owa/?ItemID=%s&exvsurl=1&viewmodel=ReadMessageItem"
def mail(idd,subj,frm,on):
  return {"uri":"mail:///messages/"+idd.replace('%2B','_'),"link":OW%idd,"subject":subj,"from":frm,"on":on}
P8="AAMkADJhMDgxZWU2LTgyOWItNGQ1Yi04ODVlLWM2OWMzNjZiYmNjNwBGAAAAAABmwyNIACz2SpY5pr7g3vkZBwBCgVnAZCBUTa752dU%2BHcc2AAAAAAEMAABCgVnAZCBUTa752dU%2BHcc2AAJoyJ"
PX="AAMkADJhMDgxZWU2LTgyOWItNGQ1Yi04ODVlLWM2OWMzNjZiYmNjNwBGAAAAAABmwyNIACz2SpY5pr7g3vkZBwBCgVnAZCBUTa752dU%2BHcc2AAAAAAEMAABCgVnAZCBUTa752dU%2BHcc2AA"
TRI=OW%(PX+"JvVkzrAAA%3D");PUL=OW%(PX+"JvVkzpAAA%3D");RECAP=OW%(PX+"JvVkzBAAA%3D")
archived={a['id'] for a in s.get('doneArchive',[])};new=[]
def add(t):
  if t['id'] not in T and t['id'] not in archived:s['tasks'].append(t);new.append(t['id'])
base=dict(group="inbox",done=False,draft=False,since=TODAY,source="triage "+TODAY,due=TODAY)
add(dict(base,id="in1130-1",title="Assign a category leader to NetSuite case 0984862 (Cannot Be Made As Ordered)",note="Brian Thompson's ECOM Pending Cases alert: assigned to you, status Not Started.",link=TRI))
add(dict(base,id="in1130-2",title="An Indeed applicant (E-Com Marketing & Online Merchandising) says on-site in Heath is fine: schedule or pass",note="From the Nov 30 triage. Details on the Hiring page.",link=TRI))
T={t['id']:t for t in s['tasks']}
for i in ('in1126-2','in1126-3','in1119-6','in1125-1','in1125-3'):
  if i in T and not T[i].get('done') and T[i]['group']=='inbox':T[i]['due']=TODAY
people=[{"name":"Daniel M.","taskIds":["in1119-2","in1118-4"]},{"name":"Ethan S.","taskIds":["in1126-1","in1103-2"]},{"name":"Rob S.","taskIds":[]},{"name":"Tory K.","taskIds":[]},{"name":"Sam P.","taskIds":[]}]
for p in people:p['taskIds']=[i for i in p['taskIds'] if i in T and not T[i].get('done')]
waiting=[{"who":"Matthew Durham","what":"Adding the 3 Primed ReadyGrain Round beam images","since":"2026-11-25"}]
fyi=["NetSuite alert 11921: item group list prices need updating (sent Fri, Sat and Sun; also to Tory and Andrew).",
 "Search Console: Product snippets structured data issue on ekenamillwork.com.",
 "Semrush: 2 architecturaldepot.com keywords moved more than 5 positions.",
 "Microsoft Advertising billed Friday. M365 quarantine is holding 1 message.",
 "Friday's recap: no action items."]
inbox={"found":True,"link":TRI,"subject":"Inbox triage — Monday, Nov 30","counts":{"people":14,"other":2,"waiting":len(waiting),"fyi":9,"low":44,"drafts":0},"people":people,"other":[i for i in ["in1130-1","in1130-2","in1126-2","in1126-3","in1119-6","in1125-1","in1125-6","in1125-2","in1125-3","in1124-2","in1124-3","in1120-3"] if i in T and not T[i].get("done")],"meetings":["10:00–10:30 1:1 with Hayden (Creative Lounge - Heath)","11:30–12:00 In-person interview (Teams, tentative)"],"recap":{"found":True,"subject":"Meeting recap — Friday, Nov 27","link":RECAP},"waiting":waiting,"fyi":fyi}
sites=[("AD",603,347735,34),("Ekena",59,20195,-49),("Millwork.com",50,12964,-42),("HomeOver",14,3062,242)]
S=[{"name":n,"orders":o,"dollars":d,"pct":p} for n,o,d,p in sites]+[{"name":"FauxBeams","orders":3,"dollars":1203,"note":"$1,565 last wk"}]
WS=[("AD",1415,841696.34),("Millwork.com",144,55099.44),("Ekena",139,57114.05),("HomeOver",24,7782.12),("FauxBeams",6,2170.95),("Other",0,0)]
pulse={"found":True,"link":PUL,"label":"Fri–Sun vs last Fri–Sun. Proxy from order confirmations; NetSuite is the source of truth.","orders":729,"dollars":385160,"ordersPrev":644,"dollarsPrev":323978,"ordersPct":13,"dollarsPct":19,"sites":S,
 "flags":["Black Friday weekend +19%: AD +34% carried it; Ekena -49% and Millwork.com -42%.","Largest: AD 1767731, $12,678: knotty alder U-beams.","Largest: AD 1767798, $9,041: white oak U-beams.","Largest: AD 1768045, $5,870: EnduraCraft PVC column wraps and QuickRail kits.","10 confirmations for older order numbers ($10,004) may double count.","PacificColumns, BuyManufacturers and MyHomeSupply again returned no emails."],
 "week":{"found":True,"label":"Last week","start":"2026-11-23","end":"2026-11-29","orders":sum(x[1] for x in WS),"dollars":round(sum(x[2] for x in WS),2),"cmpOrders":2119,"cmpDollars":1209452.76,"days":"7/7","partial":False,"sites":[{"name":n,"orders":o,"dollars":d} for n,o,d in WS]}}
H=s['hiring'];H['refreshedAt']=NOW;H['refreshNote']="Teams invites still to send for the 4 confirmed phone screens (Tue 9:30 and 3:00, Wed 1:00, Thu 3:00). One Indeed applicant says on-site in Heath is fine. In-person interview today 11:30 AM. Thursday has 3 option holds for one applicant: keep the one he picks."
s['suggestionsBuilt']=NOW;s.setdefault('cases',{})['refreshedAt']=NOW;s['bugherd']['refreshedAt']=NOW
def B(i,st,en,title,sub,**k):
  b={"id":"n30-%d"%i,"start":st,"end":en,"title":title,"sub":sub,"done":False};b.update(k);return b
bh=[t for t in s['tasks'] if t['group']=='bugherd' and not t['done']];bh.sort(key=lambda t:((t.get('bh') or {}).get('assigned') or t.get('since') or ''))
bhsub="Rock time · 30 min. %d open. Do these %d: "%(len(bh),min(5,len(bh)))+", ".join("#"+t['id'][3:]+" "+re.sub(r'^#\S+\s*','',t['title'])[:40] for t in bh[:5])+"."
cs=[t for t in s['tasks'] if t['group']=='cases' and not t['done'] and ((t.get('case') or {}).get('assignedTo') in (None,'','Brody Simpson'))];cs.sort(key=lambda t:(t.get('case') or {}).get('created') or t.get('since') or '')
cssub=("Daily · 20 min. %d open from search 16559. Do these: %s. Oldest first."%(len(cs),", ".join(t['id'][2:] for t in cs))) if cs else "Daily · 20 min. Work your pending cases in NetSuite search 16559."
HOB=len([t for t in s['tasks'] if t['id'].startswith('ho-blk') and not t.get('done')])
blocks=[
 B(1,"08:00","08:20","Catch-up read","Setup day. Read the week plan on This week, then the triage: 14 carried to-dos, 2 new actions (a NetSuite case and an Indeed applicant). None of Friday's 15 blocks were ticked.",links=[{"label":"Email: Inbox triage, Nov 30","href":TRI}],view="setup"),
 B(2,"08:20","08:40","Review daily metrics & KPIs","Black Friday weekend $385,160 (729 orders), +19% vs last Fri–Sun; AD +34%, Ekena -49%. Last week $963,863, -20% (Thanksgiving week). Cyber Monday today.",links=[{"label":"Email: Sales pulse, Nov 30","href":PUL}]),
 B(3,"08:40","09:00","Team check-in","Daily · 20 min. Friday's check-in was never posted."),
 B(4,"09:00","10:00","Barron: switch the manufacturer to Barron, then final content check","Top priority until Wed Dec 2 (2 days left). You told Ethan you'd switch the manufacturer today.",taskIds=["in1126-1","br1117-6"],top=True),
 B(5,"10:00","10:30","1:1 with Hayden","Creative Lounge - Heath. New format: top 3 competitors.",meeting=True),
 B(6,"10:30","10:50","Time-sensitive sends: interview invites","Send the Teams invites for the 4 confirmed phone screens (Tue 9:30 and 3:00, Wed 1:00, Thu 3:00) and answer the Indeed applicant who's fine with on-site.",taskIds=["in1126-2","in1130-2"],top=True),
 B(7,"10:50","11:30","Set the week: projects","Open This week: check the 8 projects, the Top 3 and each day's focus. Barron launch Wed; the sale ends Tue.",view="setup"),
 B(8,"11:30","12:00","In-person interview","Teams, tentative.",meeting=True),
 B(9,"13:00","13:30","Cyber Monday: watch the sale","The 15% sale ends Tue Dec 1; the Cyber Week email is set for Dec 1. Check the sale pages and today's orders.",view="promo",top=True),
 B(10,"13:30","14:00","Overdue asks","Andrew's Balustrade Designer feedback, Criteo's Lower Funnel budget ask, and the columns.html reindex.",taskIds=["in1119-6","in1125-1","in1126-3"]),
 B(11,"14:00","14:20","Cases — complete 10",cssub+" New: case 0984862 needs a category leader.",taskIds=["in1130-1","in1125-3"]),
 B(12,"14:20","14:50","Bug Herds — complete 5 (Rock: under 10)",bhsub),
 B(13,"14:50","15:20","Small asks","Melissa's Wall Accent URLs and Shutter review, Hayden's vinyl siding A+ thoughts, the BigCommerce Dec 2 invite.",taskIds=["in1124-2","in1124-3","in1125-2","in1125-6"]),
 B(14,"15:20","16:00","Clean up the board","%d old plan-block tasks are still open: Tasks › Now › \"Mark all not needed\". Then the 11 old hiring summary copies and 8 stale \"Scheduled tasks need you\" items (list on This week)."%HOB,view="tasks"),
 B(15,"16:00","16:40","Hiring: new applicants","Work the newest Indeed applicants on the Hiring page.",taskIds=["hire1127"],view="hiring"),
 B(16,"16:40","17:00","Wrap","Daily · 20 min. Log what got done. Tomorrow: phone screen 9:30 (if confirmed), PPC Ad Review 11:00, phone screen 1:00, Andrew sync 2:00, phone screen 3:00. Last day of the sale."),
]
# ---- WEEK PLAN (Monday setup) ----
def ok(i):return i if i in T else None
def ids(l):return [i for i in l if i in T]
old={p['id']:p for p in s.get('weekPlan',{}).get('projects',[])}
def proj(pid,**k):
  p=dict(old.get(pid,{"id":pid}));p.update(k);p['taskIds']=ids(p.get('taskIds',[]));return p
stale_hire=[t['id'] for t in s['tasks'] if re.match(r'hire11\d\d$',t['id']) and t['id']!='hire1127' and not t.get('done')]
stale_wd=[t['id'] for t in s['tasks'] if t['id'].startswith('wd-') and not t.get('done')]
wp={"weekOf":TODAY,"builtAt":NOW,"showOn":TODAY,"away":None,
 "headline":"Barron launches Wednesday, so the manufacturer switch and the final content check come first. The 15% sale ends Tuesday after a strong weekend (+19%, AD +34%). Four phone screens are booked Tue–Thu; send the invites today.",
 "top":["Barron: switch the manufacturer today and finish the content check for the Wed Dec 2 launch","Hiring: send the 4 phone screen invites and run this week's screens","Cyber Week: watch the sale through Tue and fix Daniel's test email notes"],
 "catchup":[
  {"who":"Friday","text":"None of Friday's 15 plan blocks were ticked and the daily check-in was never posted.","taskId":ok("tc1127"),"tone":"warn"},
  {"who":"Sales","text":"Black Friday weekend $385,160 (729 orders), +19%. AD +34%; Ekena -49%, Millwork.com -42%. Last week $963,863, -20% (Thanksgiving week).","view":"sales","viewLabel":"Sales"},
  {"who":"Ethan","text":"You told him you'd switch the manufacturer to Barron today.","taskId":ok("in1126-1"),"tone":"bad"},
  {"who":"Daniel","text":"The Black Friday test email notes (ceiling ring image, wall panels and mantels links) are still open; the sale ends Tue Dec 1."},
  {"who":"NetSuite","text":"New pending case 0984862 (Cannot Be Made As Ordered) is assigned to you; it needs a category leader.","taskId":ok("in1130-1"),"tone":"warn"},
  {"who":"Indeed","text":"One applicant says on-site in Heath is fine and he's still interested.","taskId":ok("in1130-2")},
  {"who":"NetSuite","text":"Alert 11921 (item group list prices) came Fri, Sat and Sun.","taskId":ok("pr1113-1")},
  {"who":"Google","text":"Search Console flagged a Product snippets structured data issue on ekenamillwork.com."}],
 "timeSensitive":[
  {"when":"2026-11-30T10:00","text":"1:1 with Hayden (top 3 competitors)"},
  {"when":"2026-11-30T11:30","text":"In-person interview (Teams, tentative)"},
  {"when":"2026-11-30","text":"Switch the manufacturer to Barron (promised Ethan)","taskId":ok("in1126-1"),"tone":"bad"},
  {"when":"2026-11-30","text":"Send the Teams invites for the 4 confirmed phone screens","taskId":ok("in1126-2"),"tone":"warn"},
  {"when":"2026-12-01T09:30","text":"Phone screen (hold, awaiting confirm)"},
  {"when":"2026-12-01T11:00","text":"PPC Ad Review"},
  {"when":"2026-12-01T13:00","text":"Phone screen (confirmed)"},
  {"when":"2026-12-01T14:00","text":"Andrew weekly sync (tentative)"},
  {"when":"2026-12-01T15:00","text":"Phone screen (hold, awaiting confirm)"},
  {"when":"2026-12-01","text":"Last day of the 15% sale; Cyber Week email goes out","view":"promo","viewLabel":"Promotions","tone":"warn"},
  {"when":"2026-12-02T09:30","text":"Product Category Group Meetings (tentative, until 12:00)"},
  {"when":"2026-12-02T13:00","text":"Phone screen"},
  {"when":"2026-12-02T14:30","text":"PCI + BigCommerce demo review (tentative, until 4:00)","taskId":ok("in1125-6")},
  {"when":"2026-12-02","text":"Barron fully launched (priority deadline)","tone":"bad"},
  {"when":"2026-12-03T09:30","text":"Phone screen option holds 9:30 / 1:30 for one applicant: keep the one he picks"},
  {"when":"2026-12-03T11:00","text":"E-Commerce L-10 (you run it)"},
  {"when":"2026-12-03T15:00","text":"Phone screen (hold, awaiting confirm)"},
  {"when":"2026-12-04T11:00","text":"AI Training (you run it)"},
  {"when":"2026-12-04T14:00","text":"Team Leads (tentative)"},
  {"when":"2026-12-04","text":"Lauren out Fri and Mon, back Tue Dec 8"}],
 "hiring":[
  {"text":"Send the Teams invites for the 4 confirmed phone screens (Tue 9:30 and 3:00, Wed 1:00, Thu 3:00).","taskId":ok("in1126-2"),"tone":"warn"},
  {"text":"An Indeed applicant says on-site in Heath is fine: schedule or pass.","taskId":ok("in1130-2")},
  {"text":"Thursday has 3 option holds for one applicant: keep the one he picks and delete the others."},
  {"text":"Daniel asked (since Nov 4) if you want a call with two Indeed applicants he forwarded.","view":"hiring","viewLabel":"Hiring"},
  {"text":"Handshake is still signed out on the PC; sign in once so the check can run.","taskId":ok("hs-2026-11-25")}],
 "cleanup":[
  {"text":"%d old plan-block tasks (Check emails, Bug Herds, Wrap...) are still open. Tasks › Now has a \"Mark all not needed\" button."%HOB},
  {"text":"%d old hiring summary copies (keep hire1127, tick the rest)."%len(stale_hire),"taskId":ok("hire1126")},
  {"text":"%d \"Scheduled tasks need you\" items from Nov 5–25 are stale."%len(stale_wd),"taskId":ok("wd-2026-11-25")},
  {"text":"The BigCommerce call-time task is settled (the call happened Nov 23).","taskId":ok("in1120-1")},
  {"text":"Interview times for the Indeed applicants were given; the Teams invites task replaces it.","taskId":ok("in1125-5")},
  {"text":"The Nov 26 and Nov 27 daily check-ins were never sent; tick them as not needed.","taskId":ok("tc1126")}],
 "projects":[
  proj("p-barron",status="Launch Wed Dec 2",tone="bad",why="Brody, Nov 18: Barron fully launched by Dec 2. 3 working days left.",
   next=["Mon: switch the manufacturer to Barron (promised Ethan)","Mon–Tue: final content check on the live store","Plan the new Barron Miva store and audit what's missing","Launch Wed Dec 2"],due="2026-12-02"),
  proj("p-bf",name="Cyber Week",status="Sale ends Tue Dec 1",tone="warn",why="Black Friday weekend was +19%; the 15% sale and the Cyber Week email finish Tuesday.",
   next=["Fix Daniel's test email notes","Watch Cyber Monday and Tuesday sales","Cyber Week email Tue Dec 1","Next: Free Shipping Day Dec 14 and Last chance for holiday delivery Dec 15"],due="2026-12-01",view="promo"),
  proj("p-hire",status="4 phone screens this week",tone="warn",why="Still need the E-Commerce specialist. Screens booked Tue–Thu plus today's in-person interview.",
   next=["Send the 4 Teams invites (Mon)","In-person interview Mon 11:30","Phone screens Tue–Thu","Answer the applicant fine with on-site"],taskIds=["in1126-2","in1130-2","hire1127","hs-2026-11-25","in1125-5"],due="2026-12-03",view="hiring"),
  proj("p-g5",status="Accessories box due Fri",tone="warn",why="Clear the known problems and ship the new beam and mantel pages before fireplace season.",
   next=["Re-date or finish the overdue November items","Accessories box due Dec 4","Box Beams and Mantel launches Dec 11"],due="2026-12-04"),
  proj("p-data",status="Waiting on your OK",tone="acc",why="The inaccurate-item fixes and item group price updates are built and held for you.",
   next=["Say go to preview the AD, Miva and Ekena inaccurate-item fixes","Item group list prices (alert 11921)"],taskIds=["al-site_ad-20261109","al-site_miva-20261109","al-site_ekena-20261109","al-default_variant-20261029","al-kit_location-20261111","pr1113-1","al-group_price-20261117"]),
  proj("p-feeds",status="Ekena feed still unconfirmed",tone="warn",why="Athos paused the Ekena feed after a product drop; Search Console flagged Ekena product snippets.",
   next=["Confirm the Ekena feed in Athos (in1117-4)","Check the Ekena product snippets issue in Search Console","Merchant Center beam test checks"],view="tasks"),
  proj("p-asks",status="Not started",tone="acc",why="Your Nov 17 asks. Criteo is also waiting on a Lower Funnel budget answer.",
   next=["Answer Criteo on the Lower Funnel budget","Look over Criteo and find a solution","Find a solution with Microsoft Ads","Help Daniel with an e-commerce marketing board"],taskIds=["bq1117-1","bq1117-2","bq1117-3","in1125-1"],view="tasks"),
  proj("p-ads")],
 "days":[
  {"date":"2026-11-30","label":"Mon Nov 30","focus":"Setup day: Barron manufacturer switch, interview invites, Cyber Monday","meetings":["10:00 Hayden 1:1","11:30 In-person interview (tentative)"],"due":["Barron manufacturer switch","4 Teams invites"]},
  {"date":"2026-12-01","label":"Tue Dec 1","focus":"Barron final content check; last day of the sale","meetings":["9:30 Phone screen (hold)","11:00 PPC Ad Review","1:00 Phone screen","2:00 Andrew sync (tentative)","3:00 Phone screen (hold)"],"due":["Cyber Week email","Sale ends"],"note":["Power Hour canceled"]},
  {"date":"2026-12-02","label":"Wed Dec 2","focus":"Barron launch day","meetings":["9:30–12:00 Product Category Group Meetings (tentative)","1:00 Phone screen","2:30–4:00 PCI + BigCommerce demo review (tentative)"],"due":["Barron fully launched"]},
  {"date":"2026-12-03","label":"Thu Dec 3","focus":"G5: accessories box and overdue items","meetings":["9:30 or 1:30 Phone screen (option holds)","11:00 E-Commerce L-10 (you run it)","3:00 Phone screen (hold)"],"due":[]},
  {"date":"2026-12-04","label":"Fri Dec 4","focus":"AI Training, weekly review","meetings":["11:00 AI Training (you run it)","2:00 Team Leads (tentative)"],"due":["Accessories box (G5)","Weekly review"],"note":["Lauren out Fri and Mon"]}]}
wp['projects']=[p for p in wp['projects'] if p.get('name')]
s['weekPlan']=wp
used={b['id'] for d in s['days'].values() for b in d.get('blocks',[])}|{t['id'] for t in s['tasks']}
for b in blocks:
  assert b['id'] not in used,b['id']
  for i in b.get('taskIds',[]):assert i in T,i
s['today']=TODAY;s['days'][TODAY]={"blocks":blocks,"log":[],"inbox":inbox,"pulse":pulse};s['updated']=NOW
nj=json.dumps(s,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
open(sys.argv[2],'w').write(h[:m.start(1)]+nj+h[m.end(1):]);print('ok',new,'bh',len(bh),'cs',len(cs),'hob',HOB,len(stale_hire),len(stale_wd))
