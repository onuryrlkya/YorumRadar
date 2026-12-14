"""python konu_analizi.py YR3_sonuc.zip  (pandas, numpy, scikit-learn, matplotlib)"""
from pathlib import Path
import sys,zipfile,pandas as pd,numpy as np,matplotlib.pyplot as plt
from sklearn.feature_extraction.text import CountVectorizer
a=pd.read_csv(zipfile.ZipFile(sys.argv[1]).open('yorumlar.csv'))
g=a.groupby('konu')
v=CountVectorizer(ngram_range=(1,2),min_df=4,stop_words='bir bu çok için ama daha ürün ürünü de da ve ile ben aldım var yok gibi olarak sonra kadar iyi fakat ancak şey biraz bir çok değil ne o ki hiç bana bu da ise güzel bile ürünün'.split())
x=v.fit_transform(a.yorum)
c=np.vstack([np.asarray(x[idx].sum(axis=0)).ravel() for idx in g.indices.values()])
s=c/c.sum(1,keepdims=True)*np.log1p(int(c.sum(1).mean())/c.sum(0))
fig,ax=plt.subplots(figsize=(11,9))
for j,k in enumerate(g.indices):
 if k==-1:continue
 label=', '.join(v.get_feature_names_out()[s[j].argsort()[::-1][:4]])
 n=len(g.get_group(k));m=int(g.get_group(k).etiket.sum())
 print(k,label,n,m)
 ax.barh(k,m,color='#00796b',label='Olumsuz' if k==0 else None)
 ax.barh(k,n-m,left=m,color='#e9ba69',label='Olumlu' if k==0 else None)
 ax.text(n+4,k,str(n),va='center')
 ax.text(-5,k,f'{k}   {label}',ha='right',va='center',fontsize=9)
ax.invert_yaxis()
ax.set_yticks([])
ax.set_xlim(0,420)
ax.legend(loc='lower right')
ax.spines[['top','right','left']].set_visible(False)
ax.set_xlabel('Yorum sayısı')
fig.suptitle('YorumRadar  |  İlk %10’daki yorumların konu kümeleri',fontsize=16)
fig.text(.5,.925,'1.691 yorum 22 kümeye ayrıldı. Küme dışında kalan 613 yorum grafikte gösterilmedi.',ha='center')
fig.tight_layout(rect=[0,0,1,.93])
fig.savefig(Path(__file__).with_name('Kumeler.png'),dpi=170)
