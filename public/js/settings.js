import { VERSION, api, el, guard, html, onAction, toast, today } from './core.js';
import { lang, setLang, t } from './i18n.js';
import { notificationSection } from './notifications.js';
import { garminSection } from './garmin.js';

async function download() {
  const data = await api('GET', '/export');
  const name = `yaziou-${today()}.json`;
  const file = new File([JSON.stringify(data, null, 2)], name, { type: 'application/json' });
  // Sur iPhone, l'app installée ne sait pas télécharger : on passe par la feuille de partage.
  if (/iP(hone|ad|od)/.test(navigator.userAgent) && navigator.canShare?.({ files: [file] })) {
    await navigator.share({ files: [file] }).catch(error => { if (error.name !== 'AbortError') throw error; });
    return;
  }
  const url = URL.createObjectURL(file);
  const link = el(html`<a href="${url}" download="${name}"></a>`);
  document.body.append(link);
  link.click();
  link.remove();
  setTimeout(() => URL.revokeObjectURL(url), 10000);
}

export function loadSettings(root, redraw) {
  const view = el(html`<div>
    <header class="top"><div><h1>${t('Paramètres')}</h1><span class="version">v${VERSION}</span></div></header>

    <div class="title"><h2>${t('Langue')}</h2></div>
    <section class="card settings"><div class="segmented">
      ${[['fr', 'Français'], ['en', 'English']].map(([v, name]) => html`<button data-action="lang" data-v="${v}" class="${lang === v ? 'on' : ''}">${name}</button>`)}
    </div></section>

    <div class="title"><h2>${t('Mes données')}</h2></div>
    <section class="card settings">
      <p>${t('Profil, historique du poids et journal alimentaire dans un fichier JSON.')}</p>
      <button class="primary" data-action="export">${t('Exporter le profil (JSON)')}</button>
      <button class="primary ghost" data-action="import">${t('Importer un profil (JSON)')}</button>
      <input type="file" accept="application/json,.json" hidden>
    </section>
    <p class="muted center-text sources">${t('Données nutritionnelles : table Ciqual 2025 (Anses) et Open Food Facts (ODbL).')}</p>
  </div>`);
  const input = view.querySelector('input[type=file]');
  onAction(view, {
    lang: guard(async button => {
      await api('PUT', '/lang', { lang: button.dataset.v });
      setLang(button.dataset.v);
      redraw();
    }),
    export: guard(download),
    import: () => input.click(),
  });
  input.addEventListener('change', guard(async () => {
    const file = input.files[0];
    input.value = '';
    if (!file || !confirm(t('Importer ce fichier remplacera toutes vos données actuelles. Continuer ?'))) return;
    let data;
    try { data = JSON.parse(await file.text()); } catch { throw new Error(t('Fichier JSON illisible.')); }
    const result = await api('POST', '/import', data);
    toast(t('Import terminé : {entries} aliments, {weights} pesées.', result));
  }));
  root.replaceChildren(view);
  const slot = el('<div></div>'), first = view.querySelector('.title');
  first.before(slot);
  guard(async () => slot.before(await notificationSection()))();
  guard(async () => slot.replaceWith(await garminSection()))();
}
