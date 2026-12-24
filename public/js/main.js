import { api, closeAll, el, guard, html, icons, onAction, today } from './core.js';
import { setLang, t } from './i18n.js';
import { loadSettings } from './settings.js';
import { loadAi } from './ai.js';
import { loadWidget } from './widget.js';
import { showAuth, showSetup } from './account.js';
import { loadHome, refresh, state } from './home.js';
import { loadProfile } from './profile.js';

const root = document.getElementById('app');
let tab = 'home';

async function start() {
  const me = await api('GET', `/me?today=${today()}`);
  if (!me.user) return logout();
  setLang(me.lang);
  if (!me.profile) return showSetup(root, null, start);
  showMain(me.user);
}

function logout() {
  closeAll();
  Object.assign(state, { date: today(), followToday: true, day: null });
  tab = 'home';
  showAuth(root, start);
}

function showMain(username) {
  const shell = el(html`<div class="shell"><main></main>
    <nav class="tabbar">
      <button data-action="tab" data-v="home">${icons.home}<span>Home</span></button>
      <button data-action="tab" data-v="profile">${icons.user}<span>${t('Profil')}</span></button>
      <button data-action="tab" data-v="settings">${icons.settings}<span>${t('Paramètres')}</span></button>
      <button data-action="tab" data-v="ai">${icons.ai}<span>${t('IA')}</span></button>
      <button data-action="tab" data-v="widget">${icons.widget}<span>${t('Widget')}</span></button>
    </nav></div>`);
  const open = guard(async () => {
    shell.querySelectorAll('nav button').forEach(b => b.classList.toggle('on', b.dataset.v === tab));
    const page = el('<div></div>');
    shell.querySelector('main').replaceChildren(page);
    window.scrollTo(0, 0);
    if (tab === 'home') await loadHome(page);
    else if (tab === 'profile') await loadProfile(page, username, logout);
    else if (tab === 'ai') await loadAi(page);
    else if (tab === 'widget') await loadWidget(page);
    else loadSettings(page, () => showMain(username));
  });
  onAction(shell, { tab: button => { tab = button.dataset.v; open(); } });
  root.replaceChildren(shell);
  open();
}

addEventListener('yaziou:logout', () => { if (root.querySelector('.shell, .setup')) logout(); });
// Retour sur l'application (par exemple le lendemain) : recharger la journée.
document.addEventListener('visibilitychange', guard(async () => {
  if (document.visibilityState === 'visible' && tab === 'home' && root.querySelector('.shell')) await refresh();
}));

guard(start)();
