import { api, el, guard, html, onAction, toast } from './core.js';
import { t } from './i18n.js';

const supported = 'serviceWorker' in navigator && 'PushManager' in window && 'Notification' in window;
const registration = async () => {
  await navigator.serviceWorker.register('/sw.js');
  return navigator.serviceWorker.ready;
};
const bytes = text => Uint8Array.from(atob(text.replace(/-/g, '+').replace(/_/g, '/')), c => c.charCodeAt(0));

async function currentSubscription() {
  return supported ? (await registration()).pushManager.getSubscription() : null;
}

// À la déconnexion : cet appareil ne doit plus recevoir les rappels du compte.
export async function forgetPush() {
  try {
    const subscription = await currentSubscription();
    if (!subscription) return;
    await api('DELETE', '/push', { endpoint: subscription.endpoint });
    await subscription.unsubscribe();
  } catch (error) {
    console.error(error);
  }
}

const toggle = (action, label, on) => html`<button class="switch-row" role="switch" aria-checked="${on}" data-action="${action}">
  <span>${label}</span><i></i></button>`;

export async function notificationSection() {
  const node = el(html`<div><div class="title"><h2>${t('Notifications')}</h2></div><section class="card settings"></section></div>`);
  const card = node.querySelector('section');
  let debug = localStorage.getItem('yaziou.debug') === '1';
  let key, subscription, prefs = { subscribed: false, noon: false, evening: false };

  const draw = () => {
    const active = prefs.subscribed && Notification.permission === 'granted';
    card.innerHTML = String(html`
      ${!supported ? html`<p>${t('Sur iPhone (iOS 16.4 ou plus), ajoutez d’abord Yaziou à l’écran d’accueil puis ouvrez-le depuis son icône.')}</p>`
        : !active ? html`<p>${t('Recevez un rappel pour ajouter vos repas.')}</p><button class="primary" data-action="enable">${t('Activer les notifications')}</button>`
        : html`${toggle('noon', t('Rappel du midi (13h)'), prefs.noon)}${toggle('evening', t('Rappel du soir (20h)'), prefs.evening)}`}
      ${toggle('debug', t('Mode debug'), debug)}
      ${debug ? html`<button class="primary ghost" data-action="test" ${active ? '' : 'disabled'}>Notif Test</button>` : ''}`);
  };

  const save = async (noon, evening) => {
    const { endpoint, keys } = subscription.toJSON();
    prefs = await api('PUT', '/push', { subscription: { endpoint, keys }, noon, evening,
      timezone: Intl.DateTimeFormat().resolvedOptions().timeZone });
  };

  onAction(card, {
    // La demande d'autorisation doit partir directement de l'appui (exigence d'iOS).
    enable: guard(async () => {
      if (await Notification.requestPermission() !== 'granted') {
        throw new Error(t('Notifications refusées : autorisez-les dans les réglages du téléphone.'));
      }
      const manager = (await registration()).pushManager;
      await (await manager.getSubscription())?.unsubscribe();
      subscription = await manager.subscribe({ userVisibleOnly: true, applicationServerKey: bytes(key) });
      await save(prefs.noon, prefs.evening);
      draw();
      toast(t('Notifications activées'));
    }),
    noon: guard(async () => { await save(!prefs.noon, prefs.evening); draw(); }),
    evening: guard(async () => { await save(prefs.noon, !prefs.evening); draw(); }),
    debug: () => { debug = !debug; localStorage.setItem('yaziou.debug', debug ? '1' : '0'); draw(); },
    test: guard(async button => {
      button.disabled = true;
      try {
        await api('POST', '/push/test', { endpoint: subscription.endpoint });
        toast(t('Notification envoyée'));
      } finally {
        button.disabled = false;
      }
    }),
  });

  if (supported) {
    subscription = await currentSubscription();
    const data = await api('GET', `/push?endpoint=${encodeURIComponent(subscription?.endpoint || '')}`);
    key = data.key;
    prefs = data;
    draw();
  } else draw();
  return node;
}
