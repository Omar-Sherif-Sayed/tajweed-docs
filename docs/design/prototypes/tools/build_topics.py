"""Builds the clickable prototype of «أبواب العلم» (docs/plan/topics-plan.md) from topics.template.html and the database.

Three subjects are real: the Day of Judgement, Paradise and the Fire. Which chapter belongs to which station is written
below; the texts are read from the database (read only) and never written to a repository: the page goes to the private
folder ai-agent-workspace/Tajweed/prototypes/. Run: python -X utf8 build_topics.py
"""
import os,sys,re,json,subprocess
sys.stdout.reconfigure(encoding='utf-8')
def q(s):
    r=subprocess.run(['docker','exec','-i','tajweed-postgres','psql','-U','tajweed','-d','tajweed','-At','-v','ON_ERROR_STOP=1'],input=s.encode(),capture_output=True); assert r.returncode==0,r.stderr.decode()
    return json.loads(r.stdout.decode() or 'null')
rows=q("""select json_agg(x) from (select col.name c, trim(bt.name) b, c.position p, ct.chapter_title t, ct.intro i, h.hadith_number n, t.body,
 (select string_agg(g.grade||'¦'||g.graded_by,'‖') from sunnah_hadith_text e join sunnah_hadith_grade g on g.hadith_text_id=e.pk_id where e.hadith_id=h.pk_id) g, h.position hp
 from sunnah_chapter c join sunnah_book b on b.pk_id=c.book_id join sunnah_collection col on col.pk_id=b.collection_id join sunnah_book_text bt on bt.book_id=b.pk_id and bt.language='ar' join sunnah_chapter_text ct on ct.chapter_id=c.pk_id and ct.language='ar' left join sunnah_hadith h on h.chapter_id=c.pk_id left join sunnah_hadith_text t on t.hadith_id=h.pk_id and t.language='ar'
 where (col.name='bukhari' and trim(bt.name) in ('كتاب الرقاق','كتاب بدء الخلق')) or (col.name='muslim' and trim(bt.name) in ('كتاب صفة القيامة والجنة والنار','كتاب الجنة وصفة نعيمها وأهلها')) or (col.name='tirmidhi' and trim(bt.name) ~ '(الجنة|جهنم|القيامة)') order by col.name,b.position,c.position,h.position) x""")
dar=q("select json_agg(x) from (select c.title t, i.number_in_book n, i.text body from hadith_chapter c join hadith_section s on s.pk_id=c.section_id join hadith_book b on b.pk_id=s.book_id join hadith_item i on i.chapter_id=c.pk_id where b.code='SUNAN_DARIMI') x")
ay={(a['s'],a['a']):a['x'] for a in q("select json_agg(json_build_object('s',surah_id,'a',number_in_surah,'x',text_uthmani,'b',basmala_word_count)) from ayah")}
mu={}
for a in q("select json_agg(json_build_object('s',a.surah_id,'a',a.number_in_surah,'b',coalesce(e.number_in_surah,a.number_in_surah),'x',t.text)) from tafsir_text t join tafsir f on f.pk_id=t.tafsir_id join ayah a on a.pk_id=t.ayah_id left join ayah e on e.pk_id=t.ayah_to_id where f.name_ar like '%الميسر%'"):
    for i in range(a['a'],a['b']+1): mu[(a['s'],i)]=(a['a'],a['b'],re.sub('<[^>]*>','',a['x']).strip())
def tafsir(s,a,b):
    r=[]
    for i in range(a,b+1):
        v=mu.get((s,i))
        if v and v not in r: r.append(v)
    return [dict(a=x[0],b=x[1],x=x[2]) for x in r]
su=q("select json_agg(json_build_object('n',name_ar,'c',ayah_count) order by pk_id) from surah")
W={}
for a in q("select json_agg(json_build_object('s',a.surah_id,'a',a.number_in_surah,'x',t.text_simple_clean)) from ayah_search_text t join ayah a on a.pk_id=t.ayah_id"):
    x=re.sub('[أإآ]','ا',a['x'])
    for w,r in (('يوم القيامة','يوم القيامة'),('الساعة',r'(^| )(و|ف|ب|ل)?الساعة( |$)'),('اليوم الآخر',r'اليوم الاخر'),('يوم الدين','(يوم|بيوم) الدين')):
        if re.search(r,x): W.setdefault(w,[0]*114)[a['s']-1]+=1
AY=re.compile(r'\[quran sura="(\d+)" aya_start="(\d+)" aya_end="(\d+)"\]'); LK=re.compile(r'quran\.com/(\d+)/(\d+)(?:-(\d+))?')
def refs(s):
    r=[(int(a),int(b),int(c)) for a,b,c in AY.findall(s or '')]+[(int(a),int(b),int(c or b)) for a,b,c in LK.findall(s or '')]
    return r
def clean(s):
    s=AY.sub('',s or ''); s=re.sub(r'\[/quran\]','',s); s=re.sub(r'</p>\s*<p>|<br\s*/?>','\n',s); s=re.sub('<[^>]*>|[\u200e\u200f]','',s); s=s.replace('&quot;','"').replace('&amp;','&'); s=re.sub(r'\s*"\s*(.+?)\s*"',r' «\1»',s,flags=re.S); s=re.sub(r'\s+([.،؛:؟»])',r'\1',s); s=re.sub(r'\.(\s*\.)+','.',s); return re.sub(r'[ \t]+',' ',s).strip()
GR={"sahih":"صحيح","hasan":"حسن","da'if":"ضعيف","daif":"ضعيف"}
NAME={'bukhari':'صحيح البخاري','muslim':'صحيح مسلم','tirmidhi':'جامع الترمذي','darimi':'سنن الدارمي'}
H=[]; I={}; C={}
for r in rows:
    k=(r['c'],r['b'],r['p']); C.setdefault(k,dict(t=clean(r['t']),i=clean(r['i']),refs=refs(r['t'])+refs(r['i']),h=[]))
    if r['body']:
        g=''; 
        if r['g']: a,b=r['g'].split('‖')[0].split('¦'); a=a.split('.')[0].strip().lower(); g=GR.get(a,a)
        if r['c']=='tirmidhi' and not g: g='?'
        C[k]['refs']+=refs(r['body']); C[k]['h'].append(dict(c=r['c'],n=r['n'],t=clean(r['body']),g=g))
def K(c,b,p):
    m=[k for k in C if k[0]==c and b in k[1] and k[2]==p]; assert len(m)==1,(c,b,p,m); return C[m[0]]
def D(t):
    m=[x for x in dar if t in x['t']]; assert m,t; return dict(t=clean(m[0]['t']),i='',refs=[],h=[dict(c='darimi',n=str(x['n']),t=x['body'],g='') for x in m if x['t']==m[0]['t']])
R='كتاب الرقاق'; MQ='صفة القيامة'; MJ='كتاب الجنة'; TQ='صفة القيامة'; TJ='صفة الجنة'; TN='صفة جهنم'
Z=[('سكرات الموت',[K('bukhari',R,41),K('muslim',MJ,17),K('muslim',MJ,19)]),
('نفخ الصور',[K('bukhari',R,42),K('tirmidhi',TQ,7),D('نفخ الصور')]),
('يقبض الله الأرض',[K('bukhari',R,43),K('muslim',MQ,2)]),
('كيف الحشر',[K('bukhari',R,44),K('muslim',MJ,14),K('muslim',MQ,11),K('tirmidhi',TQ,2),D('صفة الحشر')]),
('زلزلة الساعة',[K('bukhari',R,45)]),
('يوم يقوم الناس لرب العالمين',[K('bukhari',R,46),K('muslim',MJ,15),D('سجود المؤمنين')]),
('القصاص يوم القيامة',[K('bukhari',R,47),K('tirmidhi',TQ,1)]),
('من نوقش الحساب عذب',[K('bukhari',R,48),K('muslim',MJ,18),K('tirmidhi',TQ,0),K('tirmidhi',TQ,3),D('أول ما يحاسب')]),
('سبعون ألفا بغير حساب',[K('bukhari',R,49),D('سبعون ألفا من أمتي')]),
('صفة الجنة والنار',[K('bukhari',R,50)]),
('الصراط جسر جهنم',[K('bukhari',R,51),K('tirmidhi',TQ,8)]),
('الحوض',[K('bukhari',R,52),K('tirmidhi',TQ,13),K('tirmidhi',TQ,14)]),
('الشفاعة',[K('tirmidhi',TQ,9),K('tirmidhi',TQ,10),K('tirmidhi',TQ,11),K('tirmidhi',TQ,12),D('باب: في الشفاعة')])]
def short(t):
    t=re.sub('[\u064B-\u0652\u0670\u0640]','',t); t=re.sub(r'^باب\s*:?\s*','',t); t=re.sub(r'^ما جاء (في|أن|ما)?\s*','',t); t=re.sub(r'^في ','',t); return t.strip(' .')
def own(c,b,ps,skip=()):
    r=[]; last=None
    for k in sorted([k for k in C if k[0]==c and b in k[1]],key=lambda k:k[2]):
        if k[2] not in ps or not C[k]['h']: continue
        s=short(C[k]['t'])
        if s in ('','منه'):
            if last: last[1].append(C[k])
            continue
        last=(s,[C[k]]); r.append(last)
    return r
J=own('bukhari','بدء الخلق',(7,8))+own('muslim',MJ,range(1,12))+own('tirmidhi',TJ,range(0,24))
N=own('bukhari','بدء الخلق',(9,))+own('muslim',MJ,(12,13))+own('tirmidhi',TN,range(0,11))
def door(st):
    out=[]
    for name,cs in st:
        seen=[]; 
        for c in cs:
            for r in c['refs']:
                if r not in seen and not any(r[0]==x[0] and r[1]>=x[1] and r[2]<=x[2] for x in seen): seen.append(r)
        seen=[r for r in seen if not any(r!=x and r[0]==x[0] and r[1]>=x[1] and r[2]<=x[2] for x in seen)]
        A=[dict(s=s,a=a,b=b,x=' '.join(ay[(s,i)]+' ۝'+str(i).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩')) for i in range(a,b+1)),m=tafsir(s,a,b)) for s,a,b in seen if b-a<8]
        out.append(dict(name=name,ayat=A,ch=[dict(c=c['h'][0]['c'],t=c['t'],i=c['i'],h=c['h']) for c in cs if c['h']]))
    return out
data=dict(qiyama=door(Z),janna=door(J),nar=door(N),surahs=su,words=W,groups=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'topics_counts.json'),encoding='utf-8')),books=NAME)
for k in ('qiyama','janna','nar'):
    h=[x for s in data[k] for c in s['ch'] for x in c['h']]; print(k,len(data[k]),'stations',len(h),'hadiths','weak',sum(x['g']=='ضعيف' for x in h),'grades',{x['g'] for x in h},'ayat',sum(len(s['ayat']) for s in data[k]), [ (s['name'],len(s['ayat']),sum(len(c['h']) for c in s['ch'])) for s in data[k]])
print({w:(sum(v),sum(x>0 for x in v)) for w,v in W.items()})
import os; o='C:/Programming/WorkSpaces/ai-agent-workspace/Tajweed/prototypes'; os.makedirs(o,exist_ok=True)
json.dump(data,open(o+'/topics-data.json','w',encoding='utf-8'),ensure_ascii=False); print(os.path.getsize(o+'/topics-data.json'))
print(data['qiyama'][7]['ayat'][:3]); print(data['qiyama'][1]['ch'][1]['h'][0]); print(data['qiyama'][7]['ch'][0]['h'][0]['t'])

# The page: the template beside this folder, with the fonts, the logo and the data inside it. It holds the texts of the
# books, so it is written to the private folder and never to a repository.
import base64
HERE=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); WEB=os.path.join(HERE,'../../../../tajweed-frontend')
F=WEB+'/node_modules/@fontsource/'
face=lambda fam,w,p: "@font-face{font-family:'%s';font-weight:%d;src:url(data:font/woff2;base64,%s) format('woff2')}"%(fam,w,base64.b64encode(open(F+p,'rb').read()).decode())
fonts='\n'.join([face('Amiri',700,'amiri/files/amiri-arabic-700-normal.woff2'),face('AmiriQ',400,'amiri-quran/files/amiri-quran-arabic-400-normal.woff2'),
 face('Plex',400,'ibm-plex-sans-arabic/files/ibm-plex-sans-arabic-arabic-400-normal.woff2'),face('Plex',600,'ibm-plex-sans-arabic/files/ibm-plex-sans-arabic-arabic-600-normal.woff2')])
logo=re.search(r'"(<svg.*</svg>)"',open(WEB+'/src/app/shared/component/general/icon/logo.ts',encoding='utf-8').read()).group(1).replace('--t-dot','--dot')
page=open(HERE+'/topics.template.html',encoding='utf-8').read()
page=page.replace('/*FONTS*/',fonts).replace('/*LOGO*/',logo).replace('/*DATA*/',json.dumps(data,ensure_ascii=False).replace('</','<\\/'))
open(o+'/topics.html','w',encoding='utf-8',newline='\n').write(page); print('page',len(page))
