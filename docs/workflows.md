# Çok Turlu Diyalog ve Bağlam Koruma Performansı

[Tam rapor](../reports/Turkce-Asistanlar-TR100.pdf#page=20) · [Etkileşimli sonuçlar](https://www.mertgurlek.com/tr100#dort-tur) · [12 görev ve ağırlıklar](../data/workflows.jsonl)

Tek Mesaj koşulunda gereksinimleri birlikte verdik. Çok Turlu Diyalog koşulunda aynı görev dört kullanıcı mesajı ve dört yanıttan oluştu. Konuşmalar bağımsız başladı. Mesajlar önceden sabitlendi. Adaylar araç kullanmadı.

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

[13 model](../results/TR100-comparison.csv) · [156 eşleşme](../results/TR100-156.csv) · [104 editör yanıtı](../results/TR100-104.csv) · [Hakem notları](../results/workflows.jsonl)

### Kodlama ve yanıt sınırı

208 kod tesliminde çalışabilirliği, fonksiyon doğruluğunu ve üretim güvenilirliğini ayrı ölçtük. İlk koşulda hedef 2.048 tokendı. Sınıra ulaşan 76 yerel konuşmayı 8.192 token üst sınırı ve otomatik tekrar kontrolüyle yeniden tamamladık. Bağlama sığmayan 1 konuşmada ilk puanı koruduk. T1’in ilk aşamada boş kalan 35 yanıtının 19 tanesinde ikinci koşulda görünür metin oluştu. Bu sayı kodun doğruluğunu göstermez.

[Üç ölçütte sıralamalar](../results/TR100-code-ranking.csv) · [İlk teslimler](../results/TR100-code-baseline.csv) · [Güncel teslimler](../results/TR100-code-updated.csv) · [Tekrarlanan kod konuşmaları](../results/TR100-code-pairs.csv)


## Puanlama

Sonnet 5.6 aday adlarını görmeden iki ayrı oturumda ölçütleri 0–4 arasında puanladı. Fark 10 puanı geçtiğinde veya herhangi bir ölçütte en az iki basamak ayrışma olduğunda üçüncü görüşü aldık. Toplamların ortancasını kullandık. Aynı hakem ailesindeki oturumlar insan denetimi yerine geçmez. Editörlükte aynı turun yanıtları çalışma grubuna göre birlikte sunuldu. İlk altı model, sonraki altı yerel model ve DeepSeek ayrı gruplarda değerlendirildi. İki mimari ve iki editör görevinden genel yetenek sıralaması çıkarılamaz.

## Kod ölçütleri

Sekiz görevin 76 kontrolünü yalıtılmış ortamda kullandık. Her model için koşul başına sekiz teslim var. Ortalamada görevler eşit ağırlıklı.

- **delivery** teslim edilen kod bloğunun testlere ulaşma yüzdesi. Sıfır test geçmek yükleme hatası sayılmaz.
- **accuracy** örnek ve test bölümleri ayrılınca her teslimde geçen test yüzdelerinin ortalaması. Eksik veya yüklenemeyen işlev sıfır alır.
- **reliable** son teslimde işlev tanımı bulunan ve hiçbir turda tekrar, kesilme veya boş yanıt görülmeyen konuşma yüzdesi.

Kapanmayan Markdown kod bloklarını yanıt sonuna kadar okuduk. İşlev mantığını onarmadık. Ayrıştırma ve tekrar kuralları sezgiseldir. Bu teknik ölçütleri güncel kodla tüm modellere uyguladık ve özgün hakem notlarını koruduk. Yüzdeleri hakem puanına eklemedik.

Luna ve Haiku sınırı istemde aldı. DeepSeek API üst sınırı kullandı. Bulut yanıtlarını sabit tuttuk. Yalnız sınıra takılan yerel konuşmaların ilk mesajdan tekrar edilmesi ve tekrar kontrolünün de değişmesi nedeniyle farklar saf token etkisi değildir. Yedi boş T1 örneğini aynı ayarlarla yeniden ürettiğimizde düşünme etiketi 2.048 tokenda henüz kapanmamıştı. Bu gözlemi 35 yanıtın tümüne genellemedik.

[Özet ve dışarıda kalan tekrarlar](../results/summary.json) · [İlk altı modelin denetimi](audit.md)
