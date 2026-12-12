// Top bar store button on the guide pages. Chrome visitors go straight to the
// Chrome Web Store; Firefox visitors see "Add to Firefox" and land on the
// Get started steps of the home page (which knows whether the Firefox version is live).
(function () {
  var b = document.getElementById("nav-get");
  if (!b || !/firefox|fxios/i.test(navigator.userAgent)) return;
  var img = b.querySelector("img");
  img.src = img.getAttribute("src").replace("chrome.svg", "firefox.svg");
  b.querySelector(".nav-get-t").textContent = "Add to Firefox";
  b.href = img.getAttribute("src").replace("img/firefox.svg", "#start");
  b.setAttribute("data-goatcounter-click", b.getAttribute("data-goatcounter-click").replace("add-to-chrome", "add-to-firefox"));
  b.setAttribute("data-goatcounter-title", "Add to Firefox (guide nav)");
})();
