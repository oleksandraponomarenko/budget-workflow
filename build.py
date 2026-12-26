from pathlib import Path
import os,csv,html
import xlsxwriter as xl
os.chdir(Path(__file__).parent)
months='Jan Feb Mar Apr May Jun'.split()
cases=[
('Food','What did the courier deliver?','A delivery label could mean dinner or a grocery run.','The owner confirms that the February order included a meal, a fee and a tip.','Split 39 into 32 + 5 + 2. Keep a separate grocery delivery under groceries.','March reduces the meal target to 26. Delivery charges remain visible.'),
('Travel','What did the ride make possible?','A taxi total conceals which trips were discretionary.','The owner identifies a trip to the vet and a commute.','Keep both fares in transport. Tag the clinic trip to the dog and the correct household.','The pet view now includes the fare. Adding that view to transport would count it twice.'),
('Home care','Did monthly consumption quadruple?','Two creams at 42 each exceed a monthly target of 20.','The owner explains that the purchase covers several months.','Record 84 in March. Separate products, salon visits and procedures.','April and May budgets for cream are zero. March to May averages 28 units.'),
('Aesthetics','Can the visit be funded?','A quote includes several optional services.','The owner selects a 90-unit option for June.','Compare the scope and units in the source register. Reserve 20 each month.','June draws 90 once. A balance of 30 carries forward.'),
('Pip','What might a Maltese need?','A routine groom and a possible clinical exam are different commitments.','The owner confirms a groom and keeps the clinical estimate conditional.','Track coat care, food and veterinary payments separately. Keep the possible procedure in scenarios.','A March exam is paid. There is no charge for the deferred procedure.'),
('Rio','Whose expense is this?','A transfer to a parent can support a person or pay a dog bill.','The owner identifies April reimbursement as a boxer’s veterinary visit.','Assign it to Rio in household B. Keep ordinary parental support separate.','The same payment appears in pet and household views, once in total spending.'),
('Family','Is a gift recurring support?','An extra transfer appears near a regular allowance.','The owner marks the extra amount as a birthday gift.','Preserve recipient, household and occasion in separate fields.','Keep the monthly allowance unchanged. Schedule the next gift separately.'),
('Skating','Did the lesson include ice?','One visit has two charges. Another has a single bundled price.','The owner confirms separate admission and coaching in February, and an inclusive class in March.','Link charges by visit. Keep the inclusive class intact.','February costs 14 + 38. March costs 35. June is a planned pause.'),
('Health','Will a refill recur next month?','A larger pharmacy payment could inflate the next plan.','The owner confirms a three-month supply.','Keep the purchase in its posting month. Track the refill window separately.','A January supply is followed by an April refill.'),
('Tools','Which subscription supports work?','A project tool and entertainment both recur.','The owner identifies a design tool tied to a short project.','Compare renewal dates and classify by purpose.','Pause the design tool after April while the other subscriptions continue.'),
('Debt','What is due this month?','The receipt shows the full device price and a separate instalment.','The owner confirms a six-payment schedule with no fees.','Track six payments of 45 against 270. Keep the receipt as evidence.','The remaining scheduled balance reaches zero in June.'),
('Reserves','What survives a surprise repair?','A repair arrives before a planned purchase.','The owner defers the purchase and authorizes a reserve draw.','Use 55 of the emergency reserve in April. Count the repair once.','The balance moves from 75 to 30 after the April contribution. Resume saving in May.')]
# Category, case number, beneficiary, household, channel, item, six posted values, optional targets.
items=[]
def add(g,k,item,values,plan=None,b='Owner',h='A',channel='Card'):
    def seq(v):return [v]*6 if isinstance(v,int) else v
    items.append([g,k,b,h,channel,item,seq(values),seq(values if plan is None else plan)])
add('Food',1,'Market groceries',[120,130,142,125,136,130],[125,125,140,140,135,135])
add('Food',1,'Delivered groceries',[45,51,34,42,48,39],45,channel='Courier')
add('Food',1,'Prepared meal',[24,32,26,19,27,25],[25,25,26,26,26,26],channel='Courier')
add('Food',1,'Delivery fee',5,channel='Courier')
add('Food',1,'Tip',2,channel='Courier')
add('Food',1,'Coffee',[9,14,12,11,9,12],12)
add('Food',1,'Restaurant',[0,22,0,24,0,28],[0,20,0,25,0,25])
add('Transport',2,'Commute taxi',[18,24,22,30,16,18],20)
add('Transport',2,'Vet taxi',[0,0,12,0,0,0],0,'Pip')
add('Transport',2,'Transit pass',16)
add('Home care',3,'Cream',[18,20,84,0,0,16],[20,20,20,0,0,20])
add('Home care',3,'Hair colour',[0,12,0,12,0,12])
add('Home care',3,'Hygiene',8)
add('Salon',3,'Manicure',[25,25,25,30,30,30])
add('Salon',3,'Pedicure',[0,0,20,0,0,20])
add('Salon',3,'Haircut',[0,24,0,0,24,0])
add('Aesthetics',4,'Clinic visit',[0,0,0,0,0,90])
for dog,k,h in [('Pip',5,'A'),('Rio',6,'B')]:
    def pet(item,v,p=None,ch='Card'):add('Pets',k,item,v,p,dog,h,ch)
    pet('Food',21 if k==5 else 46)
    pet('Prevention',[0,15,0,0,15,0])
    pet('Toys',[6,7,0,6,0,0] if k==5 else [6,0,0,6,0,0])
    if k==5:
        pet('Maltese grooming',[32,0,32,0,32,0])
        pet('Eye follow-up',[0,18,0,0,0,0])
        pet('Vet exam',[0,0,28,0,0,0],0)
        pet('Travel carrier',[0,0,0,0,38,0],[0,0,0,38,38,0])
    else:
        pet('Boxer vet visit',[0,0,0,41,0,0],0,'Reimbursement')
        pet('Nail care',[0,9,0,0,9,0])
        pet('Bedding',[0,0,0,0,0,19])
add('Family',7,'Parent support',85,b='Parent',h='B',channel='Transfer')
add('Family',7,'Study allowance',65,b='Adult child',h='C',channel='Transfer')
add('Gifts',7,'Birthday gift',[0,0,30,0,0,0],b='Adult child',h='C',channel='Transfer')
add('Gifts',7,'Holiday parcel',[0,0,0,0,0,18],b='Parent',h='B')
for name,v in [('Rink entry',[14,14,0,14,14,0]),('Private coach',[38,38,0,38,38,0]),('Group incl ice',[0,0,35,0,0,0]),('Blade sharpening',[0,8,0,0,0,0])]:add('Skating',8,name,v,[38,35,0,38,38,0] if name=='Private coach' else None)
add('Health',9,'Quarterly supply',[72,0,0,72,0,0])
add('Health',9,'Check-up',[0,0,18,0,0,0])
add('Health',9,'Dental care',[0,0,0,0,45,0])
add('Work tools',10,'Design software',[12,12,12,12,0,0])
add('Work tools',10,'AI workspace',19)
add('Leisure',10,'Streaming',7)
add('Leisure',10,'Books',[8,13,0,15,6,10],10)
add('Education',10,'Course',[0,0,0,0,60,0])
add('Writing',10,'Editorial review',[0,0,50,0,0,0])
add('Instalments',11,'Device payment',45)
add('Household',12,'Repair',[0,0,0,55,0,0],0)
add('Household',12,'Supplies',14)
add('Utilities',12,'Energy',[68,66,54,42,36,30],[70,70,60,50,40,35])
add('Utilities',12,'Internet',11)
add('Legal',12,'Document fees',[0,0,25,0,0,0])
add('Clothing',12,'Shoes',[0,32,0,0,0,0])
add('Giving',7,'Donation',5)
add("Pets",5,"Winter jacket",[0,24,0,0,0,0],[0,20,0,0,0,0],"Pip",channel="Zoo")
add("Pets",5,"Treats",[0,6,0,0,0,0],0,"Pip",channel="Zoo")
add("Pets",6,"Treats",[0,8,0,0,0,0],0,"Rio","B","Zoo")
ledger=[];payments={};plans=[];review=[];views=[]
for i,m in enumerate(months):
    for j,(g,k,b,h,ch,item,v,p) in enumerate(items,1):
        code=f'L{j:02}'
        plans.append([m,code,g,item,b,p[i],v[i],p[i]-v[i],k])
        if not v[i]:continue
        for part in ([42,42] if item=='Cream' and i==2 else [v[i]]):
            pid=m+('-03' if j in (3,4,5) else f'-{j:02}')
            if item=='Cream' and i==2:pid+='b' if pid+'a' in payments else 'a'
            if i==1 and g=="Pets" and item in ("Food","Winter jacket","Toys","Treats"):
                pid="Feb-ZOO"; ch="Zoo"
            visit=m+'-ICE' if g=='Skating' and item!='Blade sharpening' else pid
            day=10 if j%3==0 else 20 if j%3==1 else 28
            if j in (3,4,5) or visit.endswith("ICE"):day=10
            if pid=="Feb-ZOO":day=20
            if item=="Private coach":ch="Transfer"
            if pid.endswith('b'):day=28
            if pid=="Mar-11a":day=10
            payments.setdefault(pid,[m,day,pid,ch,0])[4]+=part
            ledger.append([m,pid,visit,code,g,item,b,h,part,k])
    current=[r for r in plans if r[0]==m]
    tot=sum(r[5] for r in current);paid=sum(r[6] for r in current)
    review.append([m,tot,paid,tot-paid,20,90 if i==5 else 0,20*(i+1)-(90 if i==5 else 0),10,55 if i==3 else 0,45+10*(i+1)-(55 if i>=3 else 0),270-45*(i+1)])
    for dim,col,keys in [('Home',7,'ABC'),('For',6,['Owner','Parent','Adult child','Pip','Rio'])]:
        for key in keys:views.append([m,dim,key,sum(r[8] for r in ledger if r[0]==m and r[col]==key)])
print(len(items),len(ledger),len(payments),review)

evidence=[
['Feb-ZOO','20 Feb','Capture B','112 posted','Which dog received each item?','Hold allocation until the owner responds'],
['Feb-ZOO','20 Feb','Receipt','6 lines','Who received the two food bags?','Receipt prices establish the split'],
['Feb-ZOO','20 Feb','Voice','Pip and Rio','Small bag, coat, toy and 6 in treats for Pip. Rest for Rio.','Pip 58 + Rio 54 = 112'],
['Feb-ZOO','28 Feb','Capture C','112 repeated','Same date, reference and amount','Overlap excluded. One payment remains.'],
['Feb-36','09 Feb','Plan','About 35','Private lesson expected','No posting yet'],
['Feb-36','10 Feb','Voice','38 paid','I paid the coach. The ticket was separate.','User reported. Await bank match.'],
['Feb-36','10 Feb','Capture A','38 posted','Match to voice report','Confirm once. Plan less paid = -3.'],
['Feb-35','10 Feb','Capture A','14 posted','Separate entry ticket','Same visit. Total paid 52.'],
['Feb-03','10 Feb','Voice + receipt','39 posted','Dinner, fee and tip','Allocate 32 + 5 + 2'],
['Mar-11a','10 Mar','Voice','42 posted','Cream for several months','Compare with Mar-11b before forecasting']]
# Fictional evidence, with activity dates inside one simulated year.
scenarios=[['Pip','Routine','Groom','Planned','32','Track separately from clinical care'],['Pip','Concern','Exam','Paid in March','28','Same exam as the ledger entry'],['Pip','Exam','Further tests','Conditional','40–75','Only if recommended'],['Pip','Exam','Monitor','Alternative','Unknown','No automatic posting'],['Pip','Elective','Procedure','Deferred','180','Revisit timing with clinician'],['Rio','Routine','Prevention','Planned','15','Household B'],['Rio','Concern','Visit','Paid in April','41','Owner reimburses parent once'],['Rio','Visit','Follow-up','Conditional','Unknown','Confirm quote before budgeting']]
book=xl.Workbook('Beyond-the-Spreadsheet.xlsx')
def style(bg,fg,bold=False):
    return book.add_format(dict(bg_color=bg,font_color=fg,bold=bold,align='left',valign='vcenter',text_wrap=True,indent=1))
top=style('#16364A','white',True);hdr=style('#116B68','white',True)
tints=[style(c,'#143448') for c in ['#EAF4F2','#F6F8FA','#FFF1D9']]
def sheet(name,label,heads,rows,widths,fx={},links={},height=23):
    s=book.add_worksheet(name);s.hide_gridlines(2);s.freeze_panes(3,1)
    s.merge_range(0,0,0,len(heads)-1,label,top);s.set_row(0,32)
    s.write_url(1,0,'internal:Start!A1',string='Contents')
    s.merge_range(1,1,1,len(heads)-1,'SYNTHETIC   /   Owner pays. Agent reconciles supplied records and helps plan.',tints[0]);s.set_row(1,31)
    for j,v in enumerate(widths):s.set_column(j,j,v)
    s.write_row(2,0,heads,hdr);s.set_row(2,33)
    for n,row in enumerate(rows,4):
        s.set_row(n-1,height)
        for j,x in enumerate(row):
            if j in fx:s.write_formula(n-1,j,'='+fx[j](n,row),tints[n%2],x)
            elif j in links:s.write_url(n-1,j,'internal:'+links[j](x),string=str(x))
            else:s.write(n-1,j,x,tints[2 if (name,j) in [('Budget',5),('Ledger',8)] else n%2])
    if name!='Start':s.autofilter(2,0,len(rows)+2,len(heads)-1)
    with open('data/'+name+'.csv','w',newline='',encoding='utf8') as f:
        csv.writer(f).writerows([heads]+rows)
sheet('Start','Beyond the Spreadsheet   /   Workbook guide',['Open','How to read','Boundary'],[
['Monthly','January to June. Positive variance means under plan.','Demo units. Opening reserves 0 and 45. Device balance 270.'],
['Evidence','Follow a screenshot, receipt and spoken clarification.','Illustrative dialogue. No audio or bank access.'],
['Payments','One row per posted debit. Gaps should equal zero.','Payment total is an independent control.'],
['Ledger','Filter payment ID Feb-ZOO or visit Feb-ICE.','Owner paid all rows. Amber amounts are inputs.'],
['Budget','One row per month and line. Filter by case.','Amber targets are inputs. Paid follows Ledger.'],
['Views','Review by household or beneficiary.','Each view covers the same money. Never add the views.'],
['Options','Follow clinical branches and alternative costs.','Conditional estimates stay outside actuals.'],
['Cases','Compare owner decisions with agent work.','Read the companion Markdown files for details.']], [20,53,54],links={0:lambda x:x+'!A1'},height=46)
def sumif(tab,c,n,ref,v):return f'SUMIF({tab}!${c}$4:${c}${n+3},{ref},{tab}!${v}$4:${v}${n+3})'
def match(n,col,ref):return f'SUMIFS(Ledger!I$4:I$198,Ledger!A$4:A$198,A{n},Ledger!{col}$4:{col}$198,{ref}{n})'
sheet('Monthly','01   /   Rolling plan and two independent reserves',['Month','Plan','Paid','Variance','Care in','Care used','Care close','Buffer in','Repair','Buffer close','Device due'],review,[16]+[14]*10,{
1:lambda n,r:sumif('Budget','A',330,'A'+str(n),'F'),2:lambda n,r:sumif('Ledger','A',195,'A'+str(n),'I'),3:lambda n,r:f'B{n}-C{n}',5:lambda n,r:match(n,'D','').replace(f',{n})',',"L17")'),6:lambda n,r:('0' if n==4 else f'G{n-1}')+f'+E{n}-F{n}',8:lambda n,r:match(n,'D','').replace(f',{n})',',"L49")'),9:lambda n,r:('45' if n==4 else f'J{n-1}')+f'+H{n}-I{n}',10:lambda n,r:('270' if n==4 else f'K{n-1}')+'-'+match(n,'D','').replace(f',{n})',',"L48")')})
pay=list(payments.values())
dest=lambda x:'Payments!A'+str(list(payments).index(x)+4)
case={9:lambda x:'Cases!A'+str(x+3)}
sheet('Evidence','02   /   How evidence changes the record',['Payment','When','Source','Observed','Clarification','Action'],evidence,[17,14,21,21,46,40],links={0:dest},height=53)
sheet('Payments','03   /   Independent statement control',['Month','Day','Payment','Channel','Posted','Allocated','Gap'],[x+[x[4],0] for x in pay],[16,11,19,23,15,16,13],{5:lambda n,r:sumif('Ledger','B',195,f'C{n}','I'),6:lambda n,r:f'E{n}-F{n}'})
sheet('Ledger','04   /   Expense allocations',['Month','Payment','Visit','Line','Category','Item','For','Home','Paid','Case'],ledger,[16,16,16,10,18,24,16,10,12,10],links={1:dest,**case})
sheet('Budget','05   /   Approved targets and reconciled expenses',['Month','Line','Category','Item','For','Plan','Paid','Variance','Case'],plans,[16,10,19,26,17,12,12,13,10],{6:lambda n,r:match(n,'D','B'),7:lambda n,r:f'F{n}-G{n}'},{8:case[9]})
sheet('Views','06   /   Two ways to group the same payments',['Month','Dimension','Group','Paid'],views,[17,24,23,22],{3:lambda n,r:match(n,'H' if r[1]=='Home' else 'G','C')})
sheet('Options','07   /   Alternative paths, never sum all branches',['Dog','From','Option','Status','Units','Rule'],scenarios,[16,18,20,20,14,42],height=40)
sheet('Cases','08   /   Decision index',['ID','Topic','Question','Owner input','Agent action','Follow-through'],[[i,c[0],c[1],*c[3:]] for i,c in enumerate(cases,1)],[16,18,32,35,39,35],height=92)
book.close()
print([(i+1,x[5]) for i,x in enumerate(items) if x[5] in ['Repair','Device payment','Clinic visit']])
def link(i):return f'cases/{i:02}.md'
for i,(name,q,signal,owner,agent,nextstep) in enumerate(cases,1):
    lines=[r for r in ledger if r[-1]==i]
    table='\n'.join('| '+' | '.join(str(r[j]) for j in [1,2,5,6,7,8])+' |' for r in lines)
    Path(link(i)).write_text(f"""[Overview](../README.md) · [All payments](../data/Payments.csv) · [Next case]({i%12+1:02}.md)

# {i:02} / {name} — {q}

*Fictional example · The owner makes every purchase and payment.*

**Signal** — {signal}

**Owner direction** — {owner}

**Agent work** — {agent}

**Next review** — {nextstep}

## Related allocations across six months

Rows below cover the whole case. Shared IDs identify parts of a single payment. Check the [plan](../data/Budget.csv) and [evidence](../data/Evidence.csv) for context.

| Payment | Visit | Item | For | Home | Units |
|---|---|---|---|---|---:|
{table}
""")
def table(headers,rows):
    return '<table><thead><tr>'+''.join('<th>'+x+'</th>' for x in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+str(x)+'</td>' for x in row)+'</tr>' for row in rows)+'</tbody></table>'
css="""*{box-sizing:border-box}body{margin:0;background:#f7f5ed;color:#142f40;font:18px/1.45 Arial}main{max-width:1160px;margin:auto}section{padding:42px;background:#f7f5ed;border-bottom:1px solid #bdcacb}small{font:bold 14px Arial;letter-spacing:2px;color:#126660}h1{font:normal 43px Georgia;margin:14px 0 22px}h2{font-size:20px;margin:0 0 12px}article{background:white;border:1px solid #d1dad8;border-radius:16px;padding:22px}aside{background:#15394a;color:white;padding:22px;border-radius:16px}b{color:#ab4a20}i{font:normal 42px Georgia;color:#fed48b}p{margin:14px 0}.grid{display:grid;grid-template-columns:1fr 1.45fr;gap:20px}table{width:100%;border-collapse:collapse;text-align:left;background:white;font-size:16px}td,th{padding:10px;border-bottom:1px solid #d7dfdb}th{background:#196863;color:white}tr:nth-child(even){background:#ebf3ef}footer{margin-top:20px;font-size:15px;color:#36605d}a{color:#10655b}details{padding:14px;background:white;margin:8px 0}.pet{white-space:nowrap}.pet svg{vertical-align:middle}summary{cursor:pointer;font-weight:bold}@media(max-width:700px){section{padding:16px;overflow:auto}.grid{display:block}h1{font-size:31px}td,th{padding:6px;font-size:14px}}"""
# Keep the two portraits inline so both outputs work offline.
# Pip uses the original Emily in Frame artwork from The Maltese Index.
portraits = {
    'Pip': '<circle cx="90" cy="90" r="80" fill="#ad586c"/><g fill="#f5ddbf"><ellipse cx="38" cy="98" rx="23" ry="48" transform="rotate(12 38 98)"/><ellipse cx="142" cy="98" rx="23" ry="48" transform="rotate(-12 142 98)"/></g><path fill="#fff9ec" d="M38 99Q22 61 60 49Q53 28 82 34Q97 14 112 40Q159 49 143 101Q160 131 129 132Q117 155 89 143Q61 155 50 135Q19 132 38 99"/><g fill="#382539"><circle cx="64" cy="87" r="9"/><circle cx="116" cy="87" r="9"/><path d="M78 105Q90 99 102 105Q102 116 90 118Q78 116 78 105"/></g><g fill="white"><circle cx="61" cy="84" r="3"/><circle cx="113" cy="84" r="3"/></g><path d="M78 121Q90 147 102 121" fill="#df8192"/><path d="M72 120Q80 128 90 117Q100 128 108 120" fill="none" stroke="#382539" stroke-width="2"/><path d="M90 47Q58 19 61 53Q62 66 90 50Q120 67 119 43Q118 23 90 47" fill="#cd355c"/><circle cx="90" cy="48" r="7" fill="#f88d9a"/>',
    'Rio': '<circle cx="90" cy="90" r="80" fill="#b5d3c8"/><path fill="#b7703e" d="M34 77Q27 24 90 28Q153 24 146 77L141 116Q136 146 90 149Q44 146 39 116Z"/><path fill="#603f34" d="M54 38Q28 29 18 64L27 109Q39 114 46 79ZM126 38Q152 29 162 64L153 109Q141 114 134 79Z"/><path fill="#fff2d9" d="M81 29Q90 27 99 29L96 65L109 105H71L84 65Z"/><path fill="none" stroke="#89512e" stroke-width="4" stroke-linecap="round" d="M53 69Q61 61 72 68M108 68Q119 61 127 69"/><path fill="#fff2d9" d="M57 130Q61 155 90 155Q119 155 123 130Z"/><path fill="#503839" d="M90 94C44 72 30 144 64 144Q81 145 90 136Q99 145 116 144C150 144 136 72 90 94Z"/><g fill="#271e26"><circle cx="62" cy="84" r="10"/><circle cx="118" cy="84" r="10"/><path d="M70 101Q90 94 110 101Q110 117 90 120Q70 117 70 101"/></g><g fill="white"><circle cx="59" cy="81" r="3"/><circle cx="115" cy="81" r="3"/></g><path d="M90 115V125Q80 134 69 130M90 125Q100 134 111 130" fill="none" stroke="#271e26" stroke-width="4" stroke-linecap="round"/>'
}

def portrait(dog, size, position=''):
    return (f'<svg {position} width="{size}" height="{size}" viewBox="0 0 180 180" '
            f'aria-hidden="true">{portraits[dog]}</svg>')

pages=[]
def page(key,num,title,body):
    pages.append(f'<section id="{key}"><small>BEYOND THE SPREADSHEET　 /　 {num}　 •　 SYNTHETIC EXAMPLE</small><h1>{title}</h1>{body}<footer>Owner only — purchases, orders and payments　 /　 Agent — reconciliation, research and planning</footer></section>')
z=[r for r in ledger if r[1]=='Feb-ZOO']
page('zoo','01','One payment. Two dogs. Six allocations.',"""<div class="grid"><div><aside>STATEMENT MOCKUP　 /　 20 FEB<br><i>Zoo　−112</i><br>Reference　Feb-ZOO　·　Posted</aside><article><h2>Agent · Which dog gets which bag?</h2><b>Owner · Spoken clarification</b><p>The small bag, coat, toy and six units of treats are for Pip. The rest goes to Rio at my mother’s home.</p>Illustrative paraphrase</article></div><article>"""+table(['Item','For','Home','Paid'],[[r[5],r[6],r[7],r[8]] for r in z])+"""<p><b><span class="pet">"""+portrait("Pip",38)+""" Pip 58</span> + <span class="pet">"""+portrait("Rio",38)+""" Rio 54</span> = 112</b></p>Difference 0　·　One repeated capture excluded</article></div>""")
page('ice','02','One visit can leave two payment records.',"""<div class="grid"><aside>FEBRUARY　 /　 VISIT FEB-ICE<br><i>52 units</i><p>14 for entry + 38 for coaching</p>The 8-unit blade service is separate. February skating totals 60.</aside><article><b>Owner · Spoken clarification</b><p>I paid the coach 38. The ticket was separate.</p><b>Agent · Match the report</b><p>Replace the estimate of 35 with a confirmed payment of 38 in actuals. Keep 35 in the original plan.</p></article></div><p></p>"""+table(['Reference','Scope','Plan','Paid','Plan less paid'],[['Feb-35','Entry',14,14,0],['Feb-36','Coach',35,38,'−3'],['Mar-37','Group class including ice',35,35,0]]))
page('months','03','What changed after each close?',table(['Month','Plan','Paid','Variance','Care fund','Buffer','Device due'],[[r[i] for i in [0,1,2,3,6,9,10]] for r in review])+"""<p>March closed 81 over plan. The owner confirmed a multi-month supply of cream. April and May opened with zero planned for cream.</p><aside>June care fund　 /　 100 opening + 20 saved − 90 used = 30 remaining</aside>""")
page('tree','04','Follow the money across households.',"""<aside>ONE PAYER　 /　 The owner pays for all three households represented here.</aside><p></p><div class="grid"><article><h2>A　/　Owner’s home</h2><b>Pip　·　Maltese</b><p>Food → small bag + treats<br>Coat → grooming + winter jacket<br>Health → eye review + exam<br>Travel → carrier + clinic taxi</p></article><article><h2>B　/　Mother’s home</h2><b>Rio　·　Boxer</b><p>Food → large bag + treats<br>Care → nail care + bedding<br>Health → prevention + vet reimbursement</p><b>Mother</b>　Monthly support + holiday parcel</article></div><p></p><article><b>C　/　Adult child’s home</b>　Study allowance + birthday gift</article><p>Count each expense once. Household, beneficiary and purpose are three views of the same ledger.</p>""")
page('flow','05','A spoken answer changes the next plan.',"""<div class="grid"><article><b>01　OWNER</b><h2>Set the target and make purchases</h2>Keep estimates separate from payments. Share selected screenshots and receipts.</article><article><b>02　AGENT</b><h2>Compare evidence with the plan</h2>Match overlaps. Flag unclear recipients, visits and bundles. Ask one precise question.</article><article><b>03　OWNER</b><h2>Explain by voice or text</h2>Confirm the purpose, correct a guess or leave the payment unresolved.</article><article><b>04　AGENT</b><h2>Reconcile and show the change</h2>Match the report to a posting. Check splits. Compare approved plan with paid amounts.</article></div><p></p><aside>05　OWNER REVIEW　 /　 Approve the next plan or return to step 02 with a correction.</aside>""")
catalog=''
for g in dict.fromkeys(x[0] for x in items):
    catalog+='<details><summary>'+g+'</summary>'+table(['Line','Item','For','Jan','Feb','Mar','Apr','May','Jun'],[[f'L{i:02}',x[5],x[2],*x[6]] for i,x in enumerate(items,1) if x[0]==g])+'</details>'
Path('Field-guide.html').write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Beyond the Spreadsheet</title><style>'+css+'</style><main>'+''.join(pages)+'<section><h1>20 categories · 58 lines</h1>Expand a category to see synthetic paid amounts.'+catalog+'</section><section><h1>12 decisions</h1>'+''.join(f'<details><summary>{c[1]}</summary><p>{c[2]}</p><b>Owner</b> {c[3]}<p><b>Agent</b> {c[4]}</p>{c[5]}</details>' for c in cases)+'</section></main></html>')
Path('docs/index.md').write_text('# Decision cards\n\n[Overview](../README.md)\n\n'+'\n'.join(f'{i}. [{c[0]} — {c[1]}](../{link(i)})' for i,c in enumerate(cases,1)))

def graphic(name,title,lines):
    height=172+len(lines)*65
    svg=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 {height}" width="1120" height="{height}" font-family="Arial, sans-serif"><rect width="1120" height="{height}" fill="#f5f4eb"/>']
    def label(x,y,t,size=21,color='#15394a'):
        svg.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}">{html.escape(str(t))}</text>')
    label(34,38,'BEYOND THE SPREADSHEET    /    SYNTHETIC DEMONSTRATION',16,'#18635e')
    label(34,88,title,35)
    for i,(key,a,b) in enumerate(lines):
        y=114+i*65
        svg.append(f'<rect x="32" y="{y}" width="1056" height="60" fill="white"/><rect x="32" y="{y}" width="227" height="60" fill="{["#15394a","#126961"][i%2]}"/>')
        dog = key.split(' ', 1)[0] if name == 'zoo' else None
        if dog in portraits:
            svg.append(portrait(dog, 48, f'x="42" y="{y+6}"'))
        label(98 if dog in portraits else 48,y+38,key,20,'white')
        label(279,y+38,a,20);label(772,y+38,b,19,'#934220')
    label(34,height-22,'OWNER   /   Orders and pays                                    AGENT   /   Reviews supplied evidence and helps plan',16)
    Path('assets/'+name+'.svg').write_text(''.join(svg)+'</svg>')
graphic('zoo','One debit. Two dogs. Six items.',[
('20 FEB   /   MOCK','Zoo     •     Debit 112     •     Posted','Ref. Feb-ZOO'),
('Owner by voice','Small bag, coat, toy and treats for Pip.','The rest goes to Rio.'),
('Pip    /    Home A','Food 21   +   coat 24   +   toy 7   +   treats 6','58 units'),
('Rio    /    Home B','Food 46   +   treats 8','54 units'),
('28 FEB   /   REPEAT','Same reference on the next capture','No new debit'),
('Reconciled','58 + 54 = 112','Difference   0')])
graphic('ice','One visit. Two independent payments.',[
('09 FEB    /    Plan','Coach estimate 35   +   admission 14','49 planned'),
('10 FEB    /    Voice','Owner reports 38 paid to the coach','Pending confirmation'),
('Capture A','Feb-36   •   38 posted to coach','Match existing report'),
('Capture A','Feb-35   •   14 for admission','Separate payment'),
('Visit Feb-ICE','52 paid   /   49 planned','3 over plan'),
('Outside visit','Blade sharpening 8','February total   60'),
('March exception','Group lesson includes ice time','35 paid once')])
graphic('tree','One payer across three households',[
('A    /    Owner','Food, home care, salon, health, skating','Work, bills, device'),
('A    /    Pip','Maltese grooming, coat, treats, food','Exam, eyes, carrier, taxi'),
('B    /    Mother','Monthly support','Holiday parcel'),
('B    /    Rio','Boxer food, treats, toys, bedding','Vet, prevention, nail care'),
('C    /    Adult child','Study allowance','Birthday gift')])
graphic('months','Six closes, each with a decision',[(r[0]+'    /    '+str(r[3])+' variance',f'Plan {r[1]}     Paid {r[2]}     Care fund {r[6]}',d) for r,d in zip(review,['Review café costs','Revise meal plan','Check stock','Delay carrier','Plan June clinic visit','Carry 30 forward'])])
graphic('flow','Who makes the decision?',[
('01     Owner','Sets priorities, shops and pays','Controls all accounts'),
('02     Agent','Matches supplied screenshots to the plan','Flags an unclear payee'),
('03     Owner','Explains purpose by voice or text','Confirms or corrects'),
('04     Agent','Updates records and checks the split','Shows variance'),
('05     Owner','Reviews the result and next plan','Approve or revisit 02')])

with open('docs/categories.md','w') as f:
    print('# Twenty categories and 58 budget lines\n\n[Overview](../README.md) · [All plans](../data/Budget.csv)\n\nEach line ID has its own target. Delivery is also a channel. A courier can carry groceries or a prepared meal.\n',file=f)
    groups=list(dict.fromkeys(x[0] for x in items))
    for start in range(0,20,4):
        print('```mermaid\nflowchart TD',file=f)
        for i,g in enumerate(groups[start:start+4],start):
            print(f' R["Owner budget"] --> G{i}["{g}"]',file=f)
            leaves=[f'L{j:02} {x[5]}'+(' / '+x[2] if x[2]!='Owner' else '') for j,x in enumerate(items,1) if x[0]==g]
            prev=f'G{i}'
            for t in range(0,len(leaves),2):
                node=f'B{i}x{t}'
                print(f' G{i} --- {node}["{" · ".join(leaves[t:t+2])}"]',file=f)
                prev=node
        print('```\n',file=f)
guide=Path('Field-guide.html')
comparison=[list(map(str.strip,l.strip('|').split('|'))) for l in Path('README.md').read_text().split('## 1.')[1].split('## 2.')[0].splitlines() if l.startswith('|')]
intro="""<section><small>FIELD GUIDE   /   REVIEW DRAFT</small><h1>Beyond the Spreadsheet</h1><p>The owner alone shops, orders and pays. The assistant has no access to banking, checkout or payment execution. It can summarize supplied evidence, research and help plan.</p><a href="#zoo">One debit</a> · <a href="#ice">Voice evidence</a> · <a href="#tree">Households</a> · <a href="#compare">Excel comparison</a> · <a href="#lines">All categories</a></section>"""
guide.write_text(guide.read_text().replace('<main>','<main>'+intro).replace('<section><h1>20 categories','<section id="compare"><h1>Spreadsheet and assistant</h1>'+table(comparison[0],comparison[2:])+'</section><section id="lines"><h1>20 categories'))
