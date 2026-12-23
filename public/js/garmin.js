import { api, el, fmt, guard, html, onAction, toast, today } from './core.js';
import { locale, t } from './i18n.js';

const KEY_PAGE = 'https://connect.garmin.com/app/settings/personalApiToken';

export async function garminSection() {
  const node = el(html`<div><div class="title"><h2>Garmin Connect</h2></div><section class="card settings"></section></div>`);
  const card = node.querySelector('section');
  let state = await api('GET', `/garmin?today=${today()}`);

  const draw = () => {
    const time = state.synced_at && new Date(state.synced_at * 1000).toLocaleTimeString(locale, { hour: '2-digit', minute: '2-digit' });
    card.innerHTML = String(state.linked ? html`
      <p><b>✅ ${t('Garmin connecté')}</b></p>
      <p>${state.today === null ? t('Pas encore synchronisé.') : t('Calories actives aujourd’hui : {kcal}', { kcal: fmt(state.today) })}
        ${time ? html`<br>${t('Dernière synchro à {time}', { time })}` : ''}</p>
      ${state.error ? html`<p class="error">${t(state.error)}</p>` : ''}
      <button class="primary" data-action="sync">${t('Synchroniser maintenant')}</button>
      <button class="link danger" data-action="unlink">${t('Déconnecter Garmin')}</button>` : html`
      <p>${t('Connectez votre compte pour ajouter vos calories d’activité à l’objectif du jour.')}</p>
      <a class="link" href="${KEY_PAGE}" target="_blank" rel="noopener noreferrer">${t('Créer une clé sur Garmin Connect')} ↗</a>
      <input type="password" placeholder="${t('Clé API personnelle')}" autocomplete="off" autocapitalize="none" spellcheck="false">
      <button class="primary" data-action="link">${t('Connecter')}</button>`);
  };
  const reload = async () => { state = await api('GET', `/garmin?today=${today()}`); draw(); };
  const sync = async () => {
    try {
      const { kcal } = await api('POST', '/garmin/sync', { date: today(), today: today(), force: true });
      toast(t('Synchronisé : {kcal} kcal actives', { kcal: fmt(kcal) }));
    } finally {
      await reload();
    }
  };
  const busy = (button, task) => guard(async () => {
    button.disabled = true;
    try { await task(); } finally { button.disabled = false; }
  })();

  onAction(card, {
    link: button => busy(button, async () => {
      state = await api('PUT', '/garmin', { key: card.querySelector('input').value, today: today() });
      draw();
      await sync();
    }),
    sync: button => busy(button, sync),
    unlink: button => busy(button, async () => {
      state = await api('DELETE', '/garmin', { today: today() });
      draw();
    }),
  });
  draw();
  return node;
}
