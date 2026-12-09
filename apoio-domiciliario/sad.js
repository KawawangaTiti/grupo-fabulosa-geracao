/* ===== SAD — carrossel de serviços, formulários e cookies ===== */
(function () {
  "use strict";

  // ===== Carrossel de serviços (setas + swipe + pontos + teclado + autoplay) =====
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  document.querySelectorAll("[data-svc-car]").forEach((car) => {
    const track = car.querySelector(".svc-car__track");
    const slides = [...track.querySelectorAll(".svc-slide")];
    const dotsBox = car.querySelector(".svc-car__dots");
    const prevs = car.querySelectorAll("[data-prev]");
    const nexts = car.querySelectorAll("[data-next]");
    const focus = car.classList.contains("svc-car--focus");
    track.style.position = "relative";
    const stepW = () => slides[1].offsetLeft - slides[0].offsetLeft;
    const perView = () => focus ? 1 : Math.max(1, Math.round((track.clientWidth + 10) / stepW()));
    const pages = () => focus ? slides.length : Math.max(1, slides.length - perView() + 1);
    const posFor = (n) => focus ? slides[n].offsetLeft - (track.clientWidth - slides[n].clientWidth) / 2 : slides[n].offsetLeft - slides[0].offsetLeft;
    const idx = () => {
      let best = 0, bd = Infinity;
      for (let n = 0; n < pages(); n++) { const d = Math.abs(posFor(n) - track.scrollLeft); if (d < bd) { bd = d; best = n; } }
      return best;
    };
    const go = (n) => { const p = pages(); n = ((n % p) + p) % p; track.scrollTo({ left: posFor(n), behavior: reducedMotion ? "auto" : "smooth" }); };

    const sync = () => {
      const i = idx();
      [...dotsBox.children].forEach((d, n) => d.classList.toggle("is-active", n === i));
      if (focus) slides.forEach((s, n) => s.classList.toggle("is-active", n === i));
      if (!autoplay) {
        prevs.forEach((b) => (b.disabled = i === 0));
        nexts.forEach((b) => (b.disabled = i === pages() - 1));
      }
    };
    const buildDots = () => {
      dotsBox.innerHTML = "";
      for (let n = 0; n < pages(); n++) {
        const b = document.createElement("button");
        b.type = "button";
        b.setAttribute("aria-label", "Ir para o serviço " + (n + 1));
        b.addEventListener("click", () => { go(n); restart(); });
        dotsBox.appendChild(b);
      }
      sync();
    };

    // autoplay: só quando visível, pausa ao passar o rato / tocar
    const dur = +car.dataset.autoplay || 0;
    const autoplay = dur > 0 && !reducedMotion;
    let timer = null, visible = false, hover = false;
    car.style.setProperty("--car-dur", dur / 1000 + "s");
    const stop = () => { clearTimeout(timer); car.classList.remove("is-playing"); };
    const restart = () => {
      stop();
      if (!autoplay || !visible || hover) return;
      void car.offsetWidth; car.classList.add("is-playing");
      timer = setTimeout(() => { go(idx() + 1); restart(); }, dur);
    };
    if (autoplay) {
      new IntersectionObserver((en) => { visible = en[0].isIntersecting; restart(); }, { threshold: 0.35 }).observe(car);
      car.addEventListener("mouseenter", () => { hover = true; stop(); });
      car.addEventListener("mouseleave", () => { hover = false; restart(); });
      car.addEventListener("focusin", () => { hover = true; stop(); });
      car.addEventListener("focusout", () => { hover = false; restart(); });
      track.addEventListener("touchstart", () => { hover = true; stop(); }, { passive: true });
      track.addEventListener("touchend", () => { hover = false; setTimeout(restart, 1500); }, { passive: true });
    }
    if (focus) slides.forEach((s, n) => s.addEventListener("click", (e) => { if (!s.classList.contains("is-active")) { e.preventDefault(); go(n); restart(); } }));
    prevs.forEach((b) => b.addEventListener("click", () => { go(idx() - 1); restart(); }));
    nexts.forEach((b) => b.addEventListener("click", () => { go(idx() + 1); restart(); }));
    track.addEventListener("scroll", () => requestAnimationFrame(sync), { passive: true });
    track.setAttribute("tabindex", "0");
    track.addEventListener("keydown", (e) => {
      if (e.key === "ArrowRight") { e.preventDefault(); go(idx() + 1); }
      if (e.key === "ArrowLeft") { e.preventDefault(); go(idx() - 1); }
    });
    let rz; window.addEventListener("resize", () => { clearTimeout(rz); rz = setTimeout(buildDots, 150); });
    buildDots();
    if (focus) requestAnimationFrame(() => { track.scrollLeft = posFor(0); sync(); });
  });

  // ===== Barra de progresso de leitura =====
  const bar = document.querySelector(".scroll-progress i");
  if (bar) {
    const upd = () => { const h = document.documentElement.scrollHeight - innerHeight; bar.style.transform = "scaleX(" + (h > 0 ? scrollY / h : 0) + ")"; };
    addEventListener("scroll", () => requestAnimationFrame(upd), { passive: true }); upd();
  }

  // ===== Animar ao aparecer (passos "Como funciona", etc.) =====
  const animIO = new IntersectionObserver((en, o) => en.forEach((e) => { if (e.isIntersecting) { e.target.classList.add("in"); o.unobserve(e.target); } }), { threshold: 0.3 });
  document.querySelectorAll("[data-animate]").forEach((el) => animIO.observe(el));

  // ===== Plano de cuidados interativo =====
  document.querySelectorAll("[data-plan]").forEach((plan) => {
    const $ = (s) => plan.querySelector(s);
    const list = $("[data-plan-list]"), who = $("[data-plan-who]"), freq = $("[data-plan-freq]");
    const meter = $("[data-plan-meter]"), step = $("[data-plan-step]"), go = $("[data-plan-go]"), wa = $("[data-plan-wa]");
    const update = () => {
      const q = plan.querySelector("input[name=quem]:checked");
      const f = plan.querySelector("input[name=freq]:checked");
      const ap = [...plan.querySelectorAll("input[name=apoio]:checked")];
      const done = (q ? 1 : 0) + (ap.length ? 1 : 0) + (f ? 1 : 0);
      meter.style.width = (done / 3) * 100 + "%";
      step.textContent = done + " de 3 passos" + (done === 3 ? " ✓" : "");
      who.textContent = q ? q.value : "Para quem? —";
      list.innerHTML = ap.length ? "" : '<li class="is-empty">Escolha pelo menos um apoio.</li>';
      ap.forEach((c) => {
        const li = document.createElement("li");
        const svg = c.nextElementSibling.querySelector("svg");
        li.innerHTML = (svg ? svg.outerHTML : "") + c.value;
        list.appendChild(li);
      });
      freq.innerHTML = f ? "Frequência: <b>" + f.value + "</b>" : "";
      const ok = ap.length > 0;
      go.classList.toggle("is-off", !ok); wa.classList.toggle("is-off", !ok);
      const txt = "Olá! Gostaria de uma proposta de Apoio Domiciliário.\n" +
        (q ? "Para quem: " + q.value + "\n" : "") +
        "Apoio pretendido: " + ap.map((c) => c.value).join(", ") + "\n" +
        (f ? "Frequência: " + f.value : "");
      go.href = "contactos.html?plano=" + encodeURIComponent(txt);
      wa.href = "https://wa.me/" + plan.dataset.wa + "?text=" + encodeURIComponent(txt);
    };
    plan.addEventListener("change", update);
    update();
  });

  // ===== Serviços: realçar o atalho da secção visível =====
  const sub = [...document.querySelectorAll(".svc-subnav a")];
  if (sub.length) {
    const io = new IntersectionObserver((en) => en.forEach((e) => {
      if (!e.isIntersecting) return;
      sub.forEach((a) => { const on = a.getAttribute("href") === "#" + e.target.id; a.classList.toggle("is-active", on); if (on) a.scrollIntoView({ block: "nearest", inline: "center", behavior: "smooth" }); });
    }), { rootMargin: "-40% 0px -55% 0px" });
    document.querySelectorAll(".svc-detail").forEach((d) => io.observe(d));
  }

  // ===== Galeria em movimento: fotos sempre visíveis e cópias clicáveis =====
  document.querySelectorAll(".gal-run .gallery__item").forEach((el) => { el.classList.remove("reveal"); el.style.transitionDelay = ""; });
  document.addEventListener("click", (e) => {
    const c = e.target.closest(".gal-run .gallery__item[aria-hidden='true']");
    if (!c) return;
    const row = c.parentElement, all = [...row.children], half = all.length / 2;
    all[all.indexOf(c) - half].click();
  });

  // ===== Formulários =====
  // Para enviar de verdade, pôr o endereço do serviço de formulários em data-endpoint
  // (ex.: https://formspree.io/f/XXXX). Sem endpoint, mostra só a confirmação (modo demonstração).
  const OK_TYPES = ["pdf", "doc", "docx"];
  const MAX_MB = 5;

  document.querySelectorAll("form[data-sad-form]").forEach((form) => {
    const fileInput = form.querySelector('input[type="file"]');
    const drop = fileInput && fileInput.closest(".file-drop");
    const dropLabel = drop && drop.querySelector("[data-file-label]");
    const defaultLabel = dropLabel && dropLabel.innerHTML;

    const setErr = (el, msg) => {
      const wrap = el.closest("label") || el.parentElement;
      let e = wrap.querySelector(".field-error");
      if (!msg) { if (e) e.remove(); el.classList.remove("is-invalid"); return; }
      if (!e) { e = document.createElement("span"); e.className = "field-error"; wrap.appendChild(e); }
      e.textContent = msg; el.classList.add("is-invalid");
    };

    const checkFile = () => {
      if (!fileInput) return true;
      const f = fileInput.files[0];
      if (!f) { setErr(fileInput, fileInput.required ? "Anexe o seu CV (PDF, DOC ou DOCX)." : ""); return !fileInput.required; }
      const ext = f.name.split(".").pop().toLowerCase();
      if (!OK_TYPES.includes(ext)) { setErr(fileInput, "Formato não aceite. Use PDF, DOC ou DOCX."); return false; }
      if (f.size > MAX_MB * 1024 * 1024) { setErr(fileInput, "O ficheiro tem mais de " + MAX_MB + " MB."); return false; }
      setErr(fileInput, ""); return true;
    };

    if (fileInput) {
      fileInput.addEventListener("change", () => {
        const f = fileInput.files[0];
        const ok = checkFile();
        drop.classList.toggle("has-file", !!f && ok);
        dropLabel.innerHTML = f && ok ? "📎 <b>" + f.name.replace(/</g, "&lt;") + "</b> (" + (f.size / 1024 / 1024).toFixed(1) + " MB)" : defaultLabel;
      });
      ["dragenter", "dragover"].forEach((ev) => drop.addEventListener(ev, () => drop.classList.add("is-over")));
      ["dragleave", "drop"].forEach((ev) => drop.addEventListener(ev, () => drop.classList.remove("is-over")));
    }

    form.querySelectorAll("input,textarea,select").forEach((el) =>
      el.addEventListener("input", () => { if (el.type !== "file" && el.checkValidity()) setErr(el, ""); })
    );

    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      if (form.querySelector(".hp input") && form.querySelector(".hp input").value) return; // spam
      let ok = true;
      form.querySelectorAll("input:not([type=file]):not([type=checkbox]),textarea,select").forEach((el) => {
        if (!el.closest(".hp") && !el.checkValidity()) {
          ok = false;
          setErr(el, el.validity.valueMissing ? "Campo obrigatório." : el.type === "email" ? "Email inválido." : "Verifique este campo.");
        }
      });
      const consent = form.querySelector('input[type=checkbox][required]');
      if (consent && !consent.checked) { ok = false; setErr(consent, "É necessário o seu consentimento."); }
      if (!checkFile()) ok = false;
      if (!ok) { const first = form.querySelector(".is-invalid"); if (first) first.focus(); return; }

      const btn = form.querySelector('button[type="submit"]');
      const endpoint = form.dataset.endpoint;
      if (endpoint) {
        btn.disabled = true; btn.textContent = "A enviar…";
        try {
          const r = await fetch(endpoint, { method: "POST", body: new FormData(form), headers: { Accept: "application/json" } });
          if (!r.ok) throw new Error(r.status);
        } catch (err) {
          btn.disabled = false; btn.textContent = btn.dataset.label;
          alert("Não foi possível enviar. Tente novamente ou contacte-nos por telefone.");
          return;
        }
      }
      const done = document.createElement("div");
      done.className = "form-ok";
      done.setAttribute("role", "status");
      done.innerHTML = '<div class="form-ok__icon">✓</div><h3>' + form.dataset.okTitle + "</h3><p>" + form.dataset.okText + "</p>";
      form.replaceWith(done);
      done.scrollIntoView({ behavior: "smooth", block: "center" });
    });
    const b = form.querySelector('button[type="submit"]'); if (b) b.dataset.label = b.textContent;
  });

  // ===== Aviso de cookies (RGPD) =====
  const KEY = "sad-cookies";
  if (!localStorage.getItem(KEY)) {
    const c = document.createElement("div");
    c.className = "cookie";
    c.setAttribute("role", "dialog");
    c.setAttribute("aria-label", "Aviso de cookies");
    const base = document.body.dataset.base || "";
    c.innerHTML = '<p>Utilizamos apenas cookies essenciais e de mapa (Google Maps) para o funcionamento do site. Saiba mais na <a href="' + base + 'cookies.html">Política de Cookies</a>.</p>' +
      '<div class="cookie__actions"><button class="btn btn--primary" data-c="all">Aceitar</button><button class="btn btn--outline-ink" data-c="min">Apenas essenciais</button></div>';
    document.body.appendChild(c);
    requestAnimationFrame(() => setTimeout(() => c.classList.add("show"), 600));
    c.addEventListener("click", (e) => {
      const v = e.target.dataset && e.target.dataset.c; if (!v) return;
      localStorage.setItem(KEY, v); c.classList.remove("show"); setTimeout(() => c.remove(), 600);
    });
  }
})();

/* ===== Vídeo institucional: reproduz na página (mp4 ou YouTube) ===== */
document.querySelectorAll("[data-video]").forEach(function (v) {
  var btn = v.querySelector(".video__play");
  btn && btn.addEventListener("click", function () {
    var src = v.getAttribute("data-video");
    if (!src) { v.classList.add("show-msg"); setTimeout(function () { v.classList.remove("show-msg"); }, 3000); return; }
    var yt = src.match(/(?:youtu\.be\/|v=|embed\/)([\w-]{11})/), el;
    if (yt) { el = document.createElement("iframe"); el.src = "https://www.youtube-nocookie.com/embed/" + yt[1] + "?autoplay=1&rel=0"; el.allow = "autoplay; encrypted-media; picture-in-picture"; el.allowFullscreen = true; el.title = "Vídeo institucional"; }
    else { el = document.createElement("video"); el.src = src; el.controls = true; el.autoplay = true; el.playsInline = true; }
    v.appendChild(el); v.classList.add("is-playing");
  });
});

/* ===== Galeria ampliada: deslizar o dedo para mudar de foto ===== */
(function () {
  var lb = document.getElementById("lightbox"); if (!lb) return;
  var x0 = null, y0 = 0;
  lb.addEventListener("touchstart", function (e) { x0 = e.touches[0].clientX; y0 = e.touches[0].clientY; }, { passive: true });
  lb.addEventListener("touchend", function (e) {
    if (x0 === null) return;
    var dx = e.changedTouches[0].clientX - x0, dy = e.changedTouches[0].clientY - y0; x0 = null;
    if (Math.abs(dx) > 45 && Math.abs(dx) > Math.abs(dy) * 1.3) {
      var b = document.getElementById(dx < 0 ? "lbNext" : "lbPrev"); b && b.click();
    } else if (dy > 90 && Math.abs(dy) > Math.abs(dx) * 1.5) {
      var c = document.getElementById("lbClose"); c && c.click();   // deslizar para baixo fecha
    }
  }, { passive: true });
})();

/* ===== Vídeo de fundo: respeita "poupança de dados" e "reduzir movimento"; só toca quando visível ===== */
document.querySelectorAll("[data-hero-video]").forEach(function (v) {
  var c = navigator.connection || {};
  if (c.saveData || window.matchMedia("(prefers-reduced-motion: reduce)").matches) { v.removeAttribute("autoplay"); v.pause(); v.preload = "none"; return; }
  if ("IntersectionObserver" in window) new IntersectionObserver(function (en) { en[0].isIntersecting ? v.play().catch(function () {}) : v.pause(); }).observe(v);
});

/* ===== Barra de contacto rápido (telemóvel): aparece depois do topo da página ===== */
(function () {
  var bar = document.querySelector(".mbar"); if (!bar) return;
  var t = function () { bar.classList.toggle("show", window.scrollY > window.innerHeight * 0.55); };
  window.addEventListener("scroll", t, { passive: true }); t();
  var nt = document.getElementById("navToggle");
  nt && nt.addEventListener("click", function () { setTimeout(function () { document.body.classList.toggle("nav-open", nt.getAttribute("aria-expanded") === "true"); }, 0); });
})();

/* ===== Santa Sofia: entrada suave e coerente de todas as secções (só .site-ss) ===== */
(function () {
  if (!document.body.classList.contains("site-ss") || !("IntersectionObserver" in window)) return;
  if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  var sel = ".section__head, .split > *, .tour__row, .tour__cta, .video, .faq, .tgrid > *, .why__item, " +
            ".cta-band .container > *, .news-band .container > *, .ss-feats > *, .section__cta, .contact__info";
  var skip = ".hero, .hero-of, .svc-car, .faces, .gal-run, .tv, .footer, .lightbox, .reveal, .steps";
  var els = [].filter.call(document.querySelectorAll(sel), function (el) {
    return !el.closest(skip) && !el.querySelector(".reveal");
  });
  els.forEach(function (el) {
    el.classList.add("reveal");
    var sibs = [].filter.call(el.parentElement.children, function (c) { return els.indexOf(c) > -1; });
    el.style.transitionDelay = (sibs.indexOf(el) % 4) * 110 + "ms";
  });
  var io = new IntersectionObserver(function (en) {
    en.forEach(function (e) {
      if (!e.isIntersecting) return;
      e.target.classList.add("in"); io.unobserve(e.target);
      setTimeout(function () { e.target.style.transitionDelay = ""; }, 1200);
    });
  }, { threshold: 0.1, rootMargin: "0px 0px -40px 0px" });
  els.forEach(function (el) { io.observe(el); });
})();

/* ===== Rede de segurança: nada fica invisível (faixas que deslizam para o lado, fim da página) ===== */
(function () {
  var check = function () {
    var vh = window.innerHeight;
    document.querySelectorAll(".reveal:not(.in)").forEach(function (el) {
      var r = el.getBoundingClientRect();
      if (r.top < vh - 20 && r.bottom > 0) el.classList.add("in");
    });
  };
  var pend = false;
  var on = function () { if (!pend) { pend = true; requestAnimationFrame(function () { pend = false; check(); }); } };
  window.addEventListener("scroll", on, { passive: true });
  window.addEventListener("resize", on);
  document.addEventListener("scroll", on, { passive: true, capture: true });   // também faixas horizontais
  window.addEventListener("load", check); setTimeout(check, 400);
})();
