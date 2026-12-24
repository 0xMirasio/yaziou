import { MEALS, api, dial, el, fmt, guard, html, icons, onAction, openLayer, toast, dayTitle, foodName } from './core.js';
import { t } from './i18n.js';
import { openScanner } from './scanner.js';

const EMOJIS = ['🍽️', '🍲', '🥗', '🍝', '🥪', '🍕', '🍔', '🥩', '🍗', '🐟', '🥚', '🧀', '🍞', '🥣', '🍎', '🥦', '🍰', '🍫', '🍪', '🥤', '☕', '🥛'];
const describe = f => `${fmt(f.kcal)} kcal / ${f.portion_only ? t('portion') : f.liquid ? '100 ml' : '100 g'}`;
const unitName = f => t(f.unit_label || 'unité');

// Quantité proposée : la dernière saisie, sinon une unité (portion, pièce), sinon 100 g ou 250 ml.
function defaults(food, initial) {
  const last = initial || food.last;
  if (last && (last.unit === 'g' ? !food.portion_only : food.unit_grams)) return { unit: last.unit, quantity: last.quantity };
  if (food.unit_grams && !food.liquid) return { unit: 'unit', quantity: 1 };
  return { unit: 'g', quantity: food.liquid ? food.unit_grams || 250 : 100 };
}
const gramsOf = (food, { unit, quantity }) => unit === 'g' ? quantity : quantity * food.unit_grams;
const kcalOf = (food, amount) => food.kcal * gramsOf(food, amount) / 100;
const amountText = (food, { unit, quantity }) => `${fmt(quantity, 2)} ${unit === 'g' ? (food.liquid ? 'ml' : 'g') : unitName(food)}`;

export function openQuantity(food, { initial, onSave, onDelete, onEdit }) {
  const units = [];
  if (!food.portion_only) units.push(['g', food.liquid ? t('Millilitres') : t('Grammes')]);
  if (food.unit_grams) units.push(['unit', unitName(food) + (food.liquid ? ` (${fmt(food.unit_grams)} ml)` : '')]);
  const chosen = defaults(food, initial);
  let unit = chosen.unit;
  const start = { g: food.unit_grams && !food.portion_only ? food.unit_grams : food.liquid ? 250 : 100, unit: 1 };
  start[unit] = chosen.quantity;

  const node = el(html`<div class="sheet"><div class="grip"></div>
    <div class="food-head"><em>${food.icon}</em><span><strong>${foodName(food)}</strong><small>${food.brand || describe(food)}</small></span></div>
    <div class="segmented">${units.map(([v, label]) => html`<button data-action="unit" data-v="${v}">${label}</button>`)}</div>
    <div class="slot"></div>
    <div class="live"><p><b></b> kcal</p><ul><li>${t('Glucides')} <b data-k="carbs"></b></li><li>${t('Protéines')} <b data-k="protein"></b></li><li>${t('Lipides')} <b data-k="fat"></b></li></ul></div>
    <button class="primary" data-action="save">${initial ? t('Enregistrer') : t('Ajouter')}</button>
    ${onEdit ? html`<button class="link" data-action="edit-dish">${t('Modifier les éléments')}</button>` : ''}
    ${onDelete ? html`<button class="link danger" data-action="delete">${t('Supprimer')}</button>` : ''}
  </div>`);

  let control;
  const update = quantity => {
    const grams = gramsOf(food, { unit, quantity });
    node.querySelector('.live p b').textContent = fmt(food.kcal * grams / 100);
    node.querySelectorAll('[data-k]').forEach(b => b.textContent = fmt(food[b.dataset.k] * grams / 100, 1) + ' g');
  };
  const build = () => {
    const value = start[unit];
    control = unit === 'g'
      ? dial({ value, min: 1, max: Math.max(food.liquid ? 1000 : 500, Math.ceil(value * 2)), nudge: food.liquid ? 10 : 5,
          unit: food.liquid ? 'ml' : 'g', label: food.liquid ? t('Quantité en millilitres') : t('Quantité en grammes'), onChange: update })
      : dial({ value, min: 0.5, max: Math.max(10, value * 2), step: 0.5, unit: unitName(food), label: t('Quantité'), onChange: update });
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
    'edit-dish': () => { close(); afterClose(onEdit); },
    unit: button => { start[unit] = control.value; unit = button.dataset.v; build(); },
    save: button => submit(button, () => onSave({ unit, quantity: control.value }), initial ? t('Modifié') : t('Ajouté')),
    delete: button => submit(button, onDelete, t('Supprimé')),
  });
  build();
}

// Feuille fermée : attendre le retour du navigateur avant d'ouvrir la suivante.
const afterClose = task => addEventListener('popstate', task, { once: true });
const emojiPicker = selected => html`<div class="emojis">${EMOJIS.map(e =>
  html`<button type="button" data-action="icon" class="${e === selected ? 'on' : ''}">${e}</button>`)}</div>`;
const select = (node, selector, button) => node.querySelectorAll(selector).forEach(b => b.classList.toggle('on', b === button));

function openCustomForm(name, onCreated) {
  let basis = 'portion', icon = EMOJIS[0];
  const node = el(html`<div class="sheet"><div class="grip"></div><h3>${t('Nouvel aliment')}</h3>
    <form novalidate>
      <input name="name" placeholder="${t('Nom (ex : gratin maison)')}" maxlength="80" value="${name}">
      ${emojiPicker(icon)}
      <div class="segmented"><button type="button" data-action="basis" data-v="portion" class="on">${t('Par portion')}</button><button type="button" data-action="basis" data-v="100g">${t('Pour 100 g')}</button><button type="button" data-action="basis" data-v="100ml">${t('Pour 100 ml')}</button></div>
      <input name="kcal" inputmode="decimal" placeholder="${t('Calories (kcal)')}">
      <div class="three"><input name="carbs" inputmode="decimal" placeholder="${t('Glucides')} g"><input name="protein" inputmode="decimal" placeholder="${t('Protéines')} g"><input name="fat" inputmode="decimal" placeholder="${t('Lipides')} g"></div>
      <p class="form-error" role="alert"></p>
      <button class="primary">${t('Créer')}</button>
    </form></div>`);
  const close = openLayer(node, { sheet: true });
  onAction(node, {
    icon: button => { icon = button.textContent; select(node, '[data-action=icon]', button); },
    basis: button => { basis = button.dataset.v; select(node, '[data-action=basis]', button); },
  });
  node.querySelector('form').addEventListener('submit', async event => {
    event.preventDefault();
    const fields = Object.fromEntries(new FormData(event.target));
    const read = v => v.trim() === '' ? null : Number(v.replace(',', '.'));
    try {
      const food = await api('POST', '/foods', { name: fields.name, icon, basis, kcal: read(fields.kcal),
        carbs: read(fields.carbs), protein: read(fields.protein), fat: read(fields.fat) });
      close();
      afterClose(() => onCreated(food));
    } catch (error) {
      node.querySelector('.form-error').textContent = error.message;
    }
  });
}

// ---------- liste d'aliments avec les vues Recherche, Code-barres et Custom ----------
// Sert à ajouter à un repas comme à composer un plat (onPick reçoit l'aliment choisi).
function foodBrowser({ onPick, onQuickAdd }) {
  const node = el(html`<div>
    <div class="modes">
      <button data-action="mode" data-v="search" class="on">${icons.search}<span>${t('Recherche')}</span></button>
      <button data-action="scan">${icons.barcode}<span>${t('Code-barres')}</span></button>
      <button data-action="mode" data-v="custom">${icons.custom}<span>${t('Custom')}</span></button>
    </div>
    <label class="search">${icons.search}<input type="search" placeholder="${t('Aliment, marque ou code-barres')}" enterkeyhint="search" autocomplete="off" aria-label="${t('Rechercher un aliment')}"></label>
    <div class="create" hidden><button class="primary ghost" data-action="new-food">${t('Nouvel aliment')}</button><button class="primary ghost" data-action="new-dish">${t('Nouveau plat')}</button></div>
    <ul class="foods"></ul>
    <p class="status muted center-text"></p>
  </div>`);
  const input = node.querySelector('input'), list = node.querySelector('.foods'), status = node.querySelector('.status');
  let mode = 'search', shown = [], sequence = 0, timer;

  const draw = (foods, empty) => {
    shown = foods;
    list.innerHTML = String(foods.length ? html`${foods.map((f, i) => {
      const amount = defaults(f);
      return html`<li>
        <button data-action="pick" data-i="${i}"><em>${f.icon}</em><span><strong>${foodName(f)}</strong>
          <small>${amountText(f, amount)}${f.is_dish ? ' · ' + t('plat') : ''}${f.brand ? ' · ' + f.brand : ''}</small></span>
          <b class="kcal">${fmt(kcalOf(f, amount))} kcal</b></button>
        <button class="plus" data-action="quick" data-i="${i}" aria-label="${t('Ajouter {name}', { name: foodName(f) })}">+</button>
        ${mode === 'custom' && f.is_dish ? html`<button class="trash" data-action="edit" data-i="${i}" aria-label="${t('Modifier {name}', { name: f.name })}">✎</button>` : ''}
        ${mode === 'custom' ? html`<button class="trash" data-action="remove" data-i="${i}" aria-label="${t('Supprimer')} ${f.name}">✕</button>` : ''}
      </li>`;
    })}` : html`<li class="empty">${empty}</li>`);
  };

  const refresh = guard(async () => {
    clearTimeout(timer);
    const query = input.value.trim(), mine = ++sequence;
    node.querySelector('.create').hidden = mode !== 'custom';
    status.textContent = '';
    if (mode === 'custom') {
      const { foods } = await api('GET', '/foods?scope=custom');
      const words = query.toLocaleLowerCase();
      if (mine === sequence) draw(foods.filter(f => f.name.toLocaleLowerCase().includes(words)), t('Vos plats et aliments créés apparaîtront ici.'));
      return;
    }
    if (!query) {
      const { foods } = await api('GET', '/foods');
      if (mine === sequence) draw(foods, t('Vos aliments déjà saisis apparaîtront ici.'));
      return;
    }
    const local = (await api('GET', `/foods?q=${encodeURIComponent(query)}`)).foods;
    if (mine !== sequence) return;
    draw(local, t('Aucun aliment connu.'));
    if (query.length < 3) return;
    status.textContent = t('Recherche dans Open Food Facts…');
    // Attendre une pause dans la frappe avant d'interroger le service public.
    timer = setTimeout(async () => {
      try {
        const online = (await api('GET', `/foods/online?q=${encodeURIComponent(query)}`)).foods;
        if (mine !== sequence) return;
        const known = new Set(local.map(f => f.id));
        draw([...local, ...online.filter(f => !known.has(f.id))], t('Aucun résultat. Créez l’aliment avec le crayon.'));
        status.textContent = online.length ? t('Données Open Food Facts (ODbL)') : '';
      } catch (error) {
        if (mine === sequence) status.textContent = error.message;
      }
    }, 600);
  });

  const show = next => {
    mode = next;
    select(node, '[data-action=mode]', node.querySelector(`[data-v=${mode}]`));
    refresh();
  };
  const scanned = guard(async code => {
    const { foods } = await api('GET', `/foods/barcode/${encodeURIComponent(code)}`);
    show('search');
    clearTimeout(timer);
    sequence++;
    input.value = code;
    draw(foods, t('Code {code} inconnu. Créez l’aliment avec le crayon.', { code }));
    status.textContent = '';
    if (foods.length) onPick(foods[0]);
  });

  onAction(node, {
    mode: button => { input.value = ''; show(button.dataset.v); },
    scan: () => openScanner(scanned),
    pick: button => onPick(shown[button.dataset.i]),
    quick: guard(async button => {
      const food = shown[button.dataset.i];
      button.disabled = true;
      try { await onQuickAdd(food, defaults(food)); }
      finally { button.disabled = false; }
    }),
    'new-food': () => openCustomForm(input.value.trim(), food => { input.value = ''; show('custom'); onPick(food); }),
    'new-dish': () => openDish(null, () => show('custom')),
    edit: guard(async button => openDish(await api('GET', `/dishes/${shown[button.dataset.i].id}`), () => show('custom'))),
    remove: guard(async button => {
      const food = shown[button.dataset.i];
      if (!confirm(t('Supprimer « {name} » ?', { name: foodName(food) }))) return;
      await api('DELETE', `/foods/${food.id}`);
      refresh();
    }),
  });
  input.addEventListener('input', refresh);
  refresh();
  return { node, refresh, query: () => input.value.trim(), stop: () => { clearTimeout(timer); sequence++; } };
}

const page = title => el(html`<div class="page"><header class="bar-top"><button class="round" data-action="back" aria-label="${t('Retour')}">‹</button>
  <h3>${title}</h3><span></span></header></div>`);

export function openAdd(meal, date, onChange) {
  const node = page(html`${t(MEALS[meal].name)}<small>${dayTitle(date)}</small>`);
  const add = async (food, amount) => {
    await api('POST', '/entries', { date, meal, food_id: food.id, ...amount });
    food.last = amount;
    await onChange();
    if (!browser.query()) browser.refresh();
  };
  const browser = foodBrowser({
    onPick: food => openQuantity(food, { onSave: amount => add(food, amount) }),
    onQuickAdd: async (food, amount) => { await add(food, amount); toast(t('Ajouté')); },
  });
  node.append(browser.node);
  const close = openLayer(node, { onClose: browser.stop });
  onAction(node.querySelector('header'), { back: () => close() });
}

// ---------- plats composés de plusieurs aliments (ou d'autres plats) ----------
export function openDish(dish, onSaved, entryId) {
  let icon = dish?.icon || '🍲';
  const items = dish ? [...dish.items] : [];
  const node = page(t(dish ? 'Modifier le plat' : 'Nouveau plat'));
  node.append(el(html`<div>
    <input name="name" placeholder="${t('Nom du plat')}" maxlength="80" value="${dish?.name || ''}">
    ${emojiPicker(icon)}
    <ul class="foods items"></ul>
    <button class="primary ghost" data-action="add-item">${t('Ajouter un élément')}</button>
    <p class="center-text total"></p>
    <p class="form-error" role="alert"></p>
    <button class="primary" data-action="save">${t('Enregistrer le plat')}</button>
  </div>`));
  const draw = () => {
    node.querySelector('.items').innerHTML = String(items.length ? html`${items.map((item, i) => html`<li>
      <button data-action="change" data-i="${i}"><em>${item.food.icon}</em><span><strong>${foodName(item.food)}</strong><small>${amountText(item.food, item)}</small></span>
        <b class="kcal">${fmt(kcalOf(item.food, item))} kcal</b></button>
      <button class="trash" data-action="drop" data-i="${i}" aria-label="${t('Supprimer')}">✕</button></li>`)}`
      : html`<li class="empty">${t('Ajoutez les éléments qui composent le plat.')}</li>`);
    node.querySelector('.total').textContent = `${t('Total du plat')} : ${fmt(items.reduce((sum, i) => sum + kcalOf(i.food, i), 0))} kcal`;
  };
  const close = openLayer(node);
  const pickItem = () => {
    const picker = page(t('Choisir un élément'));
    const add = (food, amount) => { items.push({ food, ...amount }); draw(); };
    const browser = foodBrowser({
      onPick: food => openQuantity(food, { onSave: async amount => add(food, amount) }),
      onQuickAdd: async (food, amount) => { add(food, amount); toast(t('Ajouté')); },
    });
    picker.append(browser.node);
    const closePicker = openLayer(picker, { onClose: browser.stop });
    onAction(picker.querySelector('header'), { back: () => closePicker() });
  };
  onAction(node, {
    back: () => close(),
    icon: button => { icon = button.textContent; select(node, '[data-action=icon]', button); },
    'add-item': pickItem,
    change: button => {
      const item = items[button.dataset.i];
      openQuantity(item.food, { initial: item, onSave: async amount => { Object.assign(item, amount); draw(); },
        onDelete: async () => { items.splice(items.indexOf(item), 1); draw(); } });
    },
    drop: button => { items.splice(Number(button.dataset.i), 1); draw(); },
    save: guard(async button => {
      button.disabled = true;
      try {
        const body = { name: node.querySelector('[name=name]').value, icon,
          items: items.map(i => ({ food_id: i.food.id, unit: i.unit, quantity: i.quantity })), entry_id: entryId };
        await api(dish ? 'PUT' : 'POST', dish ? `/dishes/${dish.id}` : '/dishes', body);
        close();
        toast(t('Plat enregistré'));
        onSaved();
      } catch (error) {
        node.querySelector('.form-error').textContent = error.message;
      } finally {
        button.disabled = false;
      }
    }),
  });
  draw();
}
