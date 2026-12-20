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
    const card = filtered[position];
    if (!card) { closeFlash(); return; }
    $('rad-flash-position').textContent = `Thẻ ${position + 1} / ${filtered.length} · Bộ #${card.dataset.id}`;
    $('rad-flash-char').textContent = card.querySelector('.rad-char').textContent;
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
  }
  function closeFlash() {
    $('rad-flash').hidden = true;
    $('rad-study').setAttribute('aria-expanded', 'false');
  }
  function filterCards() {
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
  syncProgress(); filterCards();
})();
