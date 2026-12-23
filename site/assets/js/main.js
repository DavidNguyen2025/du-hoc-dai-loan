/* Du Học Khai Trí — interactions (vanilla JS, no dependencies) */
(() => {
  "use strict";
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => Array.from(c.querySelectorAll(s));
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const fmt = new Intl.NumberFormat("vi-VN");

  /* ---------- i18n: chữ hiển thị theo ngôn ngữ của trang (<html lang>) ---------- */
  const htmlLang = (document.documentElement.lang || "vi").toLowerCase();
  const LANG = htmlLang.startsWith("zh") ? "zh" : htmlLang.startsWith("en") ? "en" : "vi";
  const nEn = new Intl.NumberFormat("en-US"), nZh = new Intl.NumberFormat("zh-TW");
  const T = {
    vi: {
      next: "Tiếp tục", see: "Xem gợi ý", pick: "Vui lòng chọn một phương án",
      r: {
        lang:   ["Hệ Ngôn ngữ (Hoa ngữ) 3–12 tháng", "Bạn nên bắt đầu bằng 1 khóa tiếng Trung tại trung tâm Hoa ngữ của các đại học. Đây cũng là bước đệm để lấy TOCFL và chuyển tiếp lên đại học."],
        bach:   ["Hệ Đại học (Cử nhân) 4 năm", "Với mục tiêu lấy bằng cử nhân, hãy chuẩn bị TOCFL (thường từ cấp 3 trở lên cho chương trình dạy bằng tiếng Trung) hoặc IELTS cho chương trình tiếng Anh, và nộp hồ sơ kỳ tháng 9 hoặc tháng 2."],
        master: ["Hệ Thạc sĩ / Tiến sĩ", "Nhiều chương trình sau đại học dạy bằng tiếng Anh và có học bổng toàn phần (Taiwan Scholarship, học bổng trường). Hãy chuẩn bị kế hoạch nghiên cứu và thư giới thiệu sớm."],
        work:   ["Chương trình hợp tác doanh nghiệp (chuyên ban quốc tế)", "Phù hợp nếu ngân sách hạn chế. Bạn học tại trường kết hợp thực tập có lương theo quy định. Đọc kỹ hợp đồng và kiểm tra tính pháp lý của chương trình trước khi đóng phí."]
      },
      b_low: "Ngân sách dưới 150 triệu/năm: nên ưu tiên học bổng, trường ngoài Đài Bắc và ở ký túc xá.",
      b_mid: "Ngân sách 150–250 triệu/năm đủ cho phần lớn trường công lập và tư thục ngoài Đài Bắc.",
      b_high: "Ngân sách trên 250 triệu/năm cho phép bạn chọn gần như mọi trường, kể cả Đài Bắc.",
      b_nolang: " Lưu ý: bạn chưa có tiếng Trung — hãy cộng thêm 6–12 tháng học tiếng hoặc chọn chương trình dạy bằng tiếng Anh.",
      vnd: v => fmt.format(Math.round(v / 1e6)) + " triệu ₫",
      vndShort: v => fmt.format(Math.round(v / 1e6)) + " tr ₫",
      perMonth: v => fmt.format(Math.round(v / 1e5) / 10) + " triệu ₫ / tháng",
      twdYear: v => fmt.format(Math.round(v)) + " NT$ / năm",
      rate: v => fmt.format(v) + " ₫",
      zoom: "Xem ảnh lớn", copied: "Đã sao chép liên kết", copyFail: "Không sao chép được — hãy copy từ thanh địa chỉ",
      e_name: "Vui lòng nhập họ tên", e_phone: "Số điện thoại chưa đúng định dạng", e_email: "Email chưa đúng định dạng", e_req: "Vui lòng nhập thông tin này",
      found: (n, q) => `Tìm thấy ${n} bài viết cho “${q}”`, inBody: "Khớp trong nội dung:",
      sending: "Đang gửi…", sent: "Cảm ơn bạn! Chúng tôi sẽ liên hệ trong 24 giờ làm việc.", sendFail: "Gửi chưa thành công, vui lòng thử lại hoặc gọi hotline."
    },
    en: {
      next: "Continue", see: "See my match", pick: "Please choose an option",
      r: {
        lang:   ["Mandarin language program (3–12 months)", "Start with a Chinese course at a university language center. It is also the stepping stone to passing TOCFL and moving on to a degree."],
        bach:   ["Bachelor's degree (4 years)", "To earn a bachelor's degree, prepare TOCFL (usually level 3 or higher for Chinese-taught programs) or IELTS for English-taught programs, and apply for the September or February intake."],
        master: ["Master's / PhD", "Many graduate programs are taught in English and offer full scholarships (Taiwan Scholarship, university scholarships). Prepare your study plan and recommendation letters early."],
        work:   ["Industry–academia cooperation program", "Suitable for tighter budgets: you study while doing paid internships within the legal limits. Read the contract carefully and verify the program is legitimate before paying any fees."]
      },
      b_low: "Budget under VND 150 million/year: prioritize scholarships, universities outside Taipei and dormitory housing.",
      b_mid: "A budget of VND 150–250 million/year covers most public and private universities outside Taipei.",
      b_high: "With over VND 250 million/year you can choose almost any university, including in Taipei.",
      b_nolang: " Note: you don't speak Chinese yet — add 6–12 months of language study or choose an English-taught program.",
      vnd: v => "VND " + nEn.format(Math.round(v / 1e6)) + " million",
      vndShort: v => "VND " + nEn.format(Math.round(v / 1e6)) + "M",
      perMonth: v => "VND " + nEn.format(Math.round(v / 1e5) / 10) + " million / month",
      twdYear: v => "NT$" + nEn.format(Math.round(v)) + " / year",
      rate: v => nEn.format(v) + " VND",
      zoom: "View larger image", copied: "Link copied", copyFail: "Couldn't copy — please copy it from the address bar",
      e_name: "Please enter your full name", e_phone: "Please enter a valid phone number", e_email: "Please enter a valid email address", e_req: "This field is required",
      found: (n, q) => `${n} article${n === 1 ? "" : "s"} found for “${q}”`, inBody: "Found in article:",
      sending: "Sending…", sent: "Thank you! We'll get back to you within 24 business hours.", sendFail: "Sending failed. Please try again or call our hotline."
    },
    zh: {
      next: "下一步", see: "查看建議", pick: "請選擇一個選項",
      r: {
        lang:   ["華語課程（3–12 個月）", "建議先到大學附設華語中心上中文課，這也是考取 TOCFL、銜接大學的跳板。"],
        bach:   ["學士學位（4 年）", "以取得學士學位為目標的話，中文授課學程請準備 TOCFL（通常需三級以上），英語授課學程請準備 IELTS，並申請 9 月或 2 月入學。"],
        master: ["碩士／博士", "許多研究所學程以英語授課，並提供全額獎學金（臺灣獎學金、學校獎學金）。請及早準備讀書計畫與推薦信。"],
        work:   ["產學合作專班（國際專班）", "適合預算有限者：在校學習並依規定參加有薪實習。繳費前請詳讀合約，並確認學程合法。"]
      },
      b_low: "每年預算 1.5 億越南盾以下：建議優先爭取獎學金、選擇臺北以外的學校並住宿舍。",
      b_mid: "每年 1.5–2.5 億越南盾，足以負擔臺北以外大多數公私立大學。",
      b_high: "每年預算 2.5 億越南盾以上，幾乎可選擇任何學校，包括臺北。",
      b_nolang: " 提醒：你還不會中文——請預留 6–12 個月學中文，或選擇英語授課學程。",
      vnd: v => v >= 1e8 ? (Math.round(v / 1e7) / 10) + " 億越南盾" : nZh.format(Math.round(v / 1e4)) + " 萬越南盾",
      vndShort: v => nZh.format(Math.round(v / 1e4)) + " 萬越南盾",
      perMonth: v => "每月約 " + nZh.format(Math.round(v / 1e4)) + " 萬越南盾",
      twdYear: v => "新臺幣 " + nZh.format(Math.round(v)) + " 元／年",
      rate: v => nZh.format(v) + " 越南盾",
      zoom: "檢視大圖", copied: "已複製連結", copyFail: "無法複製，請從網址列複製",
      e_name: "請輸入姓名", e_phone: "電話號碼格式不正確", e_email: "電子郵件格式不正確", e_req: "此欄位為必填",
      found: (n, q) => `找到 ${n} 篇與「${q}」相關的文章`, inBody: "內文提到：",
      sending: "傳送中…", sent: "謝謝你！我們將在 24 個工作小時內與你聯繫。", sendFail: "傳送失敗，請再試一次或撥打熱線。"
    }
  }[LANG];

  /* ---------- Theme ---------- */
  const themeBtn = $(".theme-toggle");
  if (themeBtn) {
    const sync = () => themeBtn.setAttribute("aria-pressed", document.documentElement.dataset.theme === "dark");
    sync();
    themeBtn.addEventListener("click", () => {
      const next = document.documentElement.dataset.theme === "dark" ? "light" : "dark";
      document.documentElement.dataset.theme = next;
      try { localStorage.setItem("theme", next); } catch (e) {}
      sync();
    });
  }

  /* ---------- Header + mobile nav ---------- */
  const header = $(".site-header");
  const nav = $(".nav");
  const menuBtn = $(".menu-toggle");
  if (menuBtn && nav) {
    menuBtn.addEventListener("click", () => {
      const open = nav.classList.toggle("is-open");
      menuBtn.setAttribute("aria-expanded", open);
    });
    $$(".nav__link", nav).forEach(a => a.addEventListener("click", () => {
      nav.classList.remove("is-open"); menuBtn.setAttribute("aria-expanded", "false");
    }));
    document.addEventListener("keydown", e => {
      if (e.key === "Escape" && nav.classList.contains("is-open")) { nav.classList.remove("is-open"); menuBtn.setAttribute("aria-expanded", "false"); menuBtn.focus(); }
    });
  }

  /* ---------- Language switcher ---------- */
  const langBox = $(".lang");
  if (langBox) {
    document.addEventListener("click", e => { if (langBox.open && !langBox.contains(e.target)) langBox.open = false; });
    document.addEventListener("keydown", e => { if (e.key === "Escape" && langBox.open) { langBox.open = false; $("summary", langBox).focus(); } });
  }

  /* ---------- Scroll-linked UI ---------- */
  const progress = $(".progress");
  const toTop = $(".to-top");
  const article = $(".prose");
  let ticking = false;
  const onScroll = () => {
    const y = window.scrollY;
    header && header.classList.toggle("is-scrolled", y > 20);
    toTop && toTop.classList.toggle("is-visible", y > 700);
    if (progress && article) {
      const r = article.getBoundingClientRect();
      const total = r.height - window.innerHeight * 0.6;
      const pct = Math.min(100, Math.max(0, (-r.top + window.innerHeight * 0.2) / total * 100));
      progress.style.width = pct + "%";
    }
    ticking = false;
  };
  window.addEventListener("scroll", () => { if (!ticking) { requestAnimationFrame(onScroll); ticking = true; } }, { passive: true });
  onScroll();
  toTop && toTop.addEventListener("click", () => window.scrollTo({ top: 0, behavior: reduceMotion ? "auto" : "smooth" }));

  /* ---------- Hero slideshow (banner động trang chủ) ---------- */
  const hero = $("[data-hero-slider]");
  if (hero) {
    const slides = $$(".hero__slide", hero), dots = $$(".hero__dot", hero);
    const place = $(".hero__place", hero), toggle = $(".hero__toggle", hero);
    const DELAY = 6500;
    hero.style.setProperty("--hero-delay", DELAY + "ms");
    let cur = 0, timer = null, userPaused = reduceMotion, hoverPaused = false;
    const show = (n) => {
      n = (n + slides.length) % slides.length;
      slides.forEach((s, i) => {
        const on = i === n;
        s.classList.toggle("is-active", on);
        on ? s.removeAttribute("aria-hidden") : s.setAttribute("aria-hidden", "true");
        // Ảnh lazy: tải trước ảnh kế tiếp để chuyển cảnh không bị trắng
        if (i === (n + 1) % slides.length) { const im = $("img", s); if (im) im.loading = "eager"; }
      });
      dots.forEach((d, i) => {
        d.classList.toggle("is-active", i === n);
        d.classList.toggle("is-done", i < n);
        i === n ? d.setAttribute("aria-current", "true") : d.removeAttribute("aria-current");
        // Khởi động lại animation thanh tiến trình
        const bar = $("span", d); bar.style.animation = "none"; void bar.offsetWidth; bar.style.animation = "";
      });
      if (place) place.innerHTML = "<span>" + slides[n].dataset.place + "</span>";
      cur = n;
      schedule();
    };
    const schedule = () => {
      clearTimeout(timer);
      if (!userPaused && !hoverPaused && !document.hidden) timer = setTimeout(() => show(cur + 1), DELAY);
    };
    const setPaused = () => {
      const p = userPaused || hoverPaused;
      p ? hero.setAttribute("data-paused", "") : hero.removeAttribute("data-paused");
    };
    const setUserPaused = (v) => {
      userPaused = v;
      toggle.setAttribute("aria-pressed", String(v));
      toggle.setAttribute("aria-label", v ? toggle.dataset.play : toggle.dataset.pause);
      setPaused(); show(cur);
    };
    dots.forEach((d, i) => d.addEventListener("click", () => show(i)));
    toggle.addEventListener("click", () => setUserPaused(!userPaused));
    // Rê chuột vào thanh điều khiển / focus bàn phím trong banner → tạm dừng (WCAG 2.2.2)
    const bar = $(".hero__bar", hero);
    bar.addEventListener("mouseenter", () => { hoverPaused = true; setPaused(); clearTimeout(timer); });
    bar.addEventListener("mouseleave", () => { hoverPaused = false; setPaused(); show(cur); });
    hero.addEventListener("focusin", () => { hoverPaused = true; setPaused(); clearTimeout(timer); });
    hero.addEventListener("focusout", (e) => { if (!hero.contains(e.relatedTarget)) { hoverPaused = false; setPaused(); show(cur); } });
    document.addEventListener("visibilitychange", () => document.hidden ? clearTimeout(timer) : show(cur));
    // Vuốt ngang trên điện thoại
    let x0 = null, y0 = null;
    hero.addEventListener("touchstart", (e) => { x0 = e.touches[0].clientX; y0 = e.touches[0].clientY; }, { passive: true });
    hero.addEventListener("touchend", (e) => {
      if (x0 === null) return;
      const dx = e.changedTouches[0].clientX - x0, dy = e.changedTouches[0].clientY - y0;
      if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy) * 1.5) show(cur + (dx < 0 ? 1 : -1));
      x0 = null;
    }, { passive: true });
    if (userPaused) { toggle.setAttribute("aria-pressed", "true"); toggle.setAttribute("aria-label", toggle.dataset.play); setPaused(); }
    show(0);
  }

  /* ---------- Reveal on scroll ---------- */
  const revealEls = $$(".reveal");
  if ("IntersectionObserver" in window && !reduceMotion) {
    const io = new IntersectionObserver(entries => {
      entries.forEach(en => { if (en.isIntersecting) { en.target.classList.add("is-in"); io.unobserve(en.target); } });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    revealEls.forEach(el => io.observe(el));
  } else revealEls.forEach(el => el.classList.add("is-in"));

  /* ---------- Count-up stats ---------- */
  const counters = $$("[data-count]");
  if (counters.length) {
    const run = el => {
      const end = parseFloat(el.dataset.count), suffix = el.dataset.suffix || "", prefix = el.dataset.prefix || "";
      if (reduceMotion) { el.textContent = prefix + fmt.format(end) + suffix; return; }
      const t0 = performance.now(), dur = 1600;
      const step = t => {
        const p = Math.min(1, (t - t0) / dur), eased = 1 - Math.pow(1 - p, 3);
        el.textContent = prefix + fmt.format(Math.round(end * eased)) + suffix;
        if (p < 1) requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
    };
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { run(e.target); io.unobserve(e.target); } }), { threshold: 0.6 });
    counters.forEach(c => io.observe(c));
  }

  /* ---------- Tabs (ARIA) ---------- */
  $$("[data-tabs]").forEach(root => {
    const btns = $$('[role="tab"]', root);
    const select = btn => {
      btns.forEach(b => {
        const on = b === btn;
        b.setAttribute("aria-selected", on); b.tabIndex = on ? 0 : -1;
        $("#" + b.getAttribute("aria-controls")).hidden = !on;
      });
    };
    btns.forEach((b, i) => {
      b.addEventListener("click", () => select(b));
      b.addEventListener("keydown", e => {
        const d = e.key === "ArrowRight" ? 1 : e.key === "ArrowLeft" ? -1 : 0;
        if (d) { e.preventDefault(); const n = btns[(i + d + btns.length) % btns.length]; select(n); n.focus(); }
      });
    });
  });

  /* ---------- Program finder quiz ---------- */
  const finder = $("#finder");
  if (finder) {
    const steps = $$(".finder__step", finder);
    const bar = $(".finder__progress span", finder);
    const prev = $("[data-prev]", finder), next = $("[data-next]", finder);
    const result = $(".finder__result", finder), nav = $(".finder__nav", finder);
    let i = 0;
    const show = () => {
      steps.forEach((s, k) => s.hidden = k !== i);
      bar.style.width = ((i + 1) / (steps.length + 1) * 100) + "%";
      prev.disabled = i === 0;
      next.textContent = i === steps.length - 1 ? T.see : T.next;
    };
    const answer = name => { const c = $(`input[name="${name}"]:checked`, finder); return c && c.value; };
    const recommend = () => {
      const goal = answer("goal"), lang = answer("lang"), budget = answer("budget");
      const hrefs = { lang: "cam-nang/cac-he-du-hoc-dai-loan.html", bach: "cam-nang/top-truong-dai-hoc-dai-loan.html", master: "cam-nang/hoc-bong-du-hoc-dai-loan.html", work: "cam-nang/cach-chon-cong-ty-tu-van-du-hoc-dai-loan.html" };
      let key = goal || "lang";
      if (key === "bach" && lang === "none") key = "lang";
      const pick = { t: T.r[key][0], d: T.r[key][1], href: hrefs[key] };
      let budgetNote = "";
      if (budget === "low") budgetNote = T.b_low;
      else if (budget === "mid") budgetNote = T.b_mid;
      else budgetNote = T.b_high;
      if (lang === "none" && key !== "lang") budgetNote += T.b_nolang;
      $("h3", result).textContent = pick.t;
      $("[data-desc]", result).textContent = pick.d;
      $("[data-budget]", result).textContent = budgetNote;
      $("[data-link]", result).href = (finder.dataset.base || "") + pick.href;
    };
    next.addEventListener("click", () => {
      const step = steps[i];
      if (!$("input:checked", step)) { step.querySelector(".option").animate([{ transform: "translateX(0)" }, { transform: "translateX(-6px)" }, { transform: "translateX(6px)" }, { transform: "translateX(0)" }], { duration: 300 }); toast(T.pick); return; }
      if (i < steps.length - 1) { i++; show(); $("input", steps[i]).focus(); }
      else { recommend(); steps.forEach(s => s.hidden = true); nav.hidden = true; result.hidden = false; bar.style.width = "100%"; $("h3", result).focus(); }
    });
    prev.addEventListener("click", () => { if (i > 0) { i--; show(); } });
    $("[data-restart]", finder).addEventListener("click", () => { i = 0; $$("input", finder).forEach(x => x.checked = false); result.hidden = true; nav.hidden = false; show(); });
    show();
  }

  /* ---------- Cost calculator ---------- */
  const calc = $("#calc");
  if (calc) {
    // Approximate yearly costs in NT$ (see article "Chi phí du học Đài Loan" for sources & assumptions)
    const TUITION = { lang: 120000, bach_pub: 110000, bach_pri: 115000, master: 120000 };
    const RENT = { taipei: { dorm: 30000, room: 108000 }, other: { dorm: 22000, room: 72000 } };
    const FOOD = { thrifty: 6500, normal: 8500, comfy: 12000 };
    const OTHER = 2500;      // transport + phone, per month
    const INSURANCE = 10000; // ~ per year (private insurance first months + NHI)
    const rateInput = $("#rate"), rateOut = $("#rateOut");
    const val = n => { const c = $(`input[name="${n}"]:checked`, calc) || $(`[name="${n}"]`, calc); return c.value; };
    const update = () => {
      const prog = val("program"), city = val("city"), home = val("housing"), life = val("life");
      const rate = +rateInput.value;
      rateOut.textContent = T.rate(rate);
      const rows = {
        tuition: TUITION[prog],
        housing: RENT[city][home],
        food: FOOD[life] * 12,
        other: OTHER * 12 * (city === "taipei" ? 1.2 : 1),
        insurance: INSURANCE
      };
      const total = Object.values(rows).reduce((a, b) => a + b, 0);
      $("[data-total]", calc).textContent = T.vnd(total * rate);
      $("[data-total-twd]", calc).textContent = "≈ " + T.twdYear(total) + " · ≈ " + T.perMonth(total * rate / 12);
      Object.entries(rows).forEach(([k, v]) => {
        const li = $(`[data-row="${k}"]`, calc);
        $("b", li).textContent = T.vndShort(v * rate);
        $(".bar i", li).style.width = (v / total * 100).toFixed(1) + "%";
      });
    };
    calc.addEventListener("input", update);
    update();
  }

  /* ---------- Header search (ô tìm bài viết trên mọi trang) ---------- */
  const hs = $(".hsearch");
  if (hs) {
    hs.addEventListener("toggle", () => { if (hs.open) $("input", hs).focus(); });
    document.addEventListener("click", e => { if (hs.open && !hs.contains(e.target)) hs.open = false; });
    document.addEventListener("keydown", e => { if (e.key === "Escape" && hs.open) { hs.open = false; $("summary", hs).focus(); } });
  }

  /* ---------- Filterable lists (schools, directory, blog) ---------- */
  // Bỏ dấu tiếng Việt + chữ thường để "hoc bong" khớp "Học bổng"
  const norm = s => (s || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/đ/g, "d");
  const escHtml = s => s.replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  // Trích đoạn quanh từ khóa đầu tiên tìm thấy; giữ bản đồ vị trí vì bỏ dấu có thể đổi độ dài chuỗi
  const snippet = (text, terms) => {
    let n = "", map = [];
    for (let i = 0; i < text.length; i++) { const c = norm(text[i]); n += c; for (let k = 0; k < c.length; k++) map.push(i); }
    let at = -1, len = 0;
    for (const t of terms) { const j = n.indexOf(t); if (j >= 0 && (at < 0 || j < at)) { at = j; len = t.length; } }
    if (at < 0) return "";
    const a = map[at], b = map[at + len - 1] + 1;
    let from = Math.max(0, a - 70), to = Math.min(text.length, b + 90);
    if (from > 0) { const sp = text.indexOf(" ", from); if (sp > 0 && sp < a) from = sp + 1; }
    if (to < text.length) { const sp = text.lastIndexOf(" ", to); if (sp > b) to = sp; }
    return (from > 0 ? "…" : "") + escHtml(text.slice(from, a)) + "<mark>" + escHtml(text.slice(a, b)) + "</mark>" + escHtml(text.slice(b, to)) + (to < text.length ? "…" : "");
  };

  $$("[data-filter-root]").forEach(root => {
    const items = $$("[data-item]", root);
    const chips = $$(".chip", root);
    const search = $("input[type=search]", root);
    const empty = $(".empty", root);
    const count = $("[data-count-out]", root);
    const status = $("[data-search-status]", root);
    const indexUrl = root.dataset.searchIndex;
    let active = "all", full = null, loading = null;
    const flat = t => norm(t).replace(/\s+/g, " ");
    const cardText = new Map(items.map(it => [it, flat(it.textContent)]));
    const titleText = new Map(items.map(it => [it, flat(($("h3", it) || it).textContent)]));
    const grid = items.length && items[0].parentElement;
    const occ = (hay, t) => { let n = 0, i = hay.indexOf(t); while (i >= 0 && n < 8) { n++; i = hay.indexOf(t, i + t.length); } return n; };
    // Điểm liên quan: khớp tiêu đề > mô tả/thẻ > số lần xuất hiện trong nội dung
    const score = (it, body, terms) => terms.reduce((sc, t) => sc + (titleText.get(it).includes(t) ? 20 : 0)
      + (cardText.get(it).includes(t) ? 6 : 0) + (body ? occ(body.n, t) : 0), 0);
    // Chỉ mục toàn văn: tải 1 lần khi cần. Lỗi (vd. mở file trực tiếp) thì vẫn tìm theo tiêu đề/mô tả.
    const loadIndex = () => loading || (loading = fetch(indexUrl).then(r => r.ok ? r.json() : [])
      .then(d => { full = new Map(d.map(x => [x.s, { raw: x.b, n: norm(x.b) }])); }).catch(() => { full = new Map(); }));
    const apply = () => {
      const raw = search ? search.value.trim() : "";
      let terms = norm(raw).split(/\s+/).filter(Boolean);
      const has = (it, ts) => { const b = full && full.get(it.dataset.slug); return ts.every(t => cardText.get(it).includes(t) || (b && b.n.includes(t))); };
      // Tiếng Việt đơn âm tiết: ưu tiên khớp nguyên cụm ("ky tuc xa"), chỉ khi không bài nào có cụm mới khớp từng từ
      if (terms.length > 1) { const ph = [terms.join(" ")]; if (items.some(it => has(it, ph))) terms = ph; }
      let shown = 0;
      items.forEach(it => {
        const okCat = active === "all" || (it.dataset.cat || "").split(" ").includes(active);
        const card = cardText.get(it);
        const body = full && it.dataset.slug && full.get(it.dataset.slug);
        const okQ = has(it, terms);
        const ok = okCat && okQ;
        it.classList.toggle("is-hidden", !ok);
        if (ok) shown++;
        // Từ khóa chỉ có trong nội dung bài → hiện đoạn trích để người đọc biết vì sao bài khớp
        let hit = $(".post-card__hit", it);
        const needHit = ok && terms.length && body && !terms.every(t => card.includes(t));
        if (needHit) {
          if (!hit) { hit = document.createElement("p"); hit.className = "post-card__hit"; $(".card__body", it).appendChild(hit); }
          hit.innerHTML = `<b>${T.inBody}</b> ` + snippet(body.raw, terms.filter(t => !card.includes(t)));
        } else if (hit) hit.remove();
      });
      // Sắp xếp theo độ liên quan khi đang tìm; xóa từ khóa thì trở về thứ tự gốc (mới nhất trước)
      if (indexUrl && grid) {
        const order = terms.length
          ? items.map((it, i) => [it, score(it, full && full.get(it.dataset.slug), terms), i]).sort((a, b) => b[1] - a[1] || a[2] - b[2]).map(x => x[0])
          : items;
        order.forEach(it => grid.appendChild(it));
      }
      empty && empty.classList.toggle("is-visible", shown === 0);
      if (count) count.textContent = shown;
      if (status) status.textContent = terms.length ? T.found(shown, raw) : "";
    };
    let timer;
    const onInput = () => {
      clearTimeout(timer);
      timer = setTimeout(() => {
        if (indexUrl) {
          const u = new URL(location.href);
          search.value.trim() ? u.searchParams.set("q", search.value.trim()) : u.searchParams.delete("q");
          history.replaceState(null, "", u);
          if (!full && search.value.trim()) { loadIndex().then(apply); }
        }
        apply();
      }, 120);
    };
    chips.forEach(c => c.addEventListener("click", () => {
      active = c.dataset.filter;
      chips.forEach(x => x.setAttribute("aria-pressed", x === c));
      apply();
    }));
    if (search) {
      search.addEventListener("input", onInput);
      const form = search.closest("form");
      form && form.addEventListener("submit", e => { e.preventDefault(); clearTimeout(timer); onInput(); });
    }
    const q0 = indexUrl && new URLSearchParams(location.search).get("q");
    if (q0 && search) {
      search.value = q0;
      apply();
      loadIndex().then(() => { apply(); root.scrollIntoView({ behavior: reduceMotion ? "auto" : "smooth", block: "start" }); });
    } else apply();
  });

  /* ---------- Table of contents + scrollspy ---------- */
  const toc = $(".toc ol");
  if (toc && article) {
    const heads = $$("h2[id]", article).filter(h => !h.closest(".key-takeaways"));
    heads.forEach(h => {
      const li = document.createElement("li");
      li.innerHTML = `<a href="#${h.id}">${h.textContent}</a>`;
      toc.appendChild(li);
    });
    const links = $$("a", toc);
    const spy = new IntersectionObserver(es => {
      es.forEach(e => {
        if (e.isIntersecting) links.forEach(a => a.classList.toggle("is-active", a.getAttribute("href") === "#" + e.target.id));
      });
    }, { rootMargin: "-20% 0px -70% 0px" });
    heads.forEach(h => spy.observe(h));
  }

  /* ---------- Lightbox ---------- */
  const zoomables = $$(".prose figure img, .mosaic figure img");
  if (zoomables.length) {
    const lb = document.createElement("div");
    lb.className = "lightbox"; lb.setAttribute("role", "dialog"); lb.setAttribute("aria-modal", "true"); lb.setAttribute("aria-label", T.zoom);
    lb.innerHTML = '<figure style="margin:0"><img alt=""><p></p></figure>';
    document.body.appendChild(lb);
    const img = $("img", lb), cap = $("p", lb);
    let lastFocus = null;
    const close = () => { lb.classList.remove("is-open"); lastFocus && lastFocus.focus(); };
    zoomables.forEach(z => {
      z.tabIndex = 0;
      const open = () => {
        lastFocus = z;
        img.src = z.dataset.full || z.currentSrc || z.src; img.alt = z.alt; cap.textContent = z.alt;
        lb.classList.add("is-open"); lb.tabIndex = -1; lb.focus();
      };
      z.addEventListener("click", open);
      z.addEventListener("keydown", e => { if (e.key === "Enter") open(); });
    });
    lb.addEventListener("click", close);
    document.addEventListener("keydown", e => { if (e.key === "Escape" && lb.classList.contains("is-open")) close(); });
  }

  /* ---------- Share ---------- */
  $$("[data-copy]").forEach(b => b.addEventListener("click", async () => {
    try { await navigator.clipboard.writeText(location.href); toast(T.copied); }
    catch (e) { toast(T.copyFail); }
  }));
  $$("[data-share]").forEach(a => {
    const u = encodeURIComponent(location.href);
    a.href = a.dataset.share === "facebook" ? `https://www.facebook.com/sharer/sharer.php?u=${u}` : `https://sp.zalo.me/share_to_zalo?url=${u}`;
  });

  /* ---------- Lead forms ---------- */
  $$("form[data-lead]").forEach(form => {
    const rules = {
      name: v => v.trim().length >= 2 || T.e_name,
      phone: v => /^(0|\+\d{2,3}[\s.-]?)(\d[\s.-]?){8,10}$/.test(v.trim()) || T.e_phone,
      email: v => !v || /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v.trim()) || T.e_email
    };
    const check = input => {
      const rule = rules[input.name]; if (!rule) return true;
      const field = input.closest(".field"); if (!field) return true;
      const res = (input.required && !input.value.trim()) ? T.e_req : rule(input.value);
      const ok = res === true;
      field.classList.toggle("has-error", !ok);
      input.setAttribute("aria-invalid", !ok);
      const err = $(".error", field); if (err) err.textContent = ok ? "" : res;
      return ok;
    };
    $$("input", form).forEach(i => i.addEventListener("blur", () => check(i)));
    form.addEventListener("submit", async e => {
      e.preventDefault();
      const inputs = $$("input[name]", form);
      const ok = inputs.map(check).every(Boolean);
      if (!ok) { const bad = $(".has-error input", form); bad && bad.focus(); return; }
      const data = Object.fromEntries(new FormData(form));
      data.page = location.pathname; data.time = new Date().toISOString();
      const btn = $("button[type=submit]", form); const label = btn.textContent;
      btn.disabled = true; btn.textContent = T.sending;
      try {
        const endpoint = form.dataset.endpoint;
        if (endpoint) {
          const r = await fetch(endpoint, { method: "POST", headers: { "Content-Type": "application/json", Accept: "application/json" }, body: JSON.stringify(data) });
          if (!r.ok) throw new Error(r.status);
        } else {
          // Demo mode: no backend configured yet — keep the lead in this browser only.
          const store = JSON.parse(localStorage.getItem("leads") || "[]"); store.push(data); localStorage.setItem("leads", JSON.stringify(store));
        }
        form.reset();
        toast(T.sent);
      } catch (err) {
        toast(T.sendFail);
      } finally { btn.disabled = false; btn.textContent = label; }
    });
  });

  /* ---------- Toast ---------- */
  let toastTimer;
  function toast(msg) {
    let t = $(".toast");
    if (!t) { t = document.createElement("div"); t.className = "toast"; t.setAttribute("role", "status"); t.setAttribute("aria-live", "polite"); document.body.appendChild(t); }
    t.innerHTML = '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12l5 5L20 7"/></svg>';
    t.append(msg);
    t.classList.add("is-visible");
    clearTimeout(toastTimer); toastTimer = setTimeout(() => t.classList.remove("is-visible"), 3200);
  }

  /* ---------- Footer year ---------- */
  $$("[data-year]").forEach(el => el.textContent = new Date().getFullYear());
})();
