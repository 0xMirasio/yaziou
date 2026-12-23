// Uniquement les notifications : pas de cache hors ligne.
self.addEventListener('push', event => {
  const data = event.data?.json() || {};
  event.waitUntil(self.registration.showNotification(data.title || 'Yaziou', {
    body: data.body, tag: data.tag, icon: '/icons/icon-192.png',
  }));
});

self.addEventListener('notificationclick', event => {
  event.notification.close();
  event.waitUntil(clients.matchAll({ type: 'window', includeUncontrolled: true })
    .then(windows => windows.length ? windows[0].focus() : clients.openWindow('/')));
});
