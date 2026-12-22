# TR100 · Denetim ve düzeltmeler

[26 sayfalık rapor](../reports/Turkce-Asistanlar-TR100.pdf) · [Etkileşimli karşılaştırma](https://www.mertgurlek.com/tr100#karsilastirma) · [Tüm modeller](../assets/workflows.svg)

Denetim öncesi veri sürümü [1fd56c0](https://github.com/mertgurlek/TurkishRealWorldBench/tree/1fd56c0). Puanları değiştirmedik. Açıklamaları, görev sayısının birimini ve görselleri düzelttik. Sonnet 5.6 yöntem ve örnekleri inceledi. Aritmetik kontrolleri ayrıca kodla yaptık. Bu süreç insan değerlendirmesi yerine geçmez.

## Bölüm I

İlk planda ana hakem GPT-6.1 Terra idi. Son kontrol için sonradan eklenen Gemini 4 Neon’un puanlarını ana tabloda kullandık. Bu seçim önceden sabitlenmedi. 2.990 kayıttaki 5.980 puanı ölçüt notlarından yeniden hesapladık. İki hakemin ortalama mutlak farkı 6,87 puan. 408 kayıtta fark en az 20 puan.

- Kritik tavanlar Neon’da 205 metin ve 9 araç, Terra’da 398 metin ve 11 araç puanını düşürdü. İki hakemin ham metin ortalamalarında DeepSeek ilk sırada. Tavanlardan sonra Terra’da Luna ilk sıraya geçti. Nihai araç sıralaması iki hakemde de aynı.
- Metinde Turkish Gemma ile Qwen arasındaki Neon farkı 1,47 puan. %95 aralık −4,67 ile +7,46. Görev seçimine bağlı bu belirsizlik kesin bir üstünlük iddiasını desteklemiyor.
- Claude ve Codex kaynaklarını eşit ağırlıklandırıp her kaynağın içinde oturumları yerine koyarak 20.000 kez örnekledik. Araçlarda örnekleme birimi senaryodur. İki istem biçimini aynı görev içinde eşleştirdik. 384 artış, 623 eşitlik ve 293 düşüş gördük. Ortalama fark +2,69 ve %95 aralık +0,56 ile +5,16.
- **Düzeltme.** 390 araç kaydından 62’sinde en az bir işlem girişimi engellendi. Bu kayıtlar 10 ayrı senaryoya ait ve toplam 202 engellenen girişim içeriyor. Yedi kayıtta geçersiz JSON görüldü.
- **A05.** Üçüncü ölçütün özgün metni “Hariç bırakılan B anlaşılır” idi. Kullanıcı dışlama gerekçesini açıkça istemedi. Turkish Gemma’nın aynı yanıtına bu ölçütte Neon 0/4, Terra 3/4 verdi. Toplamlar 80 ve 95 oldu.

### Hakem kararlarını inceleme

100 metin görevi ve 30 araç senaryosunun her birinde, iki hakemin puan farkının en büyük olduğu bir yanıtı seçtik. Eşit farkta ilk kaydı aldık. Aday adlarını göstermeden Sonnet 5.6’dan iki kararı yorumlamasını istedik. 18 örnekte Neon, 45’inde Terra, 11’inde iki karar için de güçlü itiraz bildirdi. 35 örneği yorum farkı olarak ele aldı, 21’inde belirgin sorun görmedi. Bu 74 itiraz kesinleşmiş hata sayısı değildir. Özellikle en yüksek farkları seçtiğimiz için bunlardan genel hata oranı hesaplanamaz.

## Bölüm II · İlk altı modelin denetimi

[Genişletilmiş sonuçlar](workflows.md) 13 modeli içerir.

Kodda yalnız son teslim, mimaride hâlâ geçerli tüm kararlar, rolde dört tur puanının ortalaması esas alındı. Kod için yeniden yürüttüğümüz 96 teslimin kayıtlı sonuçları değişmedi. 68 teslim testlere ulaştı, 21’i yüklenemedi, 7’sinde beklenen fonksiyon bulunamadı. Mimaride yalnız son yanıt ortalaması 32,55 iken tüm konuşma ortalaması 41,25 oldu.

Rol puanlarında tek mesaj yanıtları ayrı ayrı, rol görevlerindeki ilk iki hakem oturumunda ise aynı görev ve mesaj sırasındaki altı yanıt birlikte sunuldu. Üçüncü görüş yalnız ayrışan örneklerde alındı. Yönerge ve toplu sunum etkisini hakem değişkenliğinden ayıramıyoruz. Aynı P02 son yanıtında Kıvılcım Bilge’nin ilk değerlendirmesi 78,75, yeni dördüncü tur puanı 55,00. Denetçi ve ikinci bölümün hakemi aynı model ailesinden. Bağımsız bir insan doğrulaması yapmadık.

**Duyarlılık kontrolü.** Son sütunda yalnızca iki rol görevinde yeni dördüncü tur puanını kullanarak 12 görevlik ortalamayı yeniden hesapladık. Genel sıralama ve tek mesaja göre farkların yönü korunuyor. Dört tur daha yüksek toplam üretim hakkı sağladı. 33 yerel konuşmada hem token tavanı hem tekrar kontrolü değişti.

| Model | Tek Mesaj | Çok Turlu Diyalog (4 Tur) | Rol için yalnız yeni son tur |
|---|---:|---:|---:|
| GPT-6 Luna | 94,27 | 93,75 | 93,70 |
| Claude Haiku 5.5 | 89,79 | 83,46 | 82,97 |
| Qwen3.5 9B | 41,72 | 57,64 | 55,89 |
| Turkish Gemma 9B v0.1 | 44,06 | 37,49 | 34,64 |
| Bilge 9B Talimat | 10,99 | 23,85 | 22,14 |
| Kıvılcım Bilge 9B | 12,76 | 17,53 | 16,46 |

## Yeniden hesaplama

Repo kökünde Python 3.10+ ve Node.js 22 ile çalıştırın.

```sh
python scripts/verify.py
python scripts/verify_workflows.py
python scripts/verify_checks.py
node scripts/verify_bootstrap.cjs
```

[Örnekleme grupları](../results/audit/groups.json) yalnız bu veri için yeniden numaralandırılmış oturum kümelerini gösterir. [Belirsizlik ve sıralama](../results/audit/bootstrap.json) dosyası referans değerleri içerir. [Test kayıtları](../results/audit/checks.json) ile işlev notlarının uyumu sınanır. Bu komutlar özel konuşmaları, aday kodunu veya dış model çağrılarını tekrar çalıştırmaz.
