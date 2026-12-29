"""Counts, for every subject of topics_subjects.py, the texts the database holds (read only); writes topics_counts.json.

The numbers are raw: chapters are found by the words of their titles, before anyone has reviewed them.
Run: python -X utf8 count_topics.py
"""
import os,sys,re,json,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.stdout.reconfigure(encoding='utf-8')
from topics_subjects import GROUPS
def q(s):
    r=subprocess.run(['docker','exec','-i','tajweed-postgres','psql','-U','tajweed','-d','tajweed','-At','-v','ON_ERROR_STOP=1'],input=s.encode(),capture_output=True); assert r.returncode==0,r.stderr.decode()
    return json.loads(r.stdout.decode() or 'null')
he=q("select json_agg(x) from (select ct.title t, array_agg(h.hadith_id) h from hadeethenc_hadith_category h join hadeethenc_category_title ct on ct.category_id=h.category_id and ct.language='ar' group by 1) x")
bk=q("select json_agg(x) from (select col.name c, trim(bt.name) t, array_agg(h.pk_id) h from sunnah_hadith h join sunnah_collection col on col.pk_id=h.collection_id join sunnah_book_text bt on bt.book_id=h.book_id and bt.language='ar' where col.name in ('bukhari','muslim') group by 1,2) x")
ch=q("""select json_agg(x) from (
 select 's' k, col.name c, ct.chapter_title t, (select array_agg(h.pk_id) from sunnah_hadith h where h.chapter_id=c.pk_id) h from sunnah_chapter c join sunnah_book b on b.pk_id=c.book_id join sunnah_collection col on col.pk_id=b.collection_id join sunnah_chapter_text ct on ct.chapter_id=c.pk_id and ct.language='ar' where col.name in ('bukhari','muslim','nasai','abudawud','tirmidhi','ibnmajah','adab','riyadussalihin')
 union all select 'o', b.code, c.title, (select array_agg(i.pk_id) from hadith_item i where i.chapter_id=c.pk_id) from hadith_chapter c join hadith_section s on s.pk_id=c.section_id join hadith_book b on b.pk_id=s.book_id
 union all select 'd', b.code, c.title, (select array_agg(i.pk_id) from dua_item i where i.chapter_id=c.pk_id) from dua_chapter c join dua_book b on b.pk_id=c.book_id) x""")
n=lambda t: re.sub('[أإآٱ]','ا',re.sub('<[^>]*>|[\u064B-\u0652\u0670\u0640\u200f\u200e]','',t or '')).strip()
he={n(x['t']):set(x['h']) for x in he}; B={}
for x in bk: B[(x['c'],n(x['t']))]=set(x['h'])
for x in ch: x['n']=n(x['t'])
out=[]
for g,subs in GROUPS:
    row=[]
    for name,d in subs:
        S=set(); books=set()
        for t in d.get('he',[]):
            assert n(t) in he,(name,t); S|={('e',i) for i in he[n(t)]}; books.add('HE')
        for c,k in (('bukhari','b'),('muslim','m')):
            for t in d.get(k,[]):
                assert (c,n(t)) in B,(name,t); S|={('s',i) for i in B[(c,n(t))]}; books.add(c)
        nc=0
        for x in ch:
            if x['h'] and re.search(d['ch'],x['n']): S|={(x['k'],i) for i in x['h']}; books.add(x['c']); nc+=1
        row.append(dict(name=name,texts=len(S),books=len(books),chapters=nc))
    out.append(dict(group=g,subjects=row)); print('##',g,' · '.join(f"{r['name']} {r['texts']}/{r['books']}" for r in row))
print(sum(len(g['subjects']) for g in out),'subjects')
json.dump(out,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'topics_counts.json'),'w',encoding='utf-8'),ensure_ascii=False)
