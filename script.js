/* ===== Grupo Fabulosa Geração — interações ===== */
(function () {
  "use strict";

  const header = document.getElementById("header");
  const nav = document.getElementById("nav");
  const navToggle = document.getElementById("navToggle");

  // Ano no rodapé
  const yearEl = document.getElementById("year");
  if (yearEl) yearEl.textContent = new Date().getFullYear();

  // Sombra no header ao fazer scroll
  const onScroll = () => header.classList.toggle("scrolled", window.scrollY > 10);
  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });

  // Menu hambúrguer (mobile)
  navToggle.addEventListener("click", () => {
    const open = nav.classList.toggle("open");
    navToggle.classList.toggle("open", open);
    navToggle.setAttribute("aria-expanded", String(open));
  });

  // Submenus expansíveis no mobile
  document.querySelectorAll(".has-sub > .nav__link").forEach((link) => {
    link.addEventListener("click", (e) => {
      if (window.innerWidth <= 760) {
        e.preventDefault();
        link.parentElement.classList.toggle("open");
      }
    });
  });

  // Fechar menu mobile ao clicar num link
  nav.querySelectorAll("a[href^='#']").forEach((a) => {
    a.addEventListener("click", () => {
      // os itens com submenu abrem/fecham a lista — não fecham o menu
      if (a.parentElement.classList.contains("has-sub") && a.classList.contains("nav__link")) return;
      if (window.innerWidth <= 760) {
        nav.classList.remove("open");
        navToggle.classList.remove("open");
        navToggle.setAttribute("aria-expanded", "false");
      }
    });
  });

  // Destacar a secção ativa no menu
  const sections = [...document.querySelectorAll("section[id]")];
  const topLinks = [...document.querySelectorAll(".nav__link[href^='#']")];
  const linkFor = (id) => topLinks.find((l) => l.getAttribute("href") === "#" + id);

  const spy = new IntersectionObserver(
    (entries) => {
      entries.forEach((en) => {
        if (en.isIntersecting) {
          topLinks.forEach((l) => l.classList.remove("is-active"));
          const active = linkFor(en.target.id);
          if (active) active.classList.add("is-active");
        }
      });
    },
    { rootMargin: "-45% 0px -50% 0px" }
  );
  sections.forEach((s) => spy.observe(s));

  // ===== Galeria: filtros =====
  const gItems = [...document.querySelectorAll(".gallery__item")];
  // Filtros combináveis: por casa (data-inst) e por tema (data-cat)
  const groups = [...document.querySelectorAll("[data-filter-group]")];
  if (groups.length) {
    const state = {};
    groups.forEach((g) => (state[g.dataset.filterGroup] = "all"));
    const attr = { inst: "inst", cat: "cat" };
    const houseLink = document.getElementById("galleryHouseLink");
    const empty = document.getElementById("galleryEmpty");
    const matches = (it, st) =>
      Object.keys(st).every((k) => st[k] === "all" || it.dataset[attr[k]] === st[k]);

    // Telemóvel: com "todas" selecionado, mostrar só as primeiras fotos + botão "Ver todas"
    const mobile = window.matchMedia("(max-width: 760px)");
    const LIMIT = 8;
    let expanded = false;
    const gal = document.getElementById("gallery");
    const more = document.createElement("p");
    more.className = "gallery-more";
    more.innerHTML = '<button type="button" class="btn btn--outline-ink"></button>';
    gal.after(more);
    more.querySelector("button").addEventListener("click", () => {
      expanded = true; apply(true);
    });

    const apply = (animate) => {
      let shown = 0;
      const all = Object.values(state).every((v) => v === "all");
      const collapse = mobile.matches && all && !expanded;
      gItems.forEach((it) => {
        let ok = matches(it, state);
        if (ok && collapse && shown >= LIMIT) { ok = false; }
        it.classList.toggle("is-hidden", !ok);
        if (ok && animate) {
          it.classList.add("in");
          it.classList.remove("pop"); void it.offsetWidth; it.classList.add("pop");
        }
        if (ok) shown++;
      });
      // contadores: quantas fotos cada botão mostraria com o resto da seleção
      groups.forEach((g) => {
        const key = g.dataset.filterGroup;
        g.querySelectorAll(".gfilter").forEach((b) => {
          const n = gItems.filter((it) => matches(it, { ...state, [key]: b.dataset.filter })).length;
          let badge = b.querySelector(".gfilter__n");
          if (!badge) { badge = document.createElement("span"); badge.className = "gfilter__n"; b.appendChild(badge); }
          badge.textContent = n;
          b.classList.toggle("is-empty", n === 0);
        });
      });
      if (empty) empty.hidden = shown > 0;
      more.hidden = !collapse || gItems.length <= LIMIT;
      more.querySelector("button").textContent = "Ver todas as fotos (" + gItems.length + ")";
      if (houseLink) {
        const active = document.querySelector('[data-filter-group="inst"] .gfilter.is-active');
        const href = active && active.dataset.href;
        houseLink.hidden = !href;
        if (href) {
          const a = houseLink.querySelector("a");
          a.href = href;
          a.textContent = "Ver a página completa — " + active.dataset.filter + " →";
        }
      }
    };

    groups.forEach((g) =>
      g.addEventListener("click", (e) => {
        const btn = e.target.closest(".gfilter");
        if (!btn) return;
        g.querySelectorAll(".gfilter").forEach((b) => b.classList.remove("is-active"));
        btn.classList.add("is-active");
        state[g.dataset.filterGroup] = btn.dataset.filter;
        apply(true);
      })
    );
    apply(false);
    mobile.addEventListener("change", () => apply(false));
  }

  // ===== Lightbox =====
  const lb = document.getElementById("lightbox");
  if (lb && gItems.length) {
    const lbImg = document.getElementById("lbImg");
    const lbCap = document.getElementById("lbCap");
    let current = 0;

    const visible = () => gItems.filter((it) => !it.classList.contains("is-hidden"));

    const cap = (s) => (s ? s.charAt(0).toUpperCase() + s.slice(1) : "");
    const show = (item) => {
      const img = item.querySelector("img");
      if (img) { lbImg.src = img.dataset.full || img.currentSrc || img.src; lbImg.alt = img.alt || ""; }
      const cat = cap(item.dataset.cat);
      lbCap.textContent = (item.dataset.inst || "") + (item.dataset.inst && cat ? " · " : "") + cat;
    };
    const open = (item) => {
      const list = visible();
      current = list.indexOf(item);
      show(item);
      lb.classList.add("open");
      lb.setAttribute("aria-hidden", "false");
      document.body.style.overflow = "hidden";
    };
    const close = () => {
      lb.classList.remove("open");
      lb.setAttribute("aria-hidden", "true");
      document.body.style.overflow = "";
    };
    const step = (dir) => {
      const list = visible();
      if (!list.length) return;
      current = (current + dir + list.length) % list.length;
      show(list[current]);
    };

    gItems.forEach((it) => it.addEventListener("click", () => open(it)));
    document.getElementById("lbClose").addEventListener("click", close);
    document.getElementById("lbPrev").addEventListener("click", () => step(-1));
    document.getElementById("lbNext").addEventListener("click", () => step(1));
    lb.addEventListener("click", (e) => { if (e.target === lb) close(); });
    document.addEventListener("keydown", (e) => {
      if (!lb.classList.contains("open")) return;
      if (e.key === "Escape") close();
      if (e.key === "ArrowLeft") step(-1);
      if (e.key === "ArrowRight") step(1);
    });
  }

  // Animações subtis ao aparecer
  const toReveal = document.querySelectorAll(
    ".card, .pillar, .inst, .svc, .gallery__item, .about, .equipa, .contact__form"
  );
  toReveal.forEach((el) => {
    el.classList.add("reveal");
    // entrada em cascata dentro de cada grelha
    const sibs = [...el.parentElement.children];
    el.style.transitionDelay = (sibs.indexOf(el) % 6) * 90 + "ms";
  });
  const revealIO = new IntersectionObserver(
    (entries, obs) => {
      entries.forEach((en) => {
        if (en.isIntersecting) {
          en.target.classList.add("in");
          obs.unobserve(en.target);
          // depois de entrar, tirar o atraso para o hover reagir logo
          setTimeout(() => { en.target.style.transitionDelay = ""; }, 1300);
        }
      });
    },
    { threshold: 0.12 }
  );
  toReveal.forEach((el) => revealIO.observe(el));

  const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // ===== Hero em slideshow =====
  document.querySelectorAll("[data-slides]").forEach((box) => {
    const imgs = [...box.querySelectorAll("img")];
    if (imgs.length < 2) return;
    const hero = box.parentElement;
    const dots = document.createElement("div");
    dots.className = "slides__dots";
    const cap = box.dataset.captions ? document.createElement("div") : null;
    if (cap) { cap.className = "slides__caption"; hero.appendChild(cap); }
    let i = 0, timer;
    const go = (n) => {
      imgs[i].classList.remove("is-active"); dots.children[i].classList.remove("is-active");
      i = (n + imgs.length) % imgs.length;
      imgs[i].classList.add("is-active"); dots.children[i].classList.add("is-active");
      if (cap) cap.textContent = imgs[i].dataset.caption || "";
    };
    const start = () => { if (!reduced) timer = setInterval(() => go(i + 1), 6000); };
    imgs.forEach((img, n) => {
      const b = document.createElement("button");
      b.setAttribute("aria-label", "Imagem " + (n + 1));
      b.addEventListener("click", () => { clearInterval(timer); go(n); start(); });
      dots.appendChild(b);
    });
    hero.appendChild(dots);
    imgs[0].classList.add("is-active"); dots.children[0].classList.add("is-active");
    if (cap) cap.textContent = imgs[0].dataset.caption || "";
    start();
  });

  // ===== Faixa de rostos: duplicar para o loop infinito =====
  document.querySelectorAll(".faces__row").forEach((row) => {
    [...row.children].forEach((f) => {
      const c = f.cloneNode(true); c.setAttribute("aria-hidden", "true"); row.appendChild(c);
    });
  });

  // ===== Contador animado (ex.: +12 anos) =====
  const counters = document.querySelectorAll("[data-count]");
  const countIO = new IntersectionObserver((entries, obs) => {
    entries.forEach((en) => {
      if (!en.isIntersecting) return;
      obs.unobserve(en.target);
      const el = en.target, end = +el.dataset.count, pre = el.dataset.prefix || "";
      if (reduced) { el.textContent = pre + end; return; }
      const t0 = performance.now(), dur = 1400;
      const tick = (t) => {
        const p = Math.min(1, (t - t0) / dur);
        el.textContent = pre + Math.round(end * (1 - Math.pow(1 - p, 3)));
        if (p < 1) requestAnimationFrame(tick);
      };
      requestAnimationFrame(tick);
    });
  }, { threshold: 0.6 });
  counters.forEach((c) => countIO.observe(c));

  // ===== Parallax suave =====
  const px = [...document.querySelectorAll("[data-parallax]")];
  if (px.length && !reduced) {
    let ticking = false;
    const update = () => {
      const vh = window.innerHeight;
      px.forEach((img) => {
        const r = img.parentElement.getBoundingClientRect();
        if (r.bottom < 0 || r.top > vh) return;
        const off = ((r.top + r.height / 2) - vh / 2) / vh; // -1..1
        img.style.transform = "translateY(" + (off * -28).toFixed(1) + "px)";
      });
      ticking = false;
    };
    window.addEventListener("scroll", () => { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
    update();
  }

  // ===== Carrosséis no telemóvel (deslizar com o dedo) + pontos indicadores =====
  document.querySelectorAll("[data-carousel]").forEach((track) => {
    const items = [...track.children];
    const dots = document.createElement("div");
    dots.className = "car-dots";
    items.forEach((it, n) => {
      const b = document.createElement("button");
      b.type = "button";
      b.setAttribute("aria-label", "Ir para o cartão " + (n + 1));
      b.addEventListener("click", () =>
        track.scrollTo({ left: it.offsetLeft - track.offsetLeft - (track.clientWidth - it.clientWidth) / 2, behavior: "smooth" })
      );
      dots.appendChild(b);
    });
    track.after(dots);
    const sync = () => {
      const mid = track.scrollLeft + track.clientWidth / 2;
      let best = 0, bd = Infinity;
      items.forEach((it, n) => {
        const c = it.offsetLeft - track.offsetLeft + it.clientWidth / 2;
        if (Math.abs(c - mid) < bd) { bd = Math.abs(c - mid); best = n; }
      });
      [...dots.children].forEach((d, n) => d.classList.toggle("is-active", n === best));
    };
    track.addEventListener("scroll", () => requestAnimationFrame(sync), { passive: true });
    sync();
  });
})();
