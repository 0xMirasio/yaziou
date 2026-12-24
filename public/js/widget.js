// Onglet Widget : générer le script Scriptable du compte.
import { api, el, guard, html, onAction } from './core.js';
import { lang, t } from './i18n.js';
import { copy } from './ai.js';
import { widgetScript } from './widget-script.js';

export function loadWidget(root) {
  return guard(async () => {
    let { token } = await api('GET', '/widget-token');
    const view = el(html`<div><header class="top"><h1>${t('Widget')}</h1></header><section class="card settings"></section></div>`);
    const card = view.querySelector('section');
    const script = () => widgetScript({ url: location.origin, token, lang });
    const draw = () => {
      card.innerHTML = String(token ? html`
        <ol>
          <li>${t('Installez l’app gratuite Scriptable.')} <a class="link" href="https://apps.apple.com/app/scriptable/id1405459188" target="_blank" rel="noopener noreferrer">App Store ↗</a></li>
          <li>${t('Copiez le script, puis dans Scriptable appuyez sur + et collez-le.')}</li>
          <li>${t('Sur l’écran d’accueil, ajoutez un widget Scriptable de taille moyenne, puis choisissez ce script.')}</li>
        </ol>
        <textarea readonly rows="8">${script()}</textarea>
        <button class="primary" data-action="copy">${t('Copier le script')}</button>
        <p class="muted">${t('Le script contient un jeton en lecture seule : il affiche le résumé du jour, et rien d’autre.')}</p>
        <button class="link danger" data-action="revoke">${t('Désactiver le widget')}</button>` : html`
        <p>${t('Affichez le résumé du jour sur l’écran d’accueil de votre iPhone.')}</p>
        <button class="primary" data-action="create">${t('Générer le script')}</button>`);
    };
    onAction(card, {
      create: guard(async () => { ({ token } = await api('POST', '/widget-token', {})); draw(); }),
      revoke: guard(async () => {
        if (!confirm(t('Désactiver le widget ? Le script actuel ne fonctionnera plus.'))) return;
        ({ token } = await api('DELETE', '/widget-token', {}));
        draw();
      }),
      copy: guard(() => copy(script(), card.querySelector('textarea'))),
    });
    draw();
    root.replaceChildren(view);
  })();
}
