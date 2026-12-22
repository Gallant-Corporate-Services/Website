/* Written by tools/build.py. Network first, saved copy when there is no connection. */
var CACHE = 'gallant-25f85cee57';
var FILES = ["/", "/services/", "/divisions/", "/group/", "/contact/", "/assets/css/site.min.css?v=c11157045e", "/assets/js/site.js?v=034cb94f58", "/assets/js/gx.js?v=c045596fb5", "/assets/fonts/inter-var.woff2", "/assets/brand-lion.png"];
self.addEventListener('install', function (e) {
  e.waitUntil(caches.open(CACHE).then(function (c) { return c.addAll(FILES); }).then(function () { return self.skipWaiting(); }));
});
self.addEventListener('activate', function (e) {
  e.waitUntil(caches.keys().then(function (ks) { return Promise.all(ks.filter(function (k) { return k !== CACHE; }).map(function (k) { return caches.delete(k); })); }).then(function () { return self.clients.claim(); }));
});
self.addEventListener('fetch', function (e) {
  var r = e.request;
  if (r.method !== 'GET' || new URL(r.url).origin !== location.origin) return;
  e.respondWith(fetch(r).then(function (res) {
    if (res.ok) { var copy = res.clone(); e.waitUntil(caches.open(CACHE).then(function (c) { return c.put(r, copy); })); }
    return res;
  }).catch(function () {
    return caches.match(r, { ignoreSearch: r.mode === 'navigate' }).then(function (m) { return m || (r.mode === 'navigate' ? caches.match('/') : Response.error()); });
  }));
});
