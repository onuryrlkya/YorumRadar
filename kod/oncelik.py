"""Python 3 ile çalıştırın. Kaynak: winvoker/turkish-sentiment-analysis-dataset (CC BY-SA 4.0)."""
import csv,re,random,math,subprocess
from collections import Counter
from pathlib import Path
url='https://huggingface.co/datasets/winvoker/turkish-sentiment-analysis-dataset/resolve/4bd9103ad5f24d44db806d40c94c8b9ec116ad05/'
seen=set()
def read(split):
    file=Path(split+'.csv')
    if not file.exists():
        subprocess.run(['curl','-fsSL',url+file.name,'-o',str(file)],check=True)
    groups=[[],[]]
    with file.open(encoding='utf8') as stream:
        for text,label,source in csv.reader(stream):
            if source!='urun_yorumlari': continue
            key=' '.join(re.findall(r'\w+',text.replace('I','ı').replace('İ','i').lower()))
            if not key or key in seen: continue
            seen.add(key)
            groups[int(label=='Negative')].append(key)
    print(split,'olumlu / olumsuz',list(map(len,groups)))
    return groups
train=read('train')
test=read('test')
def run(name,groups):
    # Multinomial Naive Bayes, Laplace düzeltmesi
    counts=[Counter(w for s in g for w in s.split()) for g in groups]
    vocab=set(counts[0])|set(counts[1])
    den=[sum(c.values())+len(vocab) for c in counts]
    weights={w:math.log((counts[1][w]+1)*den[0]/((counts[0][w]+1)*den[1])) for w in vocab}
    prior=math.log(len(groups[1])/len(groups[0]))
    rows=[(prior+sum(weights.get(w,0) for w in s.split()),label) for label,g in enumerate(test) for s in g]
    random.Random(42).shuffle(rows)
    rows.sort(key=lambda r:r[0],reverse=True)
    for pct in (5,10,20):
        k=round(len(rows)*pct/100)
        hits=sum(y for _,y in rows[:k])
        print(name,pct,k,hits,k-hits,round(100*hits/k,2),round(100*hits/len(test[1]),2))
print("Model, yüzde, incelenen, olumsuz, olumlu, kesinlik %, yakalama %")
run("Tam",train)
run("Dengeli",[random.Random(42).sample(train[0],len(train[1])),train[1]])
