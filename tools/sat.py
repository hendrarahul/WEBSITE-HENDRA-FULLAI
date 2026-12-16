"""Isi halaman SAT HEBAT."""
from helpers import mc, tx, quiz

FORMAT = """
<div class="format">
  <h3>Format tes SAT (digital)</h3>
  <dl>
    <dt>Reading and Writing</dt><dd>2 modul, 54 soal, 64 menit</dd>
    <dt>Math</dt><dd>2 modul, 44 soal, 70 menit</dd>
  </dl>
  <p class="note-small">Skor total berada di rentang 400–1600.</p>
</div>
"""

# ------------------------------------------------------------------ SILABUS
SILABUS = """
<h2>Struktur tes</h2>
<p>SAT dikerjakan secara digital melalui aplikasi Bluebook. Total waktu tes 2 jam 14 menit, dengan jeda 10 menit di antara dua bagian.</p>
<div class="table-wrap"><table>
  <thead><tr><th>Bagian</th><th>Modul</th><th>Soal</th><th>Waktu</th></tr></thead>
  <tbody>
    <tr><td>Reading and Writing</td><td>2 modul</td><td>27 soal per modul (54)</td><td>32 menit per modul (64)</td></tr>
    <tr><td>Math</td><td>2 modul</td><td>22 soal per modul (44)</td><td>35 menit per modul (70)</td></tr>
  </tbody>
</table></div>
<h3>Tes adaptif per modul</h3>
<p>Tingkat kesulitan modul kedua bergantung pada hasilmu di modul pertama. Di dalam satu modul kamu boleh berpindah antarsoal, tetapi setelah modul selesai kamu tidak bisa kembali.</p>
<h3>Skor</h3>
<p>Tiap bagian diberi skor 200–800, sehingga skor total 400–1600. Jawaban salah tidak mengurangi nilai, jadi jangan mengosongkan soal.</p>

<h2>Reading and Writing</h2>
<p>Setiap soal punya teks pendeknya sendiri, sekitar 25–150 kata, dan semua soal berbentuk pilihan ganda dengan empat pilihan.</p>
<div class="table-wrap"><table>
  <thead><tr><th>Domain</th><th>Porsi</th><th>Keterampilan</th></tr></thead>
  <tbody>
    <tr><td>Information and Ideas</td><td>Sekitar 26% (12–14 soal)</td><td>Central Ideas and Details; Command of Evidence (teks dan data); Inferences</td></tr>
    <tr><td>Craft and Structure</td><td>Sekitar 28% (13–15 soal)</td><td>Words in Context; Text Structure and Purpose; Cross-Text Connections</td></tr>
    <tr><td>Expression of Ideas</td><td>Sekitar 20% (8–12 soal)</td><td>Rhetorical Synthesis; Transitions</td></tr>
    <tr><td>Standard English Conventions</td><td>Sekitar 26% (11–15 soal)</td><td>Boundaries (tanda baca dan batas kalimat); Form, Structure, and Sense (tata bahasa)</td></tr>
  </tbody>
</table></div>

<h2>Math</h2>
<p>Sekitar 75% soal berbentuk pilihan ganda dan 25% isian (student-produced response). Kalkulator boleh dipakai di seluruh bagian Math; Bluebook menyediakan kalkulator grafik dan lembar rumus.</p>
<div class="table-wrap"><table>
  <thead><tr><th>Domain</th><th>Porsi</th><th>Materi</th></tr></thead>
  <tbody>
    <tr><td>Algebra</td><td>Sekitar 35% (13–15 soal)</td><td>Persamaan linear satu dan dua variabel; fungsi linear; sistem dua persamaan linear; pertidaksamaan linear</td></tr>
    <tr><td>Advanced Math</td><td>Sekitar 35% (13–15 soal)</td><td>Bentuk aljabar yang setara; persamaan nonlinear dan sistemnya; fungsi nonlinear (kuadrat, eksponensial, polinomial, rasional)</td></tr>
    <tr><td>Problem-Solving and Data Analysis</td><td>Sekitar 15% (5–7 soal)</td><td>Rasio, laju, dan satuan; persentase; data satu dan dua variabel; peluang; penarikan kesimpulan dari sampel dan margin of error</td></tr>
    <tr><td>Geometry and Trigonometry</td><td>Sekitar 15% (5–7 soal)</td><td>Luas dan volume; garis, sudut, dan segitiga; segitiga siku-siku dan trigonometri; lingkaran</td></tr>
  </tbody>
</table></div>
<div class="note"><p>Aturan tes bisa berubah. Sebelum mendaftar, cek rincian terbaru di situs resmi College Board (satsuite.collegeboard.org).</p></div>
"""

# -------------------------------------------------------------- CARA BELAJAR
CARA = """
<h2>Enam langkah belajar mandiri</h2>
<ol class="steps">
  <li><h3>Kenali format tes</h3><p>Baca halaman <a href="silabus.html">Silabus</a> sampai kamu paham struktur modul, domain, dan cara penilaiannya.</p></li>
  <li><h3>Ukur kemampuan awal</h3><p>Kerjakan <a href="ujian-latihan.html">Ujian latihan</a> di situs ini, atau satu tes latihan lengkap di aplikasi Bluebook dari College Board.</p></li>
  <li><h3>Temukan domain terlemah</h3><p>Lihat domain mana yang paling banyak salah. Di sanalah waktu belajarmu paling berguna.</p></li>
  <li><h3>Belajar per domain</h3><p>Pelajari konsepnya, lalu kerjakan <a href="latihan-soal.html">Latihan soal</a> untuk domain itu.</p></li>
  <li><h3>Catat dan pelajari kesalahan</h3><p>Untuk setiap soal yang salah, tulis mengapa kamu salah: tidak tahu konsep, salah baca, atau kehabisan waktu.</p></li>
  <li><h3>Simulasi dengan waktu</h3><p>Kerjakan tes latihan lengkap secara berkala dengan batas waktu sebenarnya.</p></li>
</ol>

<h2>Contoh jadwal 8 minggu</h2>
<div class="table-wrap"><table>
  <thead><tr><th>Minggu</th><th>Fokus</th><th>Kegiatan</th></tr></thead>
  <tbody>
    <tr><td>1</td><td>Format dan kemampuan awal</td><td>Baca silabus, kerjakan ujian latihan, catat domain terlemah.</td></tr>
    <tr><td>2</td><td>Algebra</td><td>Persamaan dan fungsi linear, sistem persamaan, pertidaksamaan.</td></tr>
    <tr><td>3</td><td>Standard English Conventions</td><td>Tanda baca, batas kalimat, subject–verb agreement, pronoun.</td></tr>
    <tr><td>4</td><td>Advanced Math</td><td>Persamaan kuadrat, fungsi eksponensial, bentuk aljabar setara.</td></tr>
    <tr><td>5</td><td>Information and Ideas, Craft and Structure</td><td>Gagasan utama, bukti, inferensi, kosakata dalam konteks.</td></tr>
    <tr><td>6</td><td>Data Analysis, Geometry and Trigonometry</td><td>Persentase, statistik, peluang, segitiga, lingkaran.</td></tr>
    <tr><td>7</td><td>Expression of Ideas dan pengulangan</td><td>Transitions, rhetorical synthesis, ulangi domain terlemah.</td></tr>
    <tr><td>8</td><td>Simulasi</td><td>Tes latihan lengkap dengan waktu sebenarnya dan tinjau hasilnya.</td></tr>
  </tbody>
</table></div>

<h2>Strategi saat mengerjakan</h2>
<ul>
  <li><strong>Jawab semua soal.</strong> Jawaban salah tidak mengurangi nilai.</li>
  <li><strong>Atur waktu.</strong> Rata-rata sekitar 71 detik per soal Reading and Writing dan sekitar 95 detik per soal Math.</li>
  <li><strong>Tandai dan lanjutkan.</strong> Kalau satu soal terlalu lama, tandai, lanjut ke soal berikutnya, lalu kembali sebelum modul berakhir.</li>
  <li><strong>Reading and Writing:</strong> baca pertanyaannya dulu, baru teksnya, supaya kamu tahu apa yang dicari.</li>
  <li><strong>Math:</strong> biasakan memakai kalkulator grafik untuk memeriksa jawaban, bukan untuk semua hitungan.</li>
</ul>
<div class="note"><p>Soal di situs ini dibuat untuk latihan dan bukan soal resmi. Untuk simulasi lengkap dengan skor, gunakan tes latihan resmi di aplikasi Bluebook.</p></div>
"""

# ------------------------------------------------------------- LATIHAN SOAL
P = lambda s: "<p>%s</p>" % s

II = [
    mc("Which choice best states the main idea of the text?",
       ["Large parks are more expensive to maintain than small parks.",
        "How close a park is to residents' homes matters more than its size in how often they visit.",
        "Residents in the three cities prefer walking to driving.",
        "Ortiz believes that most cities have too many parks."], 1,
       "Temuan Ortiz: kunjungan lebih sering bila taman dekat rumah, berapa pun ukurannya.",
       P("Urban planner Maya Ortiz studied small parks in three cities. She found that residents visited parks more often when the parks were within a five-minute walk of their homes, regardless of how large the parks were. Ortiz therefore argues that cities should build many small parks rather than a few large ones.")),
    mc("A student claims that increasing daily light beyond 12 hours did not produce additional growth. Which choice best describes data from the table that support the claim?",
       ["Group A grew 6 cm.", "Group B grew more than Group A.", "Groups C and D grew the same amount.", "Group D received the most light."], 2,
       "Kelompok C (12 jam) dan D (16 jam) sama-sama tumbuh 15 cm, jadi tambahan cahaya tidak menambah pertumbuhan.",
       '<div class="table-wrap"><table><thead><tr><th>Group</th><th>Daily light</th><th>Growth after 4 weeks</th></tr></thead><tbody>'
       "<tr><td>A</td><td>4 hours</td><td>6 cm</td></tr><tr><td>B</td><td>8 hours</td><td>11 cm</td></tr>"
       "<tr><td>C</td><td>12 hours</td><td>15 cm</td></tr><tr><td>D</td><td>16 hours</td><td>15 cm</td></tr></tbody></table></div>"),
    mc("Which choice most logically completes the text?",
       ["the duration of the waggle run conveys information about distance.",
        "bees prefer food sources that are close to the hive.",
        "bees dance only when food is scarce.",
        "longer dances attract more predators to the hive."], 0,
       "Durasi tarian bertambah seiring jarak, jadi durasi itu membawa informasi tentang jarak.",
       P("Honeybees perform a \"waggle dance\" to tell nestmates where food is. In an experiment, researchers moved a feeder farther from the hive each day. As the distance increased, the bees' waggle runs lasted longer. This suggests that ______")),
]

CS = [
    mc("Which choice completes the text with the most logical and precise word?", ["precise", "hesitant", "ordinary", "lengthy"], 0,
       "Kata <em>Although</em> menandai kebalikan dari <em>vague</em>, dan rincian biaya serta tenggat menunjukkan ketepatan.",
       P("Although the committee's early proposals were vague, its final report was remarkably ______, listing exact costs and deadlines for each project.")),
    mc("Which choice best describes the function of the last sentence?",
       ["It shows that Tomas continues a tradition even though it is no longer very useful.",
        "It explains how satellite navigation works.",
        "It suggests that the lighthouse has become dangerous.",
        "It describes the ships that pass the rocks."], 0,
       "Kata <em>Yet</em> dan frasa <em>just as his mother had</em> menunjukkan tradisi yang terus dijaga.",
       P("For years, the old lighthouse had guided ships past the rocks. Now, with satellite navigation, few captains even glanced at it. Yet every evening, Tomas climbed the stairs and lit the lamp, just as his mother had.")),
    mc("Based on the texts, how would the author of Text 2 most likely respond to the economists in Text 1?",
       ["By agreeing that remote work always lowers productivity.",
        "By noting that evidence from at least one company does not show the productivity loss they predict.",
        "By arguing that employees should never work in an office.",
        "By claiming that collaboration is unimportant."], 1,
       "Teks 2 memberi bukti dari satu perusahaan bahwa produktivitas tidak turun.",
       P("<strong>Text 1</strong><br>Some economists argue that remote work lowers productivity because employees collaborate less spontaneously.") +
       P("<strong>Text 2</strong><br>A recent study of one firm found that employees who worked from home two days a week were just as productive as those who came to the office every day.")),
]

EI = [
    mc("Which choice completes the text with the most logical transition?", ["Similarly", "Nevertheless", "Therefore", "For example"], 1,
       "Kalimat kedua membatasi kabar baik di kalimat pertama, jadi hubungannya berlawanan.",
       P("The first trial of the vaccine produced promising results. ______, the researchers cautioned that larger studies were needed before drawing conclusions.")),
    mc("Which choice completes the text with the most logical transition?", ["However", "In contrast", "As a result", "Meanwhile"], 2,
       "Tanah subur adalah sebab; bertani tanpa pupuk adalah akibatnya.",
       P("The river flooded the valley each spring, leaving behind rich soil. ______, farmers there were able to grow crops without added fertilizer.")),
    mc("The student wants to emphasize the contrast between the axolotl's status in the wild and in captivity. Which choice most effectively uses the notes to accomplish this goal?",
       ["The axolotl, a salamander native to lakes near Mexico City, can regrow lost limbs.",
        "Although the axolotl is critically endangered in the wild, it is widely bred in laboratories.",
        "The axolotl is a salamander that is widely bred in laboratories.",
        "Lakes near Mexico City are home to the axolotl, which can regrow lost limbs."], 1,
       "Hanya pilihan ini yang membandingkan keadaan di alam dengan di penangkaran.",
       "<p>While researching a topic, a student has taken the following notes:</p><ul>"
       "<li>The axolotl is a salamander native to lakes near Mexico City.</li><li>It can regrow lost limbs.</li>"
       "<li>It is critically endangered in the wild.</li><li>It is widely bred in laboratories.</li></ul>"),
]

SEC = [
    mc("Which choice completes the text so that it conforms to the conventions of Standard English?", ["are", "is", "were", "have been"], 1,
       "Subjeknya <em>collection</em> (tunggal), bukan <em>maps</em>.",
       P("The collection of rare maps ______ displayed in the library's main hall.")),
    mc("Which choice completes the text so that it conforms to the conventions of Standard English?", ["artists;", "artists:", "artists", "artists. Namely"], 1,
       "Titik dua dipakai setelah kalimat lengkap untuk memperkenalkan daftar.",
       P("The museum's newest exhibit features three ______ a painter, a sculptor, and a photographer.")),
    mc("Which choice completes the text so that it conforms to the conventions of Standard English?", ["sciences,", "sciences;", "sciences", "sciences, and,"], 1,
       "Dua kalimat lengkap dipisahkan dengan titik koma. Koma saja menghasilkan comma splice.",
       P("Marie Curie won Nobel Prizes in two different ______ she remains the only person to have done so in two scientific fields.")),
]

ALG = [
    mc("If 3<i>x</i> + 7 = 22, what is the value of 6<i>x</i> − 4?", ["20", "26", "30", "34"], 1,
       "3<i>x</i> = 15, jadi <i>x</i> = 5. Maka 6(5) − 4 = 26."),
    mc("A taxi charges a fixed fee of $3 plus $2 per kilometer. Which equation gives the total cost <i>C</i>, in dollars, for a trip of <i>k</i> kilometers?",
       ["<i>C</i> = 3<i>k</i> + 2", "<i>C</i> = 2<i>k</i> + 3", "<i>C</i> = 5<i>k</i>", "<i>C</i> = 2(<i>k</i> + 3)"], 1,
       "Biaya tetap 3 dan biaya per kilometer 2, jadi <i>C</i> = 2<i>k</i> + 3."),
    tx("2<i>x</i> + <i>y</i> = 11<br><i>x</i> − <i>y</i> = 1<br>The solution to the system is (<i>x</i>, <i>y</i>). What is the value of <i>y</i>?", ["3"],
       "Jumlahkan kedua persamaan: 3<i>x</i> = 12, jadi <i>x</i> = 4. Lalu <i>y</i> = <i>x</i> − 1 = 3."),
]

ADV = [
    mc("What is the sum of the solutions to <i>x</i><sup>2</sup> − 5<i>x</i> + 6 = 0?", ["−6", "−5", "5", "6"], 2,
       "(<i>x</i> − 2)(<i>x</i> − 3) = 0, jadi <i>x</i> = 2 atau 3. Jumlahnya 5."),
    mc("The function <i>f</i> is defined by <i>f</i>(<i>x</i>) = 2<i>x</i><sup>2</sup> − 3<i>x</i> + 1. What is the value of <i>f</i>(3)?", ["8", "10", "16", "28"], 1,
       "2(9) − 3(3) + 1 = 18 − 9 + 1 = 10."),
    mc("A population of bacteria doubles every 3 hours. If there are 500 bacteria at the start, which expression gives the number of bacteria after <i>t</i> hours?",
       ["500 · 2<sup>3<i>t</i></sup>", "500 · 2<sup><i>t</i>/3</sup>", "500 · 3<sup><i>t</i>/2</sup>", "500 + 2<i>t</i>"], 1,
       "Jumlah berlipat dua setiap 3 jam, jadi banyaknya penggandaan adalah <i>t</i>/3."),
]

PSDA = [
    mc("A jacket priced at $80 is discounted by 25%. What is the sale price?", ["$55", "$60", "$64", "$20"], 1,
       "25% dari 80 adalah 20, jadi harga jualnya 80 − 20 = 60."),
    tx("The mean of five numbers is 12. Four of the numbers are 8, 10, 14, and 15. What is the fifth number?", ["13"],
       "Jumlah kelima bilangan 5 × 12 = 60. Empat bilangan berjumlah 47, jadi bilangan kelima 13."),
    mc("A car travels 150 kilometers in 2.5 hours. At the same rate, how far does it travel in 4 hours?", ["200 km", "220 km", "240 km", "260 km"], 2,
       "Lajunya 150 ÷ 2.5 = 60 km per jam. Dalam 4 jam: 240 km."),
]

GEO = [
    mc("A right triangle has legs of length 6 and 8. What is the length of its hypotenuse?", ["10", "12", "14", "48"], 0,
       "√(6<sup>2</sup> + 8<sup>2</sup>) = √100 = 10."),
    mc("What is the area of a circle with radius 5?", ["5π", "10π", "25π", "50π"], 2,
       "Luas = π<i>r</i><sup>2</sup> = 25π."),
    mc("In a right triangle, θ is an acute angle and sin θ = 3/5. What is the value of cos θ?", ["3/4", "4/5", "4/3", "5/3"], 1,
       "Sisi depan 3 dan sisi miring 5, jadi sisi samping 4. Maka cos θ = 4/5."),
]

SETS = [
    ("sat-ii", "Information and Ideas", "Reading and Writing", II),
    ("sat-cs", "Craft and Structure", "Reading and Writing", CS),
    ("sat-ei", "Expression of Ideas", "Reading and Writing", EI),
    ("sat-sec", "Standard English Conventions", "Reading and Writing", SEC),
    ("sat-alg", "Algebra", "Math", ALG),
    ("sat-adv", "Advanced Math", "Math", ADV),
    ("sat-psda", "Problem-Solving and Data Analysis", "Math", PSDA),
    ("sat-geo", "Geometry and Trigonometry", "Math", GEO),
]


def _latihan():
    out = ["<h2>Pilih topik</h2><ul class=\"linklist\">"]
    for sid, name, part, _ in SETS:
        out.append('<li><a href="#%s">%s</a> <span class="muted">%s</span></li>' % (sid, name, part))
    out.append("</ul>")
    out.append('<div class="note"><p>Tiap topik berisi tiga soal dengan pembahasan. Soal isian dijawab dengan angka. Soal dibuat untuk latihan dan bukan soal resmi.</p></div>')
    last = None
    for sid, name, part, qs in SETS:
        if part != last:
            out.append("<h2>%s</h2>" % part)
            last = part
        out.append(quiz(sid, name, qs))
    return "".join(out)


LATIHAN = _latihan()

# ------------------------------------------------------------ UJIAN LATIHAN
U_RW = [
    mc("Which choice completes the text with the most logical and precise word?", ["lucid", "obscure", "tentative", "elaborate"], 0,
       "Penjelasan yang bisa diikuti orang awam berarti jelas: <em>lucid</em>.",
       P("The scientist's explanation was so ______ that even visitors with no background in physics could follow it.")),
    mc("Which choice completes the text with the most logical and precise word?", ["dismissing", "studying", "sharing", "answering"], 0,
       "<em>Rather than</em> menandai kebalikan dari menanggapi dengan rinci, yaitu mengabaikan.",
       P("Rather than ______ the critics' concerns, the director addressed each one in detail during the interview.")),
    mc("Which choice best states the main purpose of the text?",
       ["To explain why coral reefs are considered highly important despite their small area.",
        "To argue that rainforests are more diverse than coral reefs.",
        "To describe how coral reefs form.",
        "To compare the sizes of the world's oceans."], 0,
       "Teks menyandingkan luas yang kecil dengan jumlah spesies yang besar.",
       P("Coral reefs cover less than one percent of the ocean floor. Nevertheless, they support roughly a quarter of all marine species. This is why scientists describe reefs as the rainforests of the sea.")),
    mc("Which choice best states the main idea of the text?",
       ["The app was used by riders of all ages, contrary to officials' expectations, though it had a common drawback.",
        "Older riders refused to use the new app.",
        "Paper schedules are cheaper to produce than phone apps.",
        "Officials designed the app only for younger riders."], 0,
       "Dua hal utama: pemakaian merata di semua usia, dan keluhan baterai dari semua usia.",
       P("When the city replaced its paper bus schedules with a phone app, officials expected complaints from older riders. Instead, a survey showed that riders over sixty-five used the app at nearly the same rate as younger riders. The main complaint came from riders of all ages: the app drained phone batteries.")),
    mc("Which choice most logically completes the text?",
       ["writing more words does not necessarily lead to deeper understanding.",
        "laptops should be banned from all classrooms.",
        "handwriting is faster than typing.",
        "the lecture was too difficult for both groups."], 0,
       "Kelompok laptop mencatat lebih banyak kata tetapi nilainya lebih rendah pada soal penerapan.",
       P("Researchers gave two groups of students the same lecture. One group took notes by hand; the other typed on laptops. The laptop group recorded more words, but the handwriting group scored higher on questions that required applying concepts. The researchers concluded that ______")),
    mc("A historian claims that the town's growth in the 1880s was driven mainly by the arrival of the railway. Which finding, if true, would most directly support the historian's claim?",
       ["The town's population tripled in the five years after the railway station opened, following decades of little change.",
        "The town had a well-known mayor during the 1880s.",
        "Several nearby towns also had railway stations.",
        "The railway company was founded in another city."], 0,
       "Lonjakan penduduk tepat setelah stasiun dibuka menghubungkan pertumbuhan dengan kereta api."),
    mc("Which choice completes the text with the most logical transition?", ["Consequently", "Nevertheless", "In contrast", "Instead"], 0,
       "Harga turun adalah sebab; makin banyak rumah memasangnya adalah akibat.",
       P("Solar panels have become much cheaper over the past decade. ______, many households that once could not afford them are now installing them.")),
    mc("Which choice completes the text with the most logical transition?", ["As a result", "In other words", "Even so", "Similarly"], 2,
       "Penilaian sekarang berlawanan dengan ulasan buruk di awal.",
       P("The novel received poor reviews when it was first published. ______, it is now regarded as one of the author's finest works.")),
    mc("Which choice completes the text so that it conforms to the conventions of Standard English?", ["are", "is", "were", "have been"], 1,
       "Subjek <em>Each</em> bersifat tunggal.",
       P("Each of the students in the two classes ______ required to submit a project by Friday.")),
    mc("Which choice completes the text so that it conforms to the conventions of Standard English?", ["1932", "1932,", "1932;", "1932:"], 1,
       "Keterangan sisipan <em>which was completed in 1932</em> diapit dua koma.",
       P("The bridge, which was completed in ______ still carries thousands of cars each day.")),
    mc("Which choice completes the text so that it conforms to the conventions of Standard English?", ["it's", "its", "their's", "its'"], 1,
       "<em>Its</em> adalah bentuk kepemilikan; <em>it's</em> berarti <em>it is</em>.",
       P("The company announced that ______ new headquarters would open next spring.")),
    mc("The student wants to emphasize the mountain's height. Which choice most effectively uses the notes to accomplish this goal?",
       ["Mount Kilimanjaro, a dormant volcano, is located in Tanzania.",
        "At 5,895 meters above sea level, Mount Kilimanjaro is the highest mountain in Africa.",
        "Tanzania is home to Mount Kilimanjaro, which is a dormant volcano.",
        "Mount Kilimanjaro is a mountain in Africa that is also a volcano."], 1,
       "Hanya pilihan ini yang memuat angka ketinggian dan statusnya sebagai gunung tertinggi.",
       "<p>While researching a topic, a student has taken the following notes:</p><ul>"
       "<li>Mount Kilimanjaro is in Tanzania.</li><li>It is the highest mountain in Africa.</li>"
       "<li>Its summit is 5,895 meters above sea level.</li><li>It is a dormant volcano.</li></ul>"),
]

U_MATH = [
    mc("If 5<i>x</i> − 3 = 2<i>x</i> + 12, what is the value of <i>x</i>?", ["3", "5", "9", "15"], 1,
       "3<i>x</i> = 15, jadi <i>x</i> = 5."),
    mc("A line passes through the points (0, 4) and (2, 10). What is the slope of the line?", ["2", "3", "5", "6"], 1,
       "(10 − 4) ÷ (2 − 0) = 3."),
    tx("If 4(<i>x</i> − 2) = 28, what is the value of <i>x</i>?", ["9"],
       "<i>x</i> − 2 = 7, jadi <i>x</i> = 9."),
    mc("Dina has $50. She must buy a bag that costs $10, and she wants to buy notebooks that cost $4 each. What is the greatest number of notebooks she can buy?", ["8", "9", "10", "12"], 2,
       "4<i>n</i> + 10 ≤ 50, jadi <i>n</i> ≤ 10."),
    mc("Which expression is equivalent to (<i>x</i> + 3)(<i>x</i> − 4)?",
       ["<i>x</i><sup>2</sup> − <i>x</i> − 12", "<i>x</i><sup>2</sup> + <i>x</i> − 12", "<i>x</i><sup>2</sup> − 7<i>x</i> − 12", "<i>x</i><sup>2</sup> − 12"], 0,
       "<i>x</i><sup>2</sup> − 4<i>x</i> + 3<i>x</i> − 12 = <i>x</i><sup>2</sup> − <i>x</i> − 12."),
    tx("If 2<sup><i>x</i></sup> = 64, what is the value of <i>x</i>?", ["6"],
       "2<sup>6</sup> = 64."),
    tx("The function <i>g</i> is defined by <i>g</i>(<i>x</i>) = <i>x</i><sup>2</sup> + 1. For what positive value of <i>x</i> does <i>g</i>(<i>x</i>) = 50?", ["7"],
       "<i>x</i><sup>2</sup> = 49, dan nilai positifnya 7."),
    mc("A town's population rose from 20,000 to 23,000. What was the percent increase?", ["3%", "13%", "15%", "30%"], 2,
       "Kenaikan 3.000 dari 20.000: 3.000 ÷ 20.000 = 0,15 = 15%."),
    mc("A bag contains 4 red, 6 blue, and 10 green marbles. If one marble is selected at random, what is the probability that it is NOT green?", ["1/5", "3/10", "1/2", "2/3"], 2,
       "Yang bukan hijau ada 10 dari 20 kelereng, yaitu 1/2."),
    mc("A rectangle has a perimeter of 30 and a length of 9. What is its area?", ["45", "54", "60", "135"], 1,
       "2(9 + <i>w</i>) = 30, jadi <i>w</i> = 6. Luasnya 9 × 6 = 54."),
]

UJIAN = "".join([
    """
<h2>Tentang ujian latihan ini</h2>
<p>Ini simulasi singkat, bukan tes lengkap. Jumlah soalnya lebih sedikit, tetapi waktu per soal mengikuti tes sebenarnya.</p>
<div class="table-wrap"><table>
  <thead><tr><th>Bagian</th><th>Soal</th><th>Waktu</th></tr></thead>
  <tbody>
    <tr><td>Reading and Writing</td><td>12 soal</td><td>14 menit</td></tr>
    <tr><td>Math</td><td>10 soal</td><td>16 menit</td></tr>
  </tbody>
</table></div>
<ul>
  <li>Waktu mulai berjalan saat kamu menekan tombol mulai.</li>
  <li>Saat waktu habis, jawabanmu diperiksa otomatis.</li>
  <li>Hasilnya berupa jumlah jawaban benar, bukan skor skala 400–1600.</li>
  <li>Untuk bagian Math, siapkan kalkulator dan kertas.</li>
</ul>

<h2>Bagian 1: Reading and Writing</h2>
""",
    quiz("sat-ujian-rw", "Reading and Writing", U_RW, timed=14 * 60),
    "<h2>Bagian 2: Math</h2>",
    quiz("sat-ujian-math", "Math", U_MATH, timed=16 * 60),
    """
<h2>Setelah selesai</h2>
<p>Baca pembahasan tiap soal yang salah, lalu kerjakan topik terkait di halaman <a href="latihan-soal.html">Latihan soal</a>. Untuk tes lengkap dengan skor, gunakan tes latihan resmi di aplikasi Bluebook dari College Board.</p>
""",
])

PAGES = [
    dict(slug="silabus", nav="Silabus", title="Silabus SAT lengkap",
         lead="Struktur tes, cara penilaian, dan seluruh materi di kedua bagian.",
         desc="Seluruh materi di kedua bagian tes: Reading and Writing serta Math.", body=SILABUS),
    dict(slug="cara-belajar", nav="Cara belajar", title="Cara belajar SAT mandiri",
         lead="Urutan belajar, contoh jadwal, dan strategi mengerjakan soal.",
         desc="Urutan belajar dan contoh jadwal mandiri untuk Reading and Writing serta Math.", body=CARA),
    dict(slug="latihan-soal", nav="Latihan soal", title="Latihan soal",
         lead="Soal per topik untuk delapan domain SAT, disertai pembahasan.",
         desc="Soal latihan per topik, disertai pembahasan.", body=LATIHAN),
    dict(slug="ujian-latihan", nav="Ujian latihan", title="Ujian latihan",
         lead="Simulasi singkat dengan batas waktu untuk mengukur kesiapanmu.",
         desc="Simulasi ujian dengan batas waktu, untuk mengukur kesiapan sebelum tes sebenarnya.", body=UJIAN),
]
