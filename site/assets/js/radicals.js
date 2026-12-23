/* Học liệu được render sẵn; JavaScript chỉ thêm lọc, tự kiểm tra và tiến độ. */
(() => {
  'use strict';
  const $ = id => document.getElementById(id);
  const cards = Array.from(document.querySelectorAll('.rad-card'));
  // One animation at a time; no timers or canvases for the other 213 cards.
  // Four visible stages (ms): real picture → simplified ink shape → moving into strokes → finished radical.
  const morphStages = [900, 2000, 4800, 5800], morphParticleLimit = 3200;
  const morphStageText = ['1 Hình vật', '2 Giản lược', '3 Biến thành nét', '4 Thành bộ'];
  const morphInk = [41,79,90];
  // Hilbert-curve order keeps neighbouring pixels together, so parts of the picture move as parts of the stroke.
  function hilbertIndex(x, y) {
    let d = 0;
    for (let s = 256; s > 0; s >>= 1) {
      const rx = (x & s) > 0 ? 1 : 0, ry = (y & s) > 0 ? 1 : 0;
      d += s * s * ((3 * rx) ^ ry);
      if (ry === 0) { if (rx === 1) { x = 511 - x; y = 511 - y; } [x, y] = [y, x]; }
    }
    return d;
  }
  const smooth = t => { t = Math.max(0, Math.min(1, t)); return t * t * (3 - 2 * t); };
  function drawMorphSteps(ctx, active) {
    ctx.save();
    ctx.font = '600 13px system-ui, "Segoe UI", sans-serif';
    ctx.textBaseline = 'middle';
    const widths = morphStageText.map(text => ctx.measureText(text).width + 18);
    let x = (480 - widths.reduce((a, b) => a + b, 0) - 6 * 3) / 2;
    morphStageText.forEach((text, i) => {
      ctx.fillStyle = i === active ? '#294f5a' : i < active ? 'rgba(41,79,90,.18)' : 'rgba(255,255,255,.85)';
      ctx.beginPath();
      if (ctx.roundRect) ctx.roundRect(x, 270, widths[i], 24, 12); else ctx.rect(x, 270, widths[i], 24);
      ctx.fill();
      ctx.fillStyle = i === active ? '#fff' : '#294f5a';
      ctx.fillText(text, x + 9, 282);
      x += widths[i] + 6;
    });
    ctx.restore();
  }
  let morph = null;
  function stopMorph() {
    if (!morph) return;
    cancelAnimationFrame(morph.frame);
    morph.canvas.remove();
    morph.image.style.visibility = '';
    morph.button.textContent = 'Xem hình biến thành bộ';
    morph.button.setAttribute('aria-pressed', 'false');
    morph.status.textContent = '';
    morph.status.removeAttribute('aria-live');
    morph = null;
  }
  // auto = started because the picture scrolled into view; its step messages are not read aloud.
  async function startMorph(button, auto = false) {
    if (morph && morph.button === button && morph.running) { stopMorph(); return; }
    stopMorph();
    const figure = button.closest('figure'), image = figure.querySelector('img');
    const canvas = document.createElement('canvas');
    canvas.width = 480; canvas.height = 300;
    canvas.setAttribute('aria-hidden', 'true');
    // Automatic playback for reduced-motion users is gentle: no flying pixels, the ink shape cross-fades into the strokes.
    const gentle = auto && reducedMotion.matches;
    const state = {button, image, canvas, figure, auto, gentle, status: figure.querySelector('.rad-morph-status'), frame: 0, running: true};
    morph = state;
    if (auto) state.status.setAttribute('aria-live', 'off');
    button.textContent = 'Dừng hoạt ảnh';
    button.setAttribute('aria-pressed', 'true');
    state.status.textContent = 'Đang chuẩn bị hình…';
    try {
      await image.decode();
      await document.fonts.ready;
      if (morph !== state) return;
      const ctx = canvas.getContext('2d');
      if (!ctx) throw new Error('Canvas unavailable');
      const sample = document.createElement('canvas');
      sample.width = 480; sample.height = 300;
      const sc = sample.getContext('2d', {willReadFrequently: true});
      // Sample only the main object, excluding the contextual symbols and caption.
      sc.drawImage(image, 130, 40, 218, 218, 131, 40, 218, 218);
      const pixels = sc.getImageData(0, 0, 480, 300).data;
      const source = [];
      const backgrounds = [[248,241,229],[227,231,237],[221,231,218],[197,205,214]];
      for (let y = 40; y < 258; y += 3) for (let x = 131; x < 349; x += 3) {
        const k = (y * 480 + x) * 4;
        if (pixels[k+3] < 128 || backgrounds.some(c => c.every((v,i) => Math.abs(v-pixels[k+i]) < 12))) continue;
        source.push({x,y,color: [pixels[k],pixels[k+1],pixels[k+2]]});
      }
      sc.clearRect(0,0,480,300);
      sc.fillStyle = '#294f5a';
      sc.font = '220px "Microsoft JhengHei", "Noto Serif TC", "PMingLiU", serif';
      sc.textAlign = 'center'; sc.textBaseline = 'middle';
      sc.fillText(button.dataset.morph,240,146);
      const targetPixels = sc.getImageData(0,0,480,300).data, target = [];
      for (let y=20;y<280;y+=3) for (let x=90;x<390;x+=3) {
        if (targetPixels[(y*480+x)*4+3]>128) target.push({x,y});
      }
      if (!source.length || !target.length) throw new Error('Empty shape');
      const byCurve = (a, b) => a.h - b.h;
      source.forEach(p => { p.h = hilbertIndex(p.x, p.y); }); source.sort(byCurve);
      target.forEach(p => { p.h = hilbertIndex(p.x, p.y); }); target.sort(byCurve);
      const count = Math.min(morphParticleLimit, Math.max(source.length,target.length));
      const particles = Array.from({length:count},(_,i)=>({
        from: source[Math.floor(i*source.length/count)], to: target[Math.floor(i*target.length/count)],
        // Neighbouring groups leave in waves and travel on a gentle arc instead of a straight line.
        delay: .35 * i / count, lift: 10 + 22 * Math.abs(Math.sin(i * 12.9898))
      }));
      figure.insertBefore(canvas,image);
      image.style.visibility = 'hidden';
      const char = button.dataset.morph;
      const pinyin = figure.parentElement.querySelector('[lang="zh-Latn"]')?.textContent || '';
      const stageStatus = [
        'Bước 1/4: hình vật thật.',
        'Bước 2/4: giản lược vật chính thành mảng mực, bỏ bớt cảnh nền.',
        gentle ? 'Bước 3/4: mảng mực mờ dần, nét chữ hiện dần ngay trên hình.' : 'Bước 3/4: từng phần của hình dịch dần thành nét chữ.',
        'Bước 4/4: thành bộ ' + char + (pinyin ? ' (' + pinyin + ')' : '') + '.'
      ];
      const [s1, s2, s3, s4] = morphStages;
      const started = performance.now();
      let shownStage = -1;
      function draw(now) {
        if (morph !== state) return;
        // A click always plays the full version: many Windows PCs turn off "Animation effects" for speed,
        // which browsers report as reduced motion. That preference only makes automatic playback gentle.
        const t = Math.min(s4, now - started);
        const stage = t < s1 ? 0 : t < s2 ? 1 : t < s3 ? 2 : 3;
        if (stage !== shownStage && t < s4) { shownStage = stage; state.status.textContent = stageStatus[stage]; }
        const simplify = smooth((t - s1) / (s2 - s1));   // 0 → 1 during stage 2
        const move = (t - s2) / (s3 - s2);                 // raw 0 → 1 during stage 3
        const settle = smooth((t - s3) / (s4 - s3));       // 0 → 1 during stage 4
        ctx.fillStyle = '#f8f1e5'; ctx.fillRect(0,0,480,300);
        // The original scene fades to a faint ghost so the learner still sees where the strokes came from.
        ctx.globalAlpha = 1 - .85 * simplify - .15 * settle;
        ctx.drawImage(image,0,0,480,300);
        ctx.globalAlpha = 1;
        if (t >= s1) {
          const fadeIn = gentle ? Math.max(smooth(move), settle) : settle;
          ctx.globalAlpha = gentle ? 1 - fadeIn : 1 - settle;
          const inkOnly = simplify >= 1;
          if (inkOnly) ctx.fillStyle = `rgb(${morphInk.join(',')})`;
          for (const p of particles) {
            const k = gentle ? 0 : smooth((move - p.delay) / .65);
            if (!inkOnly) ctx.fillStyle = `rgb(${p.from.color.map((v,i)=>Math.round(v + (morphInk[i]-v) * simplify)).join(',')})`;
            const size = 3.4 + .4 * simplify * (1 - k);
            ctx.fillRect(p.from.x + (p.to.x - p.from.x) * k, p.from.y + (p.to.y - p.from.y) * k - p.lift * Math.sin(Math.PI * k), size, size);
          }
          ctx.globalAlpha = fadeIn;
          ctx.drawImage(sample,0,0);
          ctx.globalAlpha = 1;
        }
        if (stage === 3 && pinyin) {
          ctx.save(); ctx.globalAlpha = settle;
          ctx.fillStyle = '#294f5a'; ctx.font = '600 18px system-ui, "Segoe UI", sans-serif'; ctx.textAlign = 'center';
          ctx.fillText(pinyin, 240, 34);
          ctx.restore();
        }
        drawMorphSteps(ctx, stage);
        if (t < s4) state.frame = requestAnimationFrame(draw);
        else {
          state.running=false;
          button.textContent='Xem lại biến hình';
          button.setAttribute('aria-pressed','false');
          state.status.textContent='Đã biến thành bộ ' + char + '. Bấm “Xem lại biến hình” để xem lại 4 bước.';
          scheduleAutoMorph();
        }
      }
      state.frame=requestAnimationFrame(draw);
    } catch {
      if (morph !== state) return;
      stopMorph();
      state.status.textContent='Không tạo được hoạt ảnh. Kiểm tra hình và thử lại.';
    }
  }
  document.querySelectorAll('[data-morph]').forEach(button => { button.hidden=false; });
  document.addEventListener('click', event => {
    const button=event.target.closest('[data-morph]');
    if (button) startMorph(button);
  });
  // Play each library picture once when it is mostly on screen, so the change is seen without looking for the button.
  // Only one animation runs; a manual one is never interrupted. Learners can switch to "only when clicked".
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  const morphModeKey = 'formosa.radicals.morph-mode.v1';
  let morphMode = 'auto';
  try { if (localStorage.getItem(morphModeKey) === 'click') morphMode = 'click'; } catch { /* storage blocked: keep default */ }
  $('rad-morph-mode').value = morphMode;
  $('rad-morph-mode').addEventListener('change', event => {
    morphMode = event.target.value === 'click' ? 'click' : 'auto';
    try { localStorage.setItem(morphModeKey, morphMode); } catch { /* choice still applies to this visit */ }
    if (morphMode === 'click' && morph && morph.auto) stopMorph();
    else scheduleAutoMorph();
  });
  const autoPlayed = new WeakSet(), onScreen = new Set(), autoDelayMs = 500;
  let autoTimer = 0;
  function scheduleAutoMorph() {
    clearTimeout(autoTimer);
    // Wait briefly so fast scrolling does not start animations for pictures merely passing by.
    autoTimer = setTimeout(() => {
      if (morphMode !== 'auto' || document.hidden || (morph && morph.running)) return;
      const next = [...onScreen].filter(figure => !autoPlayed.has(figure))
        .sort((a, b) => a.compareDocumentPosition(b) & Node.DOCUMENT_POSITION_FOLLOWING ? -1 : 1)[0];
      if (!next) return;
      autoPlayed.add(next);
      startMorph(next.querySelector('[data-morph]'), true);
    }, autoDelayMs);
  }
  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver(entries => {
      for (const entry of entries) {
        const figure = entry.target;
        if (entry.intersectionRatio >= .6) onScreen.add(figure); else onScreen.delete(figure);
        // An automatic animation scrolled away stops, so the next picture on screen can play.
        if (entry.intersectionRatio < .2 && morph && morph.auto && morph.figure === figure) stopMorph();
      }
      scheduleAutoMorph();
    }, {threshold: [0, .2, .6]});
    document.querySelectorAll('.rad-grid .rad-illustration').forEach(figure => observer.observe(figure));
  }
  window.addEventListener('pagehide',stopMorph);
  document.addEventListener('visibilitychange',()=>{if(document.hidden) stopMorph(); else scheduleAutoMorph();});

  const storageKey = 'formosa.radicals.known.v1';
  const validIds = new Set(cards.map(card => Number(card.dataset.id)));
  let known = new Set(), filtered = cards.slice(), position = 0;
  const normalize = value => value.normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/g, 'd').replace(/Đ/g, 'D').toLowerCase().trim();
  const searchText = new Map(cards.map(card => [card, normalize(card.textContent)]));
  const storageError = () => { $('rad-storage').textContent = 'Không thể lưu tiến độ trong trình duyệt. Thay đổi hiện tại chỉ được giữ trong phiên đang mở.'; };
  try {
    const saved = JSON.parse(localStorage.getItem(storageKey) || '[]');
    if (!Array.isArray(saved)) throw new Error('Invalid progress');
    known = new Set(saved.filter(id => Number.isInteger(id) && validIds.has(id)));
  } catch { storageError(); }
  const audioTimeoutMs = 15000;
  let activeAudio = null, activeId = null, activeRate = 1, audioLoading = false, audioTimer = null, audioVersion = 0;
  function syncAudioControls() {
    document.querySelectorAll('[data-audio]').forEach(button => {
      const active = Number(button.dataset.audio) === activeId && Number(button.dataset.rate) === activeRate;
      button.hidden = false;
      if (!button.dataset.audioLabel) button.dataset.audioLabel = button.getAttribute('aria-label');
      button.setAttribute('aria-label', active ? `Dừng đọc bộ ${button.dataset.audio}` : button.dataset.audioLabel);
      button.setAttribute('aria-pressed', String(active));
      button.setAttribute('aria-busy', String(active && audioLoading));
      button.querySelector('span').textContent = active ? (audioLoading ? 'Dừng tải' : 'Dừng âm') : (Number(button.dataset.rate) === 1 ? 'Nghe âm' : 'Nghe chậm');
    });
    $('rad-audio-stop').disabled = activeAudio === null;
  }
  function stopAudio(message = '') {
    audioVersion++;
    clearTimeout(audioTimer);
    if (activeAudio) {
      const previous = activeAudio;
      activeAudio = null;
      previous.pause();
      previous.removeAttribute('src');
      previous.load();
    }
    activeId = null; audioLoading = false;
    $('rad-audio-host').replaceChildren();
    syncAudioControls();
    if (message) $('rad-audio-status').textContent = message;
  }
  function startAudio(button) {
    const id = Number(button.dataset.audio), rate = Number(button.dataset.rate);
    if (!validIds.has(id) || ![1,0.75].includes(rate)) return;
    if (id === activeId && rate === activeRate) { stopAudio('Đã dừng đọc.'); return; }
    stopAudio();
    const version = audioVersion;
    const card = cards[id - 1];
    const label = `${card.querySelector('.rad-char').textContent} · ${card.querySelector('[lang="zh-Latn"]').textContent}`;
    const player = new Audio();
    activeAudio = player; activeId = id; activeRate = rate; audioLoading = true;
    $('rad-audio-host').replaceChildren(player);
    player.preload = 'none';
    player.playbackRate = rate;
    player.defaultPlaybackRate = rate;
    player.preservesPitch = true;
    const current = () => version === audioVersion && player === activeAudio;
    const loading = () => {
      if (!current()) return;
      audioLoading = true; syncAudioControls();
      clearTimeout(audioTimer);
      audioTimer = setTimeout(() => {
        if (current()) stopAudio('Tải âm thanh quá 15 giây. Kiểm tra mạng rồi bấm nghe để thử lại.');
      }, audioTimeoutMs);
    };
    player.addEventListener('playing', () => {
      if (!current()) return;
      clearTimeout(audioTimer); audioLoading = false; syncAudioControls();
      $('rad-audio-status').textContent = `Đang đọc ${label}${rate < 1 ? ' · tốc độ 75%' : ''}. Bấm lại nút nghe hoặc “Dừng đọc” để tắt.`;
    });
    player.addEventListener('waiting', loading);
    player.addEventListener('ended', () => { if (current()) stopAudio(`Đã đọc ${label}. Bạn có thể bấm nghe lại.`); });
    player.addEventListener('error', () => { if (current()) stopAudio('Không tải được âm thanh. Kiểm tra mạng và thử lại; kiểm tra âm lượng thiết bị nếu chưa nghe thấy.'); });
    $('rad-audio-status').textContent = `Đang tải âm ${label}…`;
    player.src = `assets/audio/radicals/${String(id).padStart(3,'0')}.mp3`;
    loading();
    player.play().catch(error => {
      if (current()) stopAudio(error.name === 'NotAllowedError'
        ? 'Trình duyệt chặn phát âm thanh. Bấm nghe lại để cho phép phát.'
        : 'Không phát được âm thanh. Kiểm tra mạng, âm lượng thiết bị rồi thử lại.');
    });
    syncAudioControls();
  }
  $('rad-audio-stop').addEventListener('click', () => stopAudio('Đã dừng đọc.'));
  document.addEventListener('click', event => {
    const button = event.target.closest('[data-audio]');
    if (button) startAudio(button);
  });
  window.addEventListener('pagehide', () => stopAudio());
  document.addEventListener('visibilitychange', () => { if (document.hidden && activeAudio) stopAudio('Đã dừng đọc khi chuyển khỏi trang.'); });
  function syncProgress() {
    $('rad-progress').textContent = `${known.size} / 214`;
    $('rad-reset').disabled = !known.size;
    document.querySelectorAll('[data-known]').forEach(button => {
      const id = Number(button.dataset.known);
      const learned = known.has(id);
      button.setAttribute('aria-pressed', String(learned));
      button.textContent = `${learned ? 'Đã nhớ · Bỏ đánh dấu' : 'Đánh dấu đã nhớ'} · ${cards[id - 1].querySelector('.rad-char').textContent}`;
      button.hidden = false;
    });
  }
  function renderFlash() {
    stopMorph();
    if ($('rad-flash').hidden) return;
    if (activeAudio) stopAudio('Đã dừng đọc khi chuyển thẻ.');
    const card = filtered[position];
    if (!card) { closeFlash(); return; }
    $('rad-flash-position').textContent = `Thẻ ${position + 1} / ${filtered.length} · Bộ #${card.dataset.id}`;
    $('rad-flash-char').textContent = card.querySelector('.rad-char').textContent;
    const audioButtons = card.querySelector('.rad-audio-actions').cloneNode(true);
    $('rad-flash-audio').replaceChildren(...audioButtons.children);
    // Chỉ sao chép DOM học liệu tĩnh đã được escape khi build, không chèn dữ liệu nhập.
    const answer = card.cloneNode(true);
    answer.removeAttribute('class');
    answer.querySelector('.rad-heading .rad-char').remove();
    $('rad-answer').replaceChildren(answer);
    $('rad-answer').hidden = true;
    $('rad-reveal').hidden = false;
    $('rad-reveal').setAttribute('aria-expanded', 'false');
    $('rad-prev').disabled = position === 0;
    $('rad-next').disabled = position === filtered.length - 1;
    syncProgress();
    syncAudioControls();
  }
  function closeFlash() {
    stopMorph();
    if (activeAudio) stopAudio('Đã dừng đọc.');
    $('rad-flash').hidden = true;
    $('rad-study').setAttribute('aria-expanded', 'false');
  }
  function filterCards() {
    stopMorph();
    if (activeAudio) stopAudio('Đã dừng đọc khi đổi bộ lọc.');
    const query = normalize($('rad-search').value);
    const group = $('rad-group').value, strokes = $('rad-strokes').value, state = $('rad-state').value;
    filtered = cards.filter(card => {
      const learned = known.has(Number(card.dataset.id));
      const match = (!query || (/^\d+$/.test(query) ? Number(query) === Number(card.dataset.id) : searchText.get(card).includes(query)))
        && (!group || (group === 'common' ? card.dataset.common === '1' : card.dataset.group === group)) && (!strokes || card.dataset.strokes === strokes)
        && (!state || (state === 'known' ? learned : !learned));
      card.hidden = !match;
      return match;
    });
    $('rad-count').textContent = `Hiển thị ${filtered.length} / 214 bộ · Đã nhớ ${known.size}`;
    $('rad-empty').hidden = filtered.length > 0;
    $('rad-study').disabled = !filtered.length;
    position = 0;
    renderFlash();
  }
  function save() {
    try { localStorage.setItem(storageKey, JSON.stringify([...known].sort((a,b) => a-b))); }
    catch { storageError(); }
    syncProgress();
  }
  document.addEventListener('click', event => {
    const button = event.target.closest('[data-known]');
    if (!button) return;
    const id = Number(button.dataset.known);
    known.has(id) ? known.delete(id) : known.add(id);
    save();
    // Tránh đổi thẻ đang ôn khi chỉ cập nhật trạng thái, trừ khi lọc theo trạng thái.
    if ($('rad-state').value) filterCards();
    else $('rad-count').textContent = `Hiển thị ${filtered.length} / 214 bộ · Đã nhớ ${known.size}`;
  });
  $('rad-search').addEventListener('input', filterCards);
  ['rad-group', 'rad-strokes', 'rad-state'].forEach(id => $(id).addEventListener('change', filterCards));
  $('rad-clear').addEventListener('click', () => {
    ['rad-search','rad-group','rad-strokes','rad-state'].forEach(id => { $(id).value = ''; });
    filterCards();
    $('rad-search').focus();
  });
  $('rad-reset').addEventListener('click', () => {
    if (!window.confirm('Xóa toàn bộ dấu đã nhớ của 214 bộ trên trình duyệt này?')) return;
    known.clear(); save(); filterCards();
  });
  $('rad-study').addEventListener('click', () => {
    $('rad-flash').hidden = false;
    $('rad-study').setAttribute('aria-expanded','true');
    position = 0; renderFlash(); $('rad-reveal').focus();
  });
  $('rad-reveal').addEventListener('click', () => {
    $('rad-answer').hidden = false;
    $('rad-reveal').setAttribute('aria-expanded','true');
    $('rad-reveal').hidden = true;
    $('rad-answer').querySelector('[data-known]').focus();
    // Revealing the answer plays the picture-to-radical change once, unless the learner chose "only when clicked".
    if (morphMode === 'auto') startMorph($('rad-answer').querySelector('[data-morph]'), true);
  });
  $('rad-prev').addEventListener('click', () => { if (position > 0) { position--; renderFlash(); $('rad-reveal').focus(); } });
  $('rad-next').addEventListener('click', () => { if (position < filtered.length - 1) { position++; renderFlash(); $('rad-reveal').focus(); } });
  $('rad-close').addEventListener('click', () => { closeFlash(); $('rad-study').focus(); });
  $('rad-tools').hidden = false;
  $('rad-audio-bar').hidden = false;
  syncAudioControls();
  syncProgress(); filterCards();
})();
