# 30-day word sheet

A vocabulary trainer for bank recruitment exams: 589 words with Bangla meanings, synonyms, antonyms and past-exam tags.

- `data/*.txt`: the word list, typed from the two scanned PDFs (Units 1 to 20 and Level-02 lessons 1 to 10). The column format is on the first line of `units-01-05.txt`.
- `build_words.py`: checks the lists, merges repeated words, puts bank-exam words first and writes `site/words.json`. Run `python3 build_words.py`.
- `site/`: the website. It is published as a Claude artifact; progress is stored in the artifact's per-person database, so it follows the signed-in user between devices. Opened anywhere else, it works but does not save.
