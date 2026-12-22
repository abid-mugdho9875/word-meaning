# 30-day word sheet

A vocabulary trainer for bank recruitment exams: 589 words with Bangla meanings, synonyms, antonyms and past-exam tags.

- `data/*.txt`: the word list, typed from the two scanned PDFs (Units 1 to 20 and Level-02 lessons 1 to 10). The column format is on the first line of `units-01-05.txt`.
- `build_words.py`: checks the lists, merges repeated words, puts bank-exam words first and writes `docs/words.json`. Run `python3 build_words.py`.
- `docs/`: the website, plain HTML with no build step. In the Claude artifact, progress is stored per person and follows the signed-in user between devices. On GitHub Pages, progress is saved in the browser, and the Progress page can save and open a file to move it to another device.

To put it online: Settings, Pages, "Deploy from a branch", choose this branch and the `/docs` folder.
