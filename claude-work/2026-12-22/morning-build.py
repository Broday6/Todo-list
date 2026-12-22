import json,re,sys
from datetime import datetime,timezone
h=open(sys.argv[1]).read();m=re.search(r'<script id="state" type="application/json">(.*?)</script>',h,re.S)
s=json.loads(m.group(1).replace('<\\/','</'))
for t in s['tasks']:t.setdefault('done',False)
T={t['id']:t for t in s['tasks']}
TODAY='2026-12-22';NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
if s['today']==TODAY and s['days'].get(TODAY,{}).get('blocks'):print('ALREADY');sys.exit(0)
OW="https://outlook.office365.com/owa/?ItemID=%s&exvsurl=1&viewmodel=ReadMessageItem"
def mail(idd,subj,frm,on):
  return {"uri":"mail:///messages/"+idd.replace('%2B','_'),"link":OW%idd,"subject":subj,"from":frm,"on":on}
P8="AAMkADJhMDgxZWU2LTgyOWItNGQ1Yi04ODVlLWM2OWMzNjZiYmNjNwBGAAAAAABmwyNIACz2SpY5pr7g3vkZBwBCgVnAZCBUTa752dU%2BHcc2AAAAAAEMAABCgVnAZCBUTa752dU%2BHcc2AAJoyJ"
# Merge a BugHerd task another run added twice (bh-9174, both open): keep the first, fill its blanks from the second.
seen={};keep=[]
for t in s['tasks']:
  if t['id'] in seen and t['id'].startswith('bh-') and not t.get('done') and not seen[t['id']].get('done'):
    f=seen[t['id']]
    for k,v in t.items():
      if f.get(k) in (None,'',[]) and v not in (None,'',[]):f[k]=v
    continue
  seen.setdefault(t['id'],t);keep.append(t)
s['tasks']=keep;T={t['id']:t for t in s['tasks']}
NM=json.load(open(sys.argv[3])) if len(sys.argv)>3 else {}
WHO=NM.get('new','the new hire')
PX="AAMkADJhMDgxZWU2LTgyOWItNGQ1Yi04ODVlLWM2OWMzNjZiYmNjNwBGAAAAAABmwyNIACz2SpY5pr7g3vkZBwBCgVnAZCBUTa752dU%2BHcc2AAAAAAEMAABCgVnAZCBUTa752dU%2BHcc2AA"
TRI=OW%(PX+"KALMyiAAA%3D");PUL=OW%(PX+"KALMyhAAA%3D");REC=OW%(PX+"KALMyWAAA%3D")
archived={a['id'] for a in s.get('doneArchive',[])};new=[]
def add(t):
  if t['id'] not in T and t['id'] not in archived:s['tasks'].append(t);new.append(t['id'])
base=dict(group="inbox",done=False,draft=False,since=TODAY,source="triage "+TODAY,due=TODAY,link=TRI)
add(dict(base,id="in1222-1",title="Decide who owns the Barron installation instructions and tell Tory",note="Tory K. · email Barron Design & AZ Faux - Game Plan (Dec 21). Daniel says he doesn't. Ethan gave Ryan the instruction updates on Oct 9; nothing since. Your call.",since="2026-12-21",**{"from":"Tory K."}))
add(dict(base,id="in1222-2",title="OK Melissa's URL asks: TimberThane Elliptical and Arch Top, plus a Pro Series Hinge Kits URL",note="Melissa Conklin · email Shutter Catalog Section. Your call.",since="2026-12-21",**{"from":"Melissa Conklin"}))
add(dict(base,id="in1222-3",title="Give Baldomero the part number for 16ft primed (not on Barron)",note="Baldomero Moreno · Teams Dec 21. Your call: which SKU?",since="2026-12-21",**{"from":"Baldomero Moreno"}))
T={t['id']:t for t in s['tasks']}
def note(i,txt):
  t=T.get(i)
  if t and not t.get('done') and txt not in (t.get('note') or ''):t['note']=(t.get('note') or '')+' '+txt
note('pr1208-1',"Dec 21: AP sent the newest Bill Price Needs Review and asks which prices are good for today's payment; Daniel asked \"are we on this?\".")
if 'pr1208-1' in T and not T['pr1208-1'].get('done'):T['pr1208-1']['due']=TODAY
note('in1218-1',"Ethan replied Dec 17: the agreement included taking over their account; up to you and Daniel.")
note('in1217-1',"Dec 21: Sam told Tory no opportunity for now, but create a contact per dealer contact.")
for i in ('in1221-1','in1221-2','in1221-3','in1218-1','in1218-2','in1216-1','in1216-2','in1216-3','in1217-1','in1217-3','in1217-4','in1215-3','in1215-4','in1214-2','in1214-3','in1210-1','in1210-3','in1210-4','in1209-1','in1208-2','in1201-3','in1211-1','in1211-2','in1211-3','in1211-4'):
  t=T.get(i)
  if t and not t.get('done') and t.get('group')=='inbox':t['due']=TODAY
people=[{"name":"Daniel M.","taskIds":["pr1208-1","in1216-1","in1216-2","in1214-3","in1201-3","in1119-2","in1118-4"]},{"name":"Ethan S.","taskIds":["in1218-1","in1216-3","in1211-1","in1211-2","in1208-1","in1210-3","in1103-2"]},{"name":"Rob S.","taskIds":["in1210-4"]},{"name":"Tory K.","taskIds":["in1222-1","in1211-4","in1203-4"]},{"name":"Sam P.","taskIds":["in1217-1"]}]
for p in people:p['taskIds']=[i for i in p['taskIds'] if i in T and not T[i].get('done')]
fyi=["Ethan and Andrew say redirect the Local Pro page to adPRO; Tory says webdev will update it.",
 "Wall Motif kit components corrected by Selina; Emily withdrew her spreadsheet ask.",
 "AD category images: 17 missing; Andrew made gable-vent categories and is uploading images. You replied Mon.",
 "Tory sent NetSuite results for kits and item groups with lead-time issues.",
 "BugHerd #9176 new comment: \"Can we remove the style being no corbels?\"",
 "Daniel forwarded more applicant mails for sales; hiring is retired on the board.",
 "Drafts not sent: Merchant Center question (Ethan, Daniel, Tory), Higgsfield proposal, Wall Motif kit reply, cover photo. Ethan \"Barron design assets\" still has a [paste Canva link] gap.",
 "Closed since last digest: none verified."]
inbox={"found":True,"link":TRI,"subject":"Inbox triage — Tuesday, Dec 22","counts":{"people":1,"other":5,"waiting":0,"fyi":18,"low":62,"drafts":0},"people":people,
 "other":[i for i in ["in1222-2","in1222-3","in1208-2","in1221-1","in1221-2","in1221-3"] if i in T and not T[i].get("done")],
 "meetings":[],"recap":{"found":True,"subject":"Meeting recap — Monday, Dec 21","link":REC},"waiting":[],"fyi":fyi}
sites=[("AD",194,116547.65,-18),("Ekena",35,25139.49,43),("Millwork.com",15,3253.24,-75),("HomeOver",7,2729.67,-78)]
S=[{"name":n,"orders":o,"dollars":d,"pct":p} for n,o,d,p in sites]+[{"name":"FauxBeams","orders":3,"dollars":3444.30,"note":"$86 last wk"}]
WS=[("AD",194,116547.65),("Millwork.com",15,3253.24),("Ekena",35,25139.49),("HomeOver",7,2729.67),("FauxBeams",3,3444.30),("Other",0,0)]
pulse={"found":True,"link":PUL,"label":"Mon vs last Mon. Proxy from order confirmations; NetSuite is the source of truth.","orders":254,"dollars":round(sum(x['dollars'] for x in S),2),"ordersPrev":328,"dollarsPrev":184469,"ordersPct":-23,"dollarsPct":-18,"sites":S,
 "flags":["Down 18%; Millwork.com 15 orders vs 32 last week (check the store or confirmation emails). Ekena +43%.","Largest: $21,666 Serenity fiberglass pergolas (AD, older order #).","Largest: $7,082 Endura-Stone 16' FRP round columns (AD).","Largest: $6,581 TrueCraft PVC Saratoga gable brackets (Ekena).","8 confirmations for older orders ($27,813) may double count."],
 "week":{"found":True,"label":"Week to date","start":"2026-12-21","end":"2026-12-21","orders":sum(x[1] for x in WS),"dollars":round(sum(x[2] for x in WS),2),"cmpOrders":328,"cmpDollars":184469.41,"days":"1/1","partial":False,"sites":[{"name":n,"orders":o,"dollars":d} for n,o,d in WS]}}
s['suggestionsBuilt']=NOW;s.setdefault('cases',{})['refreshedAt']=NOW;s['bugherd']['refreshedAt']=NOW
def B(i,st,en,title,sub,**k):
  b={"id":"d1222-%d"%i,"start":st,"end":en,"title":title,"sub":sub,"done":False};b.update(k)
  b['taskIds']=[x for x in b.get('taskIds',[]) if x in T];return b
cs=[t for t in s['tasks'] if t['group']=='cases' and not t['done'] and ((t.get('case') or {}).get('assignedTo') in (None,'','Brody Simpson'))]
blocks=[
 B(1,"08:00","08:20","Check and respond to emails","Daily · 20 min. 1 new to-do (Tory: who owns Barron install instructions?), 5 other actions. Work them from the Inbox section.",links=[{"label":"Email: Inbox triage, Dec 22","href":TRI}]),
 B(2,"08:20","08:35","Review daily metrics & KPIs","Daily · 15 min. Mon $151,114, -18% vs last Mon. Millwork.com -75% (15 orders vs 32), Ekena +43%. Details in the Sales section."),
 B(3,"08:35","10:00","Holiday sale: set it up on all sites (starts Fri)","Today's week-plan focus. Reply to Lauren on her 4 shutter materials first, then set up the Christmas & New Year's sale on every site. Has to be live before Dec 24.",taskIds=["in1221-1"],top=True,links=[{"label":"Promotions tab","view":"promo"}]),
 B(4,"10:00","10:30","Andrew's Christmas Eve, AP's bill prices","Answer Andrew's Christmas Eve request (it's Thursday). Tell Accounts Payable which prices on the newest review list are good to pay.",taskIds=["in1221-3","pr1208-1"],top=True),
 B(5,"11:00","12:00","PPC Ad Review","Creative Lounge - Heath, with Lauren's team. Google sync and Power Hour are cancelled.",meeting=True),
 B(6,"13:00","13:45","Barron decisions","Merchant Center: Ethan says the agreement covered taking over theirs, your call with Daniel; your draft is unsent. Who owns the install instructions (Tory asks)? Baldomero's 16ft primed SKU. Ads account with Daniel (pushed 12 times: decide or drop).",taskIds=["in1218-1","in1222-1","in1222-3","in1201-3","bq1208-2"],top=True),
 B(7,"14:00","14:30","Andrew X Brody Weekly Sync","Teams. Tentative, not answered.",meeting=True),
 B(8,"14:30","15:00","Melissa: catalog sections","OK her URL asks (TimberThane Elliptical and Arch Top, Pro Series Hinge Kits) and comment on the Decorative Accent PDF.",taskIds=["in1222-2","in1221-2"]),
 B(9,"15:00","15:20","Cases","Daily · 20 min. %d open from search 16559; 2 new alerts Mon."%len(cs),taskIds=["in1208-2"]),
 B(10,"15:40","16:10","Quick replies","Send the cover-photo draft to Daniel, Sam's dealer form, Rob's January guess, KnowIt cards, Anna's touch-up kits, Dallas College, Asana.",taskIds=["in1216-1","in1217-1","in1210-4","in1214-3","in1215-3","in1215-4","in1218-2"]),
 B(11,"16:10","16:30","Wrap","Log what got done. Tomorrow: no meetings; G5 launches or re-date to January, Wainscot reply. Thu: L-10 11:00 (Christmas Eve)."),
]
for b in blocks:
  if b['id'] in ('d1222-1','d1222-2','d1222-5','d1222-7','d1222-11'):b['taskIds']=[]
used={b['id'] for d in s['days'].values() for b in d.get('blocks',[])}|{t['id'] for t in s['tasks']}
for b in blocks:assert b['id'] not in used,b['id']
s['today']=TODAY;s['days'][TODAY]={"blocks":blocks,"log":[],"inbox":inbox,"pulse":pulse};s['updated']=NOW
nj=json.dumps(s,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
open(sys.argv[2],'w').write(h[:m.start(1)]+nj+h[m.end(1):]);print('ok',new,len(cs),pulse['dollars'])
