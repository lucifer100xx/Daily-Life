'use strict';

const CACHE = 'dailytrack-v8-20261228-watercolor-2';
const FILES = [
  './index.html', './manifest.webmanifest', './assets/icon-192.png', './assets/icon-512.png',
  './assets/themes.css', './assets/reference.css', './assets/art-original.webp', './assets/art-morning.webp', './assets/art-monsoon.webp', './assets/Nunito-Regular.woff', './assets/paper.svg', './assets/heritage-hills.svg', './assets/garden.svg', './assets/monsoon.svg', './assets/sprig.svg', './assets/avatar.webp',
  './assets/PlayfairDisplay-Bold.woff', './assets/Caveat-Bold.woff',
];
const essential = new Set(FILES.map(path => new URL(path, self.registration.scope).href));
const appUrl = new URL('./index.html', self.registration.scope).href;
const rootUrl = new URL('./', self.registration.scope).href;

self.addEventListener('install', event => {
  event.waitUntil(caches.open(CACHE).then(cache => cache.addAll(FILES)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', event => {
  event.waitUntil(caches.keys().then(keys => Promise.all(
    keys.filter(key => key.startsWith('dailytrack-v8-') && key !== CACHE).map(key => caches.delete(key))
  )).then(() => self.clients.claim()));
});
self.addEventListener('fetch', event => {
  const {request} = event;
  if (request.method !== 'GET' || request.headers.has('authorization') || request.headers.has('apikey')) return;
  const url = new URL(request.url);
  if (url.origin !== self.location.origin) return;
  if (request.mode === 'navigate' && [rootUrl, appUrl].includes(url.origin + url.pathname)) {
    event.respondWith((async () => {
      const response = await fetch(request).catch(() => null);
      if (response && response.status < 500) return response;
      return (await caches.open(CACHE)).match(appUrl).then(cached => cached || response || Response.error());
    })());
  } else if (essential.has(url.href)) {
    event.respondWith(caches.open(CACHE).then(cache => cache.match(request)).then(hit => hit || fetch(request)));
  }
});
self.addEventListener('notificationclick', event => {
  event.notification.close();
  event.waitUntil(self.clients.matchAll({type:'window', includeUncontrolled:true}).then(clients => {
    const existing = clients.find(client => client.url.startsWith(self.registration.scope));
    return existing ? existing.focus() : self.clients.openWindow(appUrl);
  }));
});


