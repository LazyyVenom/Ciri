# Command matching on other people's phrases

Measured 24 Dec 2026. Plain Python, no neural network. It scores **which action** was picked, not the details such as the time or the song.

Test set: 2,974 English commands written by crowd workers. 644 ask for something our tools cover. The rest should trigger nothing.

| Setup | Right, of 644 | Wrong actions, of 2,974 |
|---|---|---|
| Our Needle trigger patterns, alone | 304 (47%) | 201 (6.8%) |
| Same patterns plus a short veto list | 298 (46%) | 80 (2.7%) |
| Word-count classifier, acting at 0.9 or above | 436 (68%) | 11 (0.37%) |
| Same, acting at 0.7 or above | 516 (80%) | 26 (0.87%) |

**Main lesson:** loose patterns do the opposite of what people ask. "Cancel my seven am alarm" fires `set_alarm`.

## Limits
- This tests the patterns alone, not Needle with them. Its engine may block some mistakes and rescue some misses.
- The classifier was trained on phrases from the same crowd as the test, which flatters it. It also knows only 8 actions.
- Some test mistakes had been seen before the veto list was written. On the training set the same list gives 47% right and 3.4% wrong.
- Some labels in the data are debatable.

## Run it
From this folder, with Python 3 and nothing to install:
```sh
python3 patterns_only.py
python3 patterns_with_veto.py
python3 word_classifier.py en   # or: hi. About a minute.
```

## Data
`data/` holds the English and Hindi parts of [MASSIVE](https://huggingface.co/datasets/AmazonScience/massive) by Amazon, cut down to the text and label of each row. Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
