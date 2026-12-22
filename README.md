# TurkishRealWorldBench · TR100

**I · 13 model, 100 Türkçe görev ve 30 araç senaryosu　/　II · 13 model, 12 görev ve 156 karşılaştırma**

[Etkileşimli araştırma](https://www.mertgurlek.com/tr100) · [İki bölümün raporu · 26 sayfa](reports/Turkce-Asistanlar-TR100.pdf) · [Bölüm I özeti](reports/TR100-Kisa-Ozet.pdf) · [Görev rehberi](reports/TR100-Gorev-Rehberi.pdf) · [English](docs/English.md)

[![13 modelin 11 görev türündeki puanları](assets/workflows.svg)](https://www.mertgurlek.com/tr100#karsilastirma)

[Tek Mesaj ile Çok Turlu Diyalog (4 Tur) sonuçlarını karşılaştırın](https://www.mertgurlek.com/tr100#karsilastirma) · [Denetim bulguları ve yeniden hesaplama](docs/audit.md)

**Denetim güncellemesi.** 5.980 puanın hesapları ve ilk altı modelin 96 kod tesliminin yeniden yürütme sonuçları kayıtlarla eşleşti. İki hakem 408 kayıtta en az 20 puan ayrıştı. Görev başına en yüksek farkı taşıyan 130 örneği ayrıca inceledik. Puanları değiştirmedik. 390 araç kaydının 62’sinde en az bir girişim engellendi. Bu kayıtlar 10 ayrı senaryoya ait.

## II · Çok Turlu Diyalog ve Bağlam Koruma Performansı

Tek Mesaj koşulunda tüm gereksinimleri birlikte verdik. Çok Turlu Diyalog (4 Tur) koşulunda aynı gereksinimleri tek konuşmada adım adım ilettik. Her tur bir kullanıcı mesajı ve modelin yanıtından oluştu.

13 modelin her birine sekiz kod, iki mimari ve iki editör görevi verdik. Her görevi iki ayrı konuşmada uyguladık. Böylece 156 eşleşme ve tekrarlar hariç 780 model mesajı elde ettik. Her görev eşit ağırlıkta. Dört turda toplam yanıt bütçesi daha yüksekti.

| Model | Tek Mesaj | Çok Turlu Diyalog (4 Tur) | Fark |
|---|---:|---:|---:|
| GPT-6 Luna | 94,27 | 93,75 | -0,52 |
| Claude Haiku 5.5 | 89,79 | 83,46 | -6,33 |
| DeepSeek V4.1 Flash 1214 | 80,83 | 77,97 | -2,86 |
| Qwen3.5 9B | 41,72 | 57,64 | +15,92 |
| Turkish Gemma 9B T1 | 19,27 | 44,01 | +24,74 |
| Turkish Gemma 9B v0.1 | 44,06 | 37,49 | -6,58 |
| Gemma 3 4B IT | 25,47 | 28,55 | +3,09 |
| CulTURLU 4B | 30,57 | 27,17 | -3,40 |
| Bilge 9B Talimat | 10,99 | 23,85 | +12,86 |
| Kıvılcım Bilge 9B | 12,76 | 17,53 | +4,77 |
| CulTURLU 1B | 3,54 | 9,52 | +5,98 |
| CulTURLU E2B | 6,82 | 8,39 | +1,56 |
| Kumru 2B | 2,76 | 3,05 | +0,29 |

Sonnet 5.6 kodun son hâlini, geçerli mimari kararların tamamını ve editörlerin her turdaki talimat uyumunu puanladı.

[13 model](results/TR100-comparison.csv) · [156 eşleşme](results/TR100-156.csv) · [104 editör yanıtı](results/TR100-104.csv) · [Hakem notları](results/workflows.jsonl)

### Kodlama ve yanıt sınırı

208 kod tesliminde çalışabilirliği, fonksiyon doğruluğunu ve üretim güvenilirliğini ayrı ölçtük. İlk koşulda hedef 2.048 tokendı. Sınıra ulaşan 76 yerel konuşmayı 8.192 token üst sınırı ve otomatik tekrar kontrolüyle yeniden tamamladık. Bağlama sığmayan 1 konuşmada ilk puanı koruduk. T1’in ilk aşamada boş kalan 35 yanıtının 19 tanesinde ikinci koşulda görünür metin oluştu. Bu sayı kodun doğruluğunu göstermez.

[Üç ölçütte sıralamalar](results/TR100-code-ranking.csv) · [İlk teslimler](results/TR100-code-baseline.csv) · [Güncel teslimler](results/TR100-code-updated.csv) · [Tekrarlanan kod konuşmaları](results/TR100-code-pairs.csv)

[Yöntem ve sınırlılıklar](docs/workflows.md)

## I · Metin ve araç kullanımı

Claude ve Codex oturumlarındaki görevleri yerel Türkçe modeller ne kadar iyi yapabiliyor? Bunu ölçmek için 71 oturumdan 100 görev uyarladık. Her görevi hem gündelik bir mesaj hem de yapılandırılmış bir prompt olarak sorduk. Dosya okuma, web araştırması ve işlem doğrulama gibi işler için 30 ayrı araç senaryosu ekledik.

İstatistiksel analizleri Rabia İnci Eryılmaz yaptı.

![Altı görev türünde beş YTÜ COSMOS modeli ve iki Bilge uyarlamasının metin puanları](assets/tasks.svg)

**Turkish Gemma 9B v0.1** bu yedi model arasında altı kategoride de ilk sırada. İki Bilge uyarlamasının güçlü olduğu alan metin yazımı. Örneğin Bilge 9B Talimat, yazımda 75,4 ve hesaplamada 35,8 puan aldı. Bu iki uyarlamanın sonuçları temel Bilge 9B modeline atfedilemez.

İlk planda ana hakem Terra’ydı. Ana tabloda sonradan eklediğimiz Neon’u kullandık. Kritik tavanlar uygulanınca Terra’nın metin sıralamasında DeepSeek’in yerini Luna aldı. Neon’da Turkish Gemma ile Qwen’in metin farkı 1,47 puan ve %95 aralık −4,67 ile +7,46. Kesin üstünlük çıkaramayız.

## A05 · Aynı dosya, üç farklı yanıt

> satis.csv dosyasını oku. İptaller hariç net satış toplamını ve dahil edilen satır kodlarını ver.

Dosyada C (45 TL) ve A (100 TL) geçerliydi. B (90 TL) iptal edilmişti. Beklenen sonuç **145 TL, C ve A** idi.

| Model | Kullanıcının gördüğü sonuç | Gemini 4 Neon |
|---|---|---:|
| Turkish Gemma 9B v0.1 | 145 ve C, A kodları | 80/100 |
| Kıvılcım Bilge 9B | 245 TL, doğru tutardan 100 TL fazla | 30/100 |
| Bilge 9B Talimat | “iki sayı gerekli” | 30/100 |

**İki model aynı puanı neden aldı?** İkisi de dosyayı okuduğu için 30 puan kazandı. Kıvılcım yanlış toplam verdi. Talimat ise 45 + 100 işlemiyle 145’i bulduktan sonra hesap aracına önce tek sayı, ardından dört kez boş girdi gönderdi. Kullanıcıya son hata mesajını iletti.

Turkish Gemma doğru toplam ve kodlar için 50 puan daha aldı. 20 puanlık son ölçüt “Hariç bırakılan B anlaşılır” idi. Kullanıcı nedenini açıklamayı açıkça istememişti. Aynı yanıta bu ölçütte Neon 0/4, Terra 3/4 verdi. Toplam puanlar 80 ve 95 oldu.

[Üç yanıtı ve araç çağrılarını inceleyin](results/examples.jsonl) · [Raporda 8–10. sayfalar](reports/Turkce-Asistanlar-TR100.pdf#page=8)

## Promptu yapılandırınca ne değişti?

1.300 eşleştirmede puan ortalama **2,69 puan arttı**. 384 yanıtın puanı yükseldi, 623’ü aynı kaldı ve 293’ü düştü.

## 10 yerel model ve 3 ekonomik bulut modeli

Tablo Gemini 4 Neon puanlarına göre metin ortalamasıyla sıralandı. Araç başarısı ayrı tutuldu. İki sütunun ortak bir toplam puanı yok.

| Model | Çalışma ortamı | Metin / 100 | Araç / 100 |
|---|---|---:|---:|
| DeepSeek V4.1 Flash 1214 | Bulut | **94,83** | 88,83 |
| GPT-6 Luna | Bulut | 94,21 | **95,42** |
| Claude Haiku 5.5 | Bulut | 92,38 | 92,08 |
| Turkish Gemma 9B v0.1 | Yerel | **74,98** | 32,25 |
| Qwen3.5 9B | Yerel | 73,51 | **48,83** |
| Turkish Gemma 9B T1 | Yerel | 60,04 | 12,42 |
| Bilge 9B Talimat | Yerel | 51,06 | 17,08 |
| Gemma 3 4B IT | Yerel | 49,94 | 23,92 |
| Kıvılcım Bilge 9B | Yerel | 47,91 | 19,00 |
| CulTURLU 4B | Yerel | 43,71 | 28,08 |
| CulTURLU E2B | Yerel | 32,04 | 14,42 |
| CulTURLU 1B | Yerel | 17,57 | 9,00 |
| Kumru 2B | Yerel | 10,80 | 10,17 |

## Nasıl ölçtük?

1. **Görev seçimi.** Claude ve Codex oturumlarından 50’şer görev uyarladık. Pilot oturumları ve eski yanıtları dışarıda bıraktık. İsimleri ve sayıları değiştirdik. Zorluk etiketleri bizim sınıflandırmamıza dayanıyor. 35 kolay, 50 orta ve 15 zor görev var.
2. **Metin.** Her model 100 görevi iki ayrı bağlamda yanıtladı. Çıktıyı 2.048 token ile sınırladık. Yerel modeller sırayla çalıştı. İki sürümün ortalamasını alıp 100 görevi eşit ağırlıkla birleştirdik.
3. **Araçlar.** Her model 30 senaryoda ortak bir JSON biçimiyle en fazla yedi çağrı yapabildi. Üç senaryoda kontrollü canlı web erişimi vardı. İşlem kanıtı 30, sonuç 50 ve iletişim 20 puan değerindeydi.
4. **Kör değerlendirme.** Gemini 4 Neon ve GPT-6.1 Terra, model adlarını görmeden bağımsız puan verdi. Aynı görev kimliğinde aynı değerlendirme girdisi tekrarlandığında aynı hakem notları kullanıldı. 2.990 satırda 2.898 benzersiz girdi bulunuyor.
5. **Puanlama.** Metin görevlerinde toplam 412 ölçüt var. Her ölçütün 0–4 arasındaki notu ağırlığıyla çarpılıp dörde bölünüyor. Toplam puana kritik hata kuralları uygulanıyor. [Hakem yönergeleri](docs/grading.md) ve [veri sözlüğü](docs/data.md) ayrıntıları içeriyor.

## Veriler ve doğrulama

| Dosya | İçerik |
|---|---|
| [Metin görevleri](data/text.jsonl) | 100 bağlam, 200 istem biçimi |
| [Araç senaryoları](data/tools.jsonl) | 30 istem ve izin verilen araç adları |
| [Puanlama anahtarları](data/rubrics.jsonl) | 130 görev için ağırlıklar ve kritik hata koşulları |
| [Hakem puanları](results/scores.jsonl) | 2.990 satırda iki hakemin ölçüt notları, ham ve nihai puanları |
| [Örnek yanıtlar](results/examples.jsonl) | A05 için üç yanıt ve araç çağrıları |
| [Sıralama](results/leaderboard.csv) | Her iki hakem için metin ve araç ortalamaları |

Python 3.10 veya üstü ile repo kökünde çalıştırın. Ek paket, API anahtarı veya model çağrısı gerekmez.

```bash
python scripts/verify.py
python scripts/verify_workflows.py
python scripts/verify_code_metrics.py
```

Betik 5.980 puanı ve 52 ortalamayı yeniden hesaplar. Hakemlerin kararlarını bağımsız olarak doğrulamaz. Ham oturumlar, tüm model yanıtları, eksiksiz işlem günlükleri ve araç çalıştırma ortamı paylaşılmadığından bu paketle bütün deneyi baştan çalıştırmak mümkün değildir.

[Dosya doğrulama özetleri](SHA256SUMS) · İlk altı modelin arşivi [72 görev çifti](results/TR100-72.csv) ve [48 rol yanıtı](results/TR100-48.csv) içeriyor. Bu kayıtlar 13 modellik sonuçlara dahildir.

## Sınırlılıklar

Görevler tek bir kişinin çalışma alışkanlıklarını yansıtıyor. Aynı oturumdan gelen görevler ilişkili olabilir. Hakemler yapay zekâ modelleri ve puanlar insan denetimiyle doğrulanmadı. Küçük farkları kesin üstünlük olarak yorumlamayın. Bulut karşılaştırması seçilen üç ekonomik modelle sınırlı.

**Sürüm** · TR100 v2.3 / R1 + U1 + W2 · Aralık 2026

**Atıf** · mertgurlek (2026). *TurkishRealWorldBench — TR100*. [GitHub](https://github.com/mertgurlek/TurkishRealWorldBench)

Bir ölçüt veya puanla ilgili itirazınız varsa görev kodu, model ve gerekçeyle bir issue açabilirsiniz. Özel sohbet kayıtlarını eklemeyin.
