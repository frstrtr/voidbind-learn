/* Google Analytics, only after the visitor accepts.
   Until the visitor clicks Accept, gtag.js is not loaded and no analytics
   cookie is set (Google Consent Mode v2, analytics_storage 'denied' by
   default). The choice is kept in localStorage under "vb-consent"
   ("granted" or "denied"); "Cookie settings" in the footer shows the
   banner again. Decline after Accept removes the _ga cookies and, if
   gtag.js was loaded on this page, reloads it without the tag. */
(function () {
  /* The root language chooser redirects at once: no tag and no banner there;
     the page it sends the visitor to applies the stored choice. */
  if (document.documentElement.getAttribute('data-chooser') === '1') return;
  var KEY = 'vb-consent', GA_ID = 'G-W4VZL21XV7';
  function get() { try { return window.localStorage.getItem(KEY); } catch (e) { return null; } }
  function set(v) { try { window.localStorage.setItem(KEY, v); } catch (e) { /* storage blocked */ } }

  window.dataLayer = window.dataLayer || [];
  function gtag() { window.dataLayer.push(arguments); }
  gtag('consent', 'default', {
    analytics_storage: 'denied', ad_storage: 'denied',
    ad_user_data: 'denied', ad_personalization: 'denied'
  });

  var loaded = false;
  function load() {
    gtag('consent', 'update', { analytics_storage: 'granted' });
    if (loaded) return;
    loaded = true;
    gtag('js', new Date());
    gtag('config', GA_ID);
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA_ID;
    document.head.appendChild(s);
  }
  function dropCookies() {
    var host = window.location.hostname, parts = host.split('.');
    var domains = ['', host, '.' + host];
    if (parts.length > 2) domains.push('.' + parts.slice(-2).join('.'));
    document.cookie.split(';').forEach(function (c) {
      var name = c.split('=')[0].trim();
      if (name.indexOf('_ga') !== 0) return;
      domains.forEach(function (d) {
        document.cookie = name + '=; Max-Age=0; path=/' + (d ? '; domain=' + d : '');
      });
    });
  }
  function banner(on) {
    var b = document.getElementById('consent');
    if (b) b.hidden = !on;
  }
  function choose(v) {
    set(v);
    banner(false);
    if (v === 'granted') {
      load();
    } else {
      gtag('consent', 'update', { analytics_storage: 'denied' });
      dropCookies();
      if (loaded) window.location.reload();  /* stop the loaded gtag.js now */
    }
  }

  document.addEventListener('click', function (ev) {
    var t = ev.target;
    var btn = t && t.closest ? t.closest('[data-consent]') : null;
    if (btn) { choose(btn.getAttribute('data-consent')); return; }
    if (t && t.id === 'consent-open') { ev.preventDefault(); banner(true); }
  });

  function init() {
    var link = document.getElementById('consent-open');
    if (link) link.hidden = false;
    var v = get();
    if (v === 'granted') load();
    else if (v !== 'denied') banner(true);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
