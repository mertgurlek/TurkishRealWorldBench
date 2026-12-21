# TurkishRealWorldBench · TR100

**13 model · 100 Türkçe görev · 30 araç senaryosu · 2.990 sonuç**

[Etkileşimli araştırma](https://mertgurlek.com/tr100) · [Bir sayfalık özet](reports/TR100-Kisa-Ozet.pdf) · [Araştırma raporu](reports/Turkce-Asistanlar-TR100.pdf) · [Görev rehberi](reports/TR100-Gorev-Rehberi.pdf) · [Puan tablosu](results/leaderboard.csv) · [English](docs/English.md)

Claude ve Codex ile çalışırken verdiğim görevleri yerel Türkçe modeller ne kadar iyi yapabiliyor? Bunu ölçmek için 71 oturumdan 100 görev uyarladım. Her görevi hem gündelik bir mesaj hem de yapılandırılmış bir prompt olarak sordum. Dosya okuma, web araştırması ve işlem doğrulama gibi işler için 30 ayrı araç senaryosu ekledim.

![Altı görev türünde beş YTÜ COSMOS modeli ve iki Bilge uyarlamasının metin puanları](assets/tasks.svg)

**Turkish Gemma 9B v0.1** bu yedi model arasında altı kategoride de ilk sırada. İki Bilge uyarlamasının güçlü olduğu alan metin yazımı. Örneğin Bilge 9B Talimat, yazımda 75,4 ve hesaplamada 35,8 puan aldı. Bu iki uyarlamanın sonuçları temel Bilge 9B modeline atfedilemez.

## Promptu yapılandırınca ne değişti?

1.300 eşleştirmede puan ortalama **2,69 puan arttı**. 384 yanıtın puanı yükseldi, 623’ü aynı kaldı ve 293’ü düştü.

**CX54 · Yazılı bilgiden tek cümlelik yönlendirme üretme**

Modele ekran görüntüsü veya kaynak kodu verilmedi. Her iki istemde de modelin aldığı bağlam şu cümleydi.

> Eşitle düğmesi sağ üstteki Profil menüsünde, Ayarlar satırının hemen altında.

| İfade biçimi | Kullanıcının isteği | Bilge 9B Talimat | Turkish Gemma 9B v0.1 |
|---|---|---:|---:|
| Gündelik | nereye tıklayacağımı menü yön ve yanındaki satırla tek cümlede tarif et | 40 | 100 |
| Yapılandırılmış | Eşitle düğmesinin konumunu menü, yön ve komşu satırla tek cümlede anlat. | 100 | 40 |

İlkinde Talimat düğmenin adını “Eşittir” olarak değiştirdi. İkincisinde Turkish Gemma kaynakta bulunmayan bir ok işareti ekledi. [Model yanıtlarını okuyun](results/examples.jsonl).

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

## Nasıl ölçtüm?

1. **Görev seçimi.** Claude ve Codex oturumlarından 50’şer görev uyarladım. Pilot oturumları ve eski yanıtları dışarıda bıraktım. İsimleri ve sayıları değiştirdim. Zorluk etiketleri benim sınıflandırmama dayanıyor. 35 kolay, 50 orta ve 15 zor görev var.
2. **Metin.** Her model 100 görevi iki ayrı bağlamda yanıtladı. Çıktıyı 2.048 token ile sınırladım. Yerel modeller sırayla çalıştı. İki sürümün ortalamasını alıp 100 görevi eşit ağırlıkla birleştirdim.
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
| [Örnek yanıtlar](results/examples.jsonl) | Üç modelin dokuz yanıtı |
| [Sıralama](results/leaderboard.csv) | Her iki hakem için metin ve araç ortalamaları |

Python 3.10 veya üstü ile repo kökünde çalıştırın. Ek paket, API anahtarı veya model çağrısı gerekmez.

```bash
python scripts/verify.py
```

Betik 5.980 puanı ve 52 ortalamayı yeniden hesaplar. Hakemlerin kararlarını bağımsız olarak doğrulamaz. Ham oturumlar, tam model yanıtları, işlem izleri ve araç çalıştırma ortamı paylaşılmadığından bu paketle bütün deneyi baştan çalıştırmak mümkün değildir.

## Sınırlılıklar

Görevler tek bir kişinin çalışma alışkanlıklarını yansıtıyor. Aynı oturumdan gelen görevler ilişkili olabilir. Hakemler yapay zekâ modelleri ve puanlar insan denetimiyle doğrulanmadı. Örneğin A05 anahtarı, kullanıcının açıkça istemediği bir dışlama açıklamasına da puan veriyor. Küçük farkları kesin üstünlük olarak yorumlamayın. Bulut karşılaştırması seçilen üç ekonomik modelle sınırlı.

**Sürüm** · TR100 v2.2 / R1 + U1 · Aralık 2026

**Atıf** · mertgurlek (2026). *TurkishRealWorldBench — TR100*. [GitHub](https://github.com/mertgurlek/TurkishRealWorldBench)

Bir ölçüt veya puanla ilgili itirazınız varsa görev kodu, model ve gerekçeyle bir issue açabilirsiniz. Özel sohbet kayıtlarını eklemeyin.
