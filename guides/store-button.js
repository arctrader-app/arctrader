// Top bar store button on the guide pages. Chrome visitors go straight to the
// Chrome Web Store; Firefox visitors see "Add to Firefox" and land on the
// Get started steps of the home page (which knows whether the Firefox version is live).
(function () {
  // Language menu: close when clicking elsewhere or pressing Escape
  document.addEventListener("click", function (e) { document.querySelectorAll("details.lang[open]").forEach(function (d) { if (!d.contains(e.target)) d.open = false; }); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") document.querySelectorAll("details.lang[open]").forEach(function (d) { d.open = false; d.querySelector("summary").focus(); }); });
  var b = document.getElementById("nav-get");
  if (!b || !/firefox|fxios/i.test(navigator.userAgent)) return;
  var img = b.querySelector("img");
  img.src = img.getAttribute("src").replace("chrome.svg", "firefox.svg");
  var hu = document.documentElement.lang === "hu";
  var t = b.querySelector(".nav-get-t");
  if (hu) t.innerHTML = '<span class="hu-long">Hozzáadás a Firefoxhoz</span><span class="hu-short">Telepítés</span>';
  else t.textContent = "Add to Firefox";
  // data-start (Hungarian pages) points at the Hungarian home page's Get started steps.
  b.href = b.getAttribute("data-start") || img.getAttribute("src").replace("img/firefox.svg", "#start");
  b.setAttribute("data-goatcounter-click", b.getAttribute("data-goatcounter-click").replace("add-to-chrome", "add-to-firefox"));
  b.setAttribute("data-goatcounter-title", "Add to Firefox (guide nav)");
})();
