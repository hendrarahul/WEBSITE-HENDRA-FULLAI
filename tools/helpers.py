"""Komponen HTML kecil yang dipakai halaman-halaman situs."""
import json


def _json(data):
    return json.dumps(data, ensure_ascii=False).replace("</", "<\\/")


def mc(q, options, answer, explain, passage=None):
    d = {"type": "mc", "q": q, "options": options, "answer": answer, "explain": explain}
    if passage:
        d["passage"] = passage
    return d


def tx(q, accept, explain, passage=None):
    d = {"type": "text", "q": q, "accept": accept, "explain": explain}
    if passage:
        d["passage"] = passage
    return d


def quiz(qid, title, questions, timed=None, note=""):
    data = {"id": qid, "title": title, "timed": timed, "questions": questions}
    return (
        '<section class="quiz" id="%s" data-quiz="%s">'
        '<h3 class="quiz-title">%s</h3>%s'
        '<div class="quiz-body"><p class="quiz-nojs">Aktifkan JavaScript untuk mengerjakan latihan ini.</p></div>'
        '<script type="application/json">%s</script>'
        "</section>"
    ) % (qid, qid, title, note, _json(data))


def audio(aid, lines):
    """lines: daftar [nomor_pembicara, teks]."""
    data = [{"s": s, "t": t} for s, t in lines]
    return (
        '<div class="audio" data-audio="%s">'
        '<div class="audio-ui"><p class="quiz-nojs">Aktifkan JavaScript untuk memutar audio.</p></div>'
        '<script type="application/json">%s</script>'
        "</div>"
    ) % (aid, _json(data))


def timer(seconds, label):
    return '<div class="timer" data-seconds="%d" data-label="%s"></div>' % (seconds, label)


def writer(key, minwords, label):
    return '<div class="writer" data-key="%s" data-min="%d" data-label="%s"></div>' % (key, minwords, label)


def words(text):
    return len(text.split())
