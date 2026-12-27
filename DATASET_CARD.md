# TR100 · Türkçe gerçek kullanım görevleri

**v2.4 · Türkçe · Aralık 2026 · Mert Gürlek**

[Ek çalışmada](docs/v24.md) 14 modelin ortak hakem ortalamalarını, Base ve Alican Kiraz’ın 230’ar puanını ve 30 görev × 2 model × 5 koşul tablosunu yayımladık. 60 örneksiz kayıt tam koşuyla ortaktır. Ek deney önceki 13 modelin ölçümlerini değiştirmez. Aşağıdaki özgün veri tanımı ilk iki bölüm içindir.

[Veri sözlüğü](docs/data.md) · [Protokol ve çalıştırma](harness/README.md) · [Atıf](CITATION.cff) · [Lisans](LICENSE)

## Ne ölçüyoruz?

Claude ve Codex kullanan bir kişinin işlerinden uyarlanan görevlerde 13 asistanın yanıtlarını karşılaştırıyoruz. Türkçe bir talebi izleme, hesap yapma, araç seçme, kod üretme, mimari kararları ve editör talimatlarını sürdürme örneklerini kapsıyoruz. Hedef kitle araştırmacılar ve Türkçe asistan seçen geliştiriciler.

## Örneklem ve birim

| Bölüm | Girdi | Çıktı |
|---|---|---|
| I · Metin | 50 Claude ve 21 Codex oturumundan 50’şer görev, her biri iki biçimde | 2.600 yanıt |
| I · Araç | 30 ayrı senaryo, en fazla yedi çağrı | 390 sonuç ve araç adımı dizileri |
| II · İş akışı | 8 kod, 2 mimari, 2 editörlük görevi, tek mesaj ve dört tur | 156 görev çifti, 780 ana mesaj |
| II · Seçili tekrarlar | Sınıra ulaşan 76 yerel konuşma | 193 ek mesaj, bağımsız görev sayılmaz |

Görevleri yeniden yazdık, özel bağlamı ayıkladık, kişileri ve sayıları değiştirdik. Birinci bölümdeki 100 metin görevinin 35’i kolay, 50’si orta, 15’i zor olarak etiketlendi. Pilot görevleri değerlendirme kümesine dahil değil. Araç senaryoları gerçek hesaplarda işlem yapmaz. Canlı kaynaklar zamanla değişebilir.

## Nasıl yorumlanmalı?

Birinci bölümde metin ve araç puanları ayrı. Ana tabloda Gemini 4 Neon, karşılaştırmada GPT-6.1 Terra var. İki hakem arasındaki ortalama mutlak fark 6,87 puan. 408/2.990 kayıtta fark en az 20 puan. İnsan doğrulaması sınırlı. Önceden ana hakem olarak belirlenen Terra yerine Neon sonuçları öne çıkarıldı. Her ikisinin notlarını paylaşıyoruz.

İkinci bölümde Sonnet 5.6 oturumları ölçütleri değerlendirdi. Kodun işlevsel test sonuçları hakem puanından ayrıdır. Çok tur daha fazla toplam yanıt alanı sağlar. Tekrar koşulunda hem üst sınır hem tekrar kontrolü değişti. İki bölümün puanları birleştirilmez.

## Örneklem duyarlılığı

Görevleri eşit ağırlıklandırmak en fazla dokuz görev sağlayan bir oturuma daha fazla ağırlık verir. Alternatif hesapta her oturumun Neon metin ortalamasını alıp 71 ortalamayı eşit ağırlıklandırdık. Böylece Claude ve Codex kaynaklarının ağırlıkları da değişiyor. [Sonuçlar](results/session-means.csv) ana sıralamanın yerine geçmez.

## Uygun kullanım ve sınırlar

Bu, Türkçe konuşanların tamamını temsil eden rastgele örneklem değildir. İki mimari veya editörlük işiyle genel yeterlik çıkarımı yapılamaz. Tek bir değerlendirme kümesi var. Eğitim ve doğrulama ayrımı yok. Görevler, yanıtlar ve anahtarlar yayımlandı. Bunlarla eğitilmiş modelleri bağımsız bir değerlendirme gibi karşılaştırmayın.

Ham oturumları, kullanıcı hesaplarını, sağlayıcı günlüklerini ve iç düşünme metinlerini paylaşmıyoruz. Model metinleri yanlış bilgi veya çalıştırılabilir kod içerebilir. Çıktıları güvenilmeyen veri olarak işleyin. Kişisel bilgi şüphesinde içeriği tekrar yayımlamadan görev kodu ve dosya adını [iletişim sayfasından](https://www.mertgurlek.com) bildirin.

## Katkılar ve kullanım koşulları

İlk bölümün istatistiksel analizlerini Rabia İnci Eryılmaz yaptı. v2.3.1 oturum duyarlılığı ek bir hesaplamadır. Özgün veri, rapor ve görseller CC BY 4.0, yazılım MIT kapsamındadır. Üçüncü taraf içerikleri ve model çıktıları için [lisans kapsamını](LICENSE) inceleyin.
