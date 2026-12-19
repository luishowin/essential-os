// Runs before the first paint: the saved theme, and links to the old one-page site.
(function () {
  var t = null;
  try { t = localStorage.getItem("essential-theme"); } catch (e) { /* private mode */ }
  if (t !== "light" && t !== "dark") t = window.matchMedia && matchMedia("(prefers-color-scheme: light)").matches ? "light" : "dark";
  document.documentElement.setAttribute("data-theme", t);

  // The site was one page with numbered chapters. Those addresses are in old
  // posts, in the README's history and in Sprite's live answers.
  var base = new URL(".", document.currentScript.src).href;
  var moved = {
    "preview": "tour/", "stack": "tour/#helpers", "001-what-is": "about/#why", "002-why": "about/#why",
    "003-architecture": "about/#builders", "004-experience": "tour/", "005-applications": "apps/",
    "006-intelligence": "tour/#helpers", "007-ownership": "tour/#safe", "008-machine": "about/#slate",
    "009-roadmap": "progress/#stages", "010-built": "progress/", "011-support": "about/#help"
  };
  function forward() {
    var to = moved[decodeURIComponent(location.hash.slice(1))];
    if (to) location.replace(base + to);
  }
  forward();
  window.addEventListener("hashchange", forward);
})();
