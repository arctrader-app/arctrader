// Anonymous, cookie-free visit counter (GoatCounter, https://www.goatcounter.com).
// No cookies, no IP addresses stored, nothing that identifies a visitor.
//
// SETTING: put the GoatCounter site code here, the part before ".goatcounter.com".
// Example: if your dashboard is https://arctrader.goatcounter.com, write "arctrader".
// Leave it empty ("") to switch counting off completely.
var GOATCOUNTER_CODE = "arctrader";

(function () {
  var code = (GOATCOUNTER_CODE || "").trim();
  if (!code) return;
  var s = document.createElement("script");
  s.async = true;
  s.src = "https://gc.zgo.at/count.js";
  s.setAttribute("data-goatcounter", "https://" + code + ".goatcounter.com/count");
  document.head.appendChild(s);
})();
