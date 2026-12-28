import { MEALS, VERSION, api, dayTitle, dial, el, fmt, formatDate, guard, html, icons, iso, onAction, openLayer, parseDate, toast, today, foodName } from './core.js';
import { t } from './i18n.js';
import { openAdd, openQuantity, openDish } from './add.js';
import { durationText, openSportForm, openSports, sportInfo } from './sports.js';

export const state = { date: today(), followToday: true, day: null };
let container;

export async function loadHome(node) {
  container = node;
  await refresh();
}

export async function refresh() {
  if (state.followToday) state.date = today();
  const date = state.date;
  const data = await api('GET', `/day?date=${date}&today=${today()}`);
  if (date !== state.date || !container?.isConnected) return;
  state.day = data;
  draw();
  if (data.sync) syncActivity(date);
}

// Garmin est interrogé après l'affichage, pour ne pas le ralentir.
async function syncActivity(date) {
  try {
    const { changed } = await api('POST', '/garmin/sync', { date, today: today() });
    if (changed && date === state.date && container?.isConnected) await refresh();
  } catch (error) {
    toast(error.message, true);
  }
}

const total = (entries, key) => entries.reduce((sum, e) => sum + e[key], 0);

function gauge(eaten, goal) {
  const ratio = goal ? eaten / goal : 0, r = 92, length = 2 * Math.PI * r, arc = length * 0.75;
  const fill = Math.min(ratio, 1) * arc;
  const angle = (135 + Math.min(ratio, 1) * 270) * Math.PI / 180;
  return html`<svg viewBox="0 0 210 190" class="gauge ${ratio > 1 ? 'over' : ''}">
    <circle cx="105" cy="105" r="${r}" class="track" stroke-dasharray="${arc} ${length}" transform="rotate(135 105 105)"/>
    <circle cx="105" cy="105" r="${r}" class="fill" stroke-dasharray="${fill} ${length}" transform="rotate(135 105 105)"/>
    <circle cx="${105 + r * Math.cos(angle)}" cy="${105 + r * Math.sin(angle)}" r="9" class="dot"/>
  </svg>`;
}

function bar(label, value, goal) {
  const ratio = goal ? value / goal : 0;
  return html`<div class="macro ${ratio > 1 ? 'over' : ''}"><span>${t(label)}</span>
    <div class="bar"><i style="width:max(10px, ${Math.min(100, ratio * 100)}%)"></i></div>
    <b>${fmt(value)} / ${fmt(goal)} g</b></div>`;
}

function mealRow(key, entries, goal) {
  const kcal = Math.round(total(entries, 'kcal'));
  const ratio = goal ? kcal / goal : 0, length = 2 * Math.PI * 36;
  const sub = goal ? `${fmt(kcal)} / ${fmt(goal)} kcal` : kcal ? `${fmt(kcal)} kcal` : '';
  return html`<li class="meal">
    <button class="meal-main" data-action="meal" data-meal="${key}">
      <span class="ring ${ratio > 1 ? 'over' : ''} ${goal ? '' : 'plain'}">
        <svg viewBox="0 0 80 80"><circle cx="40" cy="40" r="36" class="track"/>
          ${goal && kcal ? html`<circle cx="40" cy="40" r="36" class="fill" stroke-dasharray="${Math.min(ratio, 1) * length} ${length}"/>` : ''}</svg>
        <em>${MEALS[key].icon}</em>
      </span>
      <span class="meal-text"><strong>${t(MEALS[key].name)} →</strong><small>${sub}</small></span>
    </button>
    <button class="add ${kcal || goal ? 'bright' : ''}" data-action="add" data-meal="${key}" aria-label="${t('Ajouter')} : ${t(MEALS[key].name)}">+</button>
  </li>`;
}

function banner(isToday) {
  if (!isToday) return `🗓️ ${t('Journée passée')}`;
  const hour = new Date().getHours();
  const now = hour >= 6 && hour < 10 ? 'Petit déjeuner' : hour >= 12 && hour < 14 ? 'Déjeuner'
    : hour >= 19 && hour < 22 ? 'Dîner' : 'Jeûnez';
  return `🦊 ${t('Maintenant')} : ${t(now)}`;
}

function draw() {
  const { entries, goal, weight, streak } = state.day;
  const eaten = Math.round(total(entries, 'kcal')), left = goal.kcal - eaten;
  const scroll = window.scrollY;
  const view = el(html`<div>
    <header class="top">
      <div><h1>${dayTitle(state.date)}</h1><span class="version">v${VERSION}</span></div>
      <div class="pill">
        <span class="streak ${streak.today ? 'lit' : ''}" aria-label="${t('Série (jours)')} : ${streak.count}">${icons.flame}<b>${streak.count}</b></span>
        <button data-action="calendar" aria-label="${t('Calendrier')}">${icons.calendar}</button>
      </div>
    </header>

    <div class="title"><h2>${t('Résumé')}</h2><button class="link" data-action="details">${t('Détails')}</button></div>
    <section class="card summary">
      <div class="energy">
        <div><b>${fmt(eaten)}</b><span>${t('Mangées')}</span></div>
        <div class="center">${gauge(eaten, goal.kcal)}
          <div class="remaining ${left < 0 ? 'over' : ''}"><b>${fmt(Math.abs(left))}</b><span>${left < 0 ? t('En trop') : t('Restantes')}</span></div></div>
        <div><b>${fmt(state.day.burned + total(state.day.sports, 'kcal'))}</b><span>${t('Brûlées')}</span></div>
      </div>
      <div class="macros">
        ${bar('Glucides', total(entries, 'carbs'), goal.carbs)}
        ${bar('Protéines', total(entries, 'protein'), goal.protein)}
        ${bar('Lipides', total(entries, 'fat'), goal.fat)}
      </div>
      <div class="banner">${banner(state.date === today())}</div>
    </section>

    <div class="title"><h2>${t('Alimentation')}</h2></div>
    <ul class="card meals">${Object.keys(MEALS).map(key => mealRow(key, entries.filter(e => e.meal === key), goal.meals[key]))}</ul>

    <div class="title"><h2>${t('Poids')}</h2></div>
    <section class="card weight">
      <div><b>${fmt(weight.kg, 1)} kg</b>
        <small>${weight.measured ? t('Mesuré ce jour') : t('Dernière mesure')} · ${t('objectif')} ${fmt(weight.target, 1)} kg</small></div>
      <button class="add bright" data-action="weight" aria-label="${t('Ajouter une mesure de poids')}">+</button>
    </section>

    <div class="title"><h2>${t('Sport')}</h2></div>
    <section class="card">
      <ul class="foods sports">${state.day.burned ? html`<li>
        <button data-action="garmin-info"><em>⌚</em><span><strong>Garmin</strong><small>${t('Activité synchronisée')}</small></span>
          <b class="kcal">+${fmt(state.day.burned)} kcal</b></button><span class="no-minus"></span></li>` : ''}${state.day.sports.map(s => html`<li>
        <button data-action="edit-sport" data-id="${s.id}"><em>${sportInfo(s.sport).icon}</em><span><strong>${sportInfo(s.sport).name}</strong><small>${durationText(s.minutes)}</small></span>
          <b class="kcal">+${fmt(s.kcal)} kcal</b></button>
        <button class="minus" data-action="remove-sport" data-id="${s.id}" aria-label="${t('Supprimer')} ${sportInfo(s.sport).name}">−</button></li>`)}</ul>
      <div class="weight"><strong>${t('Ajouter une Activité Sportive')}</strong>
        <button class="add bright" data-action="sport" aria-label="${t('Ajouter une Activité Sportive')}">+</button></div>
    </section>
  </div>`);
  onAction(view, {
    add: button => openAdd(button.dataset.meal, state.date, guard(refresh)),
    meal: button => openMeal(button.dataset.meal),
    calendar: guard(openCalendar),
    details: openDetails,
    weight: openWeight,
    'garmin-info': () => toast(t('Calories actives mesurées par Garmin, mises à jour automatiquement.')),
    sport: () => openSports({ ...sportContext(), date: state.date, onChange: refresh }),
    'edit-sport': button => {
      const saved = state.day.sports.find(s => s.id === Number(button.dataset.id));
      openSportForm(saved.sport, { ...sportContext(), initial: saved, onSave: async values => {
        await api('PUT', `/sports/${saved.id}`, values);
        await refresh();
      } });
    },
    'remove-sport': guard(async button => {
      button.disabled = true;
      try {
        await api('DELETE', `/sports/${button.dataset.id}`);
        toast(t('Supprimé'));
        await refresh();
      } finally { button.disabled = false; }
    }),
  });
  container.replaceChildren(view);
  window.scrollTo(0, scroll);
}

const sportContext = () => ({ weight: state.day.weight.kg, garmin: state.day.garmin });

function sheet(title, body) {
  return el(html`<div class="sheet"><div class="grip"></div><h3>${title}</h3>${body}</div>`);
}

function openDetails() {
  const { entries, goal } = state.day;
  const rows = [['Calories', total(entries, 'kcal'), goal.kcal, 'kcal'], ['Glucides', total(entries, 'carbs'), goal.carbs, 'g'],
    ['Protéines', total(entries, 'protein'), goal.protein, 'g'], ['Lipides', total(entries, 'fat'), goal.fat, 'g']];
  openLayer(sheet(`${t('Détails')} · ${dayTitle(state.date)}`, html`${state.day.burned ? html`<p class="muted">${t('Objectif {base} kcal + {burned} kcal d’activité (Garmin)', { base: fmt(goal.base), burned: fmt(state.day.burned) })}</p>` : ''}${state.day.sports.length ? html`<p class="muted">${t('Sport : + {kcal} kcal, répartis entre le déjeuner et le dîner', { kcal: fmt(total(state.day.sports, 'kcal')) })}</p>` : ''}<table>${rows.map(([n, v, g, u]) =>
    html`<tr><td>${t(n)}</td><td class="${v > g ? 'over' : ''}">${fmt(v)} / ${fmt(g)} ${u}</td></tr>`)}</table>
    <table>${Object.keys(MEALS).map(k => html`<tr><td>${MEALS[k].icon} ${t(MEALS[k].name)}</td><td>${fmt(total(entries.filter(e => e.meal === k), 'kcal'))} kcal</td></tr>`)}</table>`), { sheet: true });
}

function openMeal(meal) {
  const node = el(html`<div class="page"><header class="bar-top"><button class="round" data-action="back" aria-label="${t('Retour')}">‹</button>
    <h3>${t(MEALS[meal].name)}</h3><span></span></header>
    <p class="muted center-text sum"></p><ul class="foods"></ul>
    <button class="primary" data-action="add">${t('Ajouter des aliments')}</button></div>`);
  const list = () => {
    const entries = state.day.entries.filter(e => e.meal === meal);
    node.querySelector('.sum').textContent = `${dayTitle(state.date)} · ${fmt(total(entries, 'kcal'))} kcal`;
    node.querySelector('.foods').innerHTML = String(entries.length ? html`${entries.map(e =>
      html`<li><button data-action="edit" data-id="${e.id}"><em>${e.icon}</em><span><strong>${foodName(e)}</strong>
        <small>${fmt(e.quantity, 2)} ${e.unit === 'g' ? (e.liquid ? 'ml' : 'g') : t(e.unit_label || 'unité')}${e.brand ? ' · ' + e.brand : ''}</small></span><b>${fmt(e.kcal)} kcal</b></button>
        <button class="minus" data-action="remove" data-id="${e.id}" aria-label="${t('Supprimer')} ${foodName(e)}">−</button></li>`)}`
      : html`<li class="empty">${t('Rien pour le moment.')}</li>`);
  };
  const reload = async () => { await refresh(); list(); };
  const close = openLayer(node);
  onAction(node, {
    back: () => close(),
    add: () => openAdd(meal, state.date, guard(reload)),
    remove: guard(async button => {
      button.disabled = true; // évite un second envoi sur un double appui
      try {
        await api('DELETE', `/entries/${button.dataset.id}`);
        toast(t('Supprimé'));
        await reload();
      } finally { button.disabled = false; }
    }),
    edit: guard(async button => {
      const entry = state.day.entries.find(e => e.id === Number(button.dataset.id));
      const food = await api('GET', `/foods/${entry.food_id}`);
      openQuantity(food, {
        initial: entry,
        onSave: async values => { await api('PUT', `/entries/${entry.id}`, values); await reload(); },
        onDelete: async () => { await api('DELETE', `/entries/${entry.id}`); await reload(); },
        onEdit: food.is_dish ? guard(async () => openDish(await api('GET', `/dishes/${food.id}`), guard(reload), entry.id)) : null,
      });
    }),
  });
  list();
}

async function openCalendar() {
  let month = parseDate(state.date);
  month.setDate(1);
  const node = sheet(t('Calendrier'), html`<div class="month-nav"><button class="round" data-action="prev" aria-label="${t('Mois précédent')}">‹</button><b></b>
    <button class="round" data-action="next" aria-label="${t('Mois suivant')}">›</button></div>
    <div class="calendar"></div><p class="muted day-legend"><span>●</span> ${t('dans l’objectif')} &nbsp; <span class="over">●</span> ${t('au-dessus')}</p>
    <button class="primary" data-action="today">${t('Revenir à aujourd’hui')}</button>`);
  let request = 0;
  const draw = guard(async () => {
    const key = iso(month).slice(0, 7), mine = ++request;
    const { days } = await api('GET', `/calendar?month=${key}`);
    if (mine !== request) return;
    node.querySelector('.month-nav b').textContent = formatDate(`${key}-01`, { month: 'long', year: 'numeric' });
    node.querySelector('[data-action=next]').disabled = key >= today().slice(0, 7);
    const offset = (month.getDay() + 6) % 7;
    const count = new Date(month.getFullYear(), month.getMonth() + 1, 0).getDate();
    node.querySelector('.calendar').innerHTML = String(html`
      ${Array.from({ length: 7 }, (_, i) => html`<span>${formatDate(`2024-01-0${i + 1}`, { weekday: 'narrow' })}</span>`)}
      ${Array.from({ length: offset }, () => html`<i></i>`)}
      ${Array.from({ length: count }, (_, i) => {
        const date = `${key}-${String(i + 1).padStart(2, '0')}`, info = days[date];
        return html`<button data-action="pick" data-date="${date}" ${date > today() ? 'disabled' : ''}
          class="${date === state.date ? 'selected' : ''} ${date === today() ? 'now' : ''}">${i + 1}
          ${info ? html`<i class="${info.goal && info.kcal > info.goal ? 'over' : ''}"></i>` : ''}</button>`;
      })}`);
  });
  const close = openLayer(node, { sheet: true });
  const select = guard(async date => {
    state.date = date;
    state.followToday = date === today();
    close();
    window.scrollTo(0, 0);
    await refresh();
  });
  onAction(node, {
    prev: () => { month.setMonth(month.getMonth() - 1); draw(); },
    next: () => { month.setMonth(month.getMonth() + 1); draw(); },
    pick: button => select(button.dataset.date),
    today: () => select(today()),
  });
  draw();
}

function openWeight() {
  const node = sheet(t('Mesure du poids'), html`<input type="date" max="${today()}" value="${state.date}" aria-label="${t('Date de la mesure')}">
    <div class="slot"></div><button class="primary" data-action="save">${t('Enregistrer')}</button>`);
  const base = Math.round(state.day.weight.kg);
  const value = dial({ value: state.day.weight.kg, min: Math.max(30, base - 10), max: Math.min(300, base + 10), step: 0.1, unit: 'kg', label: t('Poids') });
  node.querySelector('.slot').replaceWith(value.node);
  const close = openLayer(node, { sheet: true });
  onAction(node, {
    save: guard(async () => {
      await api('PUT', '/weights', { date: node.querySelector('input[type=date]').value, kg: value.value, today: today() });
      close();
      toast(t('Poids enregistré'));
      await refresh();
    }),
  });
}
