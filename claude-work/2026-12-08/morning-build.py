import json,re,sys
from datetime import datetime,timezone
h=open(sys.argv[1]).read();m=re.search(r'<script id="state" type="application/json">(.*?)</script>',h,re.S)
s=json.loads(m.group(1).replace('<\\/','</'))
for t in s['tasks']:t.setdefault('done',False)
T={t['id']:t for t in s['tasks']}
TODAY='2026-12-08';NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
if s['today']==TODAY and s['days'].get(TODAY,{}).get('blocks'):print('ALREADY');sys.exit(0)
OW="https://outlook.office365.com/owa/?ItemID=%s&exvsurl=1&viewmodel=ReadMessageItem"
def mail(idd,subj,frm,on):
  return {"uri":"mail:///messages/"+idd.replace('%2B','_'),"link":OW%idd,"subject":subj,"from":frm,"on":on}
P8="AAMkADJhMDgxZWU2LTgyOWItNGQ1Yi04ODVlLWM2OWMzNjZiYmNjNwBGAAAAAABmwyNIACz2SpY5pr7g3vkZBwBCgVnAZCBUTa752dU%2BHcc2AAAAAAEMAABCgVnAZCBUTa752dU%2BHcc2AAJoyJ"
PX="AAMkADJhMDgxZWU2LTgyOWItNGQ1Yi04ODVlLWM2OWMzNjZiYmNjNwBGAAAAAABmwyNIACz2SpY5pr7g3vkZBwBCgVnAZCBUTa752dU%2BHcc2AAAAAAEMAABCgVnAZCBUTa752dU%2BHcc2AA"
TRI=OW%(PX+"J4Bew1AAA%3D");PUL=OW%(PX+"J4BewzAAA%3D")
archived={a['id'] for a in s.get('doneArchive',[])};new=[]
def add(t):
  if t['id'] not in T and t['id'] not in archived:s['tasks'].append(t);new.append(t['id'])
base=dict(group="inbox",done=False,draft=False,since=TODAY,source="triage "+TODAY,due=TODAY,link=TRI)
add(dict(base,id="in1208-1",title="Move Forgecraft brackets out of the PVC section into a new faux metal one (24x24 as the parent's primary image)",note="Ethan S. · Teams Mon. Same for swatches. Not verified whether done.",**{"from":"Ethan S."}))
add(dict(base,id="in1208-2",title="Review and delegate 4 new Drawing Clarification/Revision cases",note="Brian Thompson (NetSuite) · 4 pending-case alerts Mon, all Not Started.",**{"from":"Brian Thompson"}))
add(dict(base,id="in1208-3",title="Indeed: about 15 new applicants Mon; one earlier follow-up still unanswered",note="Indeed · E-Com Marketing. Names on the Hiring page. The role may now be filled (offer sent Mon); decide whether to keep screening.",**{"from":"Indeed"}))
T={t['id']:t for t in s['tasks']}
for i in ('in1203-4','in1201-3','in1207-7'):
  if i in T and not T[i].get('done') and T[i]['group']=='inbox':T[i]['due']=TODAY
people=[{"name":"Daniel M.","taskIds":["in1207-7","in1201-3","in1119-2","in1118-4"]},{"name":"Ethan S.","taskIds":["in1208-1","in1103-2"]},{"name":"Rob S.","taskIds":[]},{"name":"Tory K.","taskIds":["in1203-4"]},{"name":"Sam P.","taskIds":[]}]
for p in people:p['taskIds']=[i for i in p['taskIds'] if i in T and not T[i].get('done')]
waiting=[{"who":"Justin Cave","what":"A temporary phone number for Barron checkout (Tory asked which to list)","since":"2026-12-07"}]
fyi=["Hiring: the offer and onboarding went out Monday (from Brian Thompson); start date Mon Dec 14.",
 "Vinyl shutter tops go on Ekena using existing non-inventory items; NetSuite brand changes to Lifetime (asked of Lauren).",
 "Barron launch follow-ups: Sam and Jordan asked for an email alias, signatures and a phone number; Cody confirmed the new items are created.",
 "FAM lead times approved.",
 "Lauren is back today."]
inbox={"found":True,"link":TRI,"subject":"Inbox triage — Tuesday, Dec 8","counts":{"people":23,"other":9,"waiting":len(waiting),"fyi":15,"low":55,"drafts":0},"people":people,"other":[i for i in ["in1208-2","in1208-3","in1202-1","in1130-2"] if i in T and not T[i].get("done")],"meetings":[],"recap":{"found":False},"waiting":waiting,"fyi":fyi}
sites=[("AD",274,142769.85,-57),("Ekena",32,22761.22,140),("Millwork.com",23,8854.13,-31),("HomeOver",7,3708.27,275)]
S=[{"name":n,"orders":o,"dollars":d,"pct":p} for n,o,d,p in sites]+[{"name":"FauxBeams","orders":4,"dollars":1510.54,"note":"$53 last wk"}]
WS=[("AD",274,142769.85),("Millwork.com",23,8854.13),("Ekena",32,22761.22),("HomeOver",7,3708.27),("FauxBeams",4,1510.54),("Other",0,0)]
pulse={"found":True,"link":PUL,"label":"Mon vs last Mon (Cyber Monday, so % is skewed). Proxy from order confirmations; NetSuite is the source of truth.","orders":340,"dollars":round(sum(x['dollars'] for x in S),2),"ordersPrev":510,"dollarsPrev":354648,"ordersPct":-33,"dollarsPct":-49,"sites":S,
 "flags":["Last Monday was Cyber Monday, so the drop is expected.","Ekena +140%: largest order $9,960 Timberthane faux wood U-beams.","Largest: $6,662 rustic cedar brackets (AD).","Largest: $5,785 Heritage Timber U-beams (AD).","Pacific Columns, BuyManufacturers and MyHomeSupply: 0 order emails."],
 "week":{"found":True,"label":"Week to date","start":"2026-12-07","end":"2026-12-07","orders":sum(x[1] for x in WS),"dollars":round(sum(x[2] for x in WS),2),"cmpOrders":510,"cmpDollars":354647.68,"days":"1/1","partial":False,"sites":[{"name":n,"orders":o,"dollars":d} for n,o,d in WS]}}
H=s['hiring'];H['refreshedAt']=NOW;H['refreshNote']="An offer and onboarding went out Monday (start Mon Dec 14). About 15 new Indeed applicants Monday; decide whether to keep screening now that the role may be filled."
s['suggestionsBuilt']=NOW;s.setdefault('cases',{})['refreshedAt']=NOW;s['bugherd']['refreshedAt']=NOW
def B(i,st,en,title,sub,**k):
  b={"id":"d1208-%d"%i,"start":st,"end":en,"title":title,"sub":sub,"done":False};b.update(k)
  b['taskIds']=[x for x in b.get('taskIds',[]) if x in T];return b
cs=[t for t in s['tasks'] if t['group']=='cases' and not t['done'] and ((t.get('case') or {}).get('assignedTo') in (None,'','Brody Simpson'))]
bh=[t for t in s['tasks'] if t['group']=='bugherd' and not t['done']]
HOB=len([t for t in s['tasks'] if t['id'].startswith('ho-blk') and not t.get('done')])
blocks=[
 B(1,"08:00","08:20","Check and respond to emails","Daily · 20 min. 23 to-dos from key people (1 new from Ethan), 9 other actions, 0 drafts. Work them from the Inbox page.",links=[{"label":"Email: Inbox triage, Dec 8","href":TRI}]),
 B(2,"08:20","08:40","Review daily metrics & KPIs","Daily · 20 min. Mon $179,604 (340 orders), -49% vs Cyber Monday. Ekena +140%, HomeOver +275%.",links=[{"label":"Email: Sales pulse, Dec 8","href":PUL}]),
 B(3,"08:40","09:00","Talk to Lauren: Shutter Hardware Calculator","She's back today. Make clearer what's included; maybe new images (Daniel's Strety note).",taskIds=["in1207-7"]),
 B(4,"09:00","10:30","December emails: Free Shipping Day and Last chance","Week focus for Tuesday. Free Shipping Day is Mon Dec 14; the Last chance for holiday delivery email is Tue Dec 15. Plan both on the Promotions page.",view="promo",top=True),
 B(5,"10:30","11:00","Forgecraft brackets: new faux metal section","Ethan's ask: move them out of PVC, use the 24x24 as the parent's primary image, same for swatches.",taskIds=["in1208-1"],top=True),
 B(6,"11:00","12:00","PPC Ad Review","Creative Lounge - Heath, with Lauren and the team. Power Hour and the Google sync are canceled.",meeting=True),
 B(7,"13:00","13:30","Cases: 4 new drawing cases","Daily · 30 min. %d open. Start with Monday's 4 Drawing Clarification/Revision cases: delegate and set status."%len(cs),taskIds=["in1208-2"]),
 B(8,"13:30","14:00","Barron: variant setup and the ads account","Tory's variant question (since Dec 2) and the Barron/AZ Faux ads account with Daniel. Waiting on Justin for a checkout phone number.",taskIds=["in1203-4","in1201-3"],top=True),
 B(9,"14:00","14:30","Andrew X Brody Weekly Sync","Teams. Tentative.",meeting=True),
 B(10,"14:30","15:00","Hiring: keep screening?","An offer went out Monday (start Dec 14). Decide whether to keep screening the ~15 new Indeed applicants and answer the older follow-up.",taskIds=["in1208-3","hire1207"],view="hiring"),
 B(11,"15:00","15:40","Clean up the board","%d old plan-block tasks: Tasks › Now › \"Mark all not needed\". Then the old hiring summaries and stale \"Scheduled tasks need you\" items (list on This week)."%HOB,view="tasks"),
 B(12,"15:40","16:20","Bug Herds — complete 3 (Rock: under 10)","Rock time · 40 min. %d open, including #9083 (noindex on search pages)."%len(bh)),
 B(13,"16:20","16:40","Small asks","Sam's Center Thickness question for medallions and the PVC wrap pricing check, if still open."),
 B(14,"16:40","17:00","Wrap","Daily · 20 min. Log what got done. Tomorrow: Product Category Group Meetings - Leadership 9:30–12:00 (tentative); G5 launch prep (due Fri)."),
]
used={b['id'] for d in s['days'].values() for b in d.get('blocks',[])}|{t['id'] for t in s['tasks']}
for b in blocks:assert b['id'] not in used,b['id']
s['today']=TODAY;s['days'][TODAY]={"blocks":blocks,"log":[],"inbox":inbox,"pulse":pulse};s['updated']=NOW
nj=json.dumps(s,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
open(sys.argv[2],'w').write(h[:m.start(1)]+nj+h[m.end(1):]);print('ok',new,'cs',len(cs),'bh',len(bh),HOB,pulse['dollars'])
