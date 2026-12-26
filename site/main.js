// KN0001 by Howin, public site. No dependencies. Each part checks that it is needed.
(function () {
  "use strict";
  var root = document.documentElement;
  var still = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  var all = function (s, from) { return Array.prototype.slice.call((from || document).querySelectorAll(s)); };
  var one = function (s, from) { return (from || document).querySelector(s); };

  // ── Reveal on scroll. What is already on screen is never hidden. ──
  if ("IntersectionObserver" in window && !still) {
    var rv = all(".rv");
    var seen = new IntersectionObserver(function (list) {
      list.forEach(function (e) {
        if (!e.isIntersecting && e.boundingClientRect.top > 0) return;
        e.target.classList.add("in"); seen.unobserve(e.target);
        all("[data-count]", e.target).forEach(count);
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    rv.forEach(function (el) { if (el.getBoundingClientRect().top < innerHeight) el.classList.add("in"); else seen.observe(el); });
  }
  root.classList.add("js");

  function count(el) {
    if (el.done) return; el.done = true;
    var to = +el.getAttribute("data-count"), t0 = performance.now(), ms = 900;
    (function step(t) {
      var p = Math.min(1, Math.max(0, (t - t0) / ms));
      el.textContent = Math.round(to * (1 - Math.pow(1 - p, 3)));
      if (p < 1) requestAnimationFrame(step);
    })(t0);
  }

  // ── The scrollbar sits inside the page margin, so photos stay centred in their frame ──
  var gutter = function () { root.style.setProperty("--sb", Math.max(0, innerWidth - root.clientWidth) + "px"); };
  gutter(); window.addEventListener("resize", gutter);

  // ── Sprite's window unfolds from the launcher, so the styles need its real width ──
  var measure = function () {
    var pill = one("#spritePill");
    if (pill && pill.offsetWidth) one("#sprite-widget").style.setProperty("--pill-w", pill.offsetWidth + "px");
  };
  window.addEventListener("load", measure); window.addEventListener("resize", measure);
  if (document.fonts) document.fonts.ready.then(measure);

  // ── Sprite's launcher shows a question. The first press asks it. ──
  document.addEventListener("click", function (e) {
    var pill = e.target.closest && e.target.closest("#spritePill"), input = one("#chatInput");
    if (!pill || !input || !window.SpriteChat || one("#chatArea .chat-msg.user")) return;
    input.value = one(".pill-text__item.is-active", pill).textContent;
    window.SpriteChat.send();
  });

  // ── Menu and theme ──
  var menu = one(".menu"), btn = one(".menu__btn"), theme = one(".menu__theme");
  if (menu && btn) {
    var open = function (on, focus) {
      menu.classList.toggle("is-open", on); btn.setAttribute("aria-expanded", String(on));
      if (!on && focus) btn.focus();
    };
    btn.addEventListener("click", function () { open(!menu.classList.contains("is-open")); });
    document.addEventListener("click", function (e) { if (!menu.contains(e.target)) open(false); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && menu.classList.contains("is-open")) open(false, true); });
    menu.addEventListener("focusout", function (e) { if (e.relatedTarget && !menu.contains(e.relatedTarget)) open(false); });
  }
  if (theme) {
    var name = function () { theme.textContent = root.getAttribute("data-theme") === "dark" ? "Switch to light" : "Switch to dark"; };
    name();
    theme.addEventListener("click", function () {
      var t = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
      root.setAttribute("data-theme", t); name();
      try { localStorage.setItem("essential-theme", t); } catch (e) { /* private mode */ }
    });
  }

  // ── Try a colour ──
  var picks = all(".picks button");
  picks.forEach(function (b) {
    b.addEventListener("click", function () {
      picks.forEach(function (o) { o.setAttribute("aria-pressed", String(o === b)); });
      b.closest(".tile").style.setProperty("--pick", b.style.getPropertyValue("--c"));
    });
  });

  // ── Leave the assistant out ──
  var agent = one("#agent");
  if (agent) agent.addEventListener("click", function () {
    var on = agent.getAttribute("aria-checked") !== "true";
    agent.setAttribute("aria-checked", String(on)); one(".keeps").classList.toggle("no-agent", !on);
  });

  // ── The search box types only while it is on screen ──
  var finder = one("#finder");
  if (finder && !still && "IntersectionObserver" in window) {
    var q = one("[data-q]", finder), a = one(".finder__a", finder), n = 0, timer = 0, on = false;
    var base = one("img", a).getAttribute("src").replace(/[^/]+$/, "");
    var says = [["garden", "notes", "Weekend in the garden", "Note"], ["wea", "weather", "Weather", "App"], ["18*24", "calculator", "432", "Sum"]];
    var later = function (f, ms) { timer = setTimeout(f, ms); };
    var go = function () {
      if (!on) return;
      n = (n + 1) % says.length; var s = says[n], i = 0; a.classList.add("is-off");
      (function type() {
        if (!on) return;
        q.textContent = s[0].slice(0, i++);
        if (i <= s[0].length) return later(type, 85);
        one("img", a).src = base + s[1] + ".svg"; one("b", a).textContent = s[2]; one("small", a).textContent = s[3];
        a.classList.remove("is-off"); later(go, 2600);
      })();
    };
    new IntersectionObserver(function (l) {
      on = l[l.length - 1].isIntersecting; clearTimeout(timer); if (on) later(go, 1600);
    }, { threshold: 0.6 }).observe(finder);
  }

  // ── Tour: the picture that belongs to the words in the middle of the screen ──
  var steps = all(".step");
  if (steps.length && "IntersectionObserver" in window) {
    var mid = new IntersectionObserver(function (list) {
      list.forEach(function (e) {
        if (e.isIntersecting) steps.forEach(function (s) { s.classList.toggle("on", s.contains(e.target)); });
      });
    }, { rootMargin: "-50% 0px -50% 0px" });
    steps.forEach(function (s) { mid.observe(one(".step__text", s)); });
  }

  // ── Tour: what Sam would do with a request ──
  var out = one(".ask__out"), asks = all("button[data-ask]");
  asks.forEach(function (b) {
    b.addEventListener("click", function () {
      asks.forEach(function (o) { o.setAttribute("aria-pressed", String(o === b)); });
      out.textContent = b.getAttribute("data-ask");
      out.classList.remove("swap"); void out.offsetWidth; out.classList.add("swap");
    });
  });

  // ── Apps: show all, only what works, or only concepts ──
  var filters = all(".filter button");
  filters.forEach(function (b) {
    b.addEventListener("click", function () {
      var f = b.getAttribute("data-show");
      filters.forEach(function (o) { o.setAttribute("aria-pressed", String(o === b)); });
      all(".group").forEach(function (g) {
        g.hidden = f !== "all" && g.getAttribute("data-group") !== f;
        if (!g.hidden) all(".rv", g).forEach(function (r) { r.classList.add("in"); });
      });
      one("#shown").textContent = one("small", b).textContent + " apps shown";
    });
  });
})();
