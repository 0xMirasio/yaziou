// Uniquement les notifications : pas de cache hors ligne.
// Une nouvelle version remplace l'ancienne sans attendre la fermeture de l'app.
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', event => event.waitUntil(self.clients.claim()));

// Signale au serveur que l'appareil a reçu la notification (diagnostic).
async function acknowledge(error) {
  const subscription = await self.registration.pushManager.getSubscription();
  await fetch('/api/push/ack', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', 'X-Requested-With': 'yaziou' },
    body: JSON.stringify({ endpoint: subscription?.endpoint, error }),
  });
}

async function show(event) {
  let failure = null;
  try {
    const data = event.data?.json() || {};
    const options = { body: data.body, icon: '/icons/icon-192.png' };
    if (data.tag) options.tag = data.tag;
    await self.registration.showNotification(data.title || 'Yaziou', options);
  } catch (error) {
    failure = String(error);
  }
  await acknowledge(failure).catch(() => {});
}

self.addEventListener('push', event => event.waitUntil(show(event)));

self.addEventListener('notificationclick', event => {
  event.notification.close();
  event.waitUntil(clients.matchAll({ type: 'window', includeUncontrolled: true })
    .then(windows => windows.length ? windows[0].focus() : clients.openWindow('/')));
});
