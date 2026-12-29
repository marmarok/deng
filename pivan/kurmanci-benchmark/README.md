# Kurmanji speech models, measured side by side

*29 December 2026. All numbers here were measured by us, on the same recordings and with the same scorer. `python3 check.py` rebuilds both tables from the per-clip counts in this folder. We build one of the models (Deng), so please read "What to be careful about".*

**[Kurmancî](#kurmancî) · [Türkçe](#türkçe)**

## Speech to text (lower is better)

Words wrong per 100 (letters wrong per 100 in brackets).

| Model | Parameters or size | FLEURS-Kobani, reading (499) | Common Voice 27, short reading (500) | DoReCo, natural storytelling (524) |
|---|---|---:|---:|---:|
| **Deng U5** (ours) | 2.3 B | **25.2** (7.5) | 13.9 (3.5) | **48.5** (15.2) |
| Omnilingual LLM 3B v2 (Meta) | 4.4 B | 29.5 (8.4) | 15.6 (3.9) | 58.1 (20.7) |
| Omnilingual LLM 1B v2 (Meta; our starting point) | 2.3 B | 30.0 (8.7) | 16.3 (4.1) | not measured |
| TinyASR `ku` (Telegram) | 35 MB | 30.8 (11.3) | 9.6 (2.7) | 55.3 (24.8) |
| Omnilingual CTC 1B v2 (Meta) | 1.0 B | 36.1 (10.0) | 28.9 (9.3) | not measured |
| aranemini/whisper-v3-large-northern-kurdish | 1.5 B | 37.6 (12.9) | **2.9** (0.8) | 63.5 (25.9) |
| amedcj/whisper-kurmanji-v2 | 0.24 B | 44.3 (14.3) | 7.4 (1.9) | 65.6 (25.5) |
| samil24/whisper-small-kurmanji-v13 | 0.24 B | 44.5 (13.4) | 3.6 (1.0) | 63.9 (23.7) |

- On FLEURS and DoReCo, the 95% interval of every difference to Deng U5 excludes zero. On Common Voice, Deng U5 is behind four of these models. Intervals: `ears.json`.
- MehdiMsv/whisper-largev3-kurdish-persian writes Kurmanji in Arabic letters, so a Latin-letter score says nothing about it. Its rows are in the files but not in the table.

## Text to speech: how clearly is it spoken?

Each voice read the same 267 sentences. TinyASR, which is not related to our models, wrote down what it heard. Letters wrong per 100; the listening model's own mistakes are included.

| Voice | Letters wrong | Sentences heard perfectly |
|---|---:|---:|
| **Deng S34 + ManaTTS** (ours) | **2.9** | 65% |
| Deng S34 (ours; not published, it is a real reader's voice) | 3.2 | 66% |
| amedcj/kurmanji-tts-berfin | 5.4 | 48% |
| atenax/kurmanci-tts-piper (speaker 54) | 7.6 | 38% |
| facebook/mms-tts-kmr-script_latin | 7.7 | 33% |
| VoxCPM2 without our training | 31.2 | 10% |
| amedcj/kurdish-xtts-v1 | 37.2 | 4% |

**This measures clarity, not naturalness.** Only listeners can judge whether a voice sounds human.

## What to be careful about

1. **FLEURS-Kobani favours us.** Deng U5 was trained on the training and validation parts of that collection (not on the test part).
2. **Common Voice probably favours the Whisper models.** They make about 3 to 7 errors there but 38 to 44 on FLEURS. Common Voice repeats its sentences, and the models may have seen these. Their training data is not documented, so we cannot prove it.
3. **DoReCo is the fairest column.** We never trained on it. But it is two speakers in dialect spelling, so the absolute numbers are high for everyone; compare models, not levels.
4. **TinyASR** got louder audio with 0.6 s of silence around it, which suits it best. Telegram does not say which Kurdish data it was trained on.
5. **Whisper language token:** chosen for each model on 40 other Common Voice clips.
6. **Berfin** is published without its settings file, so we used the standard Piper letter table. **XTTS** needed changes on our side to accept Kurdish. Their authors may get better results.
7. We are one of the contestants. Corrections and new models are welcome under Issues.

## How it was scored

Lower case, punctuation removed, numbers written out as words on both sides, circumflexes (ê, î, û) kept. Intervals: paired bootstrap over clips, 1,000 draws. The texts themselves are not in this folder, because the licence of the FLEURS-Kobani texts is not clear to us.

**Data:** [FLEURS-Kobani](https://huggingface.co/datasets/aranemini/northern-kurdish-fleurs) · Common Voice 27 (Mozilla) · Haig, Geoff, Maria Vollmer and Hanna Thiele. 2024. *Northern Kurdish (Kurmanji) DoReCo dataset.* In Seifart, Paschen and Stave (eds.), Language Documentation Reference Corpus (DoReCo) 2.0. https://doi.org/10.34847/nkl.ca10ez5t (CC BY 4.0)

**Not measured yet:** Kurmanji text-writing models such as AlavYunus/kurmanji-qwen3-8b, and Seamless M4T.

**mazdek AI** ([mazdek.ai](https://mazdek.ai/en), closed service) offers both Kurmanji speech to text and text to speech, so it belongs in both tables. Its [content policy](https://mazdek.ai/content-use.txt) (version 2026-12-11.1) allows the evaluation of models with its output only with written permission. We have no such permission yet, so there is no score here. A missing score says nothing about its quality.

## Kurmancî

Me modelên vekirî yên kurmancî li ser heman dengan pîvan. Di xwendina dirêj û çîrokên xwezayî de guhê Deng herî kêm xeletiyan dike. Di hevokên kurt ên Common Voice de modelên din çêtir in. Dengê Deng di nav dengên ku me pîvane de yê herî zelal e. Ev pîvan zelaliyê nîşan dide, ne xwezayîbûnê. mazdek AI hêj nehatiye pîvandin, ji ber ku ji bo vê destûra nivîskî ya wan lazim e.

## Türkçe

Açık Kurmancî modellerini aynı seslerle ölçtük. Uzun okumada ve doğal anlatıda en az hatayı Deng'in kulağı yapıyor. Common Voice'un kısa cümlelerinde başka modeller daha iyi. Ölçtüğümüz sesler içinde en anlaşılır olanı Deng'in sesi. Bu ölçüm anlaşılırlığı gösterir, doğallığı göstermez. mazdek AI henüz ölçülmedi, çünkü bunun için yazılı izinleri gerekiyor.
