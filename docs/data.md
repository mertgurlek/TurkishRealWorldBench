# Veri sözlüğü

JSONL dosyaları UTF-8 kodludur. Her satır bir JSON nesnesidir. CSV biçimini dosya adına göre seçin. UTF-8 BOM işaretini okuyabilmek için Python’da utf-8-sig kullanılabilir.

| results/ dosyaları | Sütun ayracı | Ondalık |
|---|---|---|
| leaderboard.csv ve session-means.csv | virgül | nokta |
| TR100-*.csv | noktalı virgül | virgül |

**Kayıt anahtarları**

- answers.jsonl ve scores.jsonl için model, task, variant birleşimi benzersizdir. answer görünen son metindir. Boş yanıtlar da tutulur. Araç çağrıları steps dizisinde tool, arg, result alanlarını içerir.
- turns.jsonl için model, task, mode, turn, source kullanılır. base ilk koşu, replay ise seçili tekrar kaydıdır. Tekrarlanan tüm konuşmalarda ilk turdan itibaren replay satırlarını kullanın. Aynı konuşmayı iki kez saymayın.
- workflows.jsonl içindeki single, last, conversation ve turns hakem notlarıdır. single_score tek mesaj, final_score güncel çok turlu puandır. replay listesi hangi koşulun değiştirildiğini belirtir.
- TR100-156 ve TR100-104 güncel görev çiftleri ve rol turlarıdır. TR100-72 ve TR100-48 yalnız arşivdir. TR100-comparison iki bölümün ayrı sonuçlarını verir. TR100-code-baseline ile TR100-code-updated dosyaları model, task, mode ile eşleşir. pairs tekrarları, ranking sıralamaları gösterir. [Ölçütler](workflows.md)
- models.jsonl içindeki id kısa model kodudur. Bazı CSV tablolarında name kullanılır. session-means.csv içinde task_mean ana metin ortalaması, session_mean oturum ortalaması, delta ikinci değerden ilk değerin çıkarılmasıdır.
- redacted=true görünen yedi kayıtta örnek e-posta, UUID veya haricî alıntı maskelendi. Puanlar maskelemeden önceki kayıtlar üzerinden verilmiştir.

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

Yayın paketi anonimleştirilmiş görevlerden ve seçilmiş alanlardan oluşturuldu. Oturum kimlikleri, kullanıcının yerel dosya yolları, özel konuşmalar, gerekçe günlükleri, ham servis günlükleri ve kimlik bilgileri dahil edilmedi. Görevlerdeki örnek adlar ve dosya adları senaryonun parçasıdır. Gerçek kullanıcı bilgileriyle değiştirmeyin.
