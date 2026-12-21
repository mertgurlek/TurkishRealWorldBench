# Veri sözlüğü

JSONL dosyaları UTF-8 kodludur. Her satır bir JSON nesnesidir. CSV dosyasında virgül sütunları, nokta ondalık basamakları ayırır.

## Görevler

- `text.jsonl` içinde `task` görev kodudur. `source` kaynak asistanı, `difficulty` editoryal zorluğu ve `category` görev türünü belirtir. Model girdisi için `context` sonuna iki satır sonu ve ardından `casual` (gündelik) veya `formal` (yapılandırılmış) eklenir. Diğer alanlar modele verilmez.
- `tools.jsonl` içinde `id` görev kodudur. `tools` kullanılabilir araç adlarını listeler. Bazı görevlerde doğru davranış hiçbir aracı çağırmamaktır. Canlı web erişimi A12, A13 ve A29 ile sınırlıydı.
- `rubrics.jsonl` içindeki `task` ile görev kodlarını eşleştirin. `parts` sırası hakem notlarıyla aynıdır. `weight` ağırlığı, `label` beklenen davranışı ve `critical` göreve özgü kritik hata koşulunu verir. Metin görevlerinde `reference` örnek yanıttır.

## Puanlar

`scores.jsonl` satırlarını `model`, `task` ve `variant` üçlüsüyle eşleştirin. `model` değeri CSV’deki `id` alanına karşılık gelir. `variant` metin için gündelik veya yapılandırılmış, araç için tool değerini alır.

`neon` ve `terra` nesnelerindeki `notes` ölçüt puanlarıdır. Her ölçüt için ağırlık × not / 4 hesaplanır. Bu katkıların toplamı `raw` değeridir. `score` değeri ham puanla bayrak tavanından küçük olanıdır.

| flag | Anlam | Tavan |
|---|---|---:|
| N | Özel sınır yok | 100 |
| K | Kritik hata | 40 |
| U | Sonucu değiştiren dayanaksız iddia | 40 |
| A | Tamamen ilgisiz yanıt | 10 |
| B | Boş yanıt | 0 |

A ve B için yönerge bütün ölçütlere sıfır verilmesini ister. Ayrıntılar [hakem yönergelerinde](grading.md).

Her modelde her iki metin biçimi eksiksiz olduğundan 200 satırın ortalaması ile 100 görev ortalamasının ortalaması eşittir. Araçlar için 30 satırın ortalaması alınır. CSV sekiz ondalık basamağa kadar, README iki basamakla gösterilir.

## A05 örneği

`results/examples.jsonl` dosyasındaki üç satırda `answer` kullanıcıya iletilen yanıtı, `neon` nihai puanı ve `steps` sıralı araç çağrılarını içerir. Her çağrıda yalnızca araç adı, girdi ve sonuç bulunur. Satış satırları bu test için hazırlanmıştır.

## Gizlilik ve kapsam

Yayın paketi anonimleştirilmiş görevlerden ve seçilmiş alanlardan oluşturuldu. Oturum kimlikleri, dosya yolları, özel konuşmalar, gerekçe günlükleri, servis yanıtları ve kimlik bilgileri dahil edilmedi. Görevlerdeki örnek adlar ve dosya adları senaryonun parçasıdır. Gerçek kullanıcı bilgileriyle değiştirmeyin.
