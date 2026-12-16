"""Isi halaman LOLOS IELTS."""
from helpers import mc, tx, quiz, audio, timer, writer, words

FORMAT = """
<div class="format">
  <h3>Format tes IELTS</h3>
  <dl>
    <dt>Listening</dt><dd>4 bagian, 40 soal, sekitar 30 menit</dd>
    <dt>Reading</dt><dd>3 teks, 40 soal, 60 menit</dd>
    <dt>Writing</dt><dd>2 tugas, 60 menit</dd>
    <dt>Speaking</dt><dd>3 bagian, 11–14 menit</dd>
  </dl>
  <p class="note-small">Hasil dilaporkan dalam skor band, dengan band tertinggi 9.</p>
</div>
"""

# ------------------------------------------------------------------ SILABUS
SILABUS = """
<h2>Dua jenis tes</h2>
<p>IELTS punya dua jenis: <strong>Academic</strong> dan <strong>General Training</strong>. Academic dipakai untuk mendaftar kuliah atau registrasi profesi. General Training dipakai untuk bekerja, pelatihan, atau migrasi.</p>
<p>Bagian Listening dan Speaking sama untuk keduanya. Bagian Reading dan Writing berbeda. Latihan di situs ini mengikuti IELTS Academic.</p>

<h2>Listening</h2>
<p>Sekitar 30 menit, 40 soal, empat bagian dengan 10 soal per bagian. Setiap rekaman hanya diputar satu kali. Pada tes berbasis kertas ada tambahan 10 menit untuk menyalin jawaban; pada tes berbasis komputer ada 2 menit untuk memeriksa jawaban.</p>
<div class="table-wrap"><table>
  <thead><tr><th>Bagian</th><th>Isi rekaman</th></tr></thead>
  <tbody>
    <tr><td>Part 1</td><td>Percakapan dua orang dalam situasi sehari-hari, misalnya memesan tempat.</td></tr>
    <tr><td>Part 2</td><td>Satu orang berbicara dalam situasi sehari-hari, misalnya menjelaskan fasilitas.</td></tr>
    <tr><td>Part 3</td><td>Percakapan hingga empat orang dalam konteks pendidikan, misalnya diskusi tugas.</td></tr>
    <tr><td>Part 4</td><td>Satu orang berbicara tentang topik akademik, misalnya kuliah.</td></tr>
  </tbody>
</table></div>
<h3>Jenis soal Listening</h3>
<ul class="chips">
  <li>Multiple choice</li><li>Matching</li><li>Plan, map, diagram labelling</li>
  <li>Form, note, table, flow-chart, summary completion</li><li>Sentence completion</li><li>Short-answer questions</li>
</ul>

<h2>Reading (Academic)</h2>
<p>60 menit, 40 soal, tiga teks panjang yang diambil dari buku, jurnal, majalah, dan koran. Tidak ada waktu tambahan untuk menyalin jawaban.</p>
<h3>Jenis soal Reading</h3>
<ul class="chips">
  <li>Multiple choice</li><li>True / False / Not Given</li><li>Yes / No / Not Given</li>
  <li>Matching information</li><li>Matching headings</li><li>Matching features</li><li>Matching sentence endings</li>
  <li>Sentence completion</li><li>Summary, note, table, flow-chart completion</li><li>Diagram label completion</li><li>Short-answer questions</li>
</ul>
<p>Pada General Training, teksnya lebih praktis: teks pendek sehari-hari, teks seputar pekerjaan, dan satu teks yang lebih panjang.</p>

<h2>Writing (Academic)</h2>
<p>60 menit untuk dua tugas.</p>
<div class="table-wrap"><table>
  <thead><tr><th>Tugas</th><th>Yang diminta</th><th>Panjang</th><th>Saran waktu</th></tr></thead>
  <tbody>
    <tr><td>Task 1</td><td>Menjelaskan grafik, tabel, diagram, proses, atau peta dengan kata-katamu sendiri.</td><td>Minimal 150 kata</td><td>Sekitar 20 menit</td></tr>
    <tr><td>Task 2</td><td>Menulis esai sebagai tanggapan atas sebuah pendapat, argumen, atau masalah.</td><td>Minimal 250 kata</td><td>Sekitar 40 menit</td></tr>
  </tbody>
</table></div>
<p>Task 2 bobotnya dua kali Task 1. Pada General Training, Task 1 berupa surat.</p>
<h3>Empat kriteria penilaian Writing</h3>
<ol>
  <li><strong>Task Achievement</strong> (Task 1) atau <strong>Task Response</strong> (Task 2): apakah semua bagian tugas dijawab.</li>
  <li><strong>Coherence and Cohesion</strong>: alur gagasan dan hubungan antarkalimat.</li>
  <li><strong>Lexical Resource</strong>: ragam dan ketepatan kosakata.</li>
  <li><strong>Grammatical Range and Accuracy</strong>: ragam dan ketepatan tata bahasa.</li>
</ol>
<p>Keempat kriteria berbobot sama.</p>

<h2>Speaking</h2>
<p>11–14 menit, wawancara tatap muka dengan penguji, dan direkam.</p>
<div class="table-wrap"><table>
  <thead><tr><th>Bagian</th><th>Isi</th><th>Durasi</th></tr></thead>
  <tbody>
    <tr><td>Part 1</td><td>Perkenalan dan pertanyaan tentang topik yang akrab: rumah, keluarga, pekerjaan, studi, hobi.</td><td>4–5 menit</td></tr>
    <tr><td>Part 2</td><td>Kamu menerima kartu topik, mendapat 1 menit persiapan, lalu berbicara 1–2 menit.</td><td>3–4 menit</td></tr>
    <tr><td>Part 3</td><td>Diskusi lebih mendalam tentang topik Part 2.</td><td>4–5 menit</td></tr>
  </tbody>
</table></div>
<h3>Empat kriteria penilaian Speaking</h3>
<ol>
  <li><strong>Fluency and Coherence</strong></li>
  <li><strong>Lexical Resource</strong></li>
  <li><strong>Grammatical Range and Accuracy</strong></li>
  <li><strong>Pronunciation</strong></li>
</ol>

<h2>Skor band</h2>
<p>Setiap bagian diberi band 0–9. Skor keseluruhan adalah rata-rata keempat bagian, dibulatkan ke setengah band terdekat. Untuk Listening dan Reading, jumlah jawaban benar dari 40 soal diubah menjadi band; tabel konversinya sedikit berbeda antarversi tes.</p>
<div class="table-wrap"><table>
  <thead><tr><th>Band</th><th>Tingkat</th></tr></thead>
  <tbody>
    <tr><td>9</td><td>Expert user</td></tr>
    <tr><td>8</td><td>Very good user</td></tr>
    <tr><td>7</td><td>Good user</td></tr>
    <tr><td>6</td><td>Competent user</td></tr>
    <tr><td>5</td><td>Modest user</td></tr>
    <tr><td>4</td><td>Limited user</td></tr>
    <tr><td>3</td><td>Extremely limited user</td></tr>
    <tr><td>2</td><td>Intermittent user</td></tr>
    <tr><td>1</td><td>Non-user</td></tr>
  </tbody>
</table></div>
<div class="note"><p>Aturan tes bisa berubah. Sebelum mendaftar, cek rincian terbaru di situs resmi IELTS (ielts.org).</p></div>
"""

# -------------------------------------------------------------- CARA BELAJAR
CARA = """
<h2>Tujuh langkah belajar mandiri</h2>
<ol class="steps">
  <li><h3>Kenali format tes</h3><p>Baca halaman <a href="silabus.html">Silabus</a> sampai kamu hafal jumlah soal, durasi, dan jenis soal tiap bagian.</p></li>
  <li><h3>Ukur kemampuan awal</h3><p>Kerjakan latihan di halaman <a href="listening.html">Listening</a> dan <a href="reading.html">Reading</a>, lalu catat skormu. Tulis satu esai Task 2 tanpa bantuan.</p></li>
  <li><h3>Tentukan target band</h3><p>Lihat syarat kampus atau lembaga yang kamu tuju. Target yang jelas menentukan berapa lama kamu perlu belajar.</p></li>
  <li><h3>Buat jadwal tetap</h3><p>Belajar 60–90 menit setiap hari lebih efektif daripada sekali seminggu selama berjam-jam.</p></li>
  <li><h3>Latih tiap keterampilan</h3><p>Bagi waktu untuk Listening, Reading, Writing, dan Speaking. Jangan hanya mengerjakan bagian yang kamu sukai.</p></li>
  <li><h3>Catat dan pelajari kesalahan</h3><p>Sediakan buku catatan kesalahan. Tulis soalnya, jawabanmu, jawaban benar, dan alasan kamu salah.</p></li>
  <li><h3>Simulasi dengan waktu</h3><p>Dua minggu sebelum tes, kerjakan latihan lengkap dengan batas waktu sebenarnya.</p></li>
</ol>

<h2>Contoh jadwal 8 minggu</h2>
<div class="table-wrap"><table>
  <thead><tr><th>Minggu</th><th>Fokus</th><th>Kegiatan</th></tr></thead>
  <tbody>
    <tr><td>1</td><td>Format dan kemampuan awal</td><td>Baca silabus, kerjakan latihan Listening dan Reading, tulis satu esai.</td></tr>
    <tr><td>2</td><td>Listening dan kosakata</td><td>Latihan Part 1 dan 2, mulai daftar kosakata per topik.</td></tr>
    <tr><td>3</td><td>Reading</td><td>Latihan skimming dan scanning, kerjakan soal True / False / Not Given.</td></tr>
    <tr><td>4</td><td>Writing Task 1</td><td>Pelajari struktur jawaban, tulis dua laporan grafik atau tabel.</td></tr>
    <tr><td>5</td><td>Writing Task 2</td><td>Pelajari struktur esai, tulis dua esai dengan batas 40 menit.</td></tr>
    <tr><td>6</td><td>Speaking</td><td>Latihan Part 1–3 dengan timer, rekam suaramu, dengarkan ulang.</td></tr>
    <tr><td>7</td><td>Gabungan</td><td>Listening Part 3 dan 4, Reading teks panjang, perbaiki kesalahan yang berulang.</td></tr>
    <tr><td>8</td><td>Simulasi</td><td>Kerjakan latihan lengkap dengan waktu sebenarnya dan tinjau hasilnya.</td></tr>
  </tbody>
</table></div>

<h2>Contoh rutinitas harian 75 menit</h2>
<div class="table-wrap"><table>
  <thead><tr><th>Waktu</th><th>Kegiatan</th></tr></thead>
  <tbody>
    <tr><td>15 menit</td><td>Mengulang kosakata dan catatan kesalahan kemarin.</td></tr>
    <tr><td>40 menit</td><td>Latihan satu keterampilan sesuai jadwal minggu itu.</td></tr>
    <tr><td>20 menit</td><td>Memeriksa jawaban dan mencatat kesalahan baru.</td></tr>
  </tbody>
</table></div>

<h2>Kiat per keterampilan</h2>
<ul>
  <li><strong>Listening:</strong> baca soal sebelum rekaman mulai dan tandai kata kuncinya.</li>
  <li><strong>Reading:</strong> jangan membaca seluruh teks kata demi kata; cari bagian yang memuat jawabannya.</li>
  <li><strong>Writing:</strong> luangkan 3–5 menit untuk membuat kerangka sebelum menulis.</li>
  <li><strong>Speaking:</strong> jawab dengan dua atau tiga kalimat, bukan satu kata.</li>
</ul>
"""

# ---------------------------------------------------------------- LISTENING
L1_LINES = [
    [0, "Good morning, Riverside Community Centre. How can I help you?"],
    [1, "Hello, I'd like to book a place on one of your evening courses, please."],
    [0, "Of course. Which course are you interested in?"],
    [1, "The photography course for beginners."],
    [0, "Right. That one runs on Thursday evenings, from half past six to eight o'clock."],
    [1, "That's fine. How long does the course last?"],
    [0, "Ten weeks altogether, starting on the fourteenth of March."],
    [1, "And how much does it cost?"],
    [0, "It's eighty-five pounds for the full course. Students pay a reduced fee of sixty pounds."],
    [1, "I'm not a student, so I'll pay the full price."],
    [0, "No problem. Can I take your name?"],
    [1, "Yes, it's Daniel Harlow. That's H, A, R, L, O, W."],
    [0, "Thank you. Now, you will need to bring your own camera, but we provide a notebook."],
    [1, "Great. Which room is it in?"],
    [0, "Room twelve, on the second floor."],
    [1, "Thank you very much."],
]
L1_SPEAKERS = ["Receptionist", "Caller"]

L2_LINES = [
    [0, "Today I want to talk about the history of the bicycle and why it still matters."],
    [0, "The earliest machine that we would recognise as a bicycle appeared in Germany in 1817."],
    [0, "It had two wooden wheels but no pedals, so riders pushed themselves along with their feet."],
    [0, "Pedals were added in the 1860s, in France, and they were attached directly to the front wheel."],
    [0, "To go faster, makers simply made the front wheel bigger, which led to the famous high-wheel design."],
    [0, "These bicycles were fast, but they were also dangerous, because the rider sat so high above the ground."],
    [0, "The real change came in 1885 with what was called the safety bicycle."],
    [0, "It had two wheels of the same size and a chain that drove the back wheel."],
    [0, "A few years later, air-filled tyres made the ride far more comfortable, and cycling quickly became popular with ordinary people."],
    [0, "Today, cities are interested in bicycles again, mainly because they reduce traffic and pollution."],
    [0, "In my next talk, I will look at how cities design safe routes for cyclists."],
]


def _transcript(lines, speakers=None):
    out = ['<details class="transcript"><summary>Lihat transkrip (buka setelah menjawab)</summary><div>']
    for s, t in lines:
        if speakers:
            out.append("<p><strong>%s:</strong> %s</p>" % (speakers[s], t))
        else:
            out.append("<p>%s</p>" % t)
    out.append("</div></details>")
    return "".join(out)


L1_Q = [
    tx("Course: ______ for beginners", ["photography"], "Penelepon berkata: <em>The photography course for beginners.</em>"),
    tx("Day: ______ evenings", ["thursday", "thursdays"], "<em>That one runs on Thursday evenings.</em>"),
    tx("Course length: ______ weeks", ["10", "ten"], "<em>Ten weeks altogether.</em>"),
    tx("Start date: 14 ______", ["march"], "<em>Starting on the fourteenth of March.</em>"),
    tx("Full fee: £ ______", ["85", "eighty-five", "eighty five"], "Biaya penuh 85 pound. Angka 60 pound adalah biaya untuk pelajar, dan penelepon bukan pelajar."),
    tx("Caller's surname: ______", ["harlow"], "Nama dieja: H-A-R-L-O-W."),
    tx("Students must bring their own ______", ["camera", "a camera"], "<em>You will need to bring your own camera.</em> Notebook disediakan."),
    tx("Room number: ______", ["12", "twelve"], "<em>Room twelve, on the second floor.</em>"),
]

L2_Q = [
    mc("How did riders move the machine built in 1817?",
       ["By turning pedals on the front wheel", "By pushing against the ground with their feet", "By using a chain connected to the back wheel"], 1,
       "Mesin itu tidak punya pedal, jadi pengendara mendorong dengan kaki."),
    mc("Where were pedals first added?", ["Germany", "France", "England"], 1,
       "Pedal ditambahkan pada 1860-an di Prancis."),
    mc("Why did makers increase the size of the front wheel?",
       ["To make the bicycle safer", "To make the bicycle faster", "To make the bicycle cheaper"], 1,
       "<em>To go faster, makers simply made the front wheel bigger.</em>"),
    mc("What was the main problem with the high-wheel design?",
       ["It was slow", "It was uncomfortable on long trips", "It was dangerous because the rider sat high up"], 2,
       "Pembicara menyebut sepeda itu cepat tetapi berbahaya karena pengendara duduk tinggi."),
    mc("What was a feature of the safety bicycle of 1885?",
       ["A chain that drove the back wheel", "A very large front wheel", "Wooden wheels without pedals"], 0,
       "Safety bicycle punya dua roda berukuran sama dan rantai yang menggerakkan roda belakang."),
    mc("According to the speaker, why are cities interested in bicycles today?",
       ["They are cheaper than buses", "They reduce traffic and pollution", "They are popular with tourists"], 1,
       "<em>Mainly because they reduce traffic and pollution.</em>"),
    tx("The speaker's next talk will be about how cities design safe ______ for cyclists.", ["routes", "route"],
       "<em>How cities design safe routes for cyclists.</em>"),
]

LISTENING = "".join([
    """
<h2>Cara mengerjakan Listening</h2>
<ol>
  <li>Sebelum rekaman mulai, baca soal dan tandai kata kuncinya.</li>
  <li>Perkirakan jenis jawabannya: angka, nama, tanggal, atau kata benda.</li>
  <li>Dengarkan sambil menulis. Jawaban muncul sesuai urutan soal.</li>
  <li>Waspadai jebakan: pembicara sering menyebut satu informasi lalu mengoreksinya.</li>
  <li>Periksa ejaan dan batas jumlah kata yang diminta soal.</li>
</ol>
<div class="note"><p>Audio di halaman ini dibacakan oleh suara bawaan browser, jadi suaranya tidak sama dengan rekaman tes asli. Di tes sebenarnya rekaman hanya diputar satu kali; cobalah menjawab dengan sekali putar.</p></div>

<h2>Latihan 1: melengkapi formulir (gaya Part 1)</h2>
<p>Kamu akan mendengar percakapan telepon tentang pendaftaran kursus. Lengkapi catatan dengan <strong>satu kata atau satu angka</strong>.</p>
""",
    audio("ielts-l1", L1_LINES),
    quiz("ielts-listening-1", "Soal Latihan 1", L1_Q),
    _transcript(L1_LINES, L1_SPEAKERS),
    """
<h2>Latihan 2: kuliah singkat (gaya Part 4)</h2>
<p>Kamu akan mendengar seorang pembicara menjelaskan sejarah sepeda. Pilih jawaban yang benar.</p>
""",
    audio("ielts-l2", L2_LINES),
    quiz("ielts-listening-2", "Soal Latihan 2", L2_Q),
    _transcript(L2_LINES),
])

# ------------------------------------------------------------------ READING
PASSAGE = """
<article class="passage">
  <h3>The first-night effect</h3>
  <p><strong>A</strong> Many people sleep badly on their first night in a hotel or a friend's house. Sleep scientists have known about this for decades and call it the "first-night effect". In sleep laboratories it was long treated as a nuisance: data from a volunteer's first night were often thrown away because they did not represent normal sleep.</p>
  <p><strong>B</strong> In 2016, a research team at Brown University in the United States suggested that the effect is not a fault but a form of protection. Using brain imaging, they measured deep sleep in volunteers over several nights. On the first night, the left half of the brain slept less deeply than the right. The lighter the sleep on the left side, the longer the volunteers took to fall asleep.</p>
  <p><strong>C</strong> The team then played quiet, irregular sounds to the sleepers. Sounds delivered to the right ear, which is processed mainly by the left half of the brain, woke people more often and more quickly than sounds played to the left ear. By the second night, the difference between the two halves had disappeared.</p>
  <p><strong>D</strong> The researchers compared this pattern to the sleep of some marine mammals and birds. Dolphins, for example, can rest one half of the brain at a time, which lets them keep swimming and watch for danger. Humans do not do this fully, but the study suggests that in an unfamiliar place one half of our brain acts as a kind of night guard.</p>
  <p><strong>E</strong> The findings may offer some practical comfort. Frequent travellers might sleep better by bringing their own pillow or staying in similar rooms, so that the new place feels less new. It is also possible that people who travel constantly learn to switch the effect off, although this has not yet been tested.</p>
</article>
"""

TFNG = ["TRUE", "FALSE", "NOT GIVEN"]
R_Q = [
    mc("Sleep laboratories used to discard results from a volunteer's first night.", TFNG, 0,
       "Paragraf A: data malam pertama <em>were often thrown away</em>."),
    mc("The 2016 study was carried out in a hotel.", TFNG, 2,
       "Teks tidak menyebut tempat penelitian dilakukan, jadi informasinya tidak ada."),
    mc("On the first night, the right half of the brain slept less deeply than the left.", TFNG, 1,
       "Paragraf B menyatakan sebaliknya: belahan kiri yang tidur kurang nyenyak."),
    mc("The difference between the two halves of the brain was still present on the second night.", TFNG, 1,
       "Paragraf C: pada malam kedua perbedaannya <em>had disappeared</em>."),
    mc("Dolphins can rest half of their brain while they continue to swim.", TFNG, 0,
       "Paragraf D: lumba-lumba mengistirahatkan satu belahan otak sehingga tetap bisa berenang."),
    mc("The study proved that frequent travellers do not experience the first-night effect.", TFNG, 1,
       "Paragraf E menyebut hal itu baru kemungkinan dan <em>has not yet been tested</em>, jadi pernyataan ini bertentangan dengan teks."),
    mc("What is the main point of paragraph B?",
       ["The first-night effect may protect the sleeper.", "Brain imaging is difficult to use on sleeping people.",
        "Volunteers slept better in the laboratory than at home.", "Deep sleep is the same in both halves of the brain."], 0,
       "Kalimat kuncinya: efek ini <em>is not a fault but a form of protection</em>."),
    mc("Why did sounds played to the right ear wake people more easily?",
       ["The right ear hears quiet sounds better.", "They were louder than the other sounds.",
        "They are processed mainly by the half of the brain that was sleeping lightly.", "They were played later in the night."], 2,
       "Paragraf C: suara di telinga kanan diproses terutama oleh belahan kiri, yang tidurnya lebih ringan."),
    tx("Complete the sentence with ONE WORD from the passage: The writer compares one half of the brain to a night ______.", ["guard"],
       "Paragraf D: <em>a kind of night guard</em>."),
    tx("Complete the sentence with ONE WORD from the passage: Travellers may sleep better if they bring their own ______.", ["pillow"],
       "Paragraf E: <em>bringing their own pillow</em>."),
]

READING = "".join([
    """
<h2>Cara mengerjakan Reading</h2>
<ol>
  <li><strong>Skimming:</strong> baca judul dan kalimat pertama tiap paragraf untuk menangkap gagasan utama.</li>
  <li><strong>Baca soal</strong> dan tandai kata kuncinya.</li>
  <li><strong>Scanning:</strong> cari bagian teks yang memuat kata kunci atau sinonimnya.</li>
  <li><strong>Baca teliti</strong> bagian itu saja, lalu jawab.</li>
</ol>
<h3>True, False, atau Not Given</h3>
<ul>
  <li><strong>True:</strong> pernyataan sesuai dengan teks.</li>
  <li><strong>False:</strong> pernyataan bertentangan dengan teks.</li>
  <li><strong>Not Given:</strong> teks tidak memberi informasi tentang pernyataan itu.</li>
</ul>
<p>Jawab berdasarkan teks, bukan pengetahuan umummu.</p>
<div class="note"><p>Di tes sebenarnya ada tiga teks dan 40 soal dalam 60 menit, kira-kira 20 menit per teks. Teks latihan ini lebih pendek; coba selesaikan dalam 12 menit.</p></div>

<h2>Latihan Reading</h2>
""",
    timer(720, "Waktu latihan Reading"),
    PASSAGE,
    quiz("ielts-reading-1", "Soal 1–10", R_Q,
         note="<p>Soal 1–6: pilih TRUE, FALSE, atau NOT GIVEN. Soal 7–8: pilih jawaban yang benar. Soal 9–10: tulis satu kata dari teks.</p>"),
])

# ------------------------------------------------------------------ WRITING
T1_SAMPLE = """The table compares the proportion of households with internet access in three countries in 2005, 2010 and 2015.

Overall, access rose in all three countries over the decade. Country A had the highest figures throughout, while Country C remained well behind the other two despite steady growth.

In 2005, 40% of households in Country A were connected, compared with 25% in Country B and only 10% in Country C. Five years later, the figure for Country A had climbed to 62%, and Country B had almost doubled to 48%. Country C also more than doubled, but only to 22%.

By 2015, the gap between the two leading countries had narrowed considerably. Country A reached 85%, while Country B rose sharply to 80%, an increase of 55 percentage points since 2005. In Country C, fewer than half of households (45%) had access, although this was more than four times the 2005 level."""

T2_SAMPLE = """People disagree about what universities are for. Some argue that they should mainly prepare students for work, while others believe that their central purpose is to develop knowledge for its own sake. This essay discusses both views and explains why I think the two aims should be combined.

On the one hand, there are strong reasons to focus on employment. University is expensive, and most students and their families expect a degree to lead to a stable job. Courses that include practical skills, internships and contact with employers make this more likely. A graduate in engineering or nursing, for example, can begin contributing to society almost immediately. Governments also benefit, because skilled graduates support economic growth.

On the other hand, treating university only as job training has clear limits. The job market changes quickly, and specific skills can become outdated within a few years. Subjects such as philosophy, history and pure mathematics may not lead directly to a profession, yet they teach students to analyse evidence, question assumptions and think independently. In addition, much important research began as curiosity, with no obvious commercial use at the time.

In my view, the two purposes do not conflict as much as they appear to. The ability to think critically and learn independently is exactly what employers say they need, and it is developed most effectively through serious academic study. Universities should therefore keep knowledge at the centre of their work while giving students opportunities to apply it in real settings.

In conclusion, although preparing students for employment matters, it should not replace the broader aim of education. A university that does both serves its students and society best."""


def _paras(text):
    return "".join("<p>%s</p>" % p for p in text.split("\n\n"))


WRITING = "".join([
    """
<h2>Task 1: menjelaskan data</h2>
<p>Minimal 150 kata, sekitar 20 menit. Kamu melaporkan informasi yang terlihat, tanpa memberi pendapat.</p>
<h3>Struktur jawaban</h3>
<ol>
  <li><strong>Pembuka:</strong> tulis ulang soal dengan kata-katamu sendiri.</li>
  <li><strong>Overview:</strong> dua kalimat tentang gambaran umum atau tren utama, tanpa angka rinci.</li>
  <li><strong>Rincian 1:</strong> data penting pertama, dengan angka dan perbandingan.</li>
  <li><strong>Rincian 2:</strong> data penting berikutnya.</li>
</ol>

<h3>Soal latihan Task 1</h3>
<div class="prompt">
  <p>The table below shows the percentage of households with internet access in three countries in 2005, 2010 and 2015. Summarise the information by selecting and reporting the main features, and make comparisons where relevant. Write at least 150 words.</p>
  <div class="table-wrap"><table>
    <thead><tr><th>Country</th><th>2005</th><th>2010</th><th>2015</th></tr></thead>
    <tbody>
      <tr><td>Country A</td><td>40%</td><td>62%</td><td>85%</td></tr>
      <tr><td>Country B</td><td>25%</td><td>48%</td><td>80%</td></tr>
      <tr><td>Country C</td><td>10%</td><td>22%</td><td>45%</td></tr>
    </tbody>
  </table></div>
  <p class="note-small">Data dalam tabel ini dibuat untuk latihan.</p>
</div>
""",
    timer(1200, "Waktu Task 1"),
    writer("ielts-task1", 150, "Jawaban Task 1"),
    '<details class="sample"><summary>Lihat contoh jawaban Task 1 (%d kata)</summary><div>%s</div></details>' % (words(T1_SAMPLE), _paras(T1_SAMPLE)),
    """
<h2>Task 2: esai</h2>
<p>Minimal 250 kata, sekitar 40 menit. Bobotnya dua kali Task 1, jadi kerjakan dengan waktu yang cukup.</p>
<h3>Struktur esai</h3>
<ol>
  <li><strong>Pendahuluan:</strong> tulis ulang topik dan nyatakan posisimu.</li>
  <li><strong>Paragraf isi 1:</strong> satu gagasan utama, penjelasan, dan contoh.</li>
  <li><strong>Paragraf isi 2:</strong> gagasan utama kedua, penjelasan, dan contoh.</li>
  <li><strong>Kesimpulan:</strong> rangkum dan tegaskan posisimu, tanpa gagasan baru.</li>
</ol>
<h3>Jenis soal Task 2</h3>
<ul class="chips">
  <li>Opinion (agree or disagree)</li><li>Discuss both views</li><li>Advantages and disadvantages</li><li>Problem and solution</li><li>Two-part question</li>
</ul>

<h3>Soal latihan Task 2</h3>
<div class="prompt">
  <p>Some people think that universities should focus on preparing students for employment. Others believe the main purpose of university is to provide knowledge for its own sake. Discuss both views and give your own opinion. Write at least 250 words.</p>
</div>
""",
    timer(2400, "Waktu Task 2"),
    writer("ielts-task2", 250, "Jawaban Task 2"),
    '<details class="sample"><summary>Lihat contoh jawaban Task 2 (%d kata)</summary><div>%s</div></details>' % (words(T2_SAMPLE), _paras(T2_SAMPLE)),
    """
<h2>Periksa tulisanmu sendiri</h2>
<p>Situs ini tidak menilai tulisan secara otomatis. Gunakan daftar berikut, yang mengikuti empat kriteria penilaian.</p>
<ul class="checklist">
  <li>Semua bagian soal sudah dijawab, dan jumlah kata memenuhi batas minimal.</li>
  <li>Task 1 punya overview; Task 2 punya posisi yang jelas dari awal sampai akhir.</li>
  <li>Setiap paragraf punya satu gagasan utama.</li>
  <li>Kata penghubung dipakai secukupnya dan tepat.</li>
  <li>Kosakata tidak diulang-ulang; ada sinonim yang tepat.</li>
  <li>Ada kalimat sederhana dan kalimat majemuk.</li>
  <li>Ejaan, tenses, dan subject–verb agreement sudah dicek.</li>
</ul>
<div class="note"><p>Tulisanmu di kotak jawaban tersimpan otomatis di browser ini saja dan tidak dikirim ke mana pun.</p></div>
""",
])

# ----------------------------------------------------------------- SPEAKING
SPEAKING = "".join([
    """
<h2>Part 1: perkenalan dan wawancara</h2>
<p>4–5 menit. Jawab dengan dua atau tiga kalimat: jawaban, alasan, dan contoh singkat.</p>
<div class="cols">
  <div><h3>Home</h3><ul>
    <li>Do you live in a house or an apartment?</li>
    <li>What do you like most about your home?</li>
    <li>Would you like to move in the future?</li>
  </ul></div>
  <div><h3>Study or work</h3><ul>
    <li>Do you work or are you a student?</li>
    <li>Why did you choose that subject or job?</li>
    <li>What do you find most difficult about it?</li>
  </ul></div>
  <div><h3>Free time</h3><ul>
    <li>What do you usually do at weekends?</li>
    <li>Do you prefer spending free time alone or with others?</li>
    <li>Has the way you spend your free time changed?</li>
  </ul></div>
</div>

<h2>Part 2: berbicara sendiri</h2>
<p>Kamu mendapat kartu topik, 1 menit untuk persiapan, lalu berbicara 1–2 menit. Kamu boleh membuat catatan selama persiapan.</p>
<div class="prompt">
  <p><strong>Describe a book you enjoyed reading.</strong></p>
  <p>You should say:</p>
  <ul>
    <li>what the book was about</li>
    <li>when you read it</li>
    <li>why you decided to read it</li>
  </ul>
  <p>and explain why you enjoyed it.</p>
</div>
""",
    timer(60, "Persiapan Part 2"),
    timer(120, "Berbicara Part 2"),
    """
<details class="sample"><summary>Lihat contoh jawaban Part 2</summary><div>
<p>I'd like to talk about a book on the history of everyday objects, which I read about a year ago during the school holidays.</p>
<p>The book explains where ordinary things come from, such as pencils, zips and paper clips. Each chapter takes one object and describes who invented it and what problem it solved.</p>
<p>I decided to read it because a friend recommended it. To be honest, I wasn't sure at first, because I usually prefer novels, but the first chapter was so interesting that I kept going.</p>
<p>What I enjoyed most was that it changed the way I look at simple things. Before reading it, I had never thought about how much effort goes into designing something as small as a button. The writing was also clear and quite funny, so it never felt like a textbook. I finished it in about a week, and since then I've recommended it to several people.</p>
</div></details>

<h2>Part 3: diskusi</h2>
<p>4–5 menit. Pertanyaannya lebih umum dan abstrak. Beri pendapat, alasan, dan contoh.</p>
<ul>
  <li>Do people in your country read more or less than in the past? Why?</li>
  <li>What are the advantages of reading on a screen compared with reading on paper?</li>
  <li>Should schools decide which books children read? Why or why not?</li>
  <li>How might reading habits change in the future?</li>
</ul>

<h2>Cara berlatih sendiri</h2>
<ol>
  <li>Rekam jawabanmu dengan ponsel.</li>
  <li>Dengarkan ulang dan catat jeda panjang, pengulangan kata, dan kesalahan tata bahasa.</li>
  <li>Jawab pertanyaan yang sama sekali lagi dengan perbaikan.</li>
</ol>
<h3>Periksa rekamanmu</h3>
<ul class="checklist">
  <li><strong>Fluency and Coherence:</strong> berbicara tanpa jeda panjang, dan gagasan tersambung.</li>
  <li><strong>Lexical Resource:</strong> kosakata bervariasi dan sesuai topik.</li>
  <li><strong>Grammatical Range and Accuracy:</strong> ada kalimat majemuk, dan tenses tepat.</li>
  <li><strong>Pronunciation:</strong> kata jelas terdengar, dengan tekanan dan intonasi yang wajar.</li>
</ul>
""",
])

# --------------------------------------------------------------------- KUIS
K_Q = [
    mc("Berapa jumlah soal di bagian Listening?", ["30", "40", "50", "60"], 1, "Listening terdiri atas 40 soal dalam empat bagian."),
    mc("Berapa lama waktu untuk bagian Reading?", ["40 menit", "50 menit", "60 menit", "75 menit"], 2, "Reading berlangsung 60 menit untuk 40 soal."),
    mc("Berapa kali setiap rekaman Listening diputar?", ["Satu kali", "Dua kali", "Tiga kali", "Sesuai permintaan peserta"], 0, "Setiap rekaman hanya diputar satu kali."),
    mc("Berapa jumlah kata minimal untuk Writing Task 1?", ["100", "150", "200", "250"], 1, "Task 1 minimal 150 kata."),
    mc("Berapa jumlah kata minimal untuk Writing Task 2?", ["150", "200", "250", "300"], 2, "Task 2 minimal 250 kata."),
    mc("Tugas Writing mana yang bobotnya lebih besar?", ["Task 1", "Task 2", "Keduanya sama", "Bergantung pada jenis tes"], 1, "Task 2 bobotnya dua kali Task 1."),
    mc("Berapa lama waktu persiapan di Speaking Part 2?", ["30 detik", "1 menit", "2 menit", "Tidak ada"], 1, "Kamu mendapat 1 menit untuk persiapan, lalu berbicara 1–2 menit."),
    mc("Berapa skor band tertinggi IELTS?", ["8", "9", "10", "100"], 1, "Skala band IELTS adalah 0 sampai 9."),
    mc("Bagian mana yang berbeda antara Academic dan General Training?",
       ["Listening dan Speaking", "Reading dan Writing", "Listening dan Reading", "Semua bagian"], 1,
       "Listening dan Speaking sama; Reading dan Writing berbeda."),
    mc("Mana yang BUKAN kriteria penilaian Speaking?",
       ["Fluency and Coherence", "Pronunciation", "Task Achievement", "Lexical Resource"], 2,
       "Task Achievement adalah kriteria Writing Task 1."),
    mc("Pada soal True / False / Not Given, kapan jawabannya Not Given?",
       ["Saat pernyataan bertentangan dengan teks", "Saat teks tidak memberi informasi tentang pernyataan itu",
        "Saat pernyataan sesuai dengan teks", "Saat kamu tidak yakin"], 1,
       "Not Given berarti informasinya tidak ada di dalam teks."),
    mc("Skor empat bagian seorang peserta: 6.5, 6.5, 5.0, dan 7.0. Berapa skor keseluruhannya?", ["6.0", "6.25", "6.5", "7.0"], 2,
       "Rata-ratanya 6.25, lalu dibulatkan ke setengah band terdekat ke atas, yaitu 6.5."),
]

KUIS = "".join([
    """
<h2>Kuis format tes</h2>
<p>Dua belas soal untuk mengecek apakah kamu sudah hafal format IELTS. Kalau ada yang salah, baca lagi halaman <a href="silabus.html">Silabus</a>.</p>
""",
    quiz("ielts-kuis-format", "Kuis format IELTS", K_Q),
    """
<h2>Latihan lain</h2>
<ul class="linklist">
  <li><a href="listening.html#ielts-listening-1">Listening: melengkapi formulir</a></li>
  <li><a href="listening.html#ielts-listening-2">Listening: kuliah singkat</a></li>
  <li><a href="reading.html#ielts-reading-1">Reading: The first-night effect</a></li>
  <li><a href="kosakata-grammar.html#ielts-vocab-grammar">Kosakata dan grammar</a></li>
</ul>
""",
])

# ------------------------------------------------------- KOSAKATA & GRAMMAR
VOCAB = [
    ("Education", [
        ("curriculum", "kurikulum", "The school updated its science curriculum."),
        ("tuition fees", "biaya kuliah", "Tuition fees have risen in many countries."),
        ("compulsory", "wajib", "Primary education is compulsory."),
        ("literacy", "kemampuan baca-tulis", "Adult literacy has improved."),
    ]),
    ("Environment", [
        ("emissions", "emisi", "The city plans to cut carbon emissions."),
        ("renewable energy", "energi terbarukan", "Solar power is a form of renewable energy."),
        ("biodiversity", "keanekaragaman hayati", "Forests are rich in biodiversity."),
        ("conservation", "pelestarian", "The park is important for wildlife conservation."),
    ]),
    ("Technology", [
        ("innovation", "inovasi", "Innovation often begins in small companies."),
        ("automation", "otomatisasi", "Automation has changed factory work."),
        ("artificial intelligence", "kecerdasan buatan", "Artificial intelligence can translate text quickly."),
        ("privacy", "privasi", "Many users worry about online privacy."),
    ]),
    ("Health", [
        ("sedentary lifestyle", "gaya hidup kurang gerak", "A sedentary lifestyle increases health risks."),
        ("obesity", "obesitas", "Childhood obesity is a growing concern."),
        ("life expectancy", "angka harapan hidup", "Life expectancy has increased over the last century."),
        ("prevention", "pencegahan", "Prevention is better than cure."),
    ]),
    ("Work", [
        ("job satisfaction", "kepuasan kerja", "Flexible hours can improve job satisfaction."),
        ("work-life balance", "keseimbangan kerja dan hidup", "She changed jobs for a better work-life balance."),
        ("unemployment", "pengangguran", "Unemployment fell last year."),
        ("workforce", "angkatan kerja", "Women make up half of the workforce."),
    ]),
]


def _vocab_tables():
    out = []
    for topic, rows in VOCAB:
        out.append("<h3>%s</h3><div class=\"table-wrap\"><table><thead><tr><th>Kata</th><th>Arti</th><th>Contoh</th></tr></thead><tbody>" % topic)
        for w, m, ex in rows:
            out.append("<tr><td><strong>%s</strong></td><td>%s</td><td><em>%s</em></td></tr>" % (w, m, ex))
        out.append("</tbody></table></div>")
    return "".join(out)


VG_Q = [
    mc("The number of international students ______ increased sharply since 2010.", ["has", "have", "are", "were"], 0,
       "Subjeknya <em>the number</em> (tunggal), jadi memakai <em>has</em>."),
    mc("Which word is closest in meaning to \"significant\"?", ["minor", "considerable", "sudden", "unclear"], 1,
       "<em>Considerable</em> berarti cukup besar atau penting."),
    mc("Despite ______ late, he finished the report on time.", ["start", "started", "starting", "to start"], 2,
       "Setelah <em>despite</em> dipakai kata benda atau bentuk <em>-ing</em>."),
    mc("If I ______ more time, I would study abroad.", ["have", "had", "will have", "would have"], 1,
       "Second conditional: <em>if</em> + past simple, lalu <em>would</em> + kata kerja dasar."),
    mc("Many people prefer online shopping. ______, some still enjoy visiting shops.", ["Therefore", "Moreover", "However", "For example"], 2,
       "Kalimat kedua berlawanan dengan kalimat pertama, jadi memakai <em>However</em>."),
    mc("The graph shows a ______ rise in sales between 2010 and 2015.", ["steadily", "steady", "steadiness", "steadied"], 1,
       "Sebelum kata benda <em>rise</em> dipakai kata sifat: <em>a steady rise</em>."),
    mc("Prices increased ______ 10%, from 50 to 55 dollars.", ["by", "at", "in", "with"], 0,
       "<em>By</em> menunjukkan besarnya perubahan."),
    mc("______ unemployment is a serious problem in many countries.", ["A", "An", "The", "(tanpa artikel)"], 3,
       "Kata benda tak terhitung dalam makna umum tidak memakai artikel."),
]

KOSAKATA = "".join([
    "<h2>Kosakata per topik</h2><p>Topik-topik ini sering muncul di Writing Task 2 dan Speaking Part 3.</p>",
    _vocab_tables(),
    """
<h2>Bahasa untuk Writing Task 1</h2>
<div class="table-wrap"><table>
  <thead><tr><th>Makna</th><th>Kata kerja</th><th>Kata benda</th></tr></thead>
  <tbody>
    <tr><td>Naik</td><td>rise, increase, climb, grow</td><td>a rise, an increase, growth</td></tr>
    <tr><td>Turun</td><td>fall, decrease, decline, drop</td><td>a fall, a decrease, a decline, a drop</td></tr>
    <tr><td>Tetap</td><td>remain stable, level off</td><td>a period of stability</td></tr>
    <tr><td>Naik-turun</td><td>fluctuate</td><td>a fluctuation</td></tr>
    <tr><td>Titik tertinggi</td><td>peak, reach a peak</td><td>a peak</td></tr>
  </tbody>
</table></div>
<p>Untuk menyatakan besar atau kecepatan perubahan: <em>slightly, gradually, steadily, sharply, dramatically</em> (kata keterangan) dan <em>slight, gradual, steady, sharp, dramatic</em> (kata sifat).</p>

<h2>Kata penghubung</h2>
<div class="table-wrap"><table>
  <thead><tr><th>Fungsi</th><th>Contoh</th></tr></thead>
  <tbody>
    <tr><td>Menambah</td><td>in addition, moreover, furthermore</td></tr>
    <tr><td>Berlawanan</td><td>however, on the other hand, although, whereas</td></tr>
    <tr><td>Sebab</td><td>because, since, due to</td></tr>
    <tr><td>Akibat</td><td>therefore, as a result, consequently</td></tr>
    <tr><td>Contoh</td><td>for example, for instance, such as</td></tr>
    <tr><td>Kesimpulan</td><td>in conclusion, to sum up</td></tr>
  </tbody>
</table></div>

<h2>Grammar yang paling sering dipakai</h2>
<ul>
  <li><strong>Subject–verb agreement:</strong> <em>The number of students has increased.</em></li>
  <li><strong>Kalimat majemuk:</strong> <em>Although the cost is high, many families still choose private schools.</em></li>
  <li><strong>Conditional:</strong> <em>If governments invested more in public transport, traffic would decrease.</em></li>
  <li><strong>Passive:</strong> <em>The data were collected over ten years.</em></li>
  <li><strong>Perbandingan:</strong> <em>Country A had a higher figure than Country B.</em></li>
  <li><strong>Artikel:</strong> <em>the</em> untuk hal yang sudah jelas, <em>a/an</em> untuk hal yang baru disebut, tanpa artikel untuk makna umum.</li>
</ul>

<h2>Latihan kosakata dan grammar</h2>
""",
    quiz("ielts-vocab-grammar", "Delapan soal", VG_Q),
])

PAGES = [
    dict(slug="silabus", nav="Silabus", title="Silabus IELTS lengkap",
         lead="Seluruh materi yang diujikan di keempat bagian tes, beserta jenis soal dan cara penilaiannya.",
         desc="Seluruh materi yang diujikan di keempat bagian tes, beserta jenis soal yang muncul di tiap bagian.", body=SILABUS),
    dict(slug="cara-belajar", nav="Cara belajar", title="Cara belajar IELTS mandiri",
         lead="Urutan belajar dan contoh jadwal, dari mengenal tes sampai siap ujian.",
         desc="Urutan belajar dan contoh jadwal mandiri, dari mengenal tes sampai siap ujian.", body=CARA),
    dict(slug="listening", nav="Listening", title="Listening",
         lead="Cara menjawab soal Listening dan dua latihan dengan audio.",
         desc="Latihan mendengarkan dengan audio dan cara menjawab tiap jenis soalnya.", body=LISTENING),
    dict(slug="reading", nav="Reading", title="Reading",
         lead="Teknik membaca dalam batas waktu dan satu teks latihan dengan sepuluh soal.",
         desc="Latihan membaca teks dan teknik menjawab dalam batas waktu.", body=READING),
    dict(slug="writing", nav="Writing", title="Writing",
         lead="Struktur jawaban Task 1 dan Task 2, soal latihan dengan timer, dan contoh jawaban.",
         desc="Task 1 dan Task 2: struktur jawaban, contoh tulisan, dan latihan menulis.", body=WRITING),
    dict(slug="speaking", nav="Speaking", title="Speaking",
         lead="Contoh pertanyaan untuk ketiga bagian wawancara, dengan timer latihan.",
         desc="Bahan latihan untuk ketiga bagian wawancara, lengkap dengan contoh pertanyaan.", body=SPEAKING),
    dict(slug="kuis", nav="Kuis", title="Kuis uji coba",
         lead="Kuis singkat untuk mengecek pemahamanmu tentang format tes.",
         desc="Kuis singkat untuk mengecek pemahaman sebelum lanjut ke materi berikutnya.", body=KUIS),
    dict(slug="kosakata-grammar", nav="Kosakata & grammar", title="Kosakata dan grammar",
         lead="Materi pendukung yang dipakai di semua bagian tes.",
         desc="Materi pendukung yang dipakai di semua bagian tes.", body=KOSAKATA),
]

SAMPLES = {"Task 1": (T1_SAMPLE, 150), "Task 2": (T2_SAMPLE, 250)}
