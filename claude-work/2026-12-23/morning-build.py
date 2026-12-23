import json,re,sys
from datetime import datetime,timezone
h=open(sys.argv[1]).read();m=re.search(r'<script id="state" type="application/json">(.*?)</script>',h,re.S)
s=json.loads(m.group(1).replace('<\\/','</'))
for t in s['tasks']:t.setdefault('done',False)
T={t['id']:t for t in s['tasks']}
TODAY='2026-12-23';NOW=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')
if s['today']==TODAY and s['days'].get(TODAY,{}).get('blocks'):print('ALREADY');sys.exit(0)
OW="https://outlook.office365.com/owa/?ItemID=%s&exvsurl=1&viewmodel=ReadMessageItem"
def mail(idd,subj,frm,on):
  return {"uri":"mail:///messages/"+idd.replace('%2B','_'),"link":OW%idd,"subject":subj,"from":frm,"on":on}
P8="AAMkADJhMDgxZWU2LTgyOWItNGQ1Yi04ODVlLWM2OWMzNjZiYmNjNwBGAAAAAABmwyNIACz2SpY5pr7g3vkZBwBCgVnAZCBUTa752dU%2BHcc2AAAAAAEMAABCgVnAZCBUTa752dU%2BHcc2AAJoyJ"
NM=json.load(open(sys.argv[3])) if len(sys.argv)>3 else {}
WHO=NM.get('new','the new hire')
PX="AAMkADJhMDgxZWU2LTgyOWItNGQ1Yi04ODVlLWM2OWMzNjZiYmNjNwBGAAAAAABmwyNIACz2SpY5pr7g3vkZBwBCgVnAZCBUTa752dU%2BHcc2AAAAAAEMAABCgVnAZCBUTa752dU%2BHcc2AA"
TRI=OW%(PX+"KALM1BAAA%3D");PUL=OW%(PX+"KALM0%2FAAA%3D");REC=OW%(PX+"KALM0pAAA%3D")
archived={a['id'] for a in s.get('doneArchive',[])};new=[]
def add(t):
  if t['id'] not in T and t['id'] not in archived:s['tasks'].append(t);new.append(t['id'])
base=dict(group="inbox",done=False,draft=False,since=TODAY,source="triage "+TODAY,due=TODAY,link=TRI)
add(dict(base,id="in1223-1",title="Ask Ethan which vendor and items he means by \"fix the vendor pricing\"",note="Ethan S. · email Vendor pricing (Dec 22, 4:49pm). No detail given. Your call.",since="2026-12-22",**{"from":"Ethan S."}))
add(dict(base,id="in1223-2",title="Apply Ethan's AD navbar updates by section (Brackets & Corbels missing, and more)",note="Ethan S. · email RE: New AD navbar is live (Dec 22). You offered to make the changes; he also wants to chat about categorization.",since="2026-12-22",**{"from":"Ethan S."}))
add(dict(base,id="in1223-3",title="Approve or deny Cody's and Justin's SharePoint access to the AI workflows PDF",note="SharePoint · access requests for \"Building Workflows & Automations with AI.pdf\". Your AI training email to Kaylyn is also an unsent draft.",since="2026-12-22",**{"from":"SharePoint"}))
T={t['id']:t for t in s['tasks']}
def note(i,txt):
  t=T.get(i)
  if t and not t.get('done') and txt not in (t.get('note') or ''):t['note']=(t.get('note') or '')+' '+txt
note('in1222-1',"Triage says closed Dec 23: you replied Dec 22, 2:42pm that you're rebranding the guides (in Sent Items).")
note('in1218-1',"Triage says closed Dec 23: you replied Dec 22, 1:14pm that a new account is fine; Daniel will reach out (in Sent Items).")
note('pr1208-1',"Daniel Dec 22: just call them and have them email you a current price list. Hayden and Andrew say theirs are handled; Lauren can't update hers.")
note('in1221-1',"Tory confirmed Dec 22 the sale is ready on AD.")
for i in ('pr1208-1','in1221-1','in1221-2','in1221-3','in1222-2','in1222-3','in1218-2','in1216-1','in1216-2','in1216-3','in1217-1','in1217-3','in1217-4','in1215-3','in1215-4','in1214-2','in1214-3','in1210-1','in1210-3','in1210-4','in1209-1','in1208-2','in1201-3','in1211-1','in1211-2','in1211-3','in1211-4'):
  t=T.get(i)
  if t and not t.get('done') and t.get('group')=='inbox':t['due']=TODAY
people=[{"name":"Daniel M.","taskIds":["pr1208-1","in1216-1","in1216-2","in1214-3","in1201-3","in1119-2","in1118-4"]},{"name":"Ethan S.","taskIds":["in1223-1","in1223-2","in1216-3","in1211-1","in1211-2","in1208-1","in1210-3","in1103-2"]},{"name":"Rob S.","taskIds":["in1210-4"]},{"name":"Tory K.","taskIds":["in1211-4","in1203-4"]},{"name":"Sam P.","taskIds":["in1217-1"]}]
for p in people:p['taskIds']=[i for i in p['taskIds'] if i in T and not T[i].get('done')]
fyi=["Tory confirmed the Dec 25 sale is ready on AD.",
 "Lauren's Christmas Eve off is accepted; Andrew's request is still open. Tomorrow's L-10 may be thin.",
 "New AD navbar is live and cached daily; Tory is happy.",
 "Timberthane box beams: a 4th-side-unattached builder option is coming; each needs its own custom SKU.",
 "Daniel asked the old Barron agency to add you and Daniel to the Barron Merchant Center and SharePoint.",
 "Rob announced Division 16 (Paris, AR, 95,000 sq ft).",
 "Melissa's Decorative Accent categories are made; products loading.",
 "Closed since last digest: install instructions (you're rebranding the guides) and Merchant Center (new account is fine). Both in Sent Items."]
inbox={"found":True,"link":TRI,"subject":"Inbox triage — Wednesday, Dec 23","counts":{"people":2,"other":5,"waiting":0,"fyi":27,"low":105,"drafts":0},"people":people,
 "other":[i for i in ["in1223-3","in1208-2","in1222-2","in1221-1","in1221-3"] if i in T and not T[i].get("done")],
 "meetings":[],"recap":{"found":True,"subject":"Meeting recap — Tuesday, Dec 22","link":REC},"waiting":[],"fyi":fyi}
sites=[("AD",199,80169.83,-53),("Ekena",29,20965.82,-23),("Millwork.com",22,8739.30,-34),("HomeOver",5,989.90,-50)]
S=[{"name":n,"orders":o,"dollars":d,"pct":p} for n,o,d,p in sites]+[{"name":"FauxBeams","orders":2,"dollars":1684.20,"note":"$158 last wk"}]
WS=[("AD",393,196717.48),("Millwork.com",37,11992.54),("Ekena",64,46105.31),("HomeOver",12,3719.57),("FauxBeams",5,5128.50),("Other",0,0)]
pulse={"found":True,"link":PUL,"label":"Tue vs last Tue. Proxy from order confirmations; NetSuite is the source of truth.","orders":257,"dollars":round(sum(x['dollars'] for x in S),2),"ordersPrev":319,"dollarsPrev":214379,"ordersPct":-19,"dollarsPct":-47,"sites":S,
 "flags":["Down 47% (AD -53%); last Tue had big beam orders. Week to date -34%. Holiday week.","Largest: $11,035 Timberthane rough cedar beams (Ekena).","Largest: $4,894 Timberthane rustic smooth U-beams (AD).","Largest: $4,716 Endurathane Odessa leaf crown, 60 pcs (Millwork.com).","7 confirmations for older orders ($5,471) may double count."],
 "week":{"found":True,"label":"Week to date","start":"2026-12-21","end":"2026-12-22","orders":sum(x[1] for x in WS),"dollars":round(sum(x[2] for x in WS),2),"cmpOrders":647,"cmpDollars":398848.09,"days":"2/2","partial":False,"sites":[{"name":n,"orders":o,"dollars":d} for n,o,d in WS]}}
s['suggestionsBuilt']=NOW;s.setdefault('cases',{})['refreshedAt']=NOW;s['bugherd']['refreshedAt']=NOW
def B(i,st,en,title,sub,**k):
  b={"id":"d1223-%d"%i,"start":st,"end":en,"title":title,"sub":sub,"done":False};b.update(k)
  b['taskIds']=[x for x in b.get('taskIds',[]) if x in T];return b
cs=[t for t in s['tasks'] if t['group']=='cases' and not t['done'] and ((t.get('case') or {}).get('assignedTo') in (None,'','Brody Simpson'))]
blocks=[
 B(1,"08:00","08:20","Check and respond to emails","Daily · 20 min. 2 new to-dos from Ethan (vendor pricing, navbar), 5 other actions. No meetings today. Work them from the Inbox section.",links=[{"label":"Email: Inbox triage, Dec 23","href":TRI}]),
 B(2,"08:20","08:35","Review daily metrics & KPIs","Daily · 15 min. Tue $112,549, -47% vs last Tue (AD -53%). Week to date -34%. Holiday week. Details in the Sales section."),
 B(3,"08:35","09:15","Holiday sale: check every site (starts Fri)","Tory says it's ready on AD. Check Ekena, Millwork.com, HomeOver and FauxBeams, and reply to Lauren on her 4 shutter materials (she's off tomorrow).",taskIds=["in1221-1"],top=True,links=[{"label":"Promotions tab","view":"promo"}]),
 B(4,"09:15","09:35","Andrew's Christmas Eve (it's tomorrow), SharePoint requests","Answer Andrew today. Approve or deny Cody's and Justin's access to the AI workflows PDF.",taskIds=["in1221-3","in1223-3"],top=True),
 B(5,"09:35","11:00","G5 launches: launch or re-date to January","Pushed 8 times. Box Beams, White Oak, Quick Ship Real Wood and the Mantel pages. Launch what you can and re-date the rest.",taskIds=["g5q1-11","g5q1-12"],top=True),
 B(6,"11:15","12:00","Ethan: navbar updates and the Wainscot reply","Apply his AD navbar section updates (Brackets & Corbels missing from Interior and Exterior). Finish the half-written Wainscot reply.",taskIds=["in1223-2","in1216-3"]),
 B(7,"13:00","13:30","Bill prices and Ethan's vendor pricing","Daniel: call the vendors and have them email current price lists. Ask Ethan which vendor he meant.",taskIds=["pr1208-1","in1223-1"]),
 B(8,"13:30","13:50","Cases","Daily · 20 min. %d open from search 16559."%len(cs),taskIds=["in1208-2"]),
 B(9,"14:10","14:40","Melissa, Baldomero, Daniel's cover photo","OK Melissa's URL asks, give Baldomero the 16ft primed SKU, send the cover-photo draft to Daniel.",taskIds=["in1222-2","in1222-3","in1216-1"]),
 B(10,"15:00","15:30","Quick replies","Sam's dealer form, Rob's January guess, KnowIt cards, Melissa's Decorative Accent review, Anna, Dallas College, Asana.",taskIds=["in1217-1","in1210-4","in1214-3","in1221-2","in1215-3","in1215-4","in1218-2"]),
 B(11,"16:10","16:30","Wrap","Log what got done. Tomorrow (Christmas Eve): L-10 at 11:00, but Lauren is off and Andrew asked off; keep it or cancel. Fri: Christmas; AI Training and Team Leads are still on the calendar."),
]
for b in blocks:
  if b['id'] in ('d1223-1','d1223-2','d1223-11'):b['taskIds']=[]
used={b['id'] for d in s['days'].values() for b in d.get('blocks',[])}|{t['id'] for t in s['tasks']}
for b in blocks:assert b['id'] not in used,b['id']
s['today']=TODAY;s['days'][TODAY]={"blocks":blocks,"log":[],"inbox":inbox,"pulse":pulse};s['updated']=NOW
nj=json.dumps(s,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
open(sys.argv[2],'w').write(h[:m.start(1)]+nj+h[m.end(1):]);print('ok',new,len(cs),pulse['dollars'])
