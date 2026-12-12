// Anonymous, cookie-free visit counter (GoatCounter, https://www.goatcounter.com).
// No cookies, no IP addresses stored, nothing that identifies a visitor.
//
// SETTING: put the GoatCounter site code here, the part before ".goatcounter.com".
// Example: if your dashboard is https://arctrader.goatcounter.com, write "arctrader".
// Leave it empty ("") to switch counting off completely.
var GOATCOUNTER_CODE = "arctrader";

// Not counting yourself: open https://arctrader.app/#toggle-goatcounter once in each browser you use.
// It flips a switch saved in that browser only (localStorage "skipgc", GoatCounter's own name for it);
// open the same link again to be counted again. Nothing about other visitors changes.
(function () {
  var code = (GOATCOUNTER_CODE || "").trim();
  if (!code) return;
  try {
    if (location.hash === "#toggle-goatcounter") {
      var off = localStorage.getItem("skipgc") === "t";
      if (off) localStorage.removeItem("skipgc"); else localStorage.setItem("skipgc", "t");
      history.replaceState(null, "", location.pathname + location.search);
      alert(off ? "ArcTrader: this browser is counted again." : "ArcTrader: visits from this browser are no longer counted.");
    }
    if (localStorage.getItem("skipgc") === "t") return; // don't even load the counter
  } catch (e) { /* storage blocked: count as usual */ }
  var s = document.createElement("script");
  s.async = true;
  s.src = "https://gc.zgo.at/count.js";
  s.setAttribute("data-goatcounter", "https://" + code + ".goatcounter.com/count");
  document.head.appendChild(s);
})();
