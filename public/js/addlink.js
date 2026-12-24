// Page ouverte depuis le lien donné par une IA qui ne peut pas envoyer de requête elle-même.
// Tout est dans le fragment (jamais transmis au serveur) ; rien n'est enregistré sans appui sur « Ajouter ».
import { MEALS, api, el, fmt, html, onAction } from './core.js';
import { setLang, t } from './i18n.js';

const root = document.getElementById('app');

function parse() {
  const params = new URLSearchParams(location.hash.slice(1));
  const items = params.getAll('i').map(line => {
    const [name, ...values] = line.split('~');
    const [grams, kcal, protein, carbs, fat] = values.map(v => Number(v.replace(',', '.')));
    return { name, grams, kcal_100g: kcal, protein_100g: protein, carbs_100g: carbs, fat_100g: fat };
  });
  const body = { name: params.get('n') || '', items };
  if (params.get('r')) body.meal = params.get('r');
  return { token: params.get('t'), body };
}

function draw() {
  const { token, body } = parse();
  const valid = token && body.items.length && body.items.every(i => i.grams > 0 && i.kcal_100g >= 0);
  const kcal = item => item.kcal_100g * item.grams / 100;
  const node = el(valid ? html`<div class="page"><h3>${body.name}</h3>
      <p class="muted">${body.meal && MEALS[body.meal] ? t(MEALS[body.meal].name) : t('Repas choisi selon l’heure')}</p>
      <ul class="foods">${body.items.map(i => html`<li><button><span><strong>${i.name}</strong><small>${fmt(i.grams)} g</small></span><b class="kcal">${fmt(kcal(i))} kcal</b></button></li>`)}</ul>
      <p class="total center-text">${fmt(body.items.reduce((sum, i) => sum + kcal(i), 0))} kcal</p>
      <p class="form-error" role="alert"></p>
      <button class="primary" data-action="add">${t('Ajouter à Yaziou')}</button></div>`
    : html`<div class="page"><p class="center-text">${t('Lien incomplet : demandez à l’IA de le régénérer.')}</p></div>`);
  onAction(node, { add: async button => {
    button.disabled = true;
    try {
      const { message } = await api('POST', '/ai/meal', body, { Authorization: `Bearer ${token}` });
      history.replaceState(null, '', location.pathname); // le jeton ne reste pas dans la barre d'adresse
      node.innerHTML = String(html`<p class="total center-text">✅ ${message}</p><p class="muted center-text">${t('Ouvrez Yaziou pour le voir ou le modifier.')}</p>`);
    } catch (error) {
      node.querySelector('.form-error').textContent = error.message;
      button.disabled = false;
    }
  } });
  root.replaceChildren(node);
}

setLang(localStorage.getItem('yaziou.lang') || (navigator.language.startsWith('fr') ? 'fr' : 'en'));
addEventListener('hashchange', draw);
draw();
