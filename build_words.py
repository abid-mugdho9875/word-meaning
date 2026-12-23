"""Merge data/*.txt into docs/words.json. Word order is the study order: bank-exam words first."""
import json, re, glob, collections, sys
BANK = re.compile(r"bank|ব্যাংক|combined so|jrt|\b(bb|sbl|rbl|jbl|abl|pbl|dbbl|dbl|db|pb|ebl|ucb|ucbl|nbl|mbl|mtbl|ibbl|sebl|seb|sbi|bkb|ksb|pkb|nrb|nrbc|ific|ubl|jb|icb|exim|export-import|dhaka bank)\b(?! (batch|bcs))", re.I)
def split(s): return [x.strip() for x in s.split(",") if x.strip()]
words, unit = {}, None
order = ["units-01-05", "units-06-11", "units-12-16", "units-17-20", "level-02"]
problems = []
for f in order:
    for n, line in enumerate(open(f"data/{f}.txt", encoding="utf-8"), 1):
        line = line.rstrip("\n")
        if not line or line[0] == "#": continue
        if line[0] == "@": unit = line[1:]; continue
        p = line.split("|")
        if line[0] == "=":
            w = words.get(p[0][1:].lower())
            if not w or len(p) != 4: problems.append((f, n, line[:60])); continue
            w["also"] = unit
            low = lambda L: {x.lstrip("~").lower() for x in L}
            w["ex"] += [e for e in p[1].split(";") if e and e not in w["ex"]]
            for k, col in (("syn", 2), ("ant", 3)):
                w[k] += [x for x in split(p[col]) if x.lstrip("~").lower() not in low(w[k])]
            continue
        if len(p) not in (7, 8): problems.append((f, n, len(p), line[:60])); continue
        k = p[0].lower()
        if k in words: problems.append(("dup", f, n, k)); continue
        words[k] = dict(w=p[0], u=unit, ex=[e.strip() for e in p[1].split(";") if e.strip()], bn=p[2], en=p[3],
                        syn=split(p[4]), ant=split(p[5]), eg=p[6], note=p[7] if len(p) == 8 else "")
L = list(words.values())
for w in L:
    w["bank"] = sum(bool(BANK.search(e)) for e in w["ex"])
    root = re.sub(r"(ed|ing|e|y|s)$", "", w["w"].lower())[:max(4, len(w["w"]) - 3)]
    if root not in w["eg"].lower(): problems.append(("example lacks word", w["w"], w["eg"]))
    both = {x.lstrip("~").lower() for x in w["syn"]} & {x.lstrip("~").lower() for x in w["ant"]}
    if both: problems.append(("syn=ant", w["w"], both))
def rows(f):  # the data lines of a file, with their line numbers
    for n, line in enumerate(open(f"data/{f}.txt", encoding="utf-8"), 1):
        if line.strip() and line[0] != "#": yield n, line.rstrip("\n").split("|")
def stem(w): return re.sub(r"(ed|ing|e|y|s)$", "", w.lower())[:max(4, len(w) - 3)]
for n, p in rows("tricks"):  # memory tricks in Bangla
    if len(p) != 2 or p[0].lower() not in words: problems.append(("tricks", n, p[0])); continue
    words[p[0].lower()]["tip"] = p[1]
for n, p in rows("blanks"):  # fill in the blank: sentence, answer, three wrong options
    w, wrong = words.get(p[0].lower()), p[1].split(",")
    if not w or len(p) not in (2, 3) or len(set(wrong)) != 3: problems.append(("blanks", n, p[0])); continue
    text = p[2] if len(p) == 3 else w["eg"]
    m = re.search(r"\b" + re.escape(stem(w["w"])) + r"[\w-]*", text, re.I)
    if not m: problems.append(("blank lacks word", n, p[0])); continue
    text = text[:m.start()] + "____" + text[m.end():]
    text = re.sub(r"\b(an?) ____", "a/an ____", text)  # the article must not give the answer away
    text = re.sub(r"\bAn? ____", "A/an ____", text)
    w["gap"] = [text, m[0].lower(), *wrong]
sets, cur = [], None
for line in open("data/confusing.txt", encoding="utf-8"):  # sets of words that are easily mixed up
    line = line.strip()
    if line[:1] == "#": continue
    if not line: cur = None; continue
    if cur is None: cur = {"w": [], "tip": ""}; sets.append(cur)
    if line[0] == ">": cur["tip"] = line[1:].strip(); continue
    p = line.split("|")
    texts = p[3].split(" / ") if len(p) == 4 else []
    if len(texts) != 2 or any(not re.search(r"\*" + p[0] + r"\*", t, re.I) for t in texts): problems.append(("confusing", p[0])); continue
    cur["w"].append([p[0], p[1], p[2], [re.sub(r"\*.+?\*", "____", re.sub(r"\b([Aa])n? (?=\*)", r"\1/an ", t)) for t in texts]])
for x in sets:
    if len(x["w"]) < 2 or not x["tip"]: problems.append(("confusing set", x["w"][:1]))
with open("docs/confusing.json", "w", encoding="utf-8") as out:
    out.write("[\n" + ",\n".join(json.dumps(x, ensure_ascii=False, separators=(",", ":")) for x in sets) + "\n]\n")
print(len(sets), "confusing sets;", sum("tip" in w for w in L), "tricks;", sum("gap" in w for w in L), "blanks")
L.sort(key=lambda w: (-min(w["bank"], 1), 0))  # stable: book order inside each group
with open("docs/words.json", "w", encoding="utf-8") as out:
    out.write("[\n" + ",\n".join(json.dumps(w, ensure_ascii=False, separators=(",", ":")) for w in L) + "\n]\n")
print(len(L), "words;", sum(1 for w in L if w["bank"]), "with bank tags;", sum(1 for w in L if w["note"]), "notes")
print(collections.Counter(w["u"] for w in L))
for p in problems: print("!", p)
if "-t" in sys.argv:
    print(sorted({e for w in L for e in w["ex"] if BANK.search(e)})); print(); print(sorted({e for w in L for e in w["ex"] if not BANK.search(e)}))
