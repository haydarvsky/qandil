#!/usr/bin/env python3
# يبني data.js للموقع من شرح-القراءة/lantern.js، ويحوّل الخطوط إلى woff2. python3 build.py
import json,re,os
ME=os.path.dirname(os.path.abspath(__file__));SRC=os.path.join(ME,'..','شرح-القراءة','lantern.js')
s=open(SRC,encoding='utf-8').read();d=json.loads(s[s.index('{'):s.rindex('}')+1])
r2=lambda t:re.sub(r'-?\d+\.\d{3,}',lambda m:('%.2f'%float(m.group())).rstrip('0').rstrip('.'),t)
clean=lambda t:re.sub(r'ـ+(?!\.)','',t)
META={'q1':dict(title='اللوحة الأولى',split=6,tok=['أبا','حسنٍ','و','مثلك','من','ينادى','لكشف','الضرّ','و','الهول','الشديدِ']),
      'q2':dict(title='اللوحة الثانية',split=7,tok=['أ','تصرع','في','الوغى','عمرو','ابن','ودٍّ','و','تقتل','مرحباً','بطل','اليهودِ'])}
out={}
for q,L in d.items():
    W=[x for x in L['items'] if x['lay']=='T'];assert len(W)==len(META[q]['tok'])
    out[q]=dict(META[q],body=r2(L['body']),
        items=[dict(i=x['i'],lay=x['lay'],d=r2(x['d']),bb=[round(v,1) for v in x['bb']]) for x in L['items']],
        chains=[dict(side=c['side'],w=c['w'],parts=c['parts'],text=[clean(t) for t in c['text']],line=c['line']) for c in L['chains']])
open(ME+'/data.js','w',encoding='utf-8').write('window.QANDIL='+json.dumps(out,ensure_ascii=False,separators=(',',':'))+';')
print(os.path.getsize(ME+'/data.js'))
from fontTools.ttLib import TTFont
F=os.path.expanduser('~/hf-work/qandil-sharh/assets/fonts/')
for a,b in(('Jarood.ttf','jarood'),('KAHandNaskhV2.ttf','naskh'),('SakkalSaad-Medium.ttf','saad-medium'),('SakkalSaad-Bold.ttf','saad-bold')):
    f=TTFont(F+a);f.flavor='woff2';f.save(f'{ME}/fonts/{b}.woff2');print(b,os.path.getsize(f'{ME}/fonts/{b}.woff2'))
