// Onglet IA : gérer le jeton et copier le prompt à donner à une IA.
import { api, el, guard, html, onAction, toast } from './core.js';
import { lang, t } from './i18n.js';

const zone = () => Intl.DateTimeFormat().resolvedOptions().timeZone;

// Volontairement sans aucune information sur la personne : seuls l'adresse et le jeton.
function prompt(token) {
  const url = location.origin;
  return lang === 'en' ? `You add my meals to my food log. When I send you a photo of a dish:
1. Identify each food, estimate the eaten quantity in grams, and estimate per 100 g: kcal, protein, carbs, fat.
2. Do not ask for confirmation; if I give details (weight, recipe, meal), use them.
3. Send the dish:
POST ${url}/api/ai/meal
Authorization: Bearer ${token}
Content-Type: application/json
{"name":"Chicken and rice","icon":"🍗","items":[{"name":"Chicken breast","grams":150,"kcal_100g":165,"protein_100g":31,"carbs_100g":0,"fat_100g":3.6}]}
Add "meal":"breakfast", "lunch" or "dinner" only if I name the meal; otherwise the app picks it from the time of day.
4. If you cannot make HTTP POST requests, never pretend you did. Give me this clickable Markdown link instead, one "i=" per food (name~grams~kcal~protein~carbs~fat, per 100 g), spaces written as +, no & ~ ( ) in names:
[Add to Yaziou](${url}/add.html#t=${token}&n=Chicken+and+rice&i=Chicken+breast~150~165~31~0~3.6&i=White+rice~200~130~2.7~28~0.3)
Add &r=breakfast, lunch or dinner only if I name the meal.
5. Finish with a short summary: foods, grams, total kcal, and remind me these are estimates.`
  : `Tu ajoutes mes repas à mon journal alimentaire. Quand je t'envoie la photo d'un plat :
1. Identifie chaque aliment, estime la quantité mangée en grammes, et estime pour 100 g : kcal, protéines, glucides, lipides.
2. Ne demande pas de confirmation ; si je donne des précisions (poids, recette, repas), utilise-les.
3. Envoie le plat :
POST ${url}/api/ai/meal
Authorization: Bearer ${token}
Content-Type: application/json
{"name":"Poulet riz","icon":"🍗","items":[{"name":"Blanc de poulet","grams":150,"kcal_100g":165,"protein_100g":31,"carbs_100g":0,"fat_100g":3.6}]}
Ajoute "meal":"breakfast" (petit déjeuner), "lunch" ou "dinner" seulement si je précise le repas ; sinon l'application le choisit selon l'heure.
4. Si tu ne peux pas envoyer de requête HTTP POST, ne prétends jamais l'avoir fait. Donne-moi à la place ce lien Markdown cliquable, avec un « i= » par aliment (nom~grammes~kcal~protéines~glucides~lipides, pour 100 g), les espaces écrits +, sans & ~ ( ) dans les noms :
[Ajouter à Yaziou](${url}/add.html#t=${token}&n=Poulet+riz&i=Blanc+de+poulet~150~165~31~0~3.6&i=Riz+blanc~200~130~2.7~28~0.3)
Ajoute &r=breakfast, lunch ou dinner seulement si je précise le repas.
5. Termine par un court résumé : aliments, grammes, total en kcal, et rappelle que ce sont des estimations.`;
}

async function copy(text, field) {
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
