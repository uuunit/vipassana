self.addEventListener('install', function(e) {
  e.waitUntil(caches.open('vipassana-v1').then(function(c) {
    return c.addAll(['/vipassana/', '/vipassana/index.html', '/vipassana/manifest.json']);
  }));
});
self.addEventListener('fetch', function(e) {
  e.respondWith(caches.match(e.request).then(function(r) {
    return r || fetch(e.request).then(function(res) {
      if (e.request.url.indexOf('/vipassana/') >= 0) {
        var c = caches.open('vipassana-v1');
        c.then(function(cache) { cache.put(e.request, res.clone()); });
      }
      return res;
    });
  }));
});