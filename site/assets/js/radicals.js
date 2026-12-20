/* Học liệu được render sẵn; JavaScript chỉ thêm lọc, tự kiểm tra và tiến độ. */
(() => {
  'use strict';
  const $ = id => document.getElementById(id);
  const cards = Array.from(document.querySelectorAll('.rad-card'));
  // One animation at a time; no timers or canvases for the other 213 cards.
  const morphDurationMs = 4000, morphParticleLimit = 1400;
  let morph = null;
  function stopMorph() {
    if (!morph) return;
    cancelAnimationFrame(morph.frame);
    morph.canvas.remove();
    morph.image.style.visibility = '';
    morph.button.textContent = 'Xem hình biến thành bộ';
    morph.button.setAttribute('aria-pressed', 'false');
    morph.status.textContent = '';
    morph = null;
  }
  async function startMorph(button) {
    if (morph && morph.button === button && morph.running) { stopMorph(); return; }
    stopMorph();
    const figure = button.closest('figure'), image = figure.querySelector('img');
    const canvas = document.createElement('canvas');
    canvas.width = 480; canvas.height = 300;
    canvas.setAttribute('aria-hidden', 'true');
    const state = {button, image, canvas, status: figure.querySelector('.rad-morph-status'), frame: 0, running: true};
    morph = state;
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
      sc.fillText(button.dataset.morph,240,155);
      const targetPixels = sc.getImageData(0,0,480,300).data, target = [];
      for (let y=20;y<280;y+=3) for (let x=90;x<390;x+=3) {
        if (targetPixels[(y*480+x)*4+3]>128) target.push({x,y});
      }
      if (!source.length || !target.length) throw new Error('Empty shape');
      const count = Math.min(morphParticleLimit, Math.max(source.length,target.length));
      const particles = Array.from({length:count},(_,i)=>({
        from: source[Math.floor(i*source.length/count)], to: target[Math.floor(i*target.length/count)]
      }));
      figure.insertBefore(canvas,image);
      image.style.visibility = 'hidden';
      state.status.textContent = 'Hình đang biến dần thành bộ ' + button.dataset.morph;
      const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      const started = performance.now();
      function draw(now) {
        if (morph !== state) return;
        const progress = reduced ? 1 : Math.min(1,(now-started)/morphDurationMs);
        const t = Math.max(0,Math.min(1,(progress-.15)/.75));
        const eased = t*t*(3-2*t);
        ctx.fillStyle = '#f8f1e5'; ctx.fillRect(0,0,480,300);
        ctx.globalAlpha = 1-eased;
        ctx.drawImage(image,0,0,480,300);
        ctx.globalAlpha = 1;
        for (const {from,to} of particles) {
          const rgb = from.color.map((v,i)=>Math.round(v+( [41,79,90][i]-v)*eased));
          ctx.fillStyle = `rgb(${rgb.join(',')})`;
          ctx.fillRect(from.x+(to.x-from.x)*eased,from.y+(to.y-from.y)*eased,3.2,3.2);
        }
        if (progress < 1) state.frame = requestAnimationFrame(draw);
        else {
          ctx.fillStyle='#f8f1e5'; ctx.fillRect(0,0,480,300);
          ctx.drawImage(sample,0,0);
          state.running=false;
          button.textContent='Xem lại biến hình';
          button.setAttribute('aria-pressed','false');
          state.status.textContent='Đã biến thành bộ ' + button.dataset.morph;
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
  window.addEventListener('pagehide',stopMorph);
  document.addEventListener('visibilitychange',()=>{if(document.hidden) stopMorph();});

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
        && (!group || card.dataset.group === group) && (!strokes || card.dataset.strokes === strokes)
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
  });
  $('rad-prev').addEventListener('click', () => { if (position > 0) { position--; renderFlash(); $('rad-reveal').focus(); } });
  $('rad-next').addEventListener('click', () => { if (position < filtered.length - 1) { position++; renderFlash(); $('rad-reveal').focus(); } });
  $('rad-close').addEventListener('click', () => { closeFlash(); $('rad-study').focus(); });
  $('rad-tools').hidden = false;
  $('rad-audio-bar').hidden = false;
  syncAudioControls();
  syncProgress(); filterCards();
})();
