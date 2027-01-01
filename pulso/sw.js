const C = 'pulso-v2';
const BASE = ['./', 'entregas.json', 'logo.png', 'icono-192.png', 'manifest.webmanifest',
  'krub-latin-400-normal.woff2', 'krub-latin-600-normal.woff2', 'krub-latin-700-normal.woff2'];
self.addEventListener('install', e => e.waitUntil(caches.open(C).then(c => c.addAll(BASE)).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(
  caches.keys().then(k => Promise.all(k.filter(n => n.startsWith('pulso-') && n !== C).map(n => caches.delete(n)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  const r = e.request, u = new URL(r.url);
  if (r.method !== 'GET' || u.origin !== location.origin) return;
  e.respondWith(fetch(r).then(x => { if (x.ok) { const y = x.clone(); caches.open(C).then(c => c.put(r, y)); } return x; })
    .catch(() => caches.match(r, { ignoreSearch: true })));
});
/* Avisos push: listos para cuando se conecte un servicio de envío (OneSignal u otro).
   Sin servicio conectado no se recibe nada. */
self.addEventListener('push', e => {
  let d = {}; try { d = e.data ? e.data.json() : {}; } catch (_) { d = { body: e.data ? e.data.text() : '' }; }
  e.waitUntil(self.registration.showNotification(d.title || 'El pulso del seguro', {
    body: d.body || 'Ya está la entrega de esta semana: seis noticias del seguro en el mundo.',
    icon: 'icono-192.png', badge: 'icono-192.png', data: { url: d.url || '/pulso/?utm_source=app_pulso&utm_medium=push' } }));
});
self.addEventListener('notificationclick', e => {
  e.notification.close();
  const url = (e.notification.data && e.notification.data.url) || '/pulso/';
  e.waitUntil(self.clients.matchAll({ type: 'window', includeUncontained: true }).then(l => {
    const w = l.find(c => c.url.includes('/pulso/')); return w ? w.focus() : self.clients.openWindow(url); }));
});
