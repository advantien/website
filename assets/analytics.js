// Google Analytics 4 — loaded by every page (main site and landing pages).
// Set the measurement ID from GA → Admin → Data streams → advantien.com. Empty = analytics off.
(function () {
  var GA_ID = 'G-KMW84SECM5';
  if (!GA_ID) return;
  // Don't count local previews or Netlify deploy previews.
  if (!/(^|\.)advantien\.com$/.test(location.hostname)) return;
  var s = document.createElement('script');
  s.async = true;
  s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA_ID;
  document.head.appendChild(s);
  window.dataLayer = window.dataLayer || [];
  window.gtag = function () { dataLayer.push(arguments); };
  gtag('js', new Date());
  gtag('config', GA_ID);
})();
