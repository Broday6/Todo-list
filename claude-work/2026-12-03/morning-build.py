import json,re,sys
from datetime import datetime,timezone
h=open(sys.argv[1]).read();m=re.search(r'<script id="state" type="application/json">(.*?)</script>',h,re.S)
s=json.loads(m.group(1).replace('<\\/','</'))
for t in s['tasks']:t.setdefault('done',False)
T={t['id']:t for t in s['tasks']}
TODAY='2026-12-03';NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
if s['today']==TODAY and s['days'].get(TODAY,{}).get('blocks'):print('ALREADY');sys.exit(0)
OW="https://outlook.office365.com/owa/?ItemID=%s&exvsurl=1&viewmodel=ReadMessageItem"
def mail(idd,subj,frm,on):
  return {"uri":"mail:///messages/"+idd.replace('%2B','_'),"link":OW%idd,"subject":subj,"from":frm,"on":on}
P8="AAMkADJhMDgxZWU2LTgyOWItNGQ1Yi04ODVlLWM2OWMzNjZiYmNjNwBGAAAAAABmwyNIACz2SpY5pr7g3vkZBwBCgVnAZCBUTa752dU%2BHcc2AAAAAAEMAABCgVnAZCBUTa752dU%2BHcc2AAJoyJ"
NM=json.load(open(sys.argv[3])) if len(sys.argv)>3 else {}
PX="AAMkADJhMDgxZWU2LTgyOWItNGQ1Yi04ODVlLWM2OWMzNjZiYmNjNwBGAAAAAABmwyNIACz2SpY5pr7g3vkZBwBCgVnAZCBUTa752dU%2BHcc2AAAAAAEMAABCgVnAZCBUTa752dU%2BHcc2AA"
TRI=OW%(PX+"JzsSfGAAA%3D");PUL=OW%(PX+"JzsSfEAAA%3D")
archived={a['id'] for a in s.get('doneArchive',[])};new=[]
def add(t):
  if t['id'] not in T and t['id'] not in archived:s['tasks'].append(t);new.append(t['id'])
base=dict(group="inbox",done=False,draft=False,since=TODAY,source="triage "+TODAY,due=TODAY,link=TRI)
add(dict(base,id="in1203-1",title="Confirm today's phone screen time (9:30 or 1:30), delete the other hold, send the Teams invites",note="Indeed · the applicant asked Wed to confirm the time; the 3:00 applicant agreed and needs a Teams invite too.",**{"from":"Indeed"}))
add(dict(base,id="in1203-2",title="Check the 8x5 and 8x4 PVC column wrap pricing for a sales rep's quote",note="Sales · email Wed 8:56 AM with a photo. He doesn't want to quote a customer wrong. Your call: is the price right?",**{"from":"Sales"}))
add(dict(base,id="in1203-3",title="Confirm the paused architecturaldepot.com feed indexing in Athos",note="Athos Commerce · 2 emails Wed. Product count dropped over 25%; they need you to confirm.",**{"from":"Athos Commerce"}))
add(dict(base,id="in1203-4",title="Look at the variant setup for the new Barron items (Tory)",note="Tory K. · Teams, Wed 12:18 PM.",**{"from":"Tory K."}))
T={t['id']:t for t in s['tasks']}
for i in ('in1201-3','in1201-5','in1202-2','g5q1-10'):
  if i in T and not T[i].get('done') and T[i]['group']=='inbox':T[i]['due']=TODAY
people=[{"name":"Daniel M.","taskIds":["in1201-3","in1119-2","in1118-4"]},{"name":"Ethan S.","taskIds":["in1103-2"]},{"name":"Rob S.","taskIds":[]},{"name":"Tory K.","taskIds":["in1203-4"]},{"name":"Sam P.","taskIds":[]}]
for p in people:p['taskIds']=[i for i in p['taskIds'] if i in T and not T[i].get('done')]
fyi=["One Inch Increment: two orders hit by wrong consumption; Brett approved shipping and inventory adjustments; Tory removed the 36\"-47\" BMUH sizes from the sites.",
 "Justin is uploading the new crosshead descriptions to NetSuite.",
 "Rob's featherbeams gallery for industrial concepts went to Pod 1; Product Visualization is ready to work on it.",
 "Tuesday's confirmed phone screen moved to Mon Dec 7, 9:00.",
 "No meeting recap email for Wednesday."]
inbox={"found":True,"link":TRI,"subject":"Inbox triage — Thursday, Dec 3","counts":{"people":15,"other":7,"waiting":0,"fyi":31,"low":28,"drafts":0},"people":people,"other":[i for i in ["in1203-1","in1203-2","in1203-3","in1202-2","in1201-5","in1202-1","in1130-2"] if i in T and not T[i].get("done")],"meetings":[],"recap":{"found":False},"waiting":[],"fyi":fyi}
sites=[("AD",258,162100.97,50),("Ekena",42,14883.32,51),("Millwork.com",20,5040.17,-6)]
S=[{"name":n,"orders":o,"dollars":d,"pct":p} for n,o,d,p in sites]+[{"name":"HomeOver","orders":7,"dollars":5578.82,"note":"$478 last wk"},{"name":"FauxBeams","orders":2,"dollars":69.51,"note":"$482 last wk"}]
WS=[("AD",1084,813959.55),("Millwork.com",117,43850.80),("Ekena",98,44665.59),("HomeOver",14,6936.98),("FauxBeams",6,205.56),("Other",0,0)]
pulse={"found":True,"link":PUL,"label":"Wed vs last Wed. Proxy from order confirmations; NetSuite is the source of truth.","orders":329,"dollars":round(sum(x[2] for x in sites)+5578.82+69.51,2),"ordersPrev":247,"dollarsPrev":124095,"ordersPct":33,"dollarsPct":51,"sites":S,
 "flags":["The comparison day was the day before Thanksgiving, so % vs last week is inflated.","Largest: $17,695 Endura-Stone 16\" x 18' round columns (AD).","Largest: $9,777 Timberthane hand hewn U-beams (AD).","Largest: $9,484 Heritage Timber salvaged U-beams (AD).","Pacific Columns, BuyManufacturers and MyHomeSupply: 0 order emails again."],
 "week":{"found":True,"label":"Week to date","start":"2026-11-30","end":"2026-12-02","orders":sum(x[1] for x in WS),"dollars":round(sum(x[2] for x in WS),2),"cmpOrders":884,"cmpDollars":498933.93,"days":"3/3","partial":False,"sites":[{"name":n,"orders":o,"dollars":d} for n,o,d in WS]}}
H=s['hiring'];H['refreshedAt']=NOW;H['refreshNote']="Today: one applicant asked you to confirm 9:30 or 1:30 (two holds), and the 3:00 applicant agreed but needs a Teams invite. Tuesday's confirmed screen moved to Mon Dec 7, 9:00. Daniel forwarded one Indeed applicant; about 5 more are new; one asked for feedback."
s['suggestionsBuilt']=NOW;s.setdefault('cases',{})['refreshedAt']=NOW;s['bugherd']['refreshedAt']=NOW
def B(i,st,en,title,sub,**k):
  b={"id":"d1203-%d"%i,"start":st,"end":en,"title":title,"sub":sub,"done":False};b.update(k)
  b['taskIds']=[x for x in b.get('taskIds',[]) if x in T];return b
cs=[t for t in s['tasks'] if t['group']=='cases' and not t['done'] and ((t.get('case') or {}).get('assignedTo') in (None,'','Brody Simpson'))]
bh=[t for t in s['tasks'] if t['group']=='bugherd' and not t['done']]
blocks=[
 B(1,"08:00","08:20","Check and respond to emails","Daily · 20 min. 15 to-dos from key people (1 new from Tory), 7 other actions, 0 drafts. Work them from the Inbox page.",links=[{"label":"Email: Inbox triage, Dec 3","href":TRI}]),
 B(2,"08:20","08:40","Hiring sends: confirm today's phone screens","One applicant asked to confirm 9:30 or 1:30: pick one, delete the other hold, send the Teams invite. Send the 3:00 applicant's invite too.",taskIds=["in1203-1"],top=True),
 B(3,"08:40","09:00","Review daily metrics & KPIs","Daily · 20 min. Wed $187,673 (329 orders), +51% vs last Wed (inflated: day before Thanksgiving). Week to date $909,618.",links=[{"label":"Email: Sales pulse, Dec 3","href":PUL}]),
 B(4,"09:00","09:30","Quick answers: PVC wrap pricing and the Athos feed","A sales rep needs the 8x5/8x4 PVC column wrap price checked before he quotes. Athos paused AD feed indexing again and needs your confirmation.",taskIds=["in1203-2","in1203-3"]),
 B(5,"09:30","10:00",NM.get("am","Phone screen (hold option)"),"Teams, with Daniel. Hold: one of two options; keep the one he confirms.",meeting=True),
 B(6,"10:00","11:00","G5: fill the Accessories box","Week focus for Thursday. Due Fri Dec 4 on the beam and mantel pages. Then re-date or finish the overdue November G5 items.",taskIds=["g5q1-10","g5q1-08","g5q1-09"],top=True),
 B(7,"11:00","12:00","E-Commerce L-10","Creative Lounge - Heath. You run it. Power Hour is canceled.",meeting=True),
 B(8,"13:00","13:30","Barron: variant setup and the ads account","Tory asked you to look at the variant setup for the new Barron items. The Barron/AZ Faux ads account with Daniel is a day overdue.",taskIds=["in1203-4","in1201-3"],top=True),
 B(9,"13:30","14:00",NM.get("pm1","Phone screen (alternate hold)"),"Teams, with Daniel. Alternate hold; delete it if he takes 9:30.",meeting=True),
 B(10,"14:00","14:30","Cases","Daily · 30 min. %d open. Start with the 3 new pending-case alerts: delegate to a category leader and set status."%len(cs),taskIds=["in1202-2"]),
 B(11,"14:30","15:00","Hiring: Indeed picks","Daniel forwarded one applicant (\"She seems interesting\"); about 5 more are new; one asked for feedback on his application.",taskIds=["in1201-5","hire1202"],view="hiring"),
 B(12,"15:00","15:30",NM.get("pm3","Phone screen"),"Teams, with Daniel. He agreed to 3:00; send the Teams invite this morning.",meeting=True),
 B(13,"15:30","16:00","Small asks","Melissa's Shutter section review and Hayden's vinyl siding A+ thoughts.",taskIds=["in1124-3","in1125-2"]),
 B(14,"16:00","16:40","Bug Herds — complete 5 (Rock: under 10)","Rock time · 40 min. %d open."%len(bh)),
 B(15,"16:40","17:00","Wrap","Daily · 20 min. Log what got done. Tomorrow: AI Training at 11:00 (you run it), Team Leads at 2:00 (tentative), weekly review. Lauren is out Fri and Mon."),
]
used={b['id'] for d in s['days'].values() for b in d.get('blocks',[])}|{t['id'] for t in s['tasks']}
for b in blocks:assert b['id'] not in used,b['id']
s['today']=TODAY;s['days'][TODAY]={"blocks":blocks,"log":[],"inbox":inbox,"pulse":pulse};s['updated']=NOW
nj=json.dumps(s,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
open(sys.argv[2],'w').write(h[:m.start(1)]+nj+h[m.end(1):]);print('ok',new,'cs',len(cs),'bh',len(bh),pulse['dollars'])
