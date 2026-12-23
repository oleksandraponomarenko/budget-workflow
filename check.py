from pathlib import Path
import csv,re,os
from collections import Counter
from xml.etree import ElementTree as ET
from openpyxl import load_workbook
os.chdir(Path(__file__).parent)
w=load_workbook('Beyond-the-Spreadsheet.xlsx',data_only=True)
def read(n):
    with open('data/'+n+'.csv') as f:return list(csv.DictReader(f))
for s in w:
    with open('data/'+s.title+'.csv') as f:
        assert list(csv.reader(f))==[[str(v) for v in row] for row in list(s.values)[2:]],s.title
L=read('Ledger')
P=read('Payments')
B=read('Budget')
assert len(L)==195 and len(B)==348 and len(set(r['Category'] for r in L))==20
assert len(P)==len(set(x['Payment'] for x in P))==178
assert {x['Payment'] for x in P}=={x['Payment'] for x in L}
for x in P:
    assert sum(int(r['Paid']) for r in L if r['Payment']==x['Payment'])==int(x['Posted'])==int(x['Allocated']) and int(x['Gap'])==0
for x in B:
    assert sum(int(r['Paid']) for r in L if r['Month']==x['Month'] and r['Line']==x['Line'])==int(x['Paid'])==int(x['Plan'])-int(x['Variance'])
for x in read('Views'):
    assert int(x['Paid'])==sum(int(r['Paid']) for r in L if r['Month']==x['Month'] and r[x['Dimension']]==x['Group'])
care,buffer,due=0,45,270
for row in read('Monthly'):
    m=row['Month']
    def total(k):return sum(int(r['Paid']) for r in L if r['Month']==m and r['Item']==k)
    care+=20-total('Clinic visit')
    buffer+=10-total('Repair')
    due-=total('Device payment')
    paid=sum(int(r['Posted']) for r in P if r['Month']==m)
    plan=sum(int(r['Plan']) for r in B if r['Month']==m)
    assert [int(v) for v in list(row.values())[1:]]==[plan,paid,plan-paid,20,total('Clinic visit'),care,10,total('Repair'),buffer,due]
E=read('Evidence')
for key in ['Feb-ZOO','Feb-36']:
    assert sum(r['Payment']==key for r in E)>1 and sum(r['Payment']==key for r in P)==1
assert sum(int(r['Paid']) for r in L if r['Visit']=='Feb-ICE')==52
assert sum(int(r['Paid']) for r in L if r['Payment']=='Feb-ZOO' and r['For']=='Pip')==58
for s in Path('assets').glob('*.svg'):ET.parse(s)
count=0
for p in Path('.').rglob('*.md'):
    for url in re.findall(r'\]\(([^)]+)\)',re.sub(r'^    .*$', '', p.read_text(), flags=re.M)):
        if not url.startswith('https://'):
            target = url.split('#', 1)[0]
            assert (p.parent / target if target else p).is_file(), url
            count+=1
f=load_workbook('Beyond-the-Spreadsheet.xlsx')
for s in f:
    for row in s:
        for c in row:
            if c.hyperlink:
                t,a=c.hyperlink.location.split('!')
                assert f[t][a].value is not None
            if c.data_type=='f':assert '#REF!' not in c.value
print('PASS',count,'relative links, 178 payments, 195 allocations, 348 comparisons, six closes')
