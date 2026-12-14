"""python3 YR41_denetim.py YR41_sonuc.zip"""
import json,zipfile,sys,html,re
from pathlib import Path
a=json.loads(zipfile.ZipFile(sys.argv[1]).read('YR41.json'))
esc=html.escape
def norm(s):return ' '.join(s.lower().split())
def check(raw,src):
    try:
        obj=json.loads(raw)
        summary=obj['ozet']
        items=obj['kanit']
        if not isinstance(items,list) or not isinstance(summary,str):raise ValueError
        if not items:return ('Açık çekilme' if norm(summary).rstrip('.!')=='yeterli bilgi yok' else 'Kanıtsız iddia'),[]
        evidence=[]
        for x in items:
            key=str(x['id'])
            quote=x['alinti']
            ok=3<=len(quote.split())<=20 and norm(quote) in norm(src.get(key,''))
            evidence.append((key,quote,ok))
        if len(items)>3 or not all(x[2] for x in evidence):return 'Alıntı veya sayı hatası',evidence
        cited=set(re.findall(r'\[(\d+)\]',summary))
        return ('Anlam kontrolü gerekli' if cited=={x[0] for x in evidence} else 'Özette kaynak bağı eksik'),evidence
    except (ValueError,KeyError,TypeError,AttributeError):return 'Biçim hatası',[]
if __name__=='__main__':
    s="""<!doctype html><html lang=tr><meta charset=utf-8><meta name=viewport content="width=device-width"><title>YorumRadar 4.1</title><style>body{font:17px/1.6 system-ui;color:#17364c;margin:4% auto;max-width:900px;padding:15px}article{padding:16px;background:#f3f6f8;margin:15px 0}summary{cursor:pointer;color:#076b68}b{color:#963a19}h2{margin-top:45px}</style><h1>YorumRadar 4.1 · Kaynak denetimi</h1><p>Her alıntıda 3–20 sözcük ve kaynakta kesintisiz metin eşleşmesi aranır. Büyük harf ve boşluk farkları yok sayılır. Özetin anlamı ayrıca incelenmelidir. Aşağıdakiler ham deney çıktılarıdır.</p>"""
    for i,c in enumerate(a['veri'],1):
        s+='<h2>'+esc(c['soru'])+'</h2>'
        for x in a['deney']:
            if x['soru']!=i:continue
            state,ev=check(x['ham'],c['kaynaklar'])
            print(i,x['istem'],state,sum(v for _,_,v in ev),len(ev))
            s+='<article>'+esc(x['istem'])+' · <b>'+state+'</b><p>'+esc(json.loads(x['ham'])['ozet'])+'</p>'
            for k,q,ok in ev:s+='<p>'+('✓ ' if ok else '✗ ')+esc('['+k+'] '+q)+'</p>'
            s+='</article>'
        s+='<details><summary>Beş kaynak yorumu göster</summary>'+''.join('<p>'+esc('['+k+'] '+v)+'</p>' for k,v in c['kaynaklar'].items())+'</details>'
    Path(__file__).with_suffix('.html').write_text(s+'</html>')
