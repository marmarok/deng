# Frequently asked questions

*Kurdî: [PIRS-U-BERSIV.md](PIRS-U-BERSIV.md) · Türkçe: [SSS.md](SSS.md) · Questions 11, 15, 17, 21, 23, 24, 32 and 36 were updated on 30 December 2026; the others mostly describe October 2026*

These questions come from what the project lead has asked so far and from what someone looking at the project is likely to ask. Every number comes from the measurement files (`pivan/`, `dane/`, `DEFTER.md`). If a number is wrong or missing, please open an Issue on GitHub.

## The project

**1. What is Deng?**
An open project building two AI models for Kurdish:
- **The ear:** listens to Kurdish speech and writes it down. The goal is to understand an ordinary conversation.
- **The voice:** reads text aloud in Kurdish. The goal is a voice so natural that a native Kurdish listener cannot tell it from a person.

**2. Why is it needed?**
Large languages have these tools; Kurdish has none, or very weak ones. Today's machine voices read Kurdish with a foreign accent: stress falls in the wrong place and questions sound like statements. In Kurdish, stress and intonation carry meaning, so we measure them from day one.

**3. Who runs it? Who writes the code?**
- **The project lead:** A native Kurdish speaker who is not a programmer and had never trained an AI model before. Decisions and responsibility are theirs.
- **Code, measurements and calculations:** Written by Claude, an AI made by Anthropic.
- **The team:** Teammates give computing time through their own Kaggle accounts.

We say this openly. What matters is not who writes the code, but that every result is measured and visible to everyone.

**4. Can you trust code and numbers written by an AI?**
Not blindly. That is why:
- Every number comes from a result file.
- The code is open, so anyone can run the same job again.
- Mistakes are recorded. For example, a question-intonation score was first reported as 87% from a 15-sentence set. On the full set it was 66%, and it was corrected everywhere.

The real check is native speakers listening (see question 25).

**5. What is the goal? When will it be done?**
- **Definition of success:** Native Kurdish listeners cannot tell whether the voice is a person or a machine, and the ear writes conversation with at most 5 errors per 100 letters.
- **Timeline:** Our estimate runs into 2027 and 2028. This is an estimate; we measure and adjust at the end of every stage.

**6. Which Kurdish?**
- **Main language:** Standard Kurmanji, the language of writing, books and news. The voice speaks it by default.
- **The ear:** Should understand every dialect.
- **Dialects:** Every recording is labelled with its region. The dialect groups come from linguists: Öpengin and Haig (2014), five regions. The voice will speak dialects once the standard voice sounds natural.

**7. What about Sorani, Zazaki or other languages?**
Kurmanji only for now. We want to do one language well first. The others can be discussed once the team and the data grow.

## How it works

**8. How does the ear learn?**
We take an existing base model and show it Kurdish audio with the correct text.
- **Base model:** Meta's Omnilingual ASR (1 billion parameters, Apache 2.0). It knows over 1,600 languages but is weak in Kurdish.
- **Kurdish data:** About 61 hours of Kurdish recordings with their text, from Common Voice and FLEURS.
- **Learning:** The model learns to shrink the gap between what it writes and the correct text.

**9. How does the voice learn?**
- **Base model:** VoxCPM2 (Apache 2.0). It knows Turkish and Arabic, but not Kurdish.
- **Training:** A light training method (LoRA) teaches it to read Kurdish.
- **Measurement:** After each trial the voice is measured in two ways:
  - **Intelligibility:** Another machine ear transcribes it.
  - **Intonation:** An intonation judge checks whether questions sound like questions.

**10. Where does the computing happen?**
- **Kaggle:** On Google's free graphics cards, about 30 hours a week per account.
- **One job per account:** The ear, the voice and the data pipeline each run on their own account, and the accounts are never mixed.
- **The log:** DEFTER.md records where each job ran: graphics card, processor, Claude itself, or the Mac.

**11. What is open and what is closed?**
- **Open:** measurements, per-clip counts, the scorer, test sentences, the code of the first ear trainings, the list of freely licensed sources.
- **Closed:** model weights, audio and transcripts used by permission, the full source list, current training recipes.
- **Why:** see the table in [ENCAM.md](ENCAM.md#what-is-open-and-what-is-not).

**12. What is a tokenizer? Should it be adapted to Kurdish?**
- **What it does:** A model does not see text as letters or words but as small pieces. The tool that cuts text into those pieces is the tokenizer.
- **The ear:** Its tokenizer knows every Kurdish letter; none are unknown.
- **The voice:** A Kurdish word becomes 2.83 pieces on average, compared with 1.35 for English and 4.18 for Turkish. ê, î, û, ç and ş are separate pieces.
- **Decision (November):** The voice now sees Kurdish letter by letter instead of in pieces, and clarity improved. The tokenizer of the ear did not change. Details: `makale/`.

**13. Does Kurdish have more sounds than letters?**
Yes. The alphabet has 31 letters, but linguists count more sounds:
- **Aspirated and unaspirated consonants:** p, t, k and ç each have two forms.
- **Two r sounds and two l sounds.**
- **Other sounds:** ḧ, ʿ, ẍ, ŋ and xʷ.

Sources: Samî Tan; Barzo Omar Mahmoud (2016). The ear writes standard spelling. The voice learns these differences by hearing them in recordings. A separate pronunciation layer will be tried later. Details: `pivan/dengen-kurdi.md`.

**14. How are stress and intonation measured?**
- **Intonation set:** 257 sentences. Types include statement/question pairs, wh-questions, gelo and ma questions, commands, calls, emotions, dialogue and more. These sentences never enter training.
- **Intonation judge:** Looks at the pitch curve of each reading and decides whether it sounds like a question.
- **The judge's limits:** It recognises 69% of the questions and 89% of the statements in human readings. That is why the real judge is the human ear.

## Data

**15. What data is used?**

| Source | Licence | Amount | Status |
|---|---|---|---|
| Common Voice 27 (Kurmanji) | CC0 | 44,549 clips, 49.8 h | ✅ in ear training |
| FLEURS (Kurmanji) | CC BY 4.0 | 3,556 clips, 11.7 h | ✅ in ear training |
| Voice of America archive | Public domain (only material VOA produced itself) | ~1,020 h raw | ✅ part of it in ear training |
| Recordings used by permission | Permission of the rights holder | not listed | ✅ in both models; never published |

On 29 December 2026, 3,481 hours had been processed and had passed the Kurmanji check. Most of it has not been used in training yet. `dane/` lists the first ear training (October).

**16. How do you know a recording is really Kurdish?**
- **Common Voice and FLEURS:** Already Kurdish. In Common Voice, other volunteers listen to and approve each recording.
- **Voice of America:** The archive may contain guests speaking Turkish, Arabic or English, and music. So every segment must pass two checks:
  - **Language ID from the audio:** MMS-LID.
  - **Language ID from the draft text:** GlotLID.
- **Threshold:** Set with recordings known to be Kurdish.
- **Human check:** A native speaker listens to samples of accepted and rejected segments.

Full rules: `dane/qaideyen-ketina-perwerdeye.json`.

**17. How can I know you really used these recordings and did not make them up?**
- **First ear training:** Every Common Voice and FLEURS recording used in October is named in `dane/` and can be looked up in their own open files.
- **Recordings used by permission:** We cannot list or publish these, so you cannot check them from outside. We say so openly.
- **Results:** The comparison with other models is on open test sets. Per-clip counts and the scorer are in `pivan/kurmanci-benchmark/`.

**18. How much data is needed, and where will it come from?**
- **The voice:** The base model's guide recommends more than 500 hours of clean audio for a new language. The current voice learned from 33.5 hours of one reader; more has been collected (see question 15).
- **Sources:**
  - Voice of America and other open archives
  - radio, podcasts and audiobooks used by permission
  - readings and conversations from volunteers

**19. Are recordings sorted by quality?**
Yes, into four classes. Each segment is measured automatically: noise, telephone sound, music. The recording type (studio, phone, radio, YouTube, café…) is also stored.

| Class | What | Ear | Voice |
|---|---|---|---|
| A | Studio quality | ✅ | ✅ |
| B | Clean recording | ✅ | ✅ |
| C | Telephone or room sound | ✅ | ❌ |
| D | Noisy or with music | ✅ | ❌ |

- **Why the ear takes all of them:** Bad recordings prepare it for real life.
- **Why the voice takes only A and B:** A voice model copies the noise too.

**20. How do you choose "question recordings"?**
- **From the text:** In Common Voice the sentence that was read is stored with the recording. If it ends with "?", it counts as a question.
- **Question type:** If it has a question word (çi, kî, kengî, çawa…), it is a wh-question; otherwise it is a yes/no question. A fixed rule decides this, not a language model.
- **From the audio:** Some readers read questions flat. The intonation judge filters those out.

**21. What about copyright and permission?**
- **Open data:** Openly licensed or public-domain recordings.
- **Voice of America:** Only material VOA produced itself is public domain. AP, Reuters and AFP material is not.
- **By permission:** We write to rights holders, and any clear consent is enough. Each permission is recorded together with its conditions.
- **Limits:** Recordings used by permission are not published, and nobody's voice is offered as a copy.
- **Objections:** If you own a recording and do not want it used, write under Issues and it will be left out of later models.

**22. Do test sentences go into training?**
No. Test sets are locked, and the code refuses any test sentence that tries to enter training. A model that has seen the test sentences gives a false score.

## Results

**23. How good is the ear? What are CER and WER?**
- **CER:** How many letters in 100 are wrong.
- **WER:** How many words in 100 are wrong.

29 December 2026:

| Test (words wrong per 100) | Base model | Our ear |
|---|---:|---:|
| Long reading (FLEURS-Kobani) | 30.0 | **25.2** |
| Short reading (Common Voice 27) | 16.3 | **13.9** |
| Natural storytelling (DoReCo) | 58.1 (3B model) | **48.5** |

On the short sentences of Common Voice, four other open models do better than ours. We cannot give a number for everyday conversation yet: the test corrected by people is not finished. Details: [ENCAM.md](ENCAM.md#english).

**24. How is the voice doing?**
- **Clarity:** 2.9 letters wrong per 100, the best of the seven voices we measured (29 December 2026).
- **Question intonation:** Still weak. In a machine check of 74 question sentences read 12 times each, 37% sounded like questions (29 December 2026).
- **Naturalness:** We do not have a blind listening result with enough listeners.

**25. Who reads the test results? Do they show the truth?**
- **Who produces the score:** A calculation, not a person. What the ear wrote is compared letter by letter with the correct text from the source.
- **When it is reliable:** For comparing models with each other, because the test and the measure stay the same.
- **Why it is not absolute truth:**
  - Spelling differences count as errors.
  - The source texts can contain mistakes themselves.
  - The tests are read speech, not conversation.
- **The fix:** Native speakers listen. On a check page they approve test sentences one by one. A listening page is also being built:
  - **The ear:** 50 clips.
  - **The voice:** 30 sentences. Each is also played with a human reading of the same sentence, in shuffled order.

**26. How will "indistinguishable" be measured?**
- **Listeners:** 30–50 listeners from different regions hear human and machine readings of the same text without knowing which is which.
- **Success:** Listeners pick the human at most 55% of the time (a coin flip is 50%).
- **Three tests:** short sentences, long paragraphs and conversation.

## Joining

**27. Do I need to know how to code?**
No. Most tasks only need Kurdish and a phone. Volunteers who code are welcome too.

**28. Do I need a Claude account?**
No. The project runs the AI side; participants listen, read, correct and record.

**29. What tasks are there?**

| Task | What | Time |
|---|---|---|
| Language editor | Corrects what the machine wrote; writes stress and pronunciation rules | 2–3 h a week |
| Listener | Listens and says which sounds natural | 15 min every two weeks |
| Voice owner | Reads sentences in their own voice (one woman, one man) | 4–6 h a week during recording |
| Sources and permissions | Finds Kurdish radio, podcasts and books; asks for permission | 1–2 h a week |
| Dialect speaker | Speaks once for 10–15 min in their dialect | Once |
| Programmer (optional) | Code, measurement, tools | As much as they like |

**30. Who can join, and who cannot?**
- **Who can join:** Anyone who speaks Kurdish. Editors need good Kurdish reading and writing.
- **Limits:**
  - People under 18 can record only with written permission from their family.
  - Anyone who gives their voice signs a written agreement.
  - Other people's recordings cannot be sent without their owner's permission.

**31. How do I join?**
1. Look at the project on GitHub: github.com/marmarok/deng
2. Write through Tirşik or a GitHub Issue. Include:
   - your name or nickname
   - which task
   - the town where you grew up
   - hours per week
3. You do a small trial task: correct 10 sentences, or listen for 15 minutes.
4. If you give your voice, you sign a written agreement.

**32. What happens if I give my voice? What are my rights?**
- **Agreement:** Your voice is taken under a written agreement that says what it will be used for.
- **Storage:** Recordings are kept in the project's closed storage, used only for this project and not published.
- **Withdrawing:** If you withdraw your permission, your recording stays out of later models.
- **Copying:** We will not offer your voice as a copy.

**33. Will my personal information be published?**
No. Public pages show only the name you allow. Every publication is checked for personal information first.

**34. What is GitHub?**
A website where code, plans and results are kept in the open.
- **To read:** No account is needed.
- **For questions and suggestions:** A free account is enough; that is what "Issues" is for.
- **What is here:**
  - **README:** a summary of the project
  - **DEFTER:** a dated work log
  - **dane:** the list of all data
  - **pivan:** measurement results
  - **awaz:** the intonation sentences
  - **code:** open

**35. Is it paid? What if it earns money?**
Taking part is voluntary and unpaid. Participants are listed by name in "Keda wan heye" and use the model for free. If it ever earns money, participants' share is set in writing in advance.

**36. Who owns the model? What licence?**
- **Code:** Open, under the MIT licence.
- **Model:** Weights are not published today. The plan is that everyone can use the released model free of charge. The licence will be announced with the release, because some rights holders allow only non-commercial use.

**37. Are free AI tools used?**
- **Usage limit:** Claude's usage is limited, so some work is moved to other tools.
- **Routine updates:** Done with simple scripts.
- **Searching for sources and checking text:** Free outside models are used, with open data only. Recordings used by permission are never sent to them.
- **Local models:** Weak in Kurdish, so they are not used.

## Trust and risks

**38. What if the AI makes things up?**
- **Where numbers come from:** Every number is tied to a result file. If a result is not in a file, it is not claimed.
- **Unknowns:** Unknown things are labelled as estimates.
- **Kurdish examples:** These can be made up by mistake, so a native speaker checks them. For example, "ker/kerr" was once given as the wrong kind of example, and it was corrected.

**39. How are mistakes fixed?**
- **Record:** The mistake is written in DEFTER with a date.
- **Old plans:** They are archived, never deleted.
- **You can report one too:** If you see a mistake, open an Issue.

**40. Could the voice be misused (fake voices)?**
This is a real risk.
- **At release:** Copying other people's voices will be switched off. A hidden watermark in the audio is being considered.
- **Today:** The voice you can hear on the progress page is checked not to resemble the reader it learned from.

**41. What if the project stops halfway?**
- **Documents:** Every decision and measurement is written down, so nothing starts from scratch if someone leaves.
- **Code:** Open, so anyone can continue.
- **Each stage leaves something usable on its own:** For example, even today's ear is better than the base model.
