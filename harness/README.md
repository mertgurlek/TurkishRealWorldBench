# TR100 · Deney araçları

Bu dizin üç ayrı iş için kullanılabilir. Kayıtları doğrulamak model veya Docker gerektirmez. Yeni üretimler için çalışan bir yerel sunucu, kod yürütmek için önceden hazırlanmış yalıtılmış bir Docker ortamı gerekir. v2.3.1 hazırlanırken yeni yanıt üretilmedi.

## Girdileri oluşturma

Depo kökünde Python 3.10+ ve Node.js 22 kullanın.

```sh
python -X utf8 harness/run.py --task CL11
python -X utf8 harness/run.py --task K01
```

Varsayılan komut yalnız istemleri yazar. Görev filtresi olmadan model başına 254 iş tanımı listeler. Araç istemleri tools.mjs içinde duruma göre oluşur. Açıkça `--run --port 8080` verilirse istemler sırayla 127.0.0.1 üzerindeki llama.cpp uyumlu sunucuya gider. Bir seferde tek model yükleyin. Sonuçları mevcut sonuç klasörünün dışında tutun. Bu istemci ilk koşul için bir referans uygulamadır. Model indirme, ücretli bulut erişimi, yeniden hakemlik ve otomatik tekrar içermez.

## Araçlar

`node harness/tools.mjs` standart girdiden her satırda bir JSON nesnesi alır. A05 için örnek sıra aşağıdadır.

```jsonl
{"op":"start","id":"A05"}
{"op":"act","tool":"oku","arg":"satis.csv"}
{"op":"state"}
{"op":"close"}
```

Geçici örnek dosyaları her başlangıçta yeniden kurar. A12, A13 ve A29 için ağ varsayılan olarak kapalıdır. Canlı veriyi özellikle isteyenler TR100_LIVE_WEB ortam değişkenini 1 yapabilir. Kayıtlı çağrılar results/answers.jsonl içindedir. Tarihsel servis yanıtlarının aynısı garanti edilmez.

## Kod kontrolleri

checks.py dosyasındaki cases işlevi K01–K08 için 76 örnek tanımlar. Docker imajları checks.py içinde içerik özetiyle sabitlenmiştir. K04 ve K07 TypeScript, diğerleri Python kullanır. Docker kurulumu ve imajlar hazır olduğunda yalnızca inceleyip onayladığınız bir kaynak dosyası için `python harness/evaluate.py K01 yanit.txt` kullanılabilir. Komut hem teslim edilen bloğu hem de örnekleri ayrılmış işlevi çalıştırır. Ağ kapalı, dosya sistemi salt okunur, kaynaklar sınırlıdır. Tanımadığınız kodu kendi çalışma ortamınızda çalıştırmayın. Otomatik doğrulama kodları yürütmez.

## Tarihsel ayarlar

- [Model kimlikleri ve ağırlık özetleri](../data/models.jsonl) yerel GGUF dosyalarını ve Bölüm I bulut rotalarını tanımlar. Ağırlıklar dağıtılmaz. Yerel ortam llama.cpp b13523, Vulkan, RTX 5060 Ti 16 GB. Sıcaklık 0, tohum 42, tekrar cezası 1,0. Destekleyen sohbet şablonlarında enable_thinking=false istendi.
- I. bölümde yerel bağlam 4.096, metin sınırı 2.048, araç adımı 300 token. OpenRouter metin ve araç çağrıları aynı çıktı tavanlarını hedefledi. Sağlayıcının açıklamadığı ayarlar varsayılmamalı.
- Kıvılcım Bilge özel şablon ve kaynak tokenizer ile token kimliklerine çevrildi. completion çağrısı im_end ve im_start belirteçlerinde durdu. Bu modele genel sohbet istemcisini doğrudan uygulamak tarihsel koşulu yeniden üretmez. [Yerel dosya özetleri](../data/runtime.json) kimlik kontrolü içindir.
- II. bölümde yerel ilk çıktı hedefi 2.048 token, sunucuda istenen bağlam 12.288. Luna ve Haiku abonelik istemcilerinde sınır talimatla verildi. DeepSeek için OpenRouter üst sınırı 2.048 ve sıcaklık 0. Tek mesaj ve çok tur ayrı konuşmalardır.
- Seçilen yerel konuşmalar ilk mesajdan başlayarak 8.192 çıktı sınırıyla tekrarlandı. İstenen bağlam Turkish Gemma v0.1 için 12.288, diğerlerinde 36.864 olup etkin model sınırı daha düşük olabilir. Kumru K03 çok tur bağlama sığmadığı için ilk sonuç korundu. Tekrar algılama kuralı repetition.py içindedir. Hangi konuşmanın kullanıldığı results/workflows.jsonl içindeki replay listesinde bulunur.

Özel istemci oturumları, lisanslı ağırlıklar ve sağlayıcı sürümleri olmadan birebir yeniden üretim garanti edilemez. [Hakem yöntemi](../docs/workflows.md) ve [kayıt denetimi](../docs/audit.md) ayrı belgelenmiştir.