"""Membangun seluruh halaman situs. Jalankan: python3 tools/build.py"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import ielts  # noqa: E402
import sat  # noqa: E402
from helpers import words  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "Belajar SAT &amp; IELTS Mandiri"
CREDIT = "develop by Hendra Rahul"

PROGRAMS = {
    "ielts": dict(name="LOLOS IELTS", tag="Menu 1", mod=ielts,
                  lead="Semua yang kamu butuhkan untuk menyiapkan IELTS sendiri, dari mengenal format tes sampai berlatih tiap keterampilan.",
                  short="Silabus IELTS, cara belajar, kuis uji coba, serta latihan Listening, Reading, Writing, dan Speaking."),
    "sat": dict(name="SAT HEBAT", tag="Menu 2", mod=sat,
                lead="Jalur belajar SAT mandiri: pahami silabusnya, ikuti cara belajarnya, lalu uji diri dengan latihan soal.",
                short="Silabus SAT, cara belajar, latihan soal per topik, dan ujian latihan."),
}

ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

SHELL = """<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{{title}}</title>
  <meta name="description" content="{{desc}}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700&amp;family=Nunito:wght@400;600;700;800&amp;display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{{root}}assets/style.css">
</head>
<body class="{{theme}}">
  <a class="skip" href="#isi">Langsung ke isi</a>
  <header class="topbar">
    <div class="wrap">
      <a class="brand" href="{{root}}index.html">
        <span class="brand-mark" aria-hidden="true"><span></span><span></span></span>
        <span class="brand-text">
          <span class="credit">{{credit}}</span>
          <span>{{site}}</span>
        </span>
      </a>
      <nav aria-label="Menu utama">
        <ul class="menu">
          <li><a class="m-ielts"{{cur_ielts}} href="{{root}}ielts/index.html">LOLOS IELTS</a></li>
          <li><a class="m-sat"{{cur_sat}} href="{{root}}sat/index.html">SAT HEBAT</a></li>
        </ul>
      </nav>
    </div>
  </header>
{{subnav}}
  <main id="isi">
{{main}}
  </main>
  <footer>
    <div class="wrap">
      <div>
        <span class="f-brand">{{site}}</span>
        <small>{{credit}}</small>
        <small>Situs belajar mandiri. Tidak berafiliasi dengan IELTS maupun College Board. Soal latihan dibuat sendiri dan bukan soal resmi.</small>
      </div>
      <nav aria-label="Menu bawah">
        <a href="{{root}}index.html">Beranda</a>
        <a href="{{root}}ielts/index.html">LOLOS IELTS</a>
        <a href="{{root}}sat/index.html">SAT HEBAT</a>
      </nav>
    </div>
  </footer>
  <script src="{{root}}assets/app.js"></script>
</body>
</html>
"""


def render(path, title, desc, theme, main, root, program=None, subnav=""):
    html = SHELL
    rep = {
        "title": title, "desc": desc, "theme": theme, "main": main, "root": root,
        "subnav": subnav, "site": SITE, "credit": CREDIT,
        "cur_ielts": ' aria-current="true"' if program == "ielts" else "",
        "cur_sat": ' aria-current="true"' if program == "sat" else "",
    }
    for k, v in rep.items():
        html = html.replace("{{%s}}" % k, v)
    out = ROOT / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    return path


def subnav(key, current):
    prog = PROGRAMS[key]
    items = [("index", "Ringkasan")] + [(p["slug"], p["nav"]) for p in prog["mod"].PAGES]
    links = []
    for slug, label in items:
        cur = ' aria-current="page"' if slug == current else ""
        links.append('<li><a href="%s.html"%s>%s</a></li>' % (slug, cur, label))
    return '  <nav class="subnav" aria-label="Halaman %s"><div class="wrap"><ul>%s</ul></div></nav>' % (prog["name"], "".join(links))


def contents(key, prefix):
    out = ['<ol class="contents">']
    for p in PROGRAMS[key]["mod"].PAGES:
        out.append('<li><h3><a href="%s%s.html">%s</a></h3><p>%s</p></li>' % (prefix, p["slug"], p["nav"] if p["nav"] not in ("Silabus", "Kuis") else p["title"], p["desc"]))
    out.append("</ol>")
    return "".join(out)


def build_program(key):
    prog = PROGRAMS[key]
    mod = prog["mod"]
    made = []
    plain = prog["name"]

    # Halaman ringkasan
    first = mod.PAGES[0]
    main = """
    <section class="program program-%s program-hub">
      <div class="wrap">
        <div class="program-head">
          <p class="crumbs"><a href="../index.html">Beranda</a> <span aria-hidden="true">/</span> %s</p>
          <span class="tag">%s</span>
          <h1>%s</h1>
          <p>%s</p>
          %s
          <p><a class="btn" href="%s.html">Mulai dari %s %s</a></p>
        </div>
        %s
      </div>
    </section>""" % (key, plain, prog["tag"], plain, prog["lead"], mod.FORMAT, first["slug"], first["nav"].lower(), ARROW, contents(key, ""))
    made.append(render("%s/index.html" % key, "%s | Belajar SAT &amp; IELTS Mandiri" % plain, prog["short"],
                       "theme-" + key, main, "../", key, subnav(key, "index")))

    # Halaman isi
    pages = mod.PAGES
    for i, p in enumerate(pages):
        prev_ = ("index", "Ringkasan") if i == 0 else (pages[i - 1]["slug"], pages[i - 1]["nav"])
        next_ = (pages[i + 1]["slug"], pages[i + 1]["nav"]) if i + 1 < len(pages) else None
        pager = '<a class="pager-prev" href="%s.html"><span>Sebelumnya</span><strong>%s</strong></a>' % prev_
        if next_:
            pager += '<a class="pager-next" href="%s.html"><span>Berikutnya</span><strong>%s</strong></a>' % next_
        else:
            pager += '<a class="pager-next" href="index.html"><span>Selesai</span><strong>Kembali ke ringkasan</strong></a>'
        main = """
    <section class="page-head">
      <div class="wrap">
        <p class="crumbs"><a href="../index.html">Beranda</a> <span aria-hidden="true">/</span> <a href="index.html">%s</a> <span aria-hidden="true">/</span> %s</p>
        <h1>%s</h1>
        <p class="lead">%s</p>
      </div>
    </section>
    <div class="wrap">
      <div class="prose">%s</div>
      <nav class="pager" aria-label="Halaman sebelumnya dan berikutnya">%s</nav>
    </div>""" % (plain, p["nav"], p["title"], p["lead"], p["body"], pager)
        made.append(render("%s/%s.html" % (key, p["slug"]), "%s | %s" % (p["title"], plain), p["lead"],
                           "theme-" + key, main, "../", key, subnav(key, p["slug"])))
    return made


def build_home():
    def section(key, anchor):
        prog = PROGRAMS[key]
        return """
    <section class="program program-%s" id="%s">
      <div class="wrap">
        <div class="program-head">
          <span class="tag">%s</span>
          <h2>%s</h2>
          <p>%s</p>
          %s
          <p><a class="btn" href="%s/index.html">Buka %s %s</a></p>
        </div>
        %s
      </div>
    </section>""" % (key, anchor, prog["tag"], prog["name"], prog["lead"], prog["mod"].FORMAT, key, prog["name"], ARROW, contents(key, key + "/"))

    def door(key):
        prog = PROGRAMS[key]
        return """
          <a class="door door-%s" href="%s/index.html">
            <span class="kicker">%s</span>
            <h2>%s</h2>
            <p>%s</p>
            <span class="go">Buka menu %s</span>
          </a>""" % (key, key, prog["tag"], prog["name"], prog["short"], ARROW)

    main = """
    <section class="hero">
      <div class="wrap">
        <div>
          <span class="eyebrow">Belajar mandiri</span>
          <h1>Belajar <span class="c-orange">SAT</span> dan <span class="c-blue">IELTS</span> sendiri, dengan arah yang jelas.</h1>
          <p class="lead">Silabus lengkap, cara belajar, kuis, dan latihan soal ada di satu tempat. Kamu tinggal memilih jalur dan mulai dari materi pertama.</p>
          <p class="hint">Pilih jalurmu:</p>
        </div>
        <div class="doors">%s%s
        </div>
      </div>
    </section>%s%s""" % (door("ielts"), door("sat"), section("ielts", "lolos-ielts"), section("sat", "sat-hebat"))
    return render("index.html", "Belajar SAT dan IELTS Mandiri",
                  "Belajar SAT dan IELTS secara mandiri: silabus lengkap, cara belajar, kuis, dan latihan soal.",
                  "theme-home", main, "")


if __name__ == "__main__":
    made = [build_home()] + build_program("ielts") + build_program("sat")
    (ROOT / ".nojekyll").write_text("", encoding="utf-8")
    print("Halaman dibuat:", len(made))
    for m in made:
        print(" ", m)
    for name, (text, minimum) in ielts.SAMPLES.items():
        n = words(text)
        print("Contoh %s: %d kata (minimal %d) %s" % (name, n, minimum, "OK" if n >= minimum else "KURANG"))
