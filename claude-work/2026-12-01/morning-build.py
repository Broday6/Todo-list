import json,re,sys
from datetime import datetime,timezone
h=open(sys.argv[1]).read();m=re.search(r'<script id="state" type="application/json">(.*?)</script>',h,re.S)
s=json.loads(m.group(1).replace('<\\/','</'))
for t in s['tasks']:t.setdefault('done',False)
T={t['id']:t for t in s['tasks']}
TODAY='2026-12-01';NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
if s['today']==TODAY and s['days'].get(TODAY,{}).get('blocks'):print('ALREADY');sys.exit(0)
OW="https://outlook.office365.com/owa/?ItemID=%s&exvsurl=1&viewmodel=ReadMessageItem"
def mail(idd,subj,frm,on):
  return {"uri":"mail:///messages/"+idd.replace('%2B','_'),"link":OW%idd,"subject":subj,"from":frm,"on":on}
P8="AAMkADJhMDgxZWU2LTgyOWItNGQ1Yi04ODVlLWM2OWMzNjZiYmNjNwBGAAAAAABmwyNIACz2SpY5pr7g3vkZBwBCgVnAZCBUTa752dU%2BHcc2AAAAAAEMAABCgVnAZCBUTa752dU%2BHcc2AAJoyJ"
# Interview block titles carry applicant names; those live outside the repo (optional 3rd arg, a JSON file).
NM=json.load(open(sys.argv[3])) if len(sys.argv)>3 else {}
PX="AAMkADJhMDgxZWU2LTgyOWItNGQ1Yi04ODVlLWM2OWMzNjZiYmNjNwBGAAAAAABmwyNIACz2SpY5pr7g3vkZBwBCgVnAZCBUTa752dU%2BHcc2AAAAAAEMAABCgVnAZCBUTa752dU%2BHcc2AA"
TRI=OW%(PX+"JvVk1lAAA%3D");PUL=OW%(PX+"JvVk1kAAA%3D");RECAP=OW%(PX+"JvVk1AAAA%3D")
archived={a['id'] for a in s.get('doneArchive',[])};new=[]
def add(t):
  if t['id'] not in T and t['id'] not in archived:s['tasks'].append(t);new.append(t['id'])
base=dict(group="inbox",done=False,draft=False,since=TODAY,source="triage "+TODAY,due=TODAY,link=TRI)
add(dict(base,id="in1201-1",title="Fix the Crosshead categories (Daniel: \"can you get this fixed tomorrow?\")",note="Daniel M. · email. You replied Mon that you'd fix his category changes; due today.",**{"from":"Daniel M."}))
add(dict(base,id="in1201-2",title="Review and update the 2026.08.24 Bill Price sheet",note="Daniel M. · email · FW: 2026.08.24 Bill Price Needs Review (also sent to Lauren, Hayden, Andrew).",**{"from":"Daniel M."}))
add(dict(base,id="in1201-3",title="Work out the Barron/AZ Faux ads account with Daniel (Tue and Wed)",note="Daniel M. · email · RE: Barron Design & AZ Faux - Game Plan.",**{"from":"Daniel M."}))
add(dict(base,id="in1201-4",title="Fix Daniel's Black Friday test email notes (sale ends today)",note="Daniel M. · email · Fw: TEST... Ceiling ring image, wall panels link, \"Get the House Ready\" link, mantels link, cut the big top block. Open since Nov 18; check whether it's already done.",since="2026-11-18",**{"from":"Daniel M."}))
add(dict(base,id="in1201-5",title="Indeed: 8 applicants replied and 5 new applied: schedule or pass",note="Indeed · E-Com Marketing & Online Merchandising. Location works for most. Names and tiers on the Hiring page.",**{"from":"Indeed"}))
T={t['id']:t for t in s['tasks']}
if 'in1130-1' in T and not T['in1130-1'].get('done'):
  T['in1130-1']['note']=(T['in1130-1'].get('note') or '')+" Looks done: you emailed Lauren Mon (vendor out of stock). Tick it if that settles it."
for i in ('in1126-2','in1126-3','in1119-6','in1125-1','in1125-3','in1130-2'):
  if i in T and not T[i].get('done') and T[i]['group']=='inbox':T[i]['due']=TODAY
people=[{"name":"Daniel M.","taskIds":["in1201-1","in1201-4","in1201-2","in1201-3","in1119-2","in1118-4"]},{"name":"Ethan S.","taskIds":["in1126-1","in1103-2"]},{"name":"Rob S.","taskIds":[]},{"name":"Tory K.","taskIds":[]},{"name":"Sam P.","taskIds":[]}]
for p in people:p['taskIds']=[i for i in p['taskIds'] if i in T and not T[i].get('done')]
waiting=[{"who":"Matthew Durham","what":"Adding the 3 Primed ReadyGrain Round beam images","since":"2026-11-25"}]
fyi=["One Inch Increment: Ethan told Cody to create item records for 36\" to 47\" and start the builder at 36\"; Tory is chasing Ethan for direction.",
 "Barron & AZ Faux game plan: Barron pricing updated, Selina starting the remaining items, Justin porting the phone number.",
 "Andrew asked a vendor for a fulfillment contact to add their columns.",
 "NetSuite alert 11921 (item group list prices) again; Search Console structured data issues on millwork.com and homeover.com.",
 "Suspicious: a Figma \"Coastal House Proposal\" invite (Daniel says fake). Don't click.",
 "Yesterday's recap: no action items."]
inbox={"found":True,"link":TRI,"subject":"Inbox triage — Tuesday, Dec 1","counts":{"people":17,"other":2,"waiting":len(waiting),"fyi":15,"low":60,"drafts":0},"people":people,"other":[i for i in ["in1201-5","in1130-1","in1126-2","in1126-3","in1119-6","in1125-1","in1125-6","in1125-2","in1125-3","in1124-3","in1120-3"] if i in T and not T[i].get("done")],"meetings":[],"recap":{"found":True,"subject":"Meeting recap — Monday, Nov 30","link":RECAP},"waiting":waiting,"fyi":fyi}
sites=[("AD",439,331337.67,147),("Millwork.com",47,12788.33,-16),("Ekena",17,9479.08,-56)]
S=[{"name":n,"orders":o,"dollars":d,"pct":p} for n,o,d,p in sites]+[{"name":"HomeOver","orders":5,"dollars":989.93,"note":"$2,673 last wk"},{"name":"FauxBeams","orders":2,"dollars":52.67,"note":"$39 last wk"}]
WS=[("AD",439,331337.67),("Millwork.com",47,12788.33),("Ekena",17,9479.08),("HomeOver",5,989.93),("FauxBeams",2,52.67),("Other",0,0)]
pulse={"found":True,"link":PUL,"label":"Mon vs last Mon (Cyber Monday). Proxy from order confirmations; NetSuite is the source of truth.","orders":510,"dollars":round(sum(x[2] for x in WS),2),"ordersPrev":342,"dollarsPrev":173943,"ordersPct":49,"dollarsPct":104,"sites":S,
 "flags":["Cyber Monday: AD +147% while Ekena fell 56% (17 vs 32 orders).","Largest: $20,975: Fiberthane Bradford balustrade kits and newel posts.","Largest: $9,863: 13 Endura-Stone fluted columns.","Largest: $7,828: coffered ceiling beams and intersections.","10 confirmations for older order numbers ($18,601) may double count.","Pacific Columns, BuyManufacturers and MyHomeSupply: 0 order emails."],
 "week":{"found":True,"label":"Week to date","start":"2026-11-30","end":"2026-11-30","orders":sum(x[1] for x in WS),"dollars":round(sum(x[2] for x in WS),2),"cmpOrders":342,"cmpDollars":173942.78,"days":"1/1","partial":False,"sites":[{"name":n,"orders":o,"dollars":d} for n,o,d in WS]}}
H=s['hiring'];H['refreshedAt']=NOW;H['refreshNote']="Phone screens today 9:30 (hold), 1:00 (confirmed, send the Teams invite) and 3:00 (hold). 8 Indeed replies and 5 new applicants to schedule or pass. Wed 1:00 and Thu 9:30/1:30 are option holds for one applicant."
s['suggestionsBuilt']=NOW;s.setdefault('cases',{})['refreshedAt']=NOW;s['bugherd']['refreshedAt']=NOW
def B(i,st,en,title,sub,**k):
  b={"id":"n01-%d"%i,"start":st,"end":en,"title":title,"sub":sub,"done":False};b.update(k)
  b['taskIds']=[x for x in b.get('taskIds',[]) if x in T];return b
bh=[t for t in s['tasks'] if t['group']=='bugherd' and not t['done']];bh.sort(key=lambda t:((t.get('bh') or {}).get('assigned') or t.get('since') or ''))
bhsub="Rock time · 20 min. %d open. Do these %d: "%(len(bh),min(3,len(bh)))+", ".join("#"+t['id'][3:]+" "+re.sub(r'^#\S+\s*','',t['title'])[:40] for t in bh[:3])+"."
cs=[t for t in s['tasks'] if t['group']=='cases' and not t['done'] and ((t.get('case') or {}).get('assignedTo') in (None,'','Brody Simpson'))];cs.sort(key=lambda t:(t.get('case') or {}).get('created') or t.get('since') or '')
cssub=("Daily · 30 min. %d open from search 16559. Start with the newest case, then the oldest."%len(cs)) if cs else "Daily · 30 min. Work your pending cases in NetSuite search 16559."
blocks=[
 B(1,"08:00","08:20","Check and respond to emails","Daily · 20 min. 17 to-dos from key people (3 new from Daniel), 2 other actions, 0 drafts. Work them from the Inbox page.",links=[{"label":"Email: Inbox triage, Dec 1","href":TRI}]),
 B(2,"08:20","08:40","Send the interview invites","Teams invite for today's 1:00 confirmed phone screen first, then the holds once they confirm (9:30 and 3:00 today, Thu 3:00).",taskIds=["in1126-2","bq1130-3"],top=True),
 B(3,"08:40","09:00","Review daily metrics & KPIs","Daily · 20 min. Cyber Monday $354,648 (510 orders), +104% vs last Mon. AD +147%, Ekena -56%. Details on the Sales page.",links=[{"label":"Email: Sales pulse, Dec 1","href":PUL}]),
 B(4,"09:00","09:30","Fix the Crosshead categories (Daniel, due today)","Daniel asked for it today; you replied Mon that you'd fix his category changes.",taskIds=["in1201-1"]),
 B(5,"09:30","10:00",NM.get("am","Phone screen (hold)"),"Teams, with Daniel. Hold: still awaiting her confirmation on Indeed.",meeting=True),
 B(6,"10:00","11:00","Barron: finish the error check and the manufacturer switch","Top priority: launch is tomorrow (Wed Dec 2). Finish yesterday's upload error check, confirm the manufacturer switch with Ethan, then the final content check.",taskIds=["bq1130-2","in1126-1","br1117-6","br1117-2"],top=True),
 B(7,"11:00","12:00","PPC Ad Review","Creative Lounge - Heath, with Lauren and the team. Power Hour is canceled.",meeting=True),
 B(8,"12:00","12:20","Last day of the sale","The 15% sale ends today and the Cyber Week email goes out. Check Daniel's test email notes and the sale pages.",taskIds=["in1201-4"],view="promo",top=True),
 B(9,"13:00","13:30",NM.get("pm1","Phone screen (confirmed)"),"Teams, with Daniel. Confirmed; send the Teams invite this morning.",meeting=True),
 B(10,"13:30","14:00","Barron/AZ Faux ads account with Daniel","Daniel's game plan: work out the ads account Tue and Wed.",taskIds=["in1201-3"]),
 B(11,"14:00","14:30","Andrew X Brody Weekly Sync","Teams. Tentative.",meeting=True),
 B(12,"14:30","15:00","Cases — complete 10",cssub,taskIds=["in1130-1","in1125-3"]),
 B(13,"15:00","15:30",NM.get("pm3","Phone screen (hold)"),"Teams, with Daniel. Hold: still awaiting his confirmation on Indeed.",meeting=True),
 B(14,"15:30","16:00","Bill Price sheet and overdue asks","Daniel's 2026.08.24 Bill Price sheet, then Andrew's Balustrade Designer feedback, Criteo's Lower Funnel budget and the columns.html reindex.",taskIds=["in1201-2","in1119-6","in1125-1","in1126-3"]),
 B(15,"16:00","16:20","Hiring: schedule or pass","8 Indeed replies and 5 new applicants (location works for most). Pick who gets a phone screen.",taskIds=["in1201-5","hire1130"],view="hiring"),
 B(16,"16:20","16:40","Bug Herds — complete 3 (Rock: under 10)",bhsub),
 B(17,"16:40","17:00","Wrap","Daily · 20 min. Log what got done. Tomorrow: Barron launch day; Product Category Group Meetings 9:30–12:00 (tentative); phone screen option hold 1:00; PCI + BigCommerce demo review 2:30–4:00 (tentative)."),
]
used={b['id'] for d in s['days'].values() for b in d.get('blocks',[])}|{t['id'] for t in s['tasks']}
for b in blocks:assert b['id'] not in used,b['id']
s['today']=TODAY;s['days'][TODAY]={"blocks":blocks,"log":[],"inbox":inbox,"pulse":pulse};s['updated']=NOW
nj=json.dumps(s,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
open(sys.argv[2],'w').write(h[:m.start(1)]+nj+h[m.end(1):]);print('ok',new,'bh',len(bh),'cs',len(cs))
