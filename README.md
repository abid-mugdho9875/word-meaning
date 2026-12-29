# 30-day word sheet

A vocabulary trainer for bank recruitment exams: 589 words with Bangla meanings, synonyms, antonyms and past-exam tags.

- `data/*.txt`: the word list, typed from the two scanned PDFs (Units 1 to 20 and Level-02 lessons 1 to 10). The column format is on the first line of `units-01-05.txt`.
- `build_words.py`: checks the lists, merges repeated words, puts bank-exam words first and writes `docs/words.json`. Run `python3 build_words.py`.
- `data/blanks.txt`, `data/tricks.txt`, `data/confusing.txt`: fill-in-the-blank questions, Bangla memory tricks, and sets of easily confused words. The same script checks them and writes `docs/confusing.json`.
- `docs/`: the website, plain HTML with no build step. In the Claude artifact, progress is stored per person and follows the signed-in user between devices. On GitHub Pages, progress is saved in the browser first, and can sync between devices through GitHub (below).

To put it online: Settings, Pages, "Deploy from a branch", choose this branch and the `/docs` folder.

## Missed days

A past learning day that was missed or left unfinished shows a plus on the Today page. Tapping it teaches that day's share of new words (24, or fewer if you were ahead) and fills the day in. A past day is full once all its own words are learned, even if its quiz was skipped or the day was also used to catch up on other days. Words learned this way keep the missed date as their first day (`f`), so they do not count towards today's new words. The "days in a row" count is not repaired.

## Learning a day again

Tap a filled day on the Today page, press "Choose a day" there, or use the button under the calendar on the Progress page. The `#again` page lists the words whose first day (`f`) is that date, and offers the same cards and a quiz on them. Each card answer counts as a review today and moves the word's next review; the first day never changes.

## Saving progress in GitHub

The Progress page can keep `progress.json` in a private repository of your own, so every device shares the same progress.

1. Create a private repository, for example `word-progress`.
2. Create a fine-grained personal access token that can open only that repository, with Contents set to "Read and write".
3. Paste the token on the Progress page, once on each device.

The token is kept only in that browser's local storage. Never commit it. The page refuses a public repository. When two devices have both been used, the newest answer for each word is kept.
