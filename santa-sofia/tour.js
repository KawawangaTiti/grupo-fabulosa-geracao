/* ===== Santa Sofia — Visita guiada em formato "stories" =====
   Clipes reais da casa (assets/tour/*.mp4). Toque à direita/esquerda para avançar/recuar,
   manter o dedo para pausar, deslizar para baixo (ou Esc) para fechar, setas do teclado. */
(function () {
  "use strict";
  var v = document.getElementById("tourViewer");
  var dataList = document.querySelector(".tour__data");
  if (!v || !dataList) return;

  var items = [].map.call(dataList.children, function (li) {
    return { src: li.dataset.src, poster: li.dataset.poster, title: li.dataset.title, text: li.dataset.text };
  });
  var MIN = 5200;                      // cada espaço fica pelo menos ~5 s no ecrã
  var video = v.querySelector("video"), bars = v.querySelector(".tv__bars"), bg = v.querySelector(".tv__bg");
  var cap = v.querySelector(".tv__cap"), end = v.querySelector(".tv__end"), count = v.querySelector(".tv__count");
  var pauseBtn = v.querySelector(".tv__pause");
  var i = 0, t0 = 0, elapsed = 0, dur = MIN, raf = 0, paused = false, lastFocus = null;
  var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  bars.innerHTML = items.map(function () { return "<span><i></i></span>"; }).join("");
  var fills = [].slice.call(bars.querySelectorAll("i"));
  var preload = document.createElement("link");

  function seen(k) {
    var b = document.querySelector('.tour__b[data-tour-open="' + k + '"]');
    b && b.classList.add("is-seen");
  }
  function setBars() {
    fills.forEach(function (f, k) { f.style.width = k < i ? "100%" : k > i ? "0%" : f.style.width; });
  }
  function load(k) {
    i = k; elapsed = 0; end.hidden = true; cap.hidden = false; v.classList.remove("is-end");
    var it = items[i];
    video.poster = it.poster; video.src = it.src; video.loop = true;
    bg.style.backgroundImage = "url(" + it.poster + ")";
    cap.querySelector("h3").textContent = it.title;
    cap.querySelector("p").textContent = it.text;
    count.textContent = (i + 1) + " / " + items.length;
    cap.classList.remove("in"); void cap.offsetWidth; cap.classList.add("in");
    fills[i].style.width = "0%"; setBars(); seen(i);
    video.play().catch(function () {});
    dur = MIN;
    video.onloadedmetadata = function () { dur = Math.max(MIN, Math.min(9000, video.duration * 1000 * (video.duration < 3 ? 2 : 1))); };
    if (items[i + 1]) { preload.rel = "preload"; preload.as = "video"; preload.href = items[i + 1].src; document.head.appendChild(preload); }
    t0 = performance.now();
  }
  function showEnd() {
    cancelAnimationFrame(raf); video.pause(); fills.forEach(function (f) { f.style.width = "100%"; });
    cap.hidden = true; end.hidden = false; v.classList.add("is-end"); count.textContent = "";
  }
  function tick(now) {
    if (!paused && !v.classList.contains("is-end")) {
      var p = elapsed + (now - t0);
      fills[i].style.width = Math.min(100, (p / dur) * 100) + "%";
      if (p >= dur) { next(); }
    }
    raf = requestAnimationFrame(tick);
  }
  function next() { if (v.classList.contains("is-end")) return close(); if (i < items.length - 1) load(i + 1); else showEnd(); }
  function prev() { if (v.classList.contains("is-end")) return load(items.length - 1); load(Math.max(0, i - 1)); }
  function setPause(on) {
    if (on === paused) return;
    paused = on; v.classList.toggle("is-paused", on);
    pauseBtn.textContent = on ? "▶" : "❚❚"; pauseBtn.setAttribute("aria-label", on ? "Continuar" : "Pausar");
    if (on) { elapsed += performance.now() - t0; video.pause(); } else { t0 = performance.now(); video.play().catch(function () {}); }
  }
  function open(k) {
    lastFocus = document.activeElement;
    v.hidden = false; document.body.style.overflow = "hidden"; document.body.classList.add("tour-open");
    requestAnimationFrame(function () { v.classList.add("open"); });
    paused = false; v.classList.remove("is-paused"); pauseBtn.textContent = "❚❚";
    fills.forEach(function (f) { f.style.width = "0%"; });
    load(k); cancelAnimationFrame(raf); raf = requestAnimationFrame(tick);
    v.querySelector(".tv__close").focus({ preventScroll: true });
  }
  function close() {
    cancelAnimationFrame(raf); video.pause(); video.removeAttribute("src"); video.load();
    v.classList.remove("open"); document.body.style.overflow = ""; document.body.classList.remove("tour-open");
    setTimeout(function () { v.hidden = true; }, 250);
    lastFocus && lastFocus.focus && lastFocus.focus({ preventScroll: true });
  }

  document.addEventListener("click", function (e) {
    var b = e.target.closest("[data-tour-open]");
    if (b) { e.preventDefault(); open(+b.getAttribute("data-tour-open")); }
  });
  v.querySelector(".tv__close").addEventListener("click", close);
  v.querySelector(".tv__again").addEventListener("click", function () { fills.forEach(function (f) { f.style.width = "0%"; }); load(0); });
  pauseBtn.addEventListener("click", function () { setPause(!paused); });

  // toque: zona esquerda/direita; manter = pausa; deslizar para baixo = fechar
  var downAt = 0, sx = 0, sy = 0, held = false, holdT = 0;
  ["prev", "next"].forEach(function (dir) {
    var el = v.querySelector(".tv__" + dir);
    el.addEventListener("pointerdown", function (e) { downAt = Date.now(); sx = e.clientX; sy = e.clientY; held = false; holdT = setTimeout(function () { held = true; setPause(true); }, 260); });
    el.addEventListener("pointerup", function (e) {
      clearTimeout(holdT);
      var dy = e.clientY - sy, dx = e.clientX - sx;
      if (held) { setPause(false); return; }
      if (dy > 80 && Math.abs(dy) > Math.abs(dx)) return close();
      if (Math.abs(dx) > 50) return dx < 0 ? next() : prev();
      dir === "next" ? next() : prev();
    });
    el.addEventListener("pointercancel", function () { clearTimeout(holdT); if (held) setPause(false); });
  });
  document.addEventListener("keydown", function (e) {
    if (v.hidden) return;
    if (e.key === "Escape") close();
    else if (e.key === "ArrowRight") next();
    else if (e.key === "ArrowLeft") prev();
    else if (e.key === " ") { e.preventDefault(); setPause(!paused); }
  });
  document.addEventListener("visibilitychange", function () { if (!v.hidden && document.hidden) setPause(true); });
  if (reduced) MIN = 7000;
})();
