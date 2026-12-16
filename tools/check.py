"""Memeriksa hasil build: tautan internal, anchor, dan data kuis. Jalankan: python3 tools/check.py"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
pages = sorted(p for p in ROOT.rglob("*.html") if "tools" not in p.parts)
errors = []
links = 0
quizzes = 0
questions = 0

ids = {p: set(re.findall(r'\bid="([^"]+)"', p.read_text(encoding="utf-8"))) for p in pages}

for p in pages:
    html = p.read_text(encoding="utf-8")
    rel = p.relative_to(ROOT)
    for attr, url in re.findall(r'\b(href|src)="([^"]+)"', html):
        if url.startswith(("http://", "https://", "mailto:")):
            continue
        links += 1
        path, _, frag = url.partition("#")
        target = (p.parent / path).resolve() if path else p
        if not target.exists():
            errors.append("%s: tautan putus -> %s" % (rel, url))
            continue
        if frag and target.suffix == ".html" and frag not in ids.get(target, set()):
            errors.append("%s: anchor tidak ada -> %s" % (rel, url))
    for raw in re.findall(r'<script type="application/json">(.*?)</script>', html, re.S):
        data = json.loads(raw)
        if isinstance(data, list):
            continue
        quizzes += 1
        for i, q in enumerate(data["questions"], 1):
            questions += 1
            where = "%s [%s #%d]" % (rel, data["id"], i)
            if q["type"] == "mc":
                if not 0 <= q["answer"] < len(q["options"]):
                    errors.append(where + ": indeks jawaban di luar pilihan")
                if len(set(q["options"])) != len(q["options"]):
                    errors.append(where + ": ada pilihan ganda yang sama")
            elif not q["accept"]:
                errors.append(where + ": jawaban isian kosong")
            if not q.get("explain"):
                errors.append(where + ": tidak ada pembahasan")
    if html.count("<h1") != 1:
        errors.append("%s: jumlah h1 = %d" % (rel, html.count("<h1")))
    if "develop by Hendra Rahul" not in html:
        errors.append("%s: kredit tidak ada" % rel)

print("Halaman: %d | tautan internal: %d | kuis: %d | soal: %d" % (len(pages), links, quizzes, questions))
if errors:
    print("MASALAH:")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print("Semua pemeriksaan lolos.")
