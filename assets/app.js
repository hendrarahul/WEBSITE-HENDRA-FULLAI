/* Kuis, timer, audio, dan kotak tulis untuk Belajar SAT & IELTS Mandiri. */
(function () {
  'use strict';

  var store = {
    get: function (k) { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } },
    set: function (k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { /* penyimpanan tidak tersedia */ } },
    del: function (k) { try { localStorage.removeItem(k); } catch (e) { /* abaikan */ } }
  };

  function el(tag, cls, html) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (html != null) n.innerHTML = html;
    return n;
  }
  function button(label, cls) {
    var b = el('button', cls || 'btn', label);
    b.type = 'button';
    return b;
  }
  function clock(s) {
    s = Math.max(0, Math.round(s));
    var m = Math.floor(s / 60), r = s % 60;
    return m + ':' + (r < 10 ? '0' : '') + r;
  }
  function norm(s) {
    return String(s).toLowerCase().replace(/[\s,$£%]/g, '').replace(/\.$/, '');
  }

  /* ------------------------------------------------------------ Kuis */
  function initQuiz(root) {
    var src = root.querySelector('script[type="application/json"]');
    var body = root.querySelector('.quiz-body');
    if (!src || !body) return;
    var data = JSON.parse(src.textContent);
    var key = 'skor:' + data.id;
    var timed = data.timed || 0;
    var st = { checked: false, warned: false, tick: null, left: timed, used: 0 };
    body.innerHTML = '';

    var last = el('p', 'quiz-last');
    function showLast() {
      var s = store.get(key);
      last.hidden = !s;
      if (s) last.textContent = 'Skor terakhir: ' + s.benar + ' dari ' + s.total + ' benar.';
    }
    showLast();
    body.appendChild(last);

    var form = el('form', 'quiz-form');
    form.noValidate = true;
    var items = [];
    data.questions.forEach(function (q, i) {
      var box = el('div', 'q');
      if (q.passage) box.appendChild(el('div', 'q-passage', q.passage));
      var tid = data.id + '-q' + i;
      var text = el('p', 'q-text', '<span class="q-num">' + (i + 1) + '</span><span>' + q.q + '</span>');
      text.id = tid;
      box.appendChild(text);
      var inputs = [];
      if (q.type === 'mc') {
        var grp = el('div', 'opts');
        grp.setAttribute('role', 'radiogroup');
        grp.setAttribute('aria-labelledby', tid);
        q.options.forEach(function (o, j) {
          var lab = el('label', 'opt');
          var r = document.createElement('input');
          r.type = 'radio'; r.name = tid; r.value = String(j);
          lab.appendChild(r);
          lab.appendChild(el('span', 'opt-letter', 'ABCDEF'.charAt(j)));
          lab.appendChild(el('span', 'opt-text', o));
          grp.appendChild(lab);
          inputs.push(r);
        });
        box.appendChild(grp);
      } else {
        var t = document.createElement('input');
        t.type = 'text'; t.className = 'q-input'; t.autocomplete = 'off'; t.spellcheck = false;
        t.placeholder = 'Tulis jawaban';
        t.setAttribute('aria-labelledby', tid);
        box.appendChild(t);
        inputs.push(t);
      }
      var fb = el('div', 'q-fb');
      fb.hidden = true;
      box.appendChild(fb);
      form.appendChild(box);
      items.push({ q: q, box: box, inputs: inputs, fb: fb });
    });

    var timeBar = null, timeText = null;
    if (timed) {
      timeBar = el('div', 'quiz-clock');
      timeBar.appendChild(el('span', '', 'Sisa waktu'));
      timeText = el('span', '', clock(timed));
      timeBar.appendChild(timeText);
      form.appendChild(timeBar);
    }

    var actions = el('div', 'quiz-actions');
    var bCheck = el('button', 'btn', timed ? 'Selesai dan periksa' : 'Periksa jawaban');
    bCheck.type = 'submit';
    var bReset = button('Ulangi', 'btn btn-ghost');
    bReset.hidden = true;
    var msg = el('p', 'quiz-msg');
    msg.setAttribute('aria-live', 'polite');
    actions.appendChild(bCheck); actions.appendChild(bReset); actions.appendChild(msg);
    form.appendChild(actions);

    var result = el('div', 'quiz-result');
    result.hidden = true; result.tabIndex = -1;
    result.setAttribute('aria-live', 'polite');
    form.appendChild(result);

    function answerOf(it) {
      if (it.q.type === 'mc') {
        for (var i = 0; i < it.inputs.length; i++) if (it.inputs[i].checked) return i;
        return null;
      }
      var v = it.inputs[0].value.trim();
      return v === '' ? null : v;
    }
    function isRight(it, a) {
      if (a === null) return false;
      if (it.q.type === 'mc') return a === it.q.answer;
      var n = norm(a);
      return it.q.accept.some(function (x) { return norm(x) === n; });
    }
    function stopClock() {
      if (st.tick) { clearInterval(st.tick); st.tick = null; }
    }

    function check(force) {
      if (st.checked) return;
      var empty = items.filter(function (it) { return answerOf(it) === null; }).length;
      if (!force && empty && !st.warned) {
        st.warned = true;
        msg.textContent = empty + ' soal belum dijawab. Tekan tombol sekali lagi untuk tetap memeriksa.';
        return;
      }
      st.checked = true;
      stopClock();
      msg.textContent = '';
      var benar = 0;
      items.forEach(function (it) {
        var a = answerOf(it), ok = isRight(it, a), correct;
        if (ok) benar++;
        it.box.classList.add(ok ? 'is-right' : 'is-wrong');
        if (it.q.type === 'mc') {
          it.inputs.forEach(function (r, j) {
            r.disabled = true;
            if (j === it.q.answer) r.parentNode.classList.add('opt-correct');
            else if (r.checked) r.parentNode.classList.add('opt-wrong');
          });
          correct = 'ABCDEF'.charAt(it.q.answer) + '. ' + it.q.options[it.q.answer];
        } else {
          it.inputs[0].readOnly = true;
          it.inputs[0].classList.add(ok ? 'opt-correct' : 'opt-wrong');
          correct = it.q.accept[0];
        }
        var head = ok ? '<strong>Benar.</strong> ' : '<strong>' + (a === null ? 'Tidak dijawab.' : 'Belum tepat.') + '</strong> Jawaban: ' + correct + '. ';
        it.fb.innerHTML = head + (it.q.explain || '');
        it.fb.hidden = false;
      });
      var total = items.length;
      var html = '<strong>' + benar + ' dari ' + total + ' benar</strong>';
      if (timed) html += '<p>Waktu terpakai: ' + clock(timed - st.left) + ' dari ' + clock(timed) + '.</p>';
      html += '<p>Baca pembahasan di bawah tiap soal yang salah, lalu coba lagi.</p>';
      result.innerHTML = html;
      result.hidden = false;
      bCheck.hidden = true;
      bReset.hidden = false;
      if (timeBar) timeBar.hidden = true;
      store.set(key, { benar: benar, total: total });
      result.focus();
    }

    form.addEventListener('submit', function (e) { e.preventDefault(); check(false); });
    bReset.addEventListener('click', function () { stopClock(); initQuiz(root); });

    if (timed) {
      var start = el('div', 'quiz-start');
      start.appendChild(el('p', '', '<strong>' + data.questions.length + ' soal, ' + Math.round(timed / 60) + ' menit.</strong> Waktu berjalan begitu kamu menekan tombol mulai, dan jawaban diperiksa otomatis saat waktu habis.'));
      var bStart = button('Mulai ' + data.title);
      start.appendChild(bStart);
      body.appendChild(start);
      form.hidden = true;
      bStart.addEventListener('click', function () {
        start.hidden = true;
        form.hidden = false;
        st.tick = setInterval(function () {
          st.left -= 1;
          timeText.textContent = clock(st.left);
          if (st.left <= 60) timeBar.classList.add('is-low');
          if (st.left <= 0) check(true);
        }, 1000);
        var first = form.querySelector('input');
        if (first) first.focus();
      });
    }
    body.appendChild(form);
  }

  /* ----------------------------------------------------------- Timer */
  function initTimer(root) {
    var total = parseInt(root.getAttribute('data-seconds'), 10) || 60;
    var left = total, tick = null;
    root.innerHTML = '';
    root.appendChild(el('span', 'timer-label', root.getAttribute('data-label') || 'Timer'));
    var time = el('span', 'timer-time', clock(total));
    time.setAttribute('role', 'timer');
    root.appendChild(time);
    var btns = el('div', 'timer-btns');
    var bGo = button('Mulai'), bReset = button('Ulang', 'btn btn-ghost');
    btns.appendChild(bGo); btns.appendChild(bReset);
    root.appendChild(btns);
    var live = el('span', 'muted');
    live.setAttribute('aria-live', 'polite');
    root.appendChild(live);

    function stop() { if (tick) { clearInterval(tick); tick = null; } bGo.textContent = left < total && left > 0 ? 'Lanjut' : 'Mulai'; }
    bGo.addEventListener('click', function () {
      if (tick) { stop(); return; }
      if (left <= 0) { left = total; root.classList.remove('is-done'); live.textContent = ''; }
      bGo.textContent = 'Jeda';
      tick = setInterval(function () {
        left -= 1;
        time.textContent = clock(left);
        if (left <= 0) { stop(); root.classList.add('is-done'); live.textContent = 'Waktu habis.'; bGo.textContent = 'Mulai'; }
      }, 1000);
    });
    bReset.addEventListener('click', function () {
      if (tick) { clearInterval(tick); tick = null; }
      left = total; time.textContent = clock(total); bGo.textContent = 'Mulai';
      root.classList.remove('is-done'); live.textContent = '';
    });
  }

  /* ----------------------------------------------------------- Audio */
  function initAudio(root) {
    var src = root.querySelector('script[type="application/json"]');
    var ui = root.querySelector('.audio-ui');
    if (!src || !ui) return;
    var lines = JSON.parse(src.textContent);
    var synth = window.speechSynthesis;
    ui.innerHTML = '';
    var btns = el('div', 'audio-btns');
    var bPlay = button('Putar audio'), bStop = button('Berhenti', 'btn btn-ghost');
    var sid = root.getAttribute('data-audio') + '-rate';
    var lab = el('label', '', 'Kecepatan ');
    lab.setAttribute('for', sid);
    var sel = document.createElement('select');
    sel.id = sid;
    [['1', 'Normal'], ['0.8', 'Lambat']].forEach(function (o) {
      var op = document.createElement('option'); op.value = o[0]; op.textContent = o[1]; sel.appendChild(op);
    });
    btns.appendChild(bPlay); btns.appendChild(bStop); btns.appendChild(lab); btns.appendChild(sel);
    ui.appendChild(btns);
    var status = el('p', 'audio-status', 'Tekan Putar audio untuk mendengarkan.');
    status.setAttribute('aria-live', 'polite');
    ui.appendChild(status);

    if (!synth || !window.SpeechSynthesisUtterance) {
      bPlay.disabled = true; bStop.disabled = true; sel.disabled = true;
      status.textContent = 'Browser ini tidak mendukung pembacaan suara. Buka transkrip di bawah soal dan minta seseorang membacakannya, atau gunakan browser lain.';
      return;
    }
    var run = 0;
    function pool() {
      var all = synth.getVoices().filter(function (v) { return /^en/i.test(v.lang); });
      var gb = all.filter(function (v) { return /en[-_]GB/i.test(v.lang); });
      return gb.length ? gb : all;
    }
    synth.getVoices();
    bPlay.addEventListener('click', function () {
      synth.cancel();
      var my = ++run;
      var vs = pool();
      var rate = parseFloat(sel.value) || 1;
      status.textContent = 'Sedang diputar…';
      lines.forEach(function (ln, i) {
        var u = new SpeechSynthesisUtterance(ln.t);
        u.lang = 'en-GB'; u.rate = rate;
        if (vs.length) { u.voice = vs[ln.s % vs.length]; u.lang = u.voice.lang; }
        if (vs.length < 2) u.pitch = ln.s ? 0.8 : 1.15;
        if (i === lines.length - 1) u.onend = function () { if (my === run) status.textContent = 'Audio selesai.'; };
        u.onerror = function (e) { if (my === run && e.error !== 'canceled' && e.error !== 'interrupted') status.textContent = 'Audio tidak bisa diputar di browser ini. Gunakan transkrip di bawah soal.'; };
        synth.speak(u);
      });
    });
    bStop.addEventListener('click', function () { run++; synth.cancel(); status.textContent = 'Audio dihentikan.'; });
    window.addEventListener('pagehide', function () { synth.cancel(); });
  }

  /* ------------------------------------------------------ Kotak tulis */
  function initWriter(root) {
    var key = 'tulis:' + root.getAttribute('data-key');
    var min = parseInt(root.getAttribute('data-min'), 10) || 0;
    var id = 'w-' + root.getAttribute('data-key');
    root.innerHTML = '';
    var lab = el('label', '', root.getAttribute('data-label') || 'Jawaban');
    lab.setAttribute('for', id);
    var ta = document.createElement('textarea');
    ta.id = id; ta.spellcheck = false; ta.lang = 'en';
    ta.placeholder = 'Tulis jawabanmu di sini dalam bahasa Inggris.';
    var saved = store.get(key);
    if (typeof saved === 'string') ta.value = saved;
    var bar = el('div', 'writer-bar');
    var count = el('span', 'writer-count');
    count.setAttribute('aria-live', 'polite');
    var bClear = button('Hapus tulisan', 'btn btn-ghost');
    bar.appendChild(count); bar.appendChild(bClear);
    root.appendChild(lab); root.appendChild(ta); root.appendChild(bar);

    function update() {
      var n = (ta.value.trim().match(/\S+/g) || []).length;
      count.textContent = n + ' kata' + (min ? ' (minimal ' + min + ')' : '');
      count.classList.toggle('is-ok', min > 0 && n >= min);
    }
    ta.addEventListener('input', function () { store.set(key, ta.value); update(); });
    bClear.addEventListener('click', function () {
      if (ta.value && !window.confirm('Hapus seluruh tulisan di kotak ini?')) return;
      ta.value = ''; store.del(key); update(); ta.focus();
    });
    update();
  }

  function each(sel, fn) { Array.prototype.forEach.call(document.querySelectorAll(sel), fn); }
  function showCurrentTab() {
    var cur = document.querySelector('.subnav [aria-current]');
    var list = cur && cur.closest('ul');
    if (!list || list.scrollWidth <= list.clientWidth) return;
    list.scrollLeft = Math.max(0, cur.offsetLeft - list.offsetLeft - 16);
  }
  function boot() {
    showCurrentTab();
    each('.quiz', initQuiz);
    each('.timer', initTimer);
    each('.audio', initAudio);
    each('.writer', initWriter);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
