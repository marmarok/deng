# Encam · Sonuçlar · Results

*30.12.2026*

**[Kurmancî](#kurmancî) · [Türkçe](#türkçe) · [English](#english)**

## Kurmancî

- **Guh:** Di xwendina dirêj û çîrokên xwezayî de guhê Deng ji modelên din ên ku me li wir pîvane kêmtir xeletiyan dike. Di hevokên kurt ên Common Voice de çar model ji me çêtir in.
- **Deng:** Di nav heft dengên ku me pîvane de yê herî zelal dengê Deng e. Ev zelaliyê nîşan dide, ne xwezayîbûnê.
- **Hîn ne baş e:** Sohbeta rojane. Ezmûna ku mirov nivîsa wê rast kirine hîn temam nebûye, ji ber vê yekê em nabêjin "guhê me sohbetê baş fêm dike". Awaza pirsan jî hîn qels e.
- Em encamên xirab jî dinivîsin. Hûrgilî li jêr, bi tirkî û îngilîzî.

## Türkçe

### Bugün neredeyiz

Kulak, 100 sözcükte yanlış yazılan sözcük (küçük olan iyi):

| Sınav | Meta'nın hazır modeli | Deng'in kulağı (U5) |
|---|---:|---:|
| Uzun okuma (FLEURS-Kobani, 499 kesit) | 30,0 | **25,2** |
| Kısa okuma (Common Voice 27, 500 kesit) | 16,3 | **13,9** |
| Doğal anlatı (DoReCo, 524 kesit) | 58,1 (daha büyük 3B model) | **48,5** |

Ses, 100 harfte yanlış duyulan harf: Deng 2,9 · ölçtüğümüz en yakın açık ses 5,4 · aynı temel model bizim eğitimimiz olmadan 31,2.

Sekiz kulak ve yedi ses aynı kayıtlarda yan yana ölçüldü. Bizi geçen modeller de tabloda. Kesit başına sayılar ve puanlayıcı açık: [pivan/kurmanci-benchmark](pivan/kurmanci-benchmark/). `python3 check.py` iki tabloyu yeniden kurar.

### Üç ayrı saat

"Kaç saat veriniz var" sorusunun üç ayrı cevabı var:

| Ne | Saat |
|---|---:|
| Bulduğumuz kaynaklarda duran (başlıktan tahmin, çoğu indirilmedi; 14.11) | ~110.000 |
| İşlenmiş ve Kurmancî denetiminden geçmiş (29.12) | 3.481 |
| Ses modelinin eğitimde gerçekten duyduğu | 33,5 |

### Kasım ve aralıkta ne denedik

| Soru | Cevap | Ne öğrendik |
|---|---|---|
| Daha çok insan yazılı okuma kulağı iyileştirir mi? | Eski sınavda evet (−1,38). Hiç duyulmamış okurlarda **hayır** (+0,15; aralık −0,05…+0,35) | Kazanç yeni okurda görülmeden sayılmaz. Yeni okur, yeni saatten değerli |
| Üç kulağın oylaması tek kulaktan iyi mi? | **Hayır**, 0,48 puan kötü | Aynı soydan kulaklar aynı yanlışı yapıyor |
| Yedi eğitim tek modelde birleşirse? | Okumada iyi (−0,94). Sohbette kanıt yok | Bu yüzden kullanılan kulak değişmedi |
| Beş aday yazı arasından dil modeli seçerse? | Okuma ve anlatıda ~1 puan iyi. Sohbette kanıt yok | Doğru yazı çoğu zaman adayların içinde, kulak onu seçemiyor |
| Kulak soruyu ezgiden duyuyor mu? | **Evet** (okuma sesinde): yalnız yazıdan %73, kulakla %87 doğru | Gerçek programlarda aynı başarı çıkmadı |
| Eğitimimiz Behdînî ağzında işe yaradı mı? | Çok az: harf hatası 7,02 → 6,79 | Beş konuşmacı; ağız için ayrı veri gerekiyor |
| Çok konuşmacılı veri sesi iyileştirir mi? | **Hayır**, harf hatası 0,67 puan arttı | Eski ses kaldı |
| Soru ezgisi okuma anında büyütülebilir mi? | Soru gibi duyulan pay %37 → %68, ama seyrek bozuk okumalar yüzünden kabul edilmedi | Kazanç, bozukluk pahasına alınmaz |
| "i" neden "î" gibi okunuyordu? | Ses renginden değil, örnek kaydın modele veriliş yolundan. Pay %5,5 → %0,4; harf hatası 4,9 → 2,0 | İki başarısız denemeden sonra bulundu |

Eksi sayı hatanın azaldığını gösterir. Sayılar farklı sınavlardan gelir; satırlar birbiriyle karşılaştırılmaz.

### Bu sayılara neden güvenilebilir

- **Kural sonuçtan önce yazılır.** Neyin başarı sayılacağı deneme başlamadan belirlenir. Kural tutmazsa sonuç güzel görünse de kabul edilmez.
- **Sınav cümleleri kilitlidir**, eğitime girmez.
- **Şans payı yazılır.** Aralığı sıfırı içeren fark kazanç sayılmaz.
- **Olumsuz sonuç da yazılır.** Yukarıdaki tablonun yarısı böyle.
- **Hatalarımızı düzeltiriz.** Bir dinleme testinin insan-makine bölümünde dinleyici sayısı 7 sanılmıştı, 2 çıktı; o bölümden karar çıkarılmadı.

### Bilmediklerimiz

- **Sohbet:** İnsanın düzelttiği sohbet sınavı bitmedi. Kulağın günlük sohbette ne kadar iyi olduğunu henüz söyleyemiyoruz.
- **Doğallık:** Yeterli sayıda dinleyiciyle yapılmış kör dinleme sonucu yok. "İnsandan ayırt edilemez" demiyoruz.
- **Karşılaştırmayı biz yaptık** ve yarışanlardan biriyiz. FLEURS bizi, Common Voice büyük olasılıkla başkalarını kayırıyor.

### Açık olan ve olmayan

| Açık | Kapalı | Neden kapalı |
|---|---|---|
| Ölçüm sonuçları, kesit başına sayılar, puanlayıcı | Model ağırlıkları | Model hazır değil; bir kısmı izinli okurun sesini taşıyor |
| İlk kulak eğitimlerinin ve dil katmanının kodu | Güncel eğitim tarifleri ve veri hattı | Çalışma sürüyor |
| Serbest lisanslı kaynakların listesi, ağız haritası | Kaynakların tam listesi | İletişim adresleri ve izin vermemiş kaynaklar var |
| Sınav cümleleri, on ilerleme okuması | İzinle aldığımız sesler ve yazıları | Hak sahipleri yayımlansın diye vermedi |

### Nasıl destek olunur

En çok insanın düzelttiği **günlük sohbet yazısına**, **dinleyiciye** ve **yeni konuşmacılara** ihtiyacımız var. [Karşılama sayfası](https://marmarok.github.io/deng/were/) · [DESTEK.md](DESTEK.md) · [Issues](https://github.com/marmarok/deng/issues). Bir sayıyı yanlış bulursanız lütfen yazın.

## English

### Where we are

Ear, words wrong per 100 (lower is better):

| Test | Meta's model as released | Deng's ear (U5) |
|---|---:|---:|
| Long reading (FLEURS-Kobani, 499 clips) | 30.0 | **25.2** |
| Short reading (Common Voice 27, 500 clips) | 16.3 | **13.9** |
| Natural storytelling (DoReCo, 524 clips) | 58.1 (the larger 3B model) | **48.5** |

Voice, letters heard wrong per 100: Deng 2.9 · the closest open voice we measured 5.4 · the same base model without our training 31.2.

Eight ears and seven voices were measured on the same material, including the models that beat us. Per-clip counts and the scorer are open: [pivan/kurmanci-benchmark](pivan/kurmanci-benchmark/). `python3 check.py` rebuilds both tables.

### Three different kinds of hours

| What | Hours |
|---|---:|
| In the sources we found (estimated from titles, mostly not downloaded; 14 November) | ~110,000 |
| Processed and passed the Kurmanji check (29 December) | 3,481 |
| Actually heard by the voice model in training | 33.5 |

### What we tried in November and December

| Question | Answer | What we learned |
|---|---|---|
| Does more human-transcribed reading improve the ear? | On the old test, yes (−1.38). On readers it had never heard, **no** (+0.15; interval −0.05 to +0.35) | A gain counts only once it shows on new readers. New readers are worth more than new hours |
| Do three ears voting beat one? | **No**, 0.48 points worse | Ears from one family make the same mistakes |
| What if seven training runs are merged into one model? | Better on reading (−0.94). No evidence for conversation | So the ear in use did not change |
| What if a language model picks among five transcripts? | About 1 point better on reading and storytelling. No evidence for conversation | The right text is often among the candidates, but the ear cannot pick it |
| Does the ear hear a question from its melody? | **Yes**, on read speech: 73% correct from text alone, 87% with the ear | It did not carry over to real programmes |
| Did our training help on the Behdini dialect? | Very little: letter errors 7.02 → 6.79 | Five speakers; dialects need their own data |
| Does multi-speaker data improve the voice? | **No**, letter errors rose by 0.67 points | We kept the earlier voice |
| Can question melody be strengthened while reading? | Share heard as questions 37% → 68%, but rejected because of rare broken readings | We do not buy a gain with broken speech |
| Why was "i" read like "î"? | Not the voice colour but the way the sample recording was given to the model. Share 5.5% → 0.4%; letter errors 4.9 → 2.0 | Found after two failed attempts |

A minus sign means fewer errors. The numbers come from different tests, so rows cannot be compared with each other.

### Why these numbers can be trusted

- **The rule is written before the result.** What counts as success is fixed before a trial starts. If the rule fails, the result is not accepted, however good it looks.
- **Test sentences are locked** and never enter training.
- **Chance is reported.** A difference whose interval includes zero is not called a gain.
- **Negative results are published.** They make up half of the table above.
- **We correct our mistakes.** In the human-or-machine part of one listening test we thought there were 7 listeners; there were 2, so we drew no conclusion from it.

### What we do not know

- **Conversation:** The human-corrected conversation test is not finished. We cannot yet say how good the ear is on everyday talk.
- **Naturalness:** We have no blind listening result with enough listeners. We do not claim the voice is indistinguishable from a human.
- **We ran the comparison ourselves** and are one of the contestants. FLEURS favours us; Common Voice probably favours others.

### What is open and what is not

| Open | Closed | Why closed |
|---|---|---|
| Results, per-clip counts, scorer | Model weights | Not ready; some carry the voice of a reader who gave permission for training only |
| Code of the first ear trainings and the language layer | Current training recipes and data pipeline | Work in progress |
| List of freely licensed sources, dialect map | Full source list | Contains contact addresses and sources that have not given permission |
| Test sentences, ten progress readings | Audio and transcripts used by permission | Rights holders did not give them for publication |

### How to help

We most need **everyday conversation corrected by people**, **listeners** and **new speakers**. [Welcome page](https://marmarok.github.io/deng/were/) · [DESTEK.md](DESTEK.md) · [Issues](https://github.com/marmarok/deng/issues). If you think a number is wrong, please tell us.

---

*The MIT licence covers the code in this repository. This page may be read, linked and quoted with attribution.*
