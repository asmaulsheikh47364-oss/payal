/* Ads for payalapp.in (Google AdSense). Does nothing until PAYAL.adsensePub is filled in assets/config.js.
   Ads show only on the home page and the help page, never on login, account, plan or payment pages. */
(function () {
  var P = window.PAYAL || {};
  var pub = (P.adsensePub || "").trim();
  if (!/^ca-pub-\d{10,20}$/.test(pub)) return;
  var wraps = document.querySelectorAll(".adwrap[data-ad-slot-name]");
  var used = [];
  wraps.forEach(function (w) {
    var id = (P.adSlots || {})[w.getAttribute("data-ad-slot-name")];
    if (!id) return;
    var ins = document.createElement("ins");
    ins.className = "adsbygoogle";
    ins.style.display = "block";
    ins.setAttribute("data-ad-client", pub);
    ins.setAttribute("data-ad-slot", id);
    ins.setAttribute("data-ad-format", "auto");
    ins.setAttribute("data-full-width-responsive", "true");
    w.querySelector(".adbox").appendChild(ins);
    w.hidden = false;
    used.push(ins);
  });
  if (!used.length) return;
  var have = document.querySelector('script[src*="adsbygoogle.js"]');
  if (have) { used.forEach(function () { try { (window.adsbygoogle = window.adsbygoogle || []).push({}); } catch (e) {} }); return; }
  var s = document.createElement("script");
  s.async = true;
  s.crossOrigin = "anonymous";
  s.src = "https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=" + encodeURIComponent(pub);
  s.onload = function () {
    used.forEach(function () { try { (window.adsbygoogle = window.adsbygoogle || []).push({}); } catch (e) {} });
  };
  document.head.appendChild(s);
})();
