// Onglet IA : gérer le jeton et copier le prompt à donner à une IA.
import { api, el, guard, html, onAction, toast } from './core.js';
import { lang, t } from './i18n.js';

const zone = () => Intl.DateTimeFormat().resolvedOptions().timeZone;

// Volontairement sans aucune information sur la personne : seuls l'adresse et le jeton.
function prompt(token) {
  const url = location.origin;
  return lang === 'en' ? `You manage my food log through an HTTP API.

When I send you a photo (or description) of a dish:
1. Identify each food, estimate the quantity in grams, and estimate per 100 g: kcal, protein, carbs, fat.
2. Do not ask for confirmation; if I give details (weight, recipe, meal), use them.
3. Send it with an HTTP POST request.

Eaten dish, added to today's log (and to my custom dishes):
POST ${url}/api/ai/meal
Custom dish or recipe to save only, not eaten now (when I ask to create or save it):
POST ${url}/api/ai/dish

Headers for both:
Authorization: Bearer ${token}
Content-Type: application/json

Body for both:
{"name":"Chicken and rice","icon":"🍗","items":[{"name":"Chicken breast","grams":150,"kcal_100g":165,"protein_100g":31,"carbs_100g":0,"fat_100g":3.6}]}
For /api/ai/meal only, add "meal":"breakfast", "lunch" or "dinner" only if I name the meal; otherwise the app picks it from the time of day.

4. The HTTP POST is the only way. If you cannot send it, or if the reply does not contain "ok":true, say that it failed and why. Never claim it was added, and do not offer a link or any other method.
5. On success, give a short summary: foods, grams, total kcal, and remind me these are estimates.`
  : `Tu gères mon journal alimentaire au moyen d'une API HTTP.

Quand je t'envoie la photo (ou la description) d'un plat :
1. Identifie chaque aliment, estime la quantité en grammes, et estime pour 100 g : kcal, protéines, glucides, lipides.
2. Ne demande pas de confirmation ; si je donne des précisions (poids, recette, repas), utilise-les.
3. Envoie-le par une requête HTTP POST.

Plat mangé, ajouté au journal du jour (et à mes plats custom) :
POST ${url}/api/ai/meal
Plat custom ou recette à enregistrer seulement, pas mangé maintenant (quand je demande de le créer ou de l'enregistrer) :
POST ${url}/api/ai/dish

En-têtes pour les deux :
Authorization: Bearer ${token}
Content-Type: application/json

Corps pour les deux :
{"name":"Poulet riz","icon":"🍗","items":[{"name":"Blanc de poulet","grams":150,"kcal_100g":165,"protein_100g":31,"carbs_100g":0,"fat_100g":3.6}]}
Pour /api/ai/meal seulement, ajoute "meal":"breakfast" (petit déjeuner), "lunch" ou "dinner" seulement si je précise le repas ; sinon l'application le choisit selon l'heure.

4. La requête HTTP POST est le seul moyen. Si tu ne peux pas l'envoyer, ou si la réponse ne contient pas "ok":true, dis que c'est un échec et pourquoi. Ne prétends jamais que c'est ajouté, et ne propose ni lien ni autre méthode.
5. En cas de succès, donne un court résumé : aliments, grammes, total en kcal, et rappelle que ce sont des estimations.`;
}

export async function copy(text, field) {
  try {
    await navigator.clipboard.writeText(text);
  } catch {
    field.select(); // presse-papiers refusé : ancienne méthode
    if (!document.execCommand('copy')) throw new Error(t('Copie impossible : sélectionnez le texte à la main.'));
  }
  toast(t('Copié'));
}

export function loadAi(root) {
  return guard(async () => {
    let { token } = await api('GET', `/ai?timezone=${encodeURIComponent(zone())}`);
    const view = el(html`<div><header class="top"><h1>${t('IA')}</h1></header><section class="card settings"></section></div>`);
    const card = view.querySelector('section');
    const draw = () => {
      card.innerHTML = String(token ? html`
        <p>${t('Copiez ce prompt dans une IA, puis envoyez-lui la photo de votre plat.')}</p>
        <textarea readonly rows="10">${prompt(token)}</textarea>
        <button class="primary" data-action="copy">${t('Copier le prompt')}</button>
        <p class="muted">${t('Le prompt contient votre jeton : il permet d’ajouter des plats à votre compte, et rien d’autre. Ne le partagez pas.')}</p>
        <button class="link" data-action="create">${t('Changer de jeton')}</button>
        <button class="link danger" data-action="revoke">${t('Supprimer le jeton')}</button>` : html`
        <p>${t('Une IA peut analyser la photo de votre plat et l’ajouter à votre journal.')}</p>
        <button class="primary" data-action="create">${t('Créer mon jeton')}</button>`);
    };
    onAction(card, {
      create: guard(async () => {
        if (token && !confirm(t('L’ancien jeton ne fonctionnera plus. Continuer ?'))) return;
        ({ token } = await api('POST', '/ai', { timezone: zone() }));
        draw();
      }),
      revoke: guard(async () => {
        if (!confirm(t('Supprimer le jeton ? L’IA ne pourra plus ajouter de plats.'))) return;
        ({ token } = await api('DELETE', '/ai', {}));
        draw();
      }),
      copy: guard(() => copy(prompt(token), card.querySelector('textarea'))),
    });
    draw();
    root.replaceChildren(view);
  })();
}
