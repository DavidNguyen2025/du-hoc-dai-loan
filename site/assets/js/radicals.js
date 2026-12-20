/* Học liệu được render sẵn; JavaScript chỉ thêm lọc, tự kiểm tra và tiến độ. */
(() => {
  'use strict';
  const $ = id => document.getElementById(id);
  const cards = Array.from(document.querySelectorAll('.rad-card'));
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
    if (activeAudio) stopAudio('Đã dừng đọc.');
    $('rad-flash').hidden = true;
    $('rad-study').setAttribute('aria-expanded', 'false');
  }
  function filterCards() {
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
