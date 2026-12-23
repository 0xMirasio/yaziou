import { MEALS, api, dial, el, fmt, guard, html, icons, onAction, openLayer, toast, dayTitle } from './core.js';

const EMOJIS = ['🍽️', '🥗', '🍝', '🍲', '🥪', '🍕', '🍔', '🥩', '🍗', '🐟', '🥚', '🧀', '🍞', '🥣', '🍎', '🥦', '🍰', '🍫', '🍪', '🥤', '☕', '🥛'];
const describe = f => `${fmt(f.kcal)} kcal / ${f.portion_only ? 'portion' : '100 g'}`;

export function openQuantity(food, { initial, onSave, onDelete }) {
  const units = [];
  if (!food.portion_only) units.push(['g', 'Grammes']);
  if (food.unit_grams) units.push(['unit', food.unit_label || 'unité']);
  const last = initial || food.last;
  let unit = last && units.some(u => u[0] === last.unit) ? last.unit : food.unit_grams ? 'unit' : 'g';
  const start = { g: food.unit_grams && !food.portion_only ? food.unit_grams : 100, unit: 1 };
  if (last && last.unit === unit) start[unit] = last.quantity;

  const node = el(html`<div class="sheet"><div class="grip"></div>
    <div class="food-head"><em>${food.icon}</em><span><strong>${food.name}</strong><small>${food.brand || describe(food)}</small></span></div>
    <div class="segmented">${units.map(([v, label]) => html`<button data-action="unit" data-v="${v}">${label}</button>`)}</div>
    <div class="slot"></div>
    <div class="live"><p><b></b> kcal</p><ul><li>Glucides <b data-k="carbs"></b></li><li>Protéines <b data-k="protein"></b></li><li>Lipides <b data-k="fat"></b></li></ul></div>
    <button class="primary" data-action="save">${initial ? 'Enregistrer' : 'Ajouter'}</button>
    ${onDelete ? html`<button class="link danger" data-action="delete">Supprimer</button>` : ''}
  </div>`);

  let control;
  const update = quantity => {
    const grams = unit === 'g' ? quantity : quantity * food.unit_grams;
    node.querySelector('.live p b').textContent = fmt(food.kcal * grams / 100);
    node.querySelectorAll('[data-k]').forEach(b => b.textContent = fmt(food[b.dataset.k] * grams / 100, 1) + ' g');
  };
  const build = () => {
    const value = start[unit];
    control = unit === 'g'
      ? dial({ value, min: 1, max: Math.max(500, Math.ceil(value * 2)), nudge: 5, unit: 'g', label: 'Quantité en grammes', onChange: update })
      : dial({ value, min: 0.5, max: Math.max(10, value * 2), step: 0.5, unit: food.unit_label || 'unité', label: 'Quantité', onChange: update });
    node.querySelector('.slot, .dial').replaceWith(control.node);
    node.querySelectorAll('[data-action=unit]').forEach(b => b.classList.toggle('on', b.dataset.v === unit));
    update(control.value);
  };
  const close = openLayer(node, { sheet: true });
  const submit = (button, task, message) => guard(async () => {
    button.disabled = true;
    try { await task(); close(); toast(message); }
    finally { button.disabled = false; }
  })();
  onAction(node, {
    unit: button => { start[unit] = control.value; unit = button.dataset.v; build(); },
    save: button => submit(button, () => onSave({ unit, quantity: control.value }), initial ? 'Modifié' : 'Ajouté'),
    delete: button => submit(button, onDelete, 'Supprimé'),
  });
  build();
}

function openCustomForm(name, onCreated) {
  let basis = 'portion', icon = EMOJIS[0];
  const node = el(html`<div class="sheet"><div class="grip"></div><h3>Nouvel aliment</h3>
    <form novalidate>
      <input name="name" placeholder="Nom (ex : gratin maison)" maxlength="80" value="${name}">
      <div class="emojis">${EMOJIS.map((e, i) => html`<button type="button" data-action="icon" class="${i ? '' : 'on'}">${e}</button>`)}</div>
      <div class="segmented"><button type="button" data-action="basis" data-v="portion" class="on">Par portion</button><button type="button" data-action="basis" data-v="100g">Pour 100 g</button></div>
      <input name="kcal" inputmode="decimal" placeholder="Calories (kcal)">
      <div class="three"><input name="carbs" inputmode="decimal" placeholder="Glucides g"><input name="protein" inputmode="decimal" placeholder="Protéines g"><input name="fat" inputmode="decimal" placeholder="Lipides g"></div>
      <p class="form-error" role="alert"></p>
      <button class="primary">Créer</button>
    </form></div>`);
  const close = openLayer(node, { sheet: true });
  const pick = (selector, button) => node.querySelectorAll(selector).forEach(b => b.classList.toggle('on', b === button));
  onAction(node, {
    icon: button => { icon = button.textContent; pick('[data-action=icon]', button); },
    basis: button => { basis = button.dataset.v; pick('[data-action=basis]', button); },
  });
  node.querySelector('form').addEventListener('submit', async event => {
    event.preventDefault();
    const fields = Object.fromEntries(new FormData(event.target));
    const read = v => v.trim() === '' ? null : Number(v.replace(',', '.'));
    try {
      const food = await api('POST', '/foods', { name: fields.name, icon, basis, kcal: read(fields.kcal),
        carbs: read(fields.carbs), protein: read(fields.protein), fat: read(fields.fat) });
      close();
      // Attendre la fermeture avant d'ouvrir la feuille suivante (historique du navigateur).
      addEventListener('popstate', () => onCreated(food), { once: true });
    } catch (error) {
      node.querySelector('.form-error').textContent = error.message;
    }
  });
}

export function openAdd(meal, date, onChange) {
  const node = el(html`<div class="page">
    <header class="bar-top"><button class="round" data-action="back" aria-label="Retour">‹</button>
      <h3>${MEALS[meal].name}<small>${dayTitle(date)}</small></h3><span></span></header>
    <div class="search">
      <input type="search" placeholder="Aliment, marque ou code-barres" enterkeyhint="search" autocomplete="off" aria-label="Rechercher un aliment">
      <button class="round" data-action="custom" aria-label="Créer un aliment">${icons.custom}</button>
    </div>
    <div class="segmented tabs"><button data-action="tab" data-v="history" class="on">Historique</button><button data-action="tab" data-v="custom">Mes aliments</button></div>
    <ul class="foods"></ul>
    <p class="status muted center-text"></p>
  </div>`);
  const input = node.querySelector('input'), list = node.querySelector('.foods'), status = node.querySelector('.status');
  let tab = 'history', shown = [], sequence = 0, timer;

  const draw = (foods, empty) => {
    shown = foods;
    list.innerHTML = String(foods.length ? html`${foods.map((f, i) => html`<li>
      <button data-action="pick" data-i="${i}"><em>${f.icon}</em><span><strong>${f.name}</strong>
        <small>${f.brand ? f.brand + ' · ' : ''}${describe(f)}</small></span><b class="plus">+</b></button>
      ${tab === 'custom' && !input.value.trim() ? html`<button class="trash" data-action="remove" data-i="${i}" aria-label="Supprimer ${f.name}">✕</button>` : ''}
    </li>`)}` : html`<li class="empty">${empty}</li>`);
  };

  const search = guard(async () => {
    clearTimeout(timer);
    const query = input.value.trim(), mine = ++sequence;
    node.querySelector('.tabs').hidden = !!query;
    status.textContent = '';
    if (!query) {
      const { foods } = await api('GET', `/foods?scope=${tab}`);
      if (mine === sequence) draw(foods, tab === 'custom' ? 'Créez vos aliments avec le crayon ci-dessus.' : 'Vos aliments déjà saisis apparaîtront ici.');
      return;
    }
    const local = (await api('GET', `/foods?q=${encodeURIComponent(query)}`)).foods;
    if (mine !== sequence) return;
    draw(local, 'Aucun aliment connu.');
    if (query.length < 3) return;
    status.textContent = 'Recherche dans Open Food Facts…';
    // Attendre une pause dans la frappe avant d'interroger le service public.
    timer = setTimeout(async () => {
      try {
        const online = (await api('GET', `/foods/online?q=${encodeURIComponent(query)}`)).foods;
        if (mine !== sequence) return;
        const known = new Set(local.map(f => f.id));
        draw([...local, ...online.filter(f => !known.has(f.id))], 'Aucun résultat. Créez l’aliment avec le crayon.');
        status.textContent = online.length ? 'Données Open Food Facts (ODbL)' : '';
      } catch (error) {
        if (mine === sequence) status.textContent = error.message;
      }
    }, 600);
  });

  const choose = food => openQuantity(food, {
    onSave: async values => {
      await api('POST', '/entries', { date, meal, food_id: food.id, ...values });
      food.last = values;
      await onChange();
      if (!input.value.trim()) search();
    },
  });

  const close = openLayer(node, { onClose: () => { clearTimeout(timer); sequence++; } });
  onAction(node, {
    back: () => close(),
    tab: button => {
      tab = button.dataset.v;
      node.querySelectorAll('[data-action=tab]').forEach(b => b.classList.toggle('on', b === button));
      search();
    },
    pick: button => choose(shown[button.dataset.i]),
    custom: () => openCustomForm(input.value.trim(), food => {
      input.value = '';
      tab = 'custom';
      node.querySelectorAll('[data-action=tab]').forEach(b => b.classList.toggle('on', b.dataset.v === tab));
      search();
      choose(food);
    }),
    remove: guard(async button => {
      const food = shown[button.dataset.i];
      if (!confirm(`Supprimer « ${food.name} » ?`)) return;
      await api('DELETE', `/foods/${food.id}`);
      search();
    }),
  });
  input.addEventListener('input', search);
  search();
}
