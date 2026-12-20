/* Dựng khung hình video bộ thủ 1920×1080 theo thời gian t (giây).
   Hàm renderFrame(t) thuần theo t nên mỗi lần dựng ra cùng một hình; Python gọi lần lượt từng khung. */
'use strict';
const W = 1920, H = 1080;
const C = {navy: '#0b1f3a', navy2: '#12305a', red: '#e63946', gold: '#f2a541', jade: '#2a9d8f',
  ink: '#142033', ink2: '#44526a', ink3: '#6b7890', paper: '#fbf7f2', card: '#ffffff', line: '#e4e8f0',
  sheet: '#f8f1e5', inkMorph: '#294f5a'};
const VI = '"Be Vietnam Pro", "Segoe UI", sans-serif';
const ZH = '"Noto Serif TC", "Microsoft JhengHei", serif';
const canvas = document.getElementById('c');
const ctx = canvas.getContext('2d');
let TL = null;          // timeline từ Python
const R = [];           // dữ liệu từng bộ + hạt đã lấy mẫu

const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const smooth = v => { v = clamp(v); return v * v * (3 - 2 * v); };
const backOut = v => { v = clamp(v); const c = 1.7; return 1 + (c + 1) * Math.pow(v - 1, 3) + c * Math.pow(v - 1, 2); };
const fade = (t, start, dur = .45) => smooth((t - start) / dur);

function hilbertIndex(x, y) {
  let d = 0;
  for (let s = 256; s > 0; s >>= 1) {
    const rx = (x & s) > 0 ? 1 : 0, ry = (y & s) > 0 ? 1 : 0;
    d += s * s * ((3 * rx) ^ ry);
    if (ry === 0) { if (rx === 1) { x = 511 - x; y = 511 - y; } [x, y] = [y, x]; }
  }
  return d;
}

function loadImage(src) {
  return new Promise((resolve, reject) => {
    const img = new Image();
    img.onload = () => resolve(img);
    img.onerror = () => reject(new Error('Không tải được ' + src));
    img.src = src;
  });
}

// Lấy mẫu vật chính trong hình và nét chữ, ghép cặp theo đường cong Hilbert (giống website).
function prepareMorph(img, char) {
  const sample = document.createElement('canvas');
  sample.width = 480; sample.height = 300;
  const sc = sample.getContext('2d', {willReadFrequently: true});
  sc.drawImage(img, 130, 40, 218, 218, 131, 40, 218, 218);
  const px = sc.getImageData(0, 0, 480, 300).data, source = [];
  const backgrounds = [[248,241,229],[227,231,237],[221,231,218],[197,205,214]];
  for (let y = 40; y < 258; y += 3) for (let x = 131; x < 349; x += 3) {
    const k = (y * 480 + x) * 4;
    if (px[k+3] < 128 || backgrounds.some(c => c.every((v, i) => Math.abs(v - px[k+i]) < 12))) continue;
    source.push({x, y, color: [px[k], px[k+1], px[k+2]]});
  }
  sc.clearRect(0, 0, 480, 300);
  sc.fillStyle = '#000'; sc.font = `600 220px ${ZH}`;
  sc.textAlign = 'center'; sc.textBaseline = 'middle';
  sc.fillText(char, 240, 146);
  const tp = sc.getImageData(0, 0, 480, 300).data, target = [];
  for (let y = 10; y < 290; y += 3) for (let x = 60; x < 420; x += 3) if (tp[(y*480+x)*4+3] > 128) target.push({x, y});
  if (!source.length || !target.length) throw new Error('Hình hoặc chữ rỗng: ' + char);
  const byCurve = (a, b) => a.h - b.h;
  source.forEach(p => { p.h = hilbertIndex(p.x, p.y); }); source.sort(byCurve);
  target.forEach(p => { p.h = hilbertIndex(p.x, p.y); }); target.sort(byCurve);
  const count = Math.min(3200, Math.max(source.length, target.length));
  return Array.from({length: count}, (_, i) => ({
    from: source[Math.floor(i * source.length / count)], to: target[Math.floor(i * target.length / count)],
    delay: .35 * i / count, lift: 10 + 22 * Math.abs(Math.sin(i * 12.9898))
  }));
}

function roundRect(x, y, w, h, r) { ctx.beginPath(); ctx.roundRect(x, y, w, h, r); }

// p: 0 hình vật → .15 giản lược → .33 biến thành nét → .83 thành bộ → 1.
function drawMorph(d, p, x, y, s, ghost = .1) {
  const simplify = smooth((p - .15) / .18), move = (p - .33) / .5, settle = smooth((p - .83) / .17);
  ctx.save();
  ctx.translate(x, y); ctx.scale(s, s);
  roundRect(0, 0, 480, 300, 14); ctx.clip();
  ctx.fillStyle = C.sheet; ctx.fillRect(0, 0, 480, 300);
  ctx.globalAlpha = p < .15 ? 1 : Math.max(ghost, 1 - .85 * simplify - .05 * settle);
  ctx.drawImage(d.img, 0, 0, 480, 300);
  if (p >= .15) {
    ctx.globalAlpha = 1 - settle;
    const ink = [41, 79, 90], inkOnly = simplify >= 1;
    if (inkOnly) ctx.fillStyle = C.inkMorph;
    for (const q of d.particles) {
      const k = smooth((move - q.delay) / .65);
      if (!inkOnly) ctx.fillStyle = `rgb(${q.from.color.map((v, i) => Math.round(v + (ink[i] - v) * simplify)).join(',')})`;
      const size = 3.4 + .4 * simplify * (1 - k);
      ctx.fillRect(q.from.x + (q.to.x - q.from.x) * k, q.from.y + (q.to.y - q.from.y) * k - q.lift * Math.sin(Math.PI * k), size, size);
    }
    ctx.globalAlpha = settle;
    ctx.fillStyle = C.inkMorph; ctx.font = `600 220px ${ZH}`;
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText(d.char, 240, 146);
  }
  ctx.restore();
}

function wrap(text, maxWidth) {
  const words = text.split(' '), lines = [];
  let line = '';
  for (const w of words) {
    const test = line ? line + ' ' + w : w;
    if (ctx.measureText(test).width > maxWidth && line) { lines.push(line); line = w; } else line = test;
  }
  if (line) lines.push(line);
  return lines;
}

function text(str, x, y, {size = 40, weight = 400, color = C.ink, align = 'left', font = VI, alpha = 1, baseline = 'alphabetic'} = {}) {
  ctx.save();
  ctx.globalAlpha *= alpha;
  ctx.font = `${weight} ${size}px ${font}`;
  ctx.fillStyle = color; ctx.textAlign = align; ctx.textBaseline = baseline;
  ctx.fillText(str, x, y);
  ctx.restore();
}

function paragraph(str, x, y, maxWidth, lineHeight, opts) {
  ctx.save();
  ctx.font = `${opts.weight || 400} ${opts.size}px ${opts.font || VI}`;
  const lines = wrap(str, maxWidth);
  ctx.restore();
  lines.forEach((l, i) => text(l, x, y + i * lineHeight, opts));
  return lines.length;
}

function background(dark = false) {
  const g = ctx.createLinearGradient(0, 0, W, H);
  if (dark) { g.addColorStop(0, C.navy); g.addColorStop(1, C.navy2); }
  else { g.addColorStop(0, '#fdf9f3'); g.addColorStop(1, '#f3ece1'); }
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
}

function header(t, index) {
  ctx.save();
  ctx.fillStyle = C.red; ctx.beginPath(); ctx.arc(104, 66, 14, 0, Math.PI * 2); ctx.fill();
  text(U().brand, 132, 78, {size: 32, weight: 800, color: C.navy});
  ctx.save(); ctx.font = `800 32px ${VI}`; const bw = ctx.measureText(U().brand).width; ctx.restore();
  text('·  ' + (TL.episode > 1 ? `${U().episode} ${TL.episode}: ${TL.title}` : TL.title), 132 + bw + 24, 78, {size: 30, weight: 400, color: C.ink3});
  if (index != null) {
    const n = TL.radicals.length;
    text(`${index + 1} / ${n}`, 1826, 78, {size: 32, weight: 800, color: C.navy, align: 'right'});
    for (let i = 0; i < n; i++) {
      ctx.fillStyle = i < index ? C.jade : i === index ? C.red : '#d9dde6';
      ctx.beginPath(); ctx.arc(1560 + i * 18 - n * 9 + 80, 67, i === index ? 7 : 5, 0, Math.PI * 2); ctx.fill();
    }
  }
  ctx.restore();
}

// Phụ đề không có nền: chữ trắng trên cảnh nền tối, chữ xanh đậm trên cảnh nền sáng.
function caption(t, dark) {
  const c = TL.captions.filter(c => t >= c.start && t < c.end + .25).pop();   // đoạn sau thay ngay đoạn trước
  if (!c) return;
  const a = Math.min(fade(t, c.start, .2), 1 - smooth((t - c.end) / .25));
  ctx.save();
  ctx.font = `600 40px ${VI}`;
  const lines = wrap(c.text, 1500).slice(0, 2);
  ctx.restore();
  const y = 1040 - 40 - lines.length * 54;
  lines.forEach((l, i) => text(l, W / 2, y + 62 + i * 54, {size: 40, weight: 600, color: dark ? '#fff' : C.ink, align: 'center', alpha: a}));
}

function stagePills(p, x, y) {
  const names = U().stages;
  const stage = p < .15 ? 0 : p < .33 ? 1 : p < .83 ? 2 : 3;
  ctx.save(); ctx.font = `600 26px ${VI}`;
  const widths = names.map(n => ctx.measureText(n).width + 40);
  let cx = x;
  names.forEach((n, i) => {
    ctx.fillStyle = i === stage ? C.inkMorph : i < stage ? 'rgba(41,79,90,.16)' : '#fff';
    roundRect(cx, y, widths[i], 50, 25); ctx.fill();
    ctx.fillStyle = i === stage ? '#fff' : C.inkMorph; ctx.textBaseline = 'middle';
    ctx.fillText(n, cx + 20, y + 26);
    cx += widths[i] + 12;
  });
  ctx.restore();
}

function card(x, y, w, h, {alpha = 1, border = null, fill = C.card} = {}) {
  ctx.save(); ctx.globalAlpha *= alpha;
  ctx.shadowColor = 'rgba(11,31,58,.12)'; ctx.shadowBlur = 30; ctx.shadowOffsetY = 10;
  ctx.fillStyle = fill; roundRect(x, y, w, h, 24); ctx.fill();
  ctx.shadowColor = 'transparent';
  if (border) { ctx.lineWidth = 4; ctx.strokeStyle = border; roundRect(x, y, w, h, 24); ctx.stroke(); }
  ctx.restore();
}

const cueOf = (scene, kind) => scene.cues.find(c => c.kind === kind);
// Chữ giao diện theo ngôn ngữ (Python gửi trong timeline.ui).
const U = () => TL.ui;
// Cỡ chữ lớn nhất ≤ size để chuỗi vừa maxW (tên tiếng Anh thường dài hơn tên Hán Việt).
function fitSize(str, size, weight, maxW, font = VI) {
  ctx.save(); ctx.font = `${weight} ${size}px ${font}`; const w = ctx.measureText(str).width; ctx.restore();
  return w <= maxW ? size : Math.max(12, Math.floor(size * maxW / w));
}

function drawRadical(scene, t) {
  const d = R[scene.index], info = TL.radicals[scene.index];
  background(); header(t, scene.index);
  const enter = fade(t, scene.start, .6);
  const hist = cueOf(scene, 'history');
  const p = clamp((t - hist.start) / (hist.end - hist.start));
  // Khung hình bên trái
  ctx.save(); ctx.globalAlpha = enter;
  card(80, 150, 1000, 640);
  drawMorph(d, p, 100, 170, 2);
  stagePills(p, 100, 820);
  ctx.restore();
  // Cột phải: chữ, tên, âm, nghĩa
  const x = 1140, a1 = fade(t, scene.start + .2, .6);
  text(`#${String(info.id).padStart(3, '0')} · ${info.strokes} ${U().strokes}`, x, 200, {size: 30, weight: 600, color: C.ink3, alpha: a1});
  text(info.char, x - 6, 400, {size: 200, weight: 600, font: ZH, color: C.ink, alpha: a1});
  const nameLabel = U().radical_prefix + info.name;
  text(nameLabel, x + 240, 290, {size: fitSize(nameLabel, 72, 800, 540), weight: 800, color: C.navy, alpha: a1});
  const say = cueOf(scene, 'say');
  const pinPulse = t >= say.start && t < say.end ? 1 + .08 * Math.sin((t - say.start) * 9) : 1;
  ctx.save(); ctx.translate(x + 240, 360); ctx.scale(pinPulse, pinPulse);
  text(info.pinyin, 0, 0, {size: 56, weight: 600, color: C.jade, alpha: a1});
  ctx.restore();
  paragraph(info.meaning, x + 240, 420, 460, 46, {size: 38, weight: 400, color: C.ink2, alpha: a1});
  if (info.variants) {
    // Nhãn tiếng Việt và chữ Hán dùng phông riêng, để dạng như 灬 氵 hiển thị rõ.
    text(U().variants, x, 486, {size: 34, weight: 600, color: C.red, alpha: a1});
    ctx.save(); ctx.font = `600 34px ${VI}`; const lw = ctx.measureText(U().variants + ' ').width; ctx.restore();
    text(info.variants, x + lw, 490, {size: 48, weight: 600, font: ZH, color: C.red, alpha: a1});
  }
  // Ô nội dung đổi theo lời dẫn: mẹo nhớ → ví dụ → lưu ý
  const mn = cueOf(scene, 'mnemonic'), ex = cueOf(scene, 'examples'), ca = cueOf(scene, 'caution');
  const slotY = 530;
  const outMn = ex ? fade(t, ex.start - .3, .4) : 0;
  const aMn = fade(t, mn.start - .1, .5) * (1 - outMn);
  if (aMn > 0) {
    ctx.save(); ctx.translate(0, (1 - fade(t, mn.start - .1, .5)) * 30);
    card(x, slotY, 700, 300, {alpha: aMn, fill: '#fff8ea'});
    text(U().mnemonic, x + 36, slotY + 64, {size: 34, weight: 800, color: '#b86e00', alpha: aMn});
    paragraph(info.mnemonic, x + 36, slotY + 124, 630, 52, {size: 38, weight: 600, color: C.ink, alpha: aMn});
    ctx.restore();
  }
  if (ex) {
    const outEx = ca ? fade(t, ca.start - .3, .4) : 0;
    info.examples.forEach((e, i) => {
      const st = ex.marks[i];
      const pop = backOut((t - st) / .5), a = clamp((t - st) / .3) * (1 - outEx);
      if (a <= 0) return;
      const cx = x + i * 240, w = 220, y0 = slotY - 10, mid = cx + w / 2;
      const active = t >= st && (i === info.examples.length - 1 ? t < ex.end : t < ex.marks[i + 1]);
      ctx.save();
      ctx.translate(mid, y0 + 185); ctx.scale(.85 + .15 * pop, .85 + .15 * pop); ctx.translate(-mid, -(y0 + 185));
      card(cx, y0, w, 370, {alpha: a, border: active ? C.jade : null});
      text(e.char, mid, y0 + 118, {size: 100, weight: 600, font: ZH, align: 'center', alpha: a});
      text(e.pinyin, mid, y0 + 164, {size: 32, weight: 600, color: C.jade, align: 'center', alpha: a});
      // Bản tiếng Việt có dòng âm Hán Việt; bản tiếng Anh không có, nên nghĩa đưa lên chỗ đó.
      if (U().hv) text(U().hv + e.hv, mid, y0 + 200, {size: 25, weight: 600, color: C.ink3, align: 'center', alpha: a});
      text(e.meaning, mid, U().hv ? y0 + 232 : y0 + 214, {size: fitSize(e.meaning, 25, 400, w - 16), weight: 400, color: C.ink2, align: 'center', alpha: a});
      // Từ thông dụng chứa chữ này
      ctx.save(); ctx.globalAlpha = a; ctx.strokeStyle = C.line; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(cx + 24, y0 + 254); ctx.lineTo(cx + w - 24, y0 + 254); ctx.stroke(); ctx.restore();
      text(e.word, mid, y0 + 300, {size: 40, weight: 600, font: ZH, color: C.navy, align: 'center', alpha: a});
      text(e.word_pinyin, mid, y0 + 330, {size: 22, weight: 600, color: C.jade, align: 'center', alpha: a});
      text(e.word_meaning, mid, y0 + 357, {size: fitSize(e.word_meaning, 23, 400, w - 16), weight: 400, color: C.ink2, align: 'center', alpha: a});
      ctx.restore();
    });
  }
  if (ca) {
    const a = fade(t, ca.start - .1, .5);
    ctx.save(); ctx.translate(0, (1 - a) * 30);
    card(x, slotY, 700, 300, {alpha: a, fill: '#fde8ea'});
    text(U().caution, x + 36, slotY + 64, {size: 34, weight: 800, color: C.red, alpha: a});
    paragraph(info.caution, x + 36, slotY + 124, 630, 50, {size: 36, weight: 600, color: C.ink, alpha: a});
    ctx.restore();
  }
  // Chuyển cảnh: mờ dần ở cuối
  const out = smooth((t - (scene.end - .35)) / .35);
  if (out > 0) { ctx.fillStyle = `rgba(251,247,242,${out})`; ctx.fillRect(0, 0, W, H); }
}

function drawIntro(scene, t) {
  const cues = scene.cues;
  const [c0, c1, c2] = cues;
  background(true);
  // 0: mở đầu
  if (t < c1.start) {
    const a = fade(t, c0.start, .8);
    text(U().intro0a, W / 2, 470, {size: 120, weight: 800, color: C.gold, align: 'center', alpha: a});
    text(U().intro0b, W / 2, 570, {size: 48, weight: 400, color: '#dfe6f2', align: 'center', alpha: fade(t, c0.start + .8, .8)});
  } else if (t < c2.start) {
    // 1: ba hình vẽ biến thành chữ
    const picks = TL.introMorph.map(id => TL.radicals.findIndex(r => r.id === id));
    const dur = c1.end - c1.start;
    picks.forEach((ri, i) => {
      const st = c1.start + i * dur * .22, p = clamp((t - st) / (dur * .5));
      const x = 120 + i * 580, a = fade(t, c1.start + i * .25, .5);
      ctx.save(); ctx.globalAlpha = a;
      drawMorph(R[ri], p, x, 330, 1.0, 0);
      text(TL.radicals[ri].meaning.split(';')[0], x + 240, 720, {size: 48, weight: 800, color: '#fff', align: 'center'});
      ctx.restore();
    });
    text(U().intro1, W / 2, 220, {size: 64, weight: 800, color: C.gold, align: 'center', alpha: fade(t, c1.start, .6)});
  } else {
    // 2: mười bộ thủ hiện dần
    text(U().intro2, W / 2, 200, {size: 64, weight: 800, color: C.gold, align: 'center', alpha: fade(t, c2.start, .6)});
    radicalGrid(t, c2.start, c2.end, 420);
  }
  const out = smooth((t - (scene.end - .35)) / .35);
  if (out > 0) { ctx.fillStyle = `rgba(11,31,58,${out})`; ctx.fillRect(0, 0, W, H); }
}

// Vị trí ô thứ i trong lưới 2 hàng (10 bộ: 5 + 5; 11 bộ: 6 + 5), mỗi hàng căn giữa.
function gridPos(i, n, top, rowGap) {
  const cols = Math.ceil(n / 2), colW = Math.min(315, 1700 / cols);
  const row = i < cols ? 0 : 1, col = row ? i - cols : i, inRow = row ? n - cols : cols;
  return {cx: W / 2 + (col - (inRow - 1) / 2) * colW, cy: top + row * rowGap};
}

// Các bộ của tập hiện dần trong ô thẻ.
function radicalGrid(t, start, end, top) {
  const n = TL.radicals.length;
  TL.radicals.forEach((r, i) => {
    const st = start + .3 + i * (end - start - .8) / n;
    const pop = backOut((t - st) / .5), a = clamp((t - st) / .3);
    if (a <= 0) return;
    const {cx, cy} = gridPos(i, n, top, 330);
    ctx.save(); ctx.translate(cx, cy); ctx.scale(pop, pop);
    ctx.globalAlpha = a; ctx.fillStyle = 'rgba(255,255,255,.08)'; roundRect(-130, -150, 260, 290, 28); ctx.fill();
    text(r.char, 0, 40, {size: 150, weight: 600, font: ZH, color: '#fff', align: 'center'});
    text(r.name, 0, 112, {size: fitSize(r.name, r.name.length > 7 ? 32 : 38, 600, 250), weight: 600, color: C.gold, align: 'center'});
    ctx.restore();
  });
}

// Tập 2 trở đi: lưới các bộ của tập + nhắc 4 bước.
function drawGrid(scene, t) {
  background(true);
  const c = scene.cues[0];
  text(scene.heading, W / 2, 170, {size: 64, weight: 800, color: C.gold, align: 'center', alpha: fade(t, c.start - .2, .6)});
  text(scene.note, W / 2, 232, {size: 34, weight: 600, color: '#dfe6f2', align: 'center', alpha: fade(t, c.start + .3, .6)});
  radicalGrid(t, c.start, c.end, 440);
  const out = smooth((t - (scene.end - .35)) / .35);
  if (out > 0) { ctx.fillStyle = `rgba(11,31,58,${out})`; ctx.fillRect(0, 0, W, H); }
}

const HAS_CJK =/[⺀-鿿豈-﫿]/;

// Cảnh nhiều ý (vì sao học bộ thủ trước / cách nhớ lâu): tiêu đề, rồi từng thẻ hiện ra theo lời đọc.
function drawPoints(scene, t) {
  background(true);
  const [lead, ...cues] = scene.cues, n = scene.points.length;
  text(scene.heading, W / 2, 210, {size: 76, weight: 800, color: C.gold, align: 'center', alpha: fade(t, lead.start - .2, .6)});
  const gap = 40, w = Math.min(520, (1700 - gap * (n - 1)) / n), x0 = (W - (n * w + gap * (n - 1))) / 2, y = 320, h = 470;
  scene.points.forEach((p, i) => {
    const c = cues[i], st = c.start - .15;
    const a = clamp((t - st) / .35), pop = backOut((t - st) / .5);
    if (a <= 0) return;
    const active = t >= c.start && (i === n - 1 || t < cues[i + 1].start);
    const x = x0 + i * (w + gap), mid = x + w / 2;
    ctx.save();
    ctx.translate(mid, y + h / 2); ctx.scale(.85 + .15 * pop, .85 + .15 * pop); ctx.translate(-mid, -(y + h / 2));
    ctx.globalAlpha = a * (active ? 1 : .75);
    ctx.fillStyle = active ? 'rgba(255,255,255,.14)' : 'rgba(255,255,255,.07)';
    roundRect(x, y, w, h, 28); ctx.fill();
    if (active) { ctx.lineWidth = 4; ctx.strokeStyle = C.gold; roundRect(x, y, w, h, 28); ctx.stroke(); }
    ctx.fillStyle = C.red; ctx.beginPath(); ctx.arc(mid, y + 70, 36, 0, Math.PI * 2); ctx.fill();
    text(String(i + 1), mid, y + 86, {size: 44, weight: 800, color: '#fff', align: 'center'});
    paragraph(p.title, mid, y + 172, w - 60, 52, {size: 44, weight: 800, color: '#fff', align: 'center'});
    const glyphSize = n > 3 ? 66 : 80;
    text(p.glyph, mid, y + 318, {size: glyphSize, weight: 600, color: C.gold, align: 'center', font: HAS_CJK.test(p.glyph) ? ZH : VI});
    paragraph(p.note, mid, y + 400, w - 60, 40, {size: 32, weight: 400, color: '#dfe6f2', align: 'center'});
    ctx.restore();
  });
  const out = smooth((t - (scene.end - .35)) / .35);
  if (out > 0) { ctx.fillStyle = `rgba(11,31,58,${out})`; ctx.fillRect(0, 0, W, H); }
}

// Màn hình tên tập.
function drawTitle(scene, t) {
  background(true);
  const c = scene.cues[0], a = fade(t, c.start - .2, .6);
  text(U().episode.toUpperCase() + ' ' + TL.episode, W / 2, 360, {size: 44, weight: 800, color: C.red, align: 'center', alpha: a});
  text(TL.title, W / 2, 500, {size: fitSize(TL.title, 104, 800, 1780), weight: 800, color: '#fff', align: 'center', alpha: a});
  text(TL.subtitle, W / 2, 610, {size: 52, weight: 600, color: C.gold, align: 'center', alpha: fade(t, c.start + .4, .6),
    font: TL.episode > 1 ? ZH : VI});
  const out = smooth((t - (scene.end - .35)) / .35);
  if (out > 0) { ctx.fillStyle = `rgba(11,31,58,${out})`; ctx.fillRect(0, 0, W, H); }
}

function drawChapter(scene, t) {
  background(true);
  const a = fade(t, scene.start, .5) * (1 - smooth((t - (scene.end - .4)) / .4));
  text(scene.label, W / 2, 440, {size: 46, weight: 800, color: C.red, align: 'center', alpha: a});
  text(scene.title, W / 2, 590, {size: fitSize(scene.title, 150, 800, 1780), weight: 800, color: '#fff', align: 'center', alpha: a});
  const chars = scene.chars;
  chars.forEach((ch, i) => text(ch, W / 2 + (i - (chars.length - 1) / 2) * 170, 800,
    {size: 110, weight: 600, font: ZH, color: C.gold, align: 'center', alpha: a * fade(t, scene.start + .3 + i * .15, .4)}));
}

function drawOutro(scene, t) {
  background(true);
  const [c0, c1, c2] = scene.cues;
  if (t < c2.start) {
    const n = TL.radicals.length;
    TL.radicals.forEach((r, i) => {
      const a = fade(t, c0.start + i * .12, .4);
      const {cx, cy} = gridPos(i, n, 360, 300);
      text(r.char, cx, cy, {size: 140, weight: 600, font: ZH, color: '#fff', align: 'center', alpha: a});
      const label = `${r.name} · ${r.meaning.split(';')[0]}`;
      text(label, cx, cy + 70, {size: fitSize(label, label.length > 18 || n > 10 ? 26 : 32, 600, 1700 / Math.ceil(n / 2) - 12), weight: 600, color: C.gold, align: 'center', alpha: a});
    });
    if (t >= c1.start) text(TL.tagline, W / 2, 180, {size: fitSize(TL.tagline, 50, 800, 1780), weight: 800, color: C.gold, align: 'center', alpha: fade(t, c1.start, .5)});
  } else {
    const a = fade(t, c2.start, .6);
    ctx.fillStyle = C.red; ctx.globalAlpha = a; ctx.beginPath(); ctx.arc(W / 2, 330, 40, 0, Math.PI * 2); ctx.fill(); ctx.globalAlpha = 1;
    text(U().brand, W / 2, 500, {size: fitSize(U().brand, 110, 800, 1780), weight: 800, color: '#fff', align: 'center', alpha: a});
    text(U().end_line, W / 2, 590, {size: 44, weight: 600, color: C.gold, align: 'center', alpha: a});
    text(TL.url, W / 2, 680, {size: 38, weight: 400, color: '#dfe6f2', align: 'center', alpha: fade(t, c2.start + .5, .6)});
  }
}

window.init = async (timeline) => {
  TL = timeline;
  await document.fonts.load(`800 40px "Be Vietnam Pro"`);
  await document.fonts.load(`600 40px "Be Vietnam Pro"`);
  await document.fonts.load(`400 40px "Be Vietnam Pro"`);
  const allChars = TL.radicals.map(r => r.char + (r.variants || '') + r.examples.map(e => e.char + e.word).join('') + (r.caution || '')).join('') + (TL.extraChars || '');
  await document.fonts.load(`600 40px "Noto Serif TC"`, allChars);
  await document.fonts.ready;
  for (const r of TL.radicals) {
    const img = await loadImage(r.img);
    R.push({img, char: r.char, particles: prepareMorph(img, r.char)});
  }
  return {fontsOk: document.fonts.check(`600 40px "Noto Serif TC"`, '山') && document.fonts.check(`800 40px "Be Vietnam Pro"`)};
};

// Ảnh bìa: ngọn núi đang biến thành 山, tiêu đề lớn; không có phụ đề.
window.renderThumbnail = () => {
  background(true);
  const ri = Math.max(0, TL.radicals.findIndex(r => r.id === TL.thumbId));
  ctx.save(); ctx.shadowColor = 'rgba(0,0,0,.35)'; ctx.shadowBlur = 40;
  ctx.fillStyle = C.sheet; roundRect(70, 250, 880, 550, 30); ctx.fill(); ctx.restore();
  drawMorph(R[ri], .62, 90, 270, 1.75, .25);
  text('→', 1010, 560, {size: 110, weight: 800, color: C.gold, align: 'center'});
  text(TL.radicals[ri].char, 1110, 640, {size: 300, weight: 600, font: ZH, color: '#fff'});
  text(U().thumb_kicker.replace('{no}', TL.episode), 1110, 300, {size: 40, weight: 800, color: C.red});
  text(U().thumb_line1, 1110, 760, {size: 64, weight: 800, color: '#fff'});
  text(U().thumb_line2, 1110, 840, {size: 64, weight: 800, color: C.gold});
  ctx.save(); ctx.font = `800 84px ${VI}`; const tw = ctx.measureText(TL.thumbTitle).width; ctx.restore();
  text(TL.thumbTitle, W / 2, 160, {size: Math.min(84, Math.floor(84 * 1780 / tw)), weight: 800, color: '#fff', align: 'center'});
  text(U().brand, 90, 1010, {size: 36, weight: 800, color: '#dfe6f2'});
  return canvas.toDataURL('image/jpeg', .92);
};

window.renderFrame = (t) => {
  const scene = TL.scenes.find(s => t >= s.start && t < s.end) || TL.scenes[TL.scenes.length - 1];
  ctx.save();
  if (scene.type === 'intro') drawIntro(scene, t);
  else if (scene.type === 'points') drawPoints(scene, t);
  else if (scene.type === 'title') drawTitle(scene, t);
  else if (scene.type === 'grid') drawGrid(scene, t);
  else if (scene.type === 'chapter') drawChapter(scene, t);
  else if (scene.type === 'radical') drawRadical(scene, t);
  else drawOutro(scene, t);
  ctx.restore();
  caption(t, scene.type !== 'radical');
  return canvas.toDataURL('image/jpeg', .9);
};
