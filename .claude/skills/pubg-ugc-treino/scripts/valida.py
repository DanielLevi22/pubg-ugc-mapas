"""Confere campos, valores, itens e ligações do .pugc contra o catálogo do jogo. Esperado: erros []"""
from cena import *;import re,collections
L=lambda n:json.load(open(f'{S}/data/{n}.json',encoding='utf-8'))
D,EN,IT,RU,PR=map(L,('devices','enums','items','rules','profile'));err=[]
txt=json.dumps(IT);ids=set(re.findall(r'Item_[\w-]+_C',txt));en=json.dumps(EN)
def flat(v,p=''):
    if isinstance(v,dict) and set(v) in ({'itemId','itemCount'},{'objectId','deviceIndex'},{'x','y','z'}): yield p,v
    elif isinstance(v,dict):
        for k,x in v.items(): yield from flat(x,p+('.' if p else '')+k)
    elif isinstance(v,list):
        for x in v: yield from flat(x,p+'[]')
    else: yield p,v
def campo(f,v,onde):
    vp=f.get('validatorParam') or {};ty=f['type']
    if ty=='Enum':
        if f'"{v}"' not in en and '::'+str(v)+'"' not in en: err.append((onde,'enum',v))
        if vp.get('selectEnums') and v not in vp['selectEnums']: err.append((onde,'enum fora',v))
    elif ty=='Item':
        if v['itemId'] not in ids: err.append((onde,'item',v))
        if not vp.get('minNum',1)<=v['itemCount']<=vp.get('maxNum',9e9): err.append((onde,'qtd',v))
    elif ty in('Int','Float'):
        if isinstance(v,bool) or not vp.get('minValue',-9e9)<=v<=vp.get('maxValue',9e9): err.append((onde,'faixa',v))
    elif ty=='Vector':
        if any(not vp['minVector'][e]<=v[e]<=vp['maxVector'][e] for e in 'xyz'): err.append((onde,'vetor',v))
    elif ty=='Device':
        if v['objectId'] not in vp['availableDeviceObjectIdList'] or not any((o['objectId'],o['deviceIndex'])==(v['objectId'],v['deviceIndex']) for o in m['objects']): err.append((onde,'dispositivo',v))
    elif ty=='Bool' and not isinstance(v,bool): err.append((onde,'bool',v))
n=0
for o in m['objects']:
    k=str(o['objectId'])
    if k not in PR['objects']: err.append(('id',k))
    if o['deviceIndex']>0:
        F={f['path']:f for f in D[k]['fields']}
        for p,v in flat(json.loads(o['devicePropertyData'])):
            n+=1
            campo(F[p],v,(o['userDeviceName'],p)) if p in F else err.append((o['userDeviceName'],'campo?',p))
for g_ in ('roundRuleData','characterRuleData','gameRuleData','userSelectableData'):
    F={f['path']:f for f in RU[g_]}
    for p,v in m[g_].items():
        n+=1
        campo(F[p],v,(g_,p)) if p in F else err.append((g_,'campo?',p))
dev={(o['objectId'],o['deviceIndex']) for o in m['objects'] if o['deviceIndex']>0}
for e in m['deviceEventList']:
    for r,t in [(e['eventId'],'triggers')]+[(x,'actions') for x in e['relationEventId']]:
        d=r['deviceInstanceId'];n+=1
        if (d['objectId'],d['deviceIndex']) not in dev or r['eventName'] not in [a['name'] for a in D[str(d['objectId'])][t]]: err.append(('lig',r))
print('valores conferidos',n,'erros',err)
print("acoes por origem",collections.Counter({(e["eventId"]["deviceInstanceId"]["objectId"],e["eventId"]["deviceInstanceId"]["deviceIndex"]):len(e["relationEventId"]) for e in m["deviceEventList"]}).most_common(4),"itens sem gatilho",len({d for d in dev if d[0]==11}-{(r["deviceInstanceId"]["objectId"],r["deviceInstanceId"]["deviceIndex"]) for e in m["deviceEventList"] for r in e["relationEventId"]}))
print(collections.Counter(PR['objects'][str(o['objectId'])]['category'] if o['deviceIndex']<0 else 'disp' for o in m['objects']))
W={i for i in ids if i.startswith(('Item_Weapon','Item_Attach'))};us={v['itemId'] for o in m['objects'] if o['deviceIndex']>0 for p,v in flat(json.loads(o['devicePropertyData'])) if isinstance(v,dict) and 'itemId' in v}
print('NO CATALOGO E FORA DA MESA',sorted(W-us))
