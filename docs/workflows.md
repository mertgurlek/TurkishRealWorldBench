# Bölüm II · Çok Turlu Diyalog ve Bağlam Koruma Performansı

Tek Mesaj koşulunda tüm gereksinimleri birlikte verdik. Çok Turlu Diyalog (4 Tur) koşulunda aynı gereksinimleri tek konuşmada adım adım ilettik. Her tur bir kullanıcı mesajı ve modelin yanıtından oluştu.

[İki bölümün tam raporu](../reports/Turkce-Asistanlar-TR100.pdf#page=20) · [Etkileşimli sonuçlar](https://www.mertgurlek.com/tr100#dort-tur)

İlk bölümde gündelik ve yapılandırılmış istemleri **ayrı** konuşmalarda sınadık. Burada farklı bir soruya odaklandık. Aynı işi bir kerede tarif etmek ile dört mesaja bölmek sonuçları nasıl etkiliyor?

Altı modele dörder kod üretimi ve bakım görevi, iki mimari ve iki editör görevi verdik. Modelleri sırayla çalıştırdık. Her görev için sıfırdan bir tek mesaj oturumu ve dört turlu bir konuşma başlattık. Kullanıcı mesajlarını önceden sabitledik. Adaylar araç kullanmadı. Her koşulda görevler eşit ağırlıkta olduğu için 12 puanın sekizi koddan geliyor.

## Sonuçlar

| Model | Tek Mesaj | Çok Turlu Diyalog (4 Tur) | Fark |
|---|---:|---:|---:|
| GPT-6 Luna | 94,27 | 93,75 | −0,52 |
| Claude Haiku 5.5 | 89,79 | 83,46 | −6,33 |
| Qwen3.5 9B | 41,72 | 57,64 | +15,92 |
| Turkish Gemma 9B v0.1 | 44,06 | 37,49 | −6,58 |
| Bilge 9B Talimat | 10,99 | 23,85 | +12,86 |
| Kıvılcım Bilge 9B | 12,76 | 17,53 | +4,77 |

Dört turda Qwen kod bakımında 44,38 puan kazandı. İki mimari görevde Turkish Gemma (32,50) ve Qwen (31,88) başa baştı. Bilge Talimat iki editör görevinin ortalamasında 63,13 ile en yüksek yerel puanı aldı. İki editör görevi genel kişilik testi olarak yorumlanamaz.

## Aynı yanıtları iki yöntemle inceledik

- **Kod** · Son teslimi kullandık. İşlev 50, sözleşme 25, testler 15, teslim 10 puan. İlk uygun kod bloğunu izole Python 3.11 veya Node 24 ortamında görev başına 12, 9, 8, 9, 10, 8, 7 ve 13 örnekle kontrol ettik. Geçen örnek oranı sıfırsa 0, sıfırdan yüksek ama %50 altındaysa 1, %50 ila %75 altındaysa 2, %75 ve üstünde 3, tam başarıda 4 kademe verdik. Ana fonksiyonu ayrıca ayırdığımız tanı denemeleri puanı değiştirmedi.
- **Mimari** · Son özetin atladığı geçerli kararları da hesaba kattık. Açık düzeltmeler önceki kararın yerini aldı. Çözülmemiş çelişkileri koruduk. Kapsam 30, tutarlılık 35, aşamalı teslim 20 ve gerekçe 15 puan. Son yanıt ortalaması 32,55, tüm konuşma 41,25, tek mesaj 41,46 oldu. Bu değişim aynı konuşmaların yeniden değerlendirilmesinden kaynaklanıyor.
- **Editör rolleri** · Her turda hakeme o ana kadarki kullanıcı şartlarını ve o turun yanıtını verdik. Aynı görev ve tur için adaylar rastgele kimliklerle gruplandı. Rol 30, güncel isteği uygulama 35, geçerli verileri koruma 25, biçim 10 puan. İlk turda ilk isteğin yerine getirilmesini ve başlangıç verilerini esas aldık. P02’de 30 sayısı ikinci turda 32 oldu, dağılımı doğrulama talebi dördüncü turda geldi. P01’de tam üç satır ve sıralı başlıkları, P02’de en çok 60 kelimeyi kontrol ettik. Dört ayrı puanın aritmetik ortalamasını aldık. Eski son yanıt ile yeni dördüncü tur farklı oturumlarda puanlandığı için aralarındaki farkın bir bölümü hakem değişkenliğini yansıtabilir.

Hakem istemcisi kullanım kayıtlarında Claude Sonnet 5.6 kimliğini kontrol ettik. Bazı ilk koşu kayıtlarında istemci sürüm uyarısı vardı. Model adlarını gizledik. Aynı hakemin iki oturumunda 0–4 arasındaki her notu ağırlığıyla çarpıp dörde böldük ve topladık. İki toplam arasında 10 puandan fazla veya herhangi bir ölçütte en az iki kademe fark varsa üçüncü görüş aldık. Ortancayı kullandık. 48 rol yanıtının beşi üçüncü görüş gerektirdi. Tek mesaj puanları değişmedi. Dört tur ortalaması ilk yöntemde 50,26 iken nihai yöntemde 52,29 oldu. Sıralama değişmedi.

## Bütçe ve kapsam

İlk 360 yanıttan sonra 2.048 tokena ulaşan 33 yerel konuşmayı baştan, 8.192 üst sınırı ve otomatik tekrar durdurmayla yeniden çalıştırdık. Bu 78 mesaj ilk karşılıklarının yerine geçti. 26 mesaj tekrarda durdu, sekizi yine sınıra ulaştı. İki koşul aynı toplam üretim bütçesine sahip değil. Bulut istemcilerinde 2.048 sınırını yalnızca talimatla ilettik. Dört tur farkı, ek bütçe ve konuşma biçiminin birlikte etkisini içeriyor.

[Denetim ve son tur duyarlılık tablosu](audit.md)

## Dosyalar ve doğrulama

- [12 görev ve ölçütler](../data/workflows.jsonl) · P02’nin genel kabul ölçütündeki 32 sayısı nihai durumdur.
- [Kör oturumların ölçüt notları](../results/workflows.jsonl) · single ve last ilk değerlendirme, conversation mimari, turns rol notları. replay alanı yenilenen koşulları belirtir.
- [72 eşleşme](../results/TR100-72.csv) · Mimari güncel sütununda yalnız mimari değişti. Nihai dört tur sütununda roller de güncellendi. Ham puanlar yuvarlama öncesi değerlerdir.
- [48 tur ve gerekçeler](../results/TR100-48.csv) · Gerekçeler hakem yorumlarıdır.
- [İki bölümün ortak altı modeli](../results/TR100-comparison.csv) · İlk iki puan Gemini 4 Neon’a aittir. Kod, bakım, mimari ve rol sütunları dört turlu koşulu gösterir. CSV ayıracı noktalı virgül, ondalık işareti virgüldür.

`python scripts/verify_workflows.py` yayımlanan notlardan puanları hesaplar. Ham konuşmaları veya özel proje dosyalarını yayımlamıyoruz. Betik hakemlerin yorumlarını ve kod çalıştırma sonuçlarını doğrulamaz.
