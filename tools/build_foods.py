import json,re,sys
src_dir,out=sys.argv[1],sys.argv[2]
NUM={'203':'p','205':'c','204':'f','291':'fib','208':'k'}
FR={'½':.5,'¼':.25,'¾':.75,'⅓':1/3,'⅔':2/3}
def nuts(a):
    n={}
    for x in a['foodNutrients']:
        num=x['nutrient'].get('number');unit=x['nutrient'].get('unitName','')
        if num in NUM and x.get('amount') is not None:
            if num=='208' and unit.lower()!='kcal':continue
            n[NUM[num]]=round(float(x['amount']),2)
    return n
def lead(s):
    s=s.strip();m=re.match(r'^(\d+)\s+(\d+)/(\d+)\s+(.*)$',s)
    if m:return int(m[1])+int(m[2])/int(m[3]),m[4]
    m=re.match(r'^(\d+)/(\d+)\s+(.*)$',s)
    if m:return int(m[1])/int(m[2]),m[3]
    m=re.match(r'^(\d*\.?\d+)\s+(.*)$',s)
    if m:return float(m[1]),m[2]
    return 1.0,s
rows=[]
def add(name,src,a,ports):
    n=nuts(a)
    if not all(k in n for k in('p','c','f')):return
    seen=set();P=[]
    for lab,g in ports:
        lab=re.sub(r'\s+',' ',lab).strip(' ,')
        if not lab or not g or g<=0:continue
        if lab.lower()=='quantity not specified':lab='typical serving'
        key=lab.lower()
        if key in seen:continue
        seen.add(key);P.append([lab[:48],round(g,1)])
    rows.append([name,src,n['p'],n['c'],n['f'],n.get('fib',0),n.get('k'),P[:8]])
sv=json.load(open(src_dir+'/surveyDownload.json'))['SurveyFoods']
for a in sv:
    ports=[]
    for p in a.get('foodPortions',[]):
        q,lab=lead(p.get('portionDescription') or '')
        if q>0:ports.append((lab,p['gramWeight']/q))
    add(a['description'],'F',a,ports)
sr=json.load(open(src_dir+'/FoodData_Central_sr_legacy_food_json_2018-04.json'))['SRLegacyFoods']
for a in sr:
    ports=[]
    for p in a.get('foodPortions',[]):
        amt=p.get('amount') or 1;mod=p.get('modifier') or (p.get('measureUnit') or {}).get('name') or ''
        if mod=='undetermined':mod=''
        if mod and amt>0:ports.append((mod,p['gramWeight']/amt))
    add(a['description'],'S',a,ports)
json.dump({'v':1,'source':'USDA FoodData Central: FNDDS 2021-2023 (survey foods, Oct 2024) and SR Legacy (Apr 2018). Values per 100 g.','f':rows},open(out,'w'),separators=(',',':'),ensure_ascii=False)
print(len(rows),'foods')
