# External emotion data for Mochi

Neither ZIP is the published GoEmotions dataset. Keep them separate from the current model. These files contain individual texts without speaker, relationship, repair or animation annotations.

| Local check | Emotion_Sentiment_DataSet.csv | chat_dataset.csv |
|---|---:|---:|
| Rows | 160,000 | 584 |
| Blank texts | 8 | 0 |
| Extra copies of nonempty texts | 72,029 | 38 |
| Distinct nonempty texts | 87,963 | 546 |
| Distinct texts with conflicting labels | 1 | 0 |
| Distinct texts with one observed label | 87,962 | 546 |
| Distinct matches to filtered GoEmotions | 29 | 0 |
| Matches to whole Mochi train, dev or test windows | 0 | 0 |
| Rows containing Tamil or Devanagari characters | 0 | 0 |

Text comparison uses Unicode NFC, case folding and whitespace normalization. Duplicate counts exclude the first occurrence. The larger file's conflicting text appears in 12 rows labeled Normal or Depression. No row-level mental health inference is appropriate for Mochi. Excluding both categories leaves 61,625 distinct texts with one observed label across eight emotion classes, before additional privacy, quality and overlap screening.

The first ZIP's description matches the [Mendeley Data version 2 listing](https://data.mendeley.com/datasets/dp338mw226/2). That listing specifies CC BY 4.0. The original constituent datasets were not independently verified. The second ZIP supplies no license or attribution. Its labels are neutral (259), positive (178) and negative (147) before deduplication. Source rights and language mix still need verification before use.

The comparison uses the [official filtered GoEmotions splits](https://github.com/google-research/google-research/tree/master/goemotions) with 43,410 training, 5,426 development and 5,427 test examples. Exact matches after normalization can reflect common phrases. They do not establish source provenance. There are no matches between the two ZIP files. For the large file, three distinct texts match individual Mochi development turns and one matches a test turn. Screen them out of future training. No dedicated Hindi or Tamil script was observed. Romanized language coverage is unknown.

For a future experiment, deduplicate before splitting, review possible identifiers and links, and separate auxiliary emotion training from couple-specific supervision. The chat dataset is suitable for a potential sentiment diagnostic after provenance checks. Neither dataset can establish that a couple is fighting or has reconciled. No training, app modification or upload of either archive took place.

[Aggregate counts and checksums](counts.json) · [Local audit script](../../tools/pet_training/context/audit_external.py)
