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
    tn,fp,fn,tp=[sum((prior+sum(weights.get(w,0) for w in s.split())>0)==pred for s in g) for g in test for pred in [False,True]]
    print(name,'TN FP FN TP',tn,fp,fn,tp)
    print('Doğruluk %.2f%% | Negatif kesinlik %.2f%% | Yakalama %.2f%% | Negatif F1 %.2f%%'% (100*(tn+tp)/(tn+fp+fn+tp),100*tp/(tp+fp),100*tp/(tp+fn),200*tp/(2*tp+fp+fn)))
run('Doğal dağılım',train)
run('Dengeli',[random.Random(42).sample(train[0],len(train[1])),train[1]])
