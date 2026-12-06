# -*- coding: utf-8 -*-
import json,html
ST=json.load(open('/downloads/stories_eg.json',encoding='utf-8')); e=html.escape
# per-screen source for screens without a verse (a=level A list, b=level B list). '' => use verse ref
M={
'adam':(['البقرة ٣٠-٣٣','البقرة ٣١','البقرة ٣٤','البقرة ٣٥','البقرة ٣٧، الأعراف ٢٣'],['','','البقرة ٣٥، الأعراف ٢٠-٢٢','','']),
'nuh':(['العنكبوت ١٤، هود ٢٥-٢٦','العنكبوت ١٤','هود ٣٧','هود ٤٠','هود ٤٤'],['هود ٢٥-٢٦','','هود ٣٧','هود ٤٠','']),
'ibrahim':(['الأنعام ٧٦-٧٩','الأنعام ٧٦-٧٩','الأنبياء ٥١-٥٢','الأنبياء ٦٨-٦٩ والعنكبوت ٢٤ (تفسير ابن كثير)',''],['','','الأنبياء ٥١-٥٢','الأنبياء ٦٨ (تفسير ابن كثير)','']),
'yusuf':(['يوسف ٤','يوسف ١٥ (تفسير ابن كثير: الحسد)','يوسف ١٩ و٢١','يوسف ٢٢ و٥٤ و٥٦','يوسف ٩٢'],['','يوسف ١٥، تفسير ابن كثير (سبب الحسد)','يوسف ١٩ و٢١ و٤٦ و٥٤','يوسف ٢٢ و٥٦','']),
'musa':(['القصص ٤','القصص ٧ و١٣','طه ٤٢-٤٣، القصص ٣٠-٣٥','',''],['القصص ٤','','القصص ١٣ و٣٠-٣٥','','الشعراء ٦٥، القصص ٤٠']),
'isa':(['آل عمران ٤٥، مريم ١٦-٢٦','','المائدة ١١٠، آل عمران ٤٩','المائدة ١١٠، آل عمران ٤٩','آل عمران ٤٩ و٥٠'],['المائدة ٧٥','','','المائدة ١١٠']),
'muhammad':(['سيرة ابن هشام','سيرة ابن هشام (لقب الأمين)','','',''],['سيرة ابن هشام','سيرة ابن هشام، لقب «الأمين» (الصفحة ١٨٠ من طبعة طه عبد الرؤوف سعد)','صحيح مسلم ١٦٠ (بدء الوحي، غار حراء، قال له: اقرأ)','','','']),
}
o=['<html dir="rtl" lang="ar"><meta charset="utf-8"><style>body{font-family:"Noto Naskh Arabic","Amiri",serif;font-size:15px}h1{font-size:25px;border-bottom:3px solid #2f8f65;page-break-before:always}h1.f{page-break-before:avoid}.m{display:flex;gap:12px}.m img{width:110px;border-radius:8px}.src{background:#fff6dc;padding:8px;border-radius:6px;font-size:13px}.lv{color:#2f8f65;font-size:18px;margin:12px 0 4px}table{width:100%;border-collapse:collapse}td{border:1px solid #ccc;padding:6px;vertical-align:top;line-height:1.9}td.n{width:26px;text-align:center;color:#888}td.s{width:28%;font-size:12px;color:#555;line-height:1.5}.v{color:#7a3b00}</style><body>']
o.append('<h2>حزمة المراجعة (النسخة المصرية): كل شاشة ومصدرها</h2><p>13 قصة، 105 شاشة. الكلام بالمصري المبسّط. الآيات منسوخة حرفياً من api.alquran.cloud (رسم عثماني)، والأحاديث من dorar.net. القصص التربوية من تأليفنا ومعلَّمة بذلك. عمود المصدر لكل شاشة.</p>')
for k,s in enumerate(ST):
    o.append(f'<h1 class="{"f" if k==0 else ""}">{k+1}. {e(s["title"])}</h1>')
    o.append(f'<div class="m"><img src="kids-site/img/{s["img"]}.jpg"><div><p><b>الدرس:</b> {e(s["lesson"])}</p><div class="src"><b>مصدر القصة:</b> {e(s["src"])}</div><p><b>السؤال:</b> {e(s["q"]["q"])} — {" / ".join(e(x) for x in s["q"]["o"])} (الصحيح: {e(s["q"]["o"][0])})</p></div></div>')
    for lv,name,ix in (('a','المستوى أ (٤-٦)',0),('b','المستوى ب (٧-١٠)',1)):
        o.append(f'<div class="lv">{name}</div><table>')
        for i,sc in enumerate(s['scenes'][lv]):
            txt=e(sc['t'])
            if 'v' in sc: txt+=f'<br><span class="v">﴿{e(sc["v"])}﴾</span>'
            if 'ref' in sc: src='الآية/الحديث: '+e(sc['ref'])
            elif s['id'] in M and i<len(M[s['id']][ix]) and M[s['id']][ix][i]: src=e(M[s['id']][ix][i])
            elif s['type']=='value': src='قصة تربوية من تأليفنا (القيمة من: '+e(s['src'].split('.')[0])+')'
            else: src='من نص القصة: '+e(s['src'])
            o.append(f'<tr><td class="n">{i+1}</td><td>{txt}</td><td class="s">{src}</td></tr>')
        o.append('</table>')
o.append('</body></html>')
open('/downloads/review.html','w',encoding='utf-8').write('\n'.join(o))
