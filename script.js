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
  const filters = document.getElementById("galleryFilters");
  if (filters) {
    filters.addEventListener("click", (e) => {
      const btn = e.target.closest(".gfilter");
      if (!btn) return;
      filters.querySelectorAll(".gfilter").forEach((b) => b.classList.remove("is-active"));
      btn.classList.add("is-active");
      const f = btn.dataset.filter;
      gItems.forEach((it) => {
        it.classList.toggle("is-hidden", f !== "all" && it.dataset.cat !== f);
      });
    });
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
      if (img) { lbImg.src = img.src; lbImg.alt = img.alt || ""; }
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
  toReveal.forEach((el) => el.classList.add("reveal"));
  const revealIO = new IntersectionObserver(
    (entries, obs) => {
      entries.forEach((en) => {
        if (en.isIntersecting) {
          en.target.classList.add("in");
          obs.unobserve(en.target);
        }
      });
    },
    { threshold: 0.12 }
  );
  toReveal.forEach((el) => revealIO.observe(el));
})();
