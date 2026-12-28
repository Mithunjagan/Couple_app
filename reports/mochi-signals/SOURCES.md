# Training sources and attribution

Public training data was processed locally. The packages include learned numeric parameters and measurements. They exclude raw posts, subtitles, private chats, API keys and user identities. Input files and revision hashes are recorded in the workspace in `reports/mochi-signals/sources.json` and `reports/mochi-external-audit/counts.json`. No source author endorses this work.

## Emotion and sentiment

* Demszky et al., [GoEmotions](https://github.com/google-research/google-research/tree/master/goemotions), Google Research. We used the 27 English emotion labels plus neutral in the published filtered splits. See the [dataset card](https://huggingface.co/datasets/google-research-datasets/go_emotions) and [paper](https://aclanthology.org/2020.acl-main.372/).
* Muhammad et al., [BRIGHTER](https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories), English and Hindi categorical labels. English disgust values were absent. We did not treat blanks as negatives or double count the intensity edition.
* Öhman, Pàmies, Kajava and Tiedemann, [Helsinki-NLP XED](https://github.com/Helsinki-NLP/XED). We used the human-annotated English subtitle file with eight labels, including anticipation and trust. The repository identifies the source as OPUS. Subtitle dialogue differs from partner chat.
* [HinEmo, sosang11](https://huggingface.co/datasets/sosang11/hinemo/blob/main/hinemo.md), Hindi-English comments. The four classes come from the gpt_emotion column. Scores reflect agreement with these machine labels. We used one copy and excluded the mirrored dataset.
* Chakravarthi et al., [DravidianCodeMix](https://zenodo.org/records/4750858), [author repository](https://github.com/DravidianNLP/DravidianCodeMix). The Tamil-English sentiment and offensive-language tasks share comments. Separate classifiers were fitted, excluding the not-Tamil class. Offensive subclasses were combined for a binary screening experiment.
* Hossain, Syed, Sharif and Asif, [Sentiment, Emotion analysis for mental health based on text](https://data.mendeley.com/datasets/dp338mw226/2), Mendeley Data v2. We used the locally supplied archive matching this description. Eight non-diagnostic classes were retained. The original constituent sources remain unverified. Repeated or formulaic language may inflate internal scores.

## Safety research

* [Tattle Uli](https://github.com/tattle-made/uli_dataset), [dataset paper](https://aclanthology.org/2024.woah-1.16/). We used Indian English, Hindi and Tamil. The three tasks reflect two contexts for gendered abuse and explicit or aggressive language. We averaged available numeric votes per text and task, used strict majorities and masked ties, skipped annotations and malformed rows.
* [Civil Comments](https://www.tensorflow.org/datasets/catalog/civil_comments), [Google dataset files](https://huggingface.co/datasets/google/civil_comments), CC0. Only the English threat label was used. This is a public comment task and does not determine a partner's intent or immediate safety.

BRIGHTER, XED, HinEmo, DravidianCodeMix, Uli and the cited Mendeley release are listed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Adaptations include filtering, normalization, label selection, duplicate removal, split assignment where needed and training separate linear models. Check the upstream sources and rights before any redistribution or commercial deployment.

## Exclusions

* The linked [AnasAlokla V1.2](https://huggingface.co/AnasAlokla/multilingual_go_emotions_V1.2) is a model checkpoint. Its [companion data](https://huggingface.co/datasets/AnasAlokla/multilingual_go_emotions) adds no target languages beyond English and overlaps GoEmotions. Neither checkpoint nor companion data was used.
* [MentalManip](https://github.com/audreycs/MentalManip) covers manipulation, techniques and vulnerabilities. The authors specify [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) while the hosting metadata is inconsistent. Excluded from training and evaluation.
* [TamilEmo](https://github.com/Chaarangan/TamilEmo) requires a request to the authors. Nobody was contacted. The second user-supplied archive with 584 sentiment examples was also excluded because source terms were absent.
* The previous local model uses [multilingual MiniLM](https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2). Those base weights are not redistributed here.
