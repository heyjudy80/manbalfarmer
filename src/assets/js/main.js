(function () {
  "use strict";
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));

  // ── 클릭 통계: 구글 애널리틱스(gtag)가 설치되면 자동으로 기록됩니다.
  function track(name, params) {
    try { if (typeof window.gtag === "function") window.gtag("event", name, params); } catch (e) {}
  }
  document.addEventListener("click", (e) => {
    const a = e.target.closest("[data-track='store']");
    if (a) track("store_click", { channel: a.dataset.channel, herb: a.dataset.herb, page: location.pathname });
  });

  // ── 토스트
  function toast(msg) {
    const t = $("#toast"); if (!t) return;
    t.textContent = msg; t.classList.replace("opacity-0", "opacity-100");
    setTimeout(() => t.classList.replace("opacity-100", "opacity-0"), 2400);
  }

  // ── 팝업
  let lastFocus = null;
  function openModal(id) {
    const m = document.getElementById(id); if (!m) return;
    $$(".modal.flex").forEach((x) => hideModal(x));
    lastFocus = document.activeElement;
    m.classList.remove("hidden"); m.classList.add("flex");
    document.body.style.overflow = "hidden";
    const f = m.querySelector("[data-close]"); if (f) f.focus();
    if (id === "quoteModal") updateQuote();
  }
  function hideModal(m) {
    m.classList.add("hidden"); m.classList.remove("flex");
    if (!$(".modal.flex")) document.body.style.overflow = "";
  }
  function closeModal(m) {
    hideModal(m);
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }
  document.addEventListener("click", (e) => {
    const o = e.target.closest("[data-open]");
    if (o) { e.preventDefault(); openModal(o.dataset.open); return; }
    const c = e.target.closest("[data-close]");
    if (c) { closeModal(c.closest(".modal")); return; }
    if (e.target.classList && e.target.classList.contains("modal")) closeModal(e.target);
  });
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") $$(".modal.flex").forEach(closeModal);
  });

  // ── 모바일 메뉴
  const mBtn = $("#mobileMenuBtn"), mNav = $("#mobileNav");
  if (mBtn && mNav) {
    mBtn.addEventListener("click", () => mNav.classList.toggle("hidden"));
    $$(".mobile-nav-link").forEach((l) => l.addEventListener("click", () => mNav.classList.add("hidden")));
  }

  // ── 허브 필터 · 검색 · 상세 팝업
  const grid = $("#herbGrid");
  if (grid) {
    const cards = $$(".herb-card", grid);
    let filter = "전체", query = "";
    const apply = () => {
      const q = query.trim().toLowerCase(); let n = 0;
      cards.forEach((c) => {
        const ok = (filter === "전체" || c.dataset.categories.split(",").includes(filter)) &&
                   (!q || c.dataset.search.toLowerCase().includes(q));
        c.classList.toggle("hidden", !ok); if (ok) n++;
      });
      $("#herbCountLabel").textContent = `총 ${n}개 품목이 표시되고 있습니다.`;
      $("#herbEmpty").classList.toggle("hidden", n > 0);
    };
    $$(".filter-btn").forEach((b) => b.addEventListener("click", () => {
      filter = b.dataset.filter;
      $$(".filter-btn").forEach((x) => x.classList.toggle("is-active", x === b));
      apply();
    }));
    $("#herbSearch").addEventListener("input", (e) => { query = e.target.value; apply(); });

    let herbs = [];
    try { herbs = JSON.parse($("#herbData").textContent); } catch (e) {}
    grid.addEventListener("click", (e) => {
      const card = e.target.closest(".herb-card");
      const h = card && herbs.find((x) => x.id === card.dataset.herbId);
      if (!h) return;
      e.preventDefault();
      $("#modalHerbCategory").textContent = h.badge;
      $("#modalHerbTitle").textContent = `${h.icon} ${h.name}`;
      $("#modalHerbDesc").textContent = h.desc;
      $("#modalHerbUsage").textContent = h.usage;
      $("#modalHerbTarget").textContent = h.target;
      $("#modalHerbStorage").textContent = h.storage;
      $("#modalHerbSpecs").textContent = h.specs.join(" · ");
      $("#modalHerbPage").href = `/herbs/${h.id}/`;
      const box = $("#modalHerbButtons"); box.textContent = "";
      const mk = (href, label, channel, primary) => {
        const a = document.createElement("a");
        a.href = href; a.target = "_blank"; a.rel = "noopener"; a.textContent = label;
        a.dataset.track = "store"; a.dataset.channel = channel; a.dataset.herb = h.id;
        a.className = primary
          ? "flex-1 rounded-full bg-forest px-4 py-2.5 text-center text-sm font-semibold text-cream hover:bg-moss"
          : "flex-1 rounded-full border border-forest/25 bg-sand px-4 py-2.5 text-center text-sm font-semibold text-forest hover:bg-forest hover:text-cream transition";
        box.appendChild(a);
      };
      mk(h.smartstore, "스마트스토어 구매 →", "smartstore", true);
      if (h.coupang) mk(h.coupang, "쿠팡 구매 →", "coupang", false);
      track("herb_view", { herb: h.id });
      openModal("herbModal");
    });
  }

  // ── 카페/학교 안내 탭
  $$(".guide-tab").forEach((b) => b.addEventListener("click", () => {
    $$(".guide-tab").forEach((x) => x.classList.toggle("is-active", x === b));
    $$(".guide-panel").forEach((p) => p.classList.toggle("hidden", p.dataset.guidePanel !== b.dataset.guide));
  }));

  // ── 소식 분류 필터
  $$(".news-filter-btn").forEach((b) => b.addEventListener("click", () => {
    $$(".news-filter-btn").forEach((x) => x.classList.toggle("is-active", x === b));
    let n = 0;
    $$("#newsGrid .news-card").forEach((c) => {
      const ok = b.dataset.newsFilter === "전체" || c.dataset.category === b.dataset.newsFilter;
      c.classList.toggle("hidden", !ok); if (ok) n++;
    });
    const empty = $("#newsEmpty"); if (empty) empty.classList.toggle("hidden", n > 0);
  }));

  // ── 견적 문의 문구
  function updateQuote() {
    const pv = $("#quotePreview"); if (!pv) return;
    const type = $("#quoteType").value;
    const date = $("#quoteDate").value || "[희망 수령일]";
    const qty = $("#quoteQty").value.trim() || "[예상 수량/중량]";
    const sel = $$(".quote-herb-check:checked").map((x) => x.value);
    pv.textContent =
`안녕하세요, 맨발의농부 무농약 허브 문의드립니다.
• 구분: ${type}
• 희망 품목: ${sel.length ? sel.join(", ") : "선택된 허브 없음"}
• 예상 수량/중량: ${qty}
• 희망 수령일: ${date}
당일 수확 출고 가능 여부와 단가 안내 부탁드립니다.`;
  }
  ["quoteType", "quoteDate", "quoteQty", "quoteHerbCheckboxes"].forEach((id) => {
    const el = document.getElementById(id);
    if (el) { el.addEventListener("input", updateQuote); el.addEventListener("change", updateQuote); }
  });
  const copyBtn = $("#copyQuoteBtn");
  if (copyBtn) copyBtn.addEventListener("click", async () => {
    const text = $("#quotePreview").textContent;
    try {
      if (navigator.clipboard && navigator.clipboard.writeText) await navigator.clipboard.writeText(text);
      else {
        const ta = document.createElement("textarea"); ta.value = text; document.body.appendChild(ta);
        ta.select(); document.execCommand("copy"); document.body.removeChild(ta);
      }
      track("quote_copy", {});
      toast("문의 문구가 복사되었습니다!");
    } catch (e) { toast("복사에 실패했습니다. 문구를 직접 선택해 복사해 주세요."); }
  });
})();
