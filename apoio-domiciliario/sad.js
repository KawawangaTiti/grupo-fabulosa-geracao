/* ===== SAD — carrossel de serviços, formulários e cookies ===== */
(function () {
  "use strict";

  // ===== Carrossel de serviços (setas + swipe + pontos + teclado) =====
  document.querySelectorAll("[data-svc-car]").forEach((car) => {
    const track = car.querySelector(".svc-car__track");
    const slides = [...track.children];
    const dotsBox = car.querySelector(".svc-car__dots");
    const prevs = car.querySelectorAll("[data-prev]");
    const nexts = car.querySelectorAll("[data-next]");
    const stepW = () => slides[0].getBoundingClientRect().width + parseFloat(getComputedStyle(track).columnGap || 0);
    const perView = () => Math.max(1, Math.round(track.clientWidth / stepW()));
    const pages = () => Math.max(1, slides.length - perView() + 1);
    const idx = () => Math.round(track.scrollLeft / stepW());
    const go = (n) => track.scrollTo({ left: Math.max(0, Math.min(n, pages() - 1)) * stepW() });

    const buildDots = () => {
      dotsBox.innerHTML = "";
      for (let n = 0; n < pages(); n++) {
        const b = document.createElement("button");
        b.type = "button";
        b.setAttribute("aria-label", "Ir para o serviço " + (n + 1));
        b.addEventListener("click", () => go(n));
        dotsBox.appendChild(b);
      }
      sync();
    };
    const sync = () => {
      const i = idx(), max = pages() - 1;
      [...dotsBox.children].forEach((d, n) => d.classList.toggle("is-active", n === Math.min(i, max)));
      const atEnd = track.scrollLeft + track.clientWidth >= track.scrollWidth - 4;
      prevs.forEach((b) => (b.disabled = track.scrollLeft <= 4));
      nexts.forEach((b) => (b.disabled = atEnd));
    };
    prevs.forEach((b) => b.addEventListener("click", () => go(idx() - 1)));
    nexts.forEach((b) => b.addEventListener("click", () => go(idx() + 1)));
    track.addEventListener("scroll", () => requestAnimationFrame(sync), { passive: true });
    track.setAttribute("tabindex", "0");
    track.addEventListener("keydown", (e) => {
      if (e.key === "ArrowRight") { e.preventDefault(); go(idx() + 1); }
      if (e.key === "ArrowLeft") { e.preventDefault(); go(idx() - 1); }
    });
    let rz; window.addEventListener("resize", () => { clearTimeout(rz); rz = setTimeout(buildDots, 150); });
    buildDots();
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
