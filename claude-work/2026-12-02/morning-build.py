import json,re,sys
from datetime import datetime,timezone
h=open(sys.argv[1]).read();m=re.search(r'<script id="state" type="application/json">(.*?)</script>',h,re.S)
s=json.loads(m.group(1).replace('<\\/','</'))
for t in s['tasks']:t.setdefault('done',False)
T={t['id']:t for t in s['tasks']}
TODAY='2026-12-02';NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
if s['today']==TODAY and s['days'].get(TODAY,{}).get('blocks'):print('ALREADY');sys.exit(0)
OW="https://outlook.office365.com/owa/?ItemID=%s&exvsurl=1&viewmodel=ReadMessageItem"
def mail(idd,subj,frm,on):
  return {"uri":"mail:///messages/"+idd.replace('%2B','_'),"link":OW%idd,"subject":subj,"from":frm,"on":on}
P8="AAMkADJhMDgxZWU2LTgyOWItNGQ1Yi04ODVlLWM2OWMzNjZiYmNjNwBGAAAAAABmwyNIACz2SpY5pr7g3vkZBwBCgVnAZCBUTa752dU%2BHcc2AAAAAAEMAABCgVnAZCBUTa752dU%2BHcc2AAJoyJ"
NM=json.load(open(sys.argv[3])) if len(sys.argv)>3 else {}
PX="AAMkADJhMDgxZWU2LTgyOWItNGQ1Yi04ODVlLWM2OWMzNjZiYmNjNwBGAAAAAABmwyNIACz2SpY5pr7g3vkZBwBCgVnAZCBUTa752dU%2BHcc2AAAAAAEMAABCgVnAZCBUTa752dU%2BHcc2AA"
TRI=OW%(PX+"JzsSd6AAA%3D");PUL=OW%(PX+"JzsSd5AAA%3D");RECAP=OW%(PX+"Jzmb9sAAA%3D")
archived={a['id'] for a in s.get('doneArchive',[])};new=[]
def add(t):
  if t['id'] not in T and t['id'] not in archived:s['tasks'].append(t);new.append(t['id'])
base=dict(group="inbox",done=False,draft=False,since=TODAY,source="triage "+TODAY,due=TODAY,link=TRI)
add(dict(base,id="in1202-1",title="Follow up on Tuesday's phone screens: one applicant got no Teams invite, one asked video or phone",note="Indeed · replies Tue. Confirm whether the calls went ahead and rebook if needed. Names on the Hiring page.",**{"from":"Indeed"}))
add(dict(base,id="in1202-2",title="Review the 3 new NetSuite pending-case alerts and delegate to category leaders",note="Brian Thompson (NetSuite) · 3 alerts Tue asking you to review, delegate and set status.",**{"from":"Brian Thompson"}))
T={t['id']:t for t in s['tasks']}
for i in ('in1201-3','in1201-5','in1130-2','in1125-6'):
  if i in T and not T[i].get('done'):T[i]['due']=TODAY
people=[{"name":"Daniel M.","taskIds":["in1201-3","in1119-2","in1118-4"]},{"name":"Ethan S.","taskIds":["in1103-2"]},{"name":"Rob S.","taskIds":[]},{"name":"Tory K.","taskIds":[]},{"name":"Sam P.","taskIds":[]}]
for p in people:p['taskIds']=[i for i in p['taskIds'] if i in T and not T[i].get('done')]
waiting=[{"who":"Matthew Durham","what":"Adding the 3 Primed ReadyGrain Round beam images","since":"2026-11-25"}]
fyi=["Ethan confirmed in writing: hold off on new PDF/image drawings from Ryan; descriptions and dimensions are approved.",
 "One Inch Increment: each cut piece will use 0.25 of a 192\" stock length (confirmed Tue).",
 "HB&G (PermaCast) will work on dimensions and images during December.",
 "Hayden asked Ethan to order sample panels to measure.",
 "Athos paused architecturaldepot.com feed indexing again (product count dropped over 25%; needs confirmation).",
 "Yesterday's recap: no meeting action items."]
inbox={"found":True,"link":TRI,"subject":"Inbox triage — Wednesday, Dec 2","counts":{"people":15,"other":3,"waiting":len(waiting),"fyi":17,"low":55,"drafts":0},"people":people,"other":[i for i in ["in1202-1","in1202-2","in1201-5","in1130-2","in1125-6","in1124-3","in1125-2","in1120-3"] if i in T and not T[i].get("done")],"meetings":[],"recap":{"found":True,"subject":"Meeting recap — Tuesday, Dec 1","link":RECAP},"waiting":waiting,"fyi":fyi}
sites=[("AD",387,320520.91,80),("Millwork.com",50,26022.30,45),("Ekena",39,20303.19,449)]
S=[{"name":n,"orders":o,"dollars":d,"pct":p} for n,o,d,p in sites]+[{"name":"HomeOver","orders":2,"dollars":368.23,"note":"$1,569 last wk"},{"name":"FauxBeams","orders":2,"dollars":83.38,"note":"$0 last wk"}]
WS=[("AD",826,651858.58),("Millwork.com",97,38810.63),("Ekena",56,29782.27),("HomeOver",7,1358.16),("FauxBeams",4,136.05),("Other",0,0)]
pulse={"found":True,"link":PUL,"label":"Tue vs last Tue. Proxy from order confirmations; NetSuite is the source of truth.","orders":480,"dollars":round(sum(x[3-1] for x in sites)+368.23+83.38,2),"ordersPrev":295,"dollarsPrev":200896,"ordersPct":63,"dollarsPct":83,"sites":S,
 "flags":["Last day of the sale: $367,298, +83%. Ekena bounced back (+449%).","Largest: $12,956 knotty alder and rough sawn U-beams (AD).","Largest: $10,522 Timberthane rough sawn U-beams (AD).","Largest: $9,703 Heritage Timber rustic sawn U-beams (Millwork.com).","Week to date is inflated: the comparison week had no Cyber Monday.","Pacific Columns, BuyManufacturers and MyHomeSupply: 0 order emails."],
 "week":{"found":True,"label":"Week to date","start":"2026-11-30","end":"2026-12-01","orders":sum(x[1] for x in WS),"dollars":round(sum(x[2] for x in WS),2),"cmpOrders":637,"cmpDollars":374838.90,"days":"2/2","partial":False,"sites":[{"name":n,"orders":o,"dollars":d} for n,o,d in WS]}}
H=s['hiring'];H['refreshedAt']=NOW;H['refreshNote']="Follow up on Tuesday's screens: one applicant says no Teams invite arrived, another asked video or phone. Today 1:00 and Thu 9:30/1:30 are option holds for one applicant; Thu 3:00 hold awaits confirm. 10 new Indeed applicants."
s['suggestionsBuilt']=NOW;s.setdefault('cases',{})['refreshedAt']=NOW;s['bugherd']['refreshedAt']=NOW
def B(i,st,en,title,sub,**k):
  b={"id":"d1202-%d"%i,"start":st,"end":en,"title":title,"sub":sub,"done":False};b.update(k)
  b['taskIds']=[x for x in b.get('taskIds',[]) if x in T];return b
cs=[t for t in s['tasks'] if t['group']=='cases' and not t['done'] and ((t.get('case') or {}).get('assignedTo') in (None,'','Brody Simpson'))]
blocks=[
 B(1,"08:00","08:20","Check and respond to emails","Daily · 20 min. 15 to-dos from key people (0 new), 3 other actions, 0 drafts. Work them from the Inbox page.",links=[{"label":"Email: Inbox triage, Dec 2","href":TRI}]),
 B(2,"08:20","09:30","Barron launch day","Today is the Dec 2 launch deadline. Last pass on the live store, confirm the manufacturer switch landed, then plan the new Barron Miva store (br1117-1).",taskIds=["br1117-1"],top=True),
 B(3,"09:30","12:00","Product Category Group Meetings","Creative Lounge - Heath. Tentative (the Leadership one is canceled).",meeting=True),
 B(4,"12:00","12:15","Review daily metrics & KPIs","Daily · 15 min. Tue $367,298 (480 orders), +83% vs last Tue; Ekena +449%. Week to date $721,946.",links=[{"label":"Email: Sales pulse, Dec 2","href":PUL}]),
 B(5,"12:15","12:45","Hiring: fix Tuesday's phone screens","One applicant says no Teams invite arrived; another asked video or phone. Confirm and rebook, then pick from the Indeed replies and 10 new applicants.",taskIds=["in1202-1","in1201-5","in1130-2","hire1201"],view="hiring",top=True),
 B(6,"13:00","13:30",NM.get("pm1","Phone screen (hold option)"),"Teams, with Daniel. One of 3 options offered; keep the one he picks and delete the other holds (Thu 9:30, 1:30).",meeting=True),
 B(7,"13:30","14:30","Barron/AZ Faux ads account with Daniel","Due today (Daniel's game plan, Tue and Wed).",taskIds=["in1201-3"],top=True),
 B(8,"14:30","16:00","PCI + BigCommerce Demo Review","Gong link, with Tory and Justin. Tentative.",taskIds=["in1125-6"],meeting=True),
 B(9,"16:00","16:20","Cases","Daily · 20 min. %d open. Start with the 3 new pending-case alerts: delegate to a category leader and set status."%len(cs),taskIds=["in1202-2"]),
 B(10,"16:20","16:40","Small asks","Melissa's Shutter section review and Hayden's vinyl siding A+ thoughts.",taskIds=["in1124-3","in1125-2"]),
 B(11,"16:40","17:00","Wrap","Daily · 20 min. Log what got done. Tomorrow: E-Commerce L-10 at 11:00 (you run it); phone screen options 9:30 or 1:30; phone screen hold 3:00."),
]
used={b['id'] for d in s['days'].values() for b in d.get('blocks',[])}|{t['id'] for t in s['tasks']}
for b in blocks:assert b['id'] not in used,b['id']
s['today']=TODAY;s['days'][TODAY]={"blocks":blocks,"log":[],"inbox":inbox,"pulse":pulse};s['updated']=NOW
nj=json.dumps(s,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
open(sys.argv[2],'w').write(h[:m.start(1)]+nj+h[m.end(1):]);print('ok',new,'cs',len(cs),pulse['dollars'])
