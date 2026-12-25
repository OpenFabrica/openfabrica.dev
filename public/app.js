/* ==========================================================================
   openfabrica.dev — Production Interactive Runtime (EN / ZH / JA aware)
   ========================================================================== */

(function () {
  "use strict";

  const langAttr = (document.documentElement.lang || "en").toLowerCase();
  const lang = langAttr.startsWith("zh") ? "zh" : langAttr.startsWith("ja") ? "ja" : "en";

  const L = {
    en: {
      pause: "Pause motion",
      resume: "Resume motion",
      allCount: (n) => `${n} open-source repos`,
      catCount: (n) => `${n} repos in category`,
      expandAll: "Expand all",
      collapseAll: "Collapse all",
      principles: [
        { index: "01 / 04", caption: "Apps that feel at home on your machine, not a browser in disguise.", tag: "APPKIT · RUST · GO" },
        { index: "02 / 04", caption: "Your data stays on your disk. No forced accounts, no silent uploads.", tag: "0 TELEMETRY" },
        { index: "03 / 04", caption: "Source, issues and roadmaps live on GitHub. Fork it, fix it, ship it.", tag: "MIT / GPL-3.0" },
        { index: "04 / 04", caption: "Built alongside AI coding agents in the open — instructions ship in the repo.", tag: "AGENTS.MD" },
      ],
    },
    zh: {
      pause: "暂停动效",
      resume: "恢复动效",
      allCount: (n) => `共 ${n} 个开源项目`,
      catCount: (n) => `当前分类 · ${n} 个项目`,
      expandAll: "展开全部",
      collapseAll: "全部收起",
      principles: [
        { index: "01 / 04", caption: "应用就该像本地应用，而不是套了壳的浏览器。", tag: "APPKIT · RUST · GO" },
        { index: "02 / 04", caption: "数据留在你自己的硬盘上，不强制注册、不偷偷上传。", tag: "0 TELEMETRY" },
        { index: "03 / 04", caption: "源码、Issue 与路线图公开在 GitHub，欢迎 Fork。", tag: "MIT / GPL-3.0" },
        { index: "04 / 04", caption: "与 AI 编程 Agent 并肩协作，指令文件随仓库发布。", tag: "AGENTS.MD" },
      ],
    },
    ja: {
      pause: "動きを止める",
      resume: "動きを再開",
      allCount: (n) => `全 ${n} リポジトリ`,
      catCount: (n) => `この分類 · ${n} 件`,
      expandAll: "すべて開く",
      collapseAll: "すべて閉じる",
      principles: [
        { index: "01 / 04", caption: "ブラウザの仮装ではなく、マシンになじむネイティブアプリを。", tag: "APPKIT · RUST · GO" },
        { index: "02 / 04", caption: "データはあなたのディスクに。強制ログインも無断送信もありません。", tag: "0 TELEMETRY" },
        { index: "03 / 04", caption: "ソース、Issue、ロードマップは GitHub に公開。自由にフォークを。", tag: "MIT / GPL-3.0" },
        { index: "04 / 04", caption: "AI コーディングエージェントと共につくり、指示ファイルも同梱。", tag: "AGENTS.MD" },
      ],
    },
  }[lang];

  /* 1. Motion Pause / Resume */
  const motionBtn = document.getElementById("motion-toggle");
  const motionLabel = document.getElementById("motion-label");
  const motionIcon = document.getElementById("motion-icon");

  if (motionBtn) {
    motionBtn.addEventListener("click", () => {
      const cur = document.body.getAttribute("data-motion") || "on";
      const next = cur === "on" ? "paused" : "on";
      document.body.setAttribute("data-motion", next);
      const paused = next === "paused";
      motionBtn.setAttribute("aria-pressed", String(paused));
      if (motionLabel) motionLabel.textContent = paused ? L.resume : L.pause;
      if (motionIcon) motionIcon.textContent = paused ? "▶" : "Ⅱ";
    });
  }

  /* 2. Fog Band Aster: Poster vs Interactive Split Toggle + Tabs */
  const fogModeBtns = document.querySelectorAll("[data-fog-mode]");
  const asterPosterView = document.getElementById("aster-poster-view");
  const asterInteractiveView = document.getElementById("aster-interactive-view");

  fogModeBtns.forEach((btn) => {
    btn.addEventListener("click", () => {
      const mode = btn.dataset.fogMode;
      fogModeBtns.forEach((b) => b.setAttribute("aria-pressed", String(b === btn)));
      if (asterPosterView && asterInteractiveView) {
        asterPosterView.hidden = mode !== "poster";
        asterInteractiveView.hidden = mode !== "interactive";
      }
    });
  });

  const asterTabs = document.querySelectorAll(".ad-tab");
  const asterViews = document.querySelectorAll("[data-aster-view]");
  asterTabs.forEach((tab) => {
    tab.addEventListener("click", () => {
      const target = tab.dataset.tab;
      asterTabs.forEach((t) => t.setAttribute("aria-selected", String(t === tab)));
      asterViews.forEach((v) => {
        v.hidden = v.dataset.asterView !== target;
      });
    });
  });

  /* 3. Authentic Glimmer IME Interactive Vertical Candidate Panel */
  const glimmerSteps = [
    {
      preedit: "wei'm",
      pager: "1/30",
      items: [
        { word: "为毛", pos: "", def: "" },
        { word: "为嘛", pos: "adv.", def: "why" },
        { word: "微米", pos: "n.", def: "micron" },
        { word: "卫冕", pos: "v.", def: "defend title" },
        { word: "唯美", pos: "adj.", def: "aesthetic · adj. beautiful", isNew: true },
        { word: "维密", pos: "n.", def: "Victoria's Secret" },
        { word: "未满", pos: "adj.", def: "under" },
        { word: "魏玛", pos: "n.", def: "Weimar" },
        { word: "未免", pos: "adv.", def: "rather · adv. a bit too" },
      ],
    },
    {
      preedit: "wei'mi",
      pager: "1/30",
      items: [
        { word: "微米", pos: "n.", def: "micron" },
        { word: "维密", pos: "n.", def: "Victoria's Secret" },
        { word: "维秘", pos: "n.", def: "Victoria's Secret" },
        { word: "萎靡", pos: "adj.", def: "listless", isNew: true },
        { word: "卫冕", pos: "v.", def: "defend title" },
        { word: "未免", pos: "adv.", def: "rather · adv. a bit too" },
        { word: "微妙", pos: "adj.", def: "subtle · adj. delicate", isNew: true },
        { word: "威明", pos: "n.", def: "Weiming" },
        { word: "威名", pos: "n.", def: "prestige" },
      ],
    },
    {
      preedit: "wei'ming",
      pager: "1/18",
      items: [
        { word: "微明", pos: "n.", def: "glimmer · n. dawn", isNew: true },
        { word: "未明", pos: "adj.", def: "unclear" },
        { word: "闻名", pos: "v.", def: "be famous" },
        { word: "威名", pos: "n.", def: "prestige" },
        { word: "违命", pos: "v.", def: "disobey" },
        { word: "未名", pos: "n.", def: "unnamed" },
        { word: "微名", pos: "n.", def: "humble name" },
      ],
    },
  ];

  const glimmerStaticModes = {
    "kaifa-en": {
      prefix: "正在用 Rust ",
      preedit: "kai'fa",
      pager: "1/12",
      items: [
        { word: "开发", pos: "v.", def: "develop · v. exploit" },
        { word: "开放", pos: "v.", def: "open · v. liberalize", isNew: true },
        { word: "开饭", pos: "v.", def: "serve meal" },
        { word: "开方", pos: "v.", def: "extract root", isNew: true },
        { word: "开发者", pos: "n.", def: "developer" },
        { word: "开发商", pos: "n.", def: "property developer" },
        { word: "开发区", pos: "n.", def: "development zone" },
      ],
    },
    "kaifa-ja": {
      prefix: "正在用 Rust ",
      preedit: "kai'fa",
      pager: "1/12",
      items: [
        { word: "开发", pos: "名・他サ", def: "<ruby>開発<rt>かいはつ</rt></ruby>" },
        { word: "开放", pos: "名・他サ", def: "<ruby>開放<rt>かいほう</rt></ruby>", isNew: true },
        { word: "开饭", pos: "句", def: "<ruby>食事<rt>しょくじ</rt></ruby>にする" },
        { word: "开方", pos: "名", def: "<ruby>開平<rt>かいへい</rt></ruby>", isNew: true },
        { word: "开发者", pos: "名", def: "<ruby>開発者<rt>かいはつしゃ</rt></ruby>" },
        { word: "开发商", pos: "名", def: "デベロッパー" },
        { word: "开发区", pos: "名", def: "<ruby>開発区<rt>かいはつく</rt></ruby>" },
      ],
    },
  };

  const gPrefixEl = document.getElementById("glimmer-prefix");
  const gCommittedEl = document.getElementById("glimmer-committed");
  const gInlinePreeditEl = document.getElementById("glimmer-inline-preedit");
  const gPanelPreeditEl = document.getElementById("glimmer-panel-preedit");
  const gCandGridEl = document.getElementById("glimmer-cand-grid");
  const gPagerEl = document.getElementById("glimmer-cand-pager");
  const gPanelEl = document.getElementById("glimmer-cand-panel");
  const gModeBtns = document.querySelectorAll("[data-glimmer-mode]");

  let glimmerMode = "auto";
  let glimmerStepIdx = 0;
  let glimmerTimer = null;

  function renderGlimmerPanel(prefix, preedit, items, pager, selectedIdx, committed) {
    if (!gCandGridEl) return;
    gPrefixEl.textContent = prefix;
    gCommittedEl.textContent = committed;
    gInlinePreeditEl.textContent = preedit;
    gInlinePreeditEl.hidden = preedit === "";
    gPanelEl.hidden = preedit === "";
    gPanelPreeditEl.textContent = preedit;
    gPagerEl.textContent = pager;

    gCandGridEl.innerHTML = items
      .map(
        (it, i) => `
      <div class="glimmer-cand-item ${i === selectedIdx ? "is-selected" : ""}" data-cand-word="${it.word}">
        <span class="gc-idx">${i + 1}</span>
        <span class="gc-word">${it.word}</span>
        <span class="gc-gloss ${it.isNew ? "is-new" : ""}">
          ${it.pos ? `<span class="gc-pos">${it.pos}</span>` : ""}
          ${it.def ? `<span class="gc-def">${it.def}</span>` : ""}
        </span>
      </div>`
      )
      .join("");

    gCandGridEl.querySelectorAll(".glimmer-cand-item").forEach((row) => {
      row.addEventListener("click", () => {
        gCommittedEl.textContent = row.dataset.candWord || "";
        gInlinePreeditEl.textContent = "";
        gInlinePreeditEl.hidden = true;
        gPanelEl.hidden = true;
        clearTimeout(glimmerTimer);
        glimmerTimer = setTimeout(() => {
          if (glimmerMode === "auto") {
            glimmerStepIdx = 0;
            runGlimmerAuto();
          } else {
            const cfg = glimmerStaticModes[glimmerMode];
            renderGlimmerPanel(cfg.prefix, cfg.preedit, cfg.items, cfg.pager, 0, "");
          }
        }, 1600);
      });
    });
  }

  function runGlimmerAuto() {
    clearTimeout(glimmerTimer);
    if (glimmerMode !== "auto") return;
    if (glimmerStepIdx < glimmerSteps.length) {
      const s = glimmerSteps[glimmerStepIdx];
      renderGlimmerPanel("你好，", s.preedit, s.items, s.pager, 0, "");
      if (document.body.getAttribute("data-motion") !== "paused") {
        glimmerTimer = setTimeout(() => {
          glimmerStepIdx += 1;
          runGlimmerAuto();
        }, glimmerStepIdx === 0 ? 2200 : 1900);
      }
    } else {
      renderGlimmerPanel("你好，", "", [], "1/18", 0, "微明。");
      if (document.body.getAttribute("data-motion") !== "paused") {
        glimmerTimer = setTimeout(() => {
          glimmerStepIdx = 0;
          runGlimmerAuto();
        }, 1800);
      }
    }
  }

  gModeBtns.forEach((b) => {
    b.addEventListener("click", () => {
      const mode = b.dataset.glimmerMode;
      glimmerMode = mode;
      clearTimeout(glimmerTimer);
      gModeBtns.forEach((el) => el.setAttribute("aria-pressed", String(el === b)));
      if (mode === "auto") {
        glimmerStepIdx = 0;
        runGlimmerAuto();
      } else {
        const cfg = glimmerStaticModes[mode];
        if (cfg) renderGlimmerPanel(cfg.prefix, cfg.preedit, cfg.items, cfg.pager, 0, "");
      }
    });
  });

  runGlimmerAuto();

  /* 4. Workshop Matrix Category Filter */
  const filterBtns = document.querySelectorAll("[data-filter]");
  const matrixCards = document.querySelectorAll(".matrix-card");
  const matrixGrid = document.getElementById("matrix-grid");
  const matrixCountEl = document.getElementById("matrix-count");

  filterBtns.forEach((btn) => {
    btn.addEventListener("click", () => {
      const cat = btn.dataset.filter;
      filterBtns.forEach((b) => b.setAttribute("aria-pressed", String(b === btn)));
      let visible = 0;
      matrixCards.forEach((card) => {
        const cats = (card.dataset.cat || "").split(" ");
        const show = cat === "all" || cats.includes(cat);
        card.hidden = !show;
        if (show) visible += 1;
      });
      if (matrixGrid) matrixGrid.setAttribute("data-cols", visible === 2 ? "2" : "3");
      if (matrixCountEl) {
        matrixCountEl.textContent = cat === "all" ? L.allCount(visible) : L.catCount(visible);
      }
    });
  });

  /* 5. Paper Principles Polaroid Sync */
  const principleItems = document.querySelectorAll("[data-principle-idx]");
  const fieldIdxEl = document.getElementById("field-index");
  const fieldCaptionEl = document.getElementById("field-caption");
  const fieldTagEl = document.getElementById("field-tag");

  function setPrinciple(idx) {
    const item = L.principles[idx];
    if (!item) return;
    if (fieldIdxEl) fieldIdxEl.textContent = item.index;
    if (fieldCaptionEl) fieldCaptionEl.textContent = item.caption;
    if (fieldTagEl) fieldTagEl.textContent = item.tag;
    principleItems.forEach((el) => {
      const active = Number(el.dataset.principleIdx) === idx;
      el.classList.toggle("is-active", active);
      el.setAttribute("aria-pressed", String(active));
    });
  }

  principleItems.forEach((el) => {
    const idx = Number(el.dataset.principleIdx);
    el.addEventListener("mouseenter", () => setPrinciple(idx));
    el.addEventListener("focus", () => setPrinciple(idx));
    el.addEventListener("click", () => setPrinciple(idx));
  });

  /* 6. FAQ Accordion + Toggle All */
  const faqItems = document.querySelectorAll(".faq-item");
  const faqToggleAll = document.getElementById("faq-toggle-all");

  function syncFaqAllLabel() {
    if (!faqToggleAll) return;
    const allOpen = Array.from(faqItems).every((el) => el.getAttribute("data-open") === "true");
    faqToggleAll.textContent = allOpen ? L.collapseAll : L.expandAll;
  }

  faqItems.forEach((item) => {
    const trigger = item.querySelector(".faq-trigger");
    const panel = item.querySelector(".faq-panel");
    trigger.addEventListener("click", () => {
      const open = item.getAttribute("data-open") === "true";
      item.setAttribute("data-open", String(!open));
      trigger.setAttribute("aria-expanded", String(!open));
      panel.hidden = open;
      syncFaqAllLabel();
    });
  });

  if (faqToggleAll) {
    faqToggleAll.addEventListener("click", () => {
      const allOpen = Array.from(faqItems).every((el) => el.getAttribute("data-open") === "true");
      const next = !allOpen;
      faqItems.forEach((item) => {
        item.setAttribute("data-open", String(next));
        item.querySelector(".faq-trigger").setAttribute("aria-expanded", String(next));
        item.querySelector(".faq-panel").hidden = !next;
      });
      syncFaqAllLabel();
    });
  }

  /* 7. ⌘K Command Launcher */
  const cmdkBackdrop = document.getElementById("cmdk-backdrop");
  const cmdkInput = document.getElementById("cmdk-input");
  const cmdkOpenBtn = document.getElementById("cmdk-open-btn");
  const cmdkClose = document.getElementById("cmdk-close");
  const cmdkItems = Array.from(document.querySelectorAll(".cmdk-item"));

  function openCmdk() {
    if (!cmdkBackdrop) return;
    cmdkBackdrop.hidden = false;
    if (cmdkInput) {
      cmdkInput.value = "";
      filterCmdk("");
      setTimeout(() => cmdkInput.focus(), 20);
    }
  }
  function closeCmdk() { if (cmdkBackdrop) cmdkBackdrop.hidden = true; }
  function filterCmdk(q) {
    const needle = q.trim().toLowerCase();
    cmdkItems.forEach((item) => {
      const hay = (item.textContent + " " + (item.dataset.cmdkKw || "")).toLowerCase();
      item.hidden = needle !== "" && !hay.includes(needle);
    });
  }

  if (cmdkOpenBtn) cmdkOpenBtn.addEventListener("click", openCmdk);
  if (cmdkClose) cmdkClose.addEventListener("click", closeCmdk);
  if (cmdkBackdrop) cmdkBackdrop.addEventListener("click", (e) => { if (e.target === cmdkBackdrop) closeCmdk(); });
  if (cmdkInput) cmdkInput.addEventListener("input", (e) => filterCmdk(e.target.value));

  cmdkItems.forEach((item) => {
    item.addEventListener("click", () => {
      const action = item.dataset.cmdkAction;
      const val = item.dataset.cmdkVal;
      closeCmdk();
      if (action === "anchor" && val) {
        const el = document.querySelector(val);
        if (el) el.scrollIntoView({ behavior: "smooth" });
      } else if (action === "url" && val) {
        window.open(val, "_blank", "noopener,noreferrer");
      }
    });
  });

  document.addEventListener("keydown", (e) => {
    if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") {
      e.preventDefault();
      if (cmdkBackdrop && cmdkBackdrop.hidden) openCmdk();
      else closeCmdk();
    } else if (e.key === "Escape" && cmdkBackdrop && !cmdkBackdrop.hidden) {
      closeCmdk();
    }
  });

  /* 8. Nav Scrollspy */
  const navLinks = Array.from(document.querySelectorAll(".main-nav a[href^='#']"));
  const sections = navLinks.map((a) => document.querySelector(a.getAttribute("href"))).filter(Boolean);

  if ("IntersectionObserver" in window && sections.length) {
    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            const id = "#" + entry.target.id;
            navLinks.forEach((a) => a.classList.toggle("is-active", a.getAttribute("href") === id));
          }
        });
      },
      { rootMargin: "-35% 0px -55% 0px" }
    );
    sections.forEach((sec) => io.observe(sec));
  }
})();
