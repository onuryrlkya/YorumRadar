# YorumRadar

Türkçe ürün yorumlarının yalnızca onda birini okuyabilen bir ekip olumsuz yorumların ne kadarını bulabilir?

**YZM 518 (1) [403233] · Büyük Dil Modelleri**  
OSTİM Teknik Üniversitesi · Dr. Öğr. Üyesi MURAT ŞİMŞEK · 2026–2027 Güz

[Makale (PDF)](rapor/YorumRadar.pdf) · [Colab defterleri](notebooks) · [Deney çıktıları](sonuclar) · [Testler](tests/test_results.py)

## Bulgular

BERTurk V2 ilk 2.304 sırada 1.463 olumsuz yorumun 1.213’ünü buldu. Yakalama oranı **%82,91**, listedeki olumsuz yorum oranı **%52,65** oldu. Bunlar daha önce incelenmiş 23.045 kayıtlık test kümesindeki sonuçlardır.

| Model | Ortalama kesinlik (AP) | İlk %10’da yakalama |
|---|---:|---:|
| Naive Bayes | 0,4249 | %60,90 |
| TF-IDF + lojistik regresyon | 0,5259 | %66,64 |
| BERTurk V1 | 0,6619 | %79,02 |
| BERTurk V2 | 0,7538 | %82,91 |

![İnceleme kapasitesi ve doğrulama sonuçları](rapor/egitim.png)

BERTopic öncelik listesinde 22 küme buldu. 613 yorum küme dışında kaldı. Kaynaklı yanıt deneyinde üretilen 20 alıntının 14’ü kaynakla eşleşti. Uygulama, seçilen metni doğrudan kayıttan gösteriyor.

## Google Colab ile çalıştırma

Defterleri ayrı Colab oturumlarında açın. Model eğitimi ve üretim deneylerinde GPU kullanın. Kurulum hücreleri gerekli paketleri indirir. Hazır sonuçları incelemek için eğitim gerekmez.

| Defter | İşlev |
|---|---|
| [V1](notebooks/YorumRadar.ipynb) | Veri temizleme, Naive Bayes, lojistik regresyon ve BERTurk karşılaştırması |
| [V2](notebooks/YorumRadar_2.ipynb) | 24.000 örnekle ince ayar, doğrulama ve eşik seçimi |
| [V3.1](notebooks/YorumRadar_3_1.ipynb) | [Sıkıştırılmış girdiyi](veri/YR3_veri.json.gz) açmadan yükleyin. İlk [V3](notebooks/YorumRadar_3.ipynb) sürümü de arşivde yer alır. |
| [V4](notebooks/YorumRadar_4.ipynb) | [YR3_sonuc.zip](sonuclar/YR3_sonuc.zip) ile arama ve Qwen deneyleri |
| [V4.1](notebooks/YorumRadar_4_1.ipynb) | Örneksiz ve tek örnekli istemleri karşılaştırma |
| [V4.2](notebooks/YorumRadar_4_2.ipynb) | Kayıtlı yanıtları kaynaklarla karşılaştırma |
| [V5](notebooks/YorumRadar_5.ipynb) | Gradio ile sınıflandırma, konu keşfi ve kaynaklı asistan |

V5 için YR3_sonuc.zip dosyasını Colab’a yükleyin. Tek yorum sınıflandırması için V2 eğitiminin ürettiği YR2_model klasörünün içeriğini Google Drive üzerinde MyDrive/YorumRadar_Model içine koyun. config.json doğrudan bu dizinde olmalı. Model ağırlıkları depoya dahil değildir. V5 geçici bir Gradio bağlantısı oluşturur. Oturum parolasını paylaşmayın.

## Doğrulama

Depo kökünde Python 3.10 veya daha yeni bir sürümle çalıştırın.

~~~sh
python3 -m unittest discover -s tests -v
~~~

Testler kaydedilen puanları, eşikleri, konu sayılarını, arşivleri ve defterlerin Python sözdizimini kontrol eder. GPU eğitimi veya etkileşimli arayüz testi yapmaz. Yardımcı betikler [kod](kod) dizininde bulunur. Makale için rapor klasöründeki main.tex dosyasını XeLaTeX ile derleyin. Times New Roman bulunmazsa TeX Gyre Termes kullanılır.

## Veri kaynağı

[Winvoker Türkçe duygu analizi veri seti](https://huggingface.co/datasets/winvoker/turkish-sentiment-analysis-dataset) · 4bd9103 · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Ürün yorumları seçildi, metinler normalleştirildi, tekrarlar ayıklandı ve puanlar eklendi. Paylaşılan işlenmiş yorumlar aynı lisansa tabidir.
