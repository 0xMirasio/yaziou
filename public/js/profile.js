import { VERSION, api, el, fmt, formatDate, guard, html, onAction, today, dial, openLayer, toast } from './core.js';
import { locale, t } from './i18n.js';
import { showSetup } from './account.js';
import { forgetPush } from './notifications.js';

const chart = { mode: 'D', cursor: null };

// Seuils OMS : borne haute exclue, libellé, couleur.
const BMI_CLASSES = [
  [18.5, 'Maigreur', '#7ecbff'], [25, 'Normal', '#4cd964'], [30, 'Surpoids', '#ffe14d'],
  [40, 'Obèse', '#ff9f30'], [Infinity, 'Maxi obèse', '#ff4d4f'],
];
const bmiOf = (kg, heightCm) => kg / (heightCm / 100) ** 2;
// Classement sur la valeur affichée (une décimale), pour que les deux concordent.
const bmiClass = value => BMI_CLASSES.find(([limit]) => Math.round(value * 10) / 10 < limit);

// Points de la courbe : jours d'un mois, moyennes mensuelles d'une année ou moyennes annuelles.
function series(weights) {
  const MONTHS = Array.from({ length: 12 }, (_, i) => new Date(2024, i, 1).toLocaleDateString(locale, { month: 'short' }));
  const { mode, cursor } = chart;
  const [year, month] = [cursor.getFullYear(), cursor.getMonth()];
  const average = prefix => {
    const values = weights.filter(w => w.date.startsWith(prefix)).map(w => w.kg);
    return values.length ? values.reduce((a, b) => a + b) / values.length : null;
  };
  if (mode === 'D') {
    const key = `${year}-${String(month + 1).padStart(2, '0')}`;
    return { title: formatDate(`${key}-01`, { month: 'long', year: 'numeric' }),
      points: Array.from({ length: new Date(year, month + 1, 0).getDate() }, (_, i) => ({
        label: String(i + 1), tick: i % 5 === 0, name: `${i + 1} ${MONTHS[month]}`, value: average(`${key}-${String(i + 1).padStart(2, '0')}`) })) };
  }
  if (mode === 'M') {
    return { title: String(year), points: MONTHS.map((m, i) => ({
      label: String(i + 1), tick: true, name: `${m} ${year}`, value: average(`${year}-${String(i + 1).padStart(2, '0')}`) })) };
  }
  const first = weights.length ? Number(weights[0].date.slice(0, 4)) : year;
  const last = new Date().getFullYear();
  const from = Math.min(first, last - 4);
  return { title: `${from} – ${last}`, points: Array.from({ length: last - from + 1 }, (_, i) => ({
    label: String(from + i), tick: last - from < 7 || i % 2 === 0, name: String(from + i), value: average(String(from + i)) })) };
}

// `target` : ligne pointillée facultative ; `colorOf` : couleur propre à chaque point.
function plot(points, { target = null, unit = '', colorOf } = {}) {
  const known = points.map((p, i) => ({ ...p, i })).filter(p => p.value !== null);
  if (!known.length) return html`<p class="empty">${t('Aucune mesure sur cette période.')}</p>`;
  const values = known.map(p => p.value);
  let low = Math.min(...values), high = Math.max(...values);
  const showTarget = target !== null && target > low - 15 && target < high + 15;
  if (showTarget) { low = Math.min(low, target); high = Math.max(high, target); }
  low = Math.floor(low - 1); high = Math.ceil(high + 1);
  const x = i => 34 + i * (296 / Math.max(1, points.length - 1));
  const y = v => 14 + (high - v) / (high - low) * 156;
  const path = known.map((p, n) => `${n ? 'L' : 'M'}${x(p.i)} ${y(p.value)}`).join(' ');
  return html`<svg viewBox="0 0 342 196" class="chart">
    ${[high, (high + low) / 2, low].map(v => html`<line x1="34" x2="330" y1="${y(v)}" y2="${y(v)}" class="grid"/><text x="28" y="${y(v) + 4}" class="y">${fmt(v, 1)}</text>`)}
    ${showTarget ? html`<line x1="34" x2="330" y1="${y(target)}" y2="${y(target)}" class="target"/>` : ''}
    <path d="${path}" class="line"/>
    ${known.map(p => html`<circle cx="${x(p.i)}" cy="${y(p.value)}" r="4.500" class="point" style="${colorOf ? `stroke:${colorOf(p.value)}` : ''}"/>
      <circle cx="${x(p.i)}" cy="${y(p.value)}" r="12" class="hit" data-action="point" data-tip="${p.name} : ${fmt(p.value, 1)}${unit}${colorOf ? ` · ${t(bmiClass(p.value)[1])}` : ''}"/>`)}
    ${points.map((p, i) => p.tick ? html`<text x="${x(i)}" y="190" class="x">${p.label}</text>` : '')}
  </svg>`;
}

export async function loadProfile(root, username, onLogout) {
  const data = await api('GET', `/stats?today=${today()}`);
  if (!root.isConnected) return;
  const { profile, weights } = data;
  chart.cursor ??= new Date();
  chart.cursor.setDate(1);
  const bmi = bmiOf(profile.weight, profile.height_cm);
  const [, status, color] = bmiClass(bmi);
  const span = profile.start_weight - profile.target_weight;
  const progress = span ? Math.max(0, Math.min(1, (profile.start_weight - profile.weight) / span)) : 1;
  const change = profile.weight - profile.start_weight;
  const tile = (value, label) => html`<div class="tile"><b>${value}</b><span>${label}</span></div>`;

  const view = el(html`<div>
    <header class="top"><div><h1>${t('Profil')}</h1><span class="version">v${VERSION}</span></div></header>
    <section class="card identity"><span class="avatar">${username[0].toUpperCase()}</span>
      <div><strong>${username}</strong><small>${profile.sex === 'f' ? t('Femme') : t('Homme')} · ${profile.age} ${t('ans')} · ${fmt(profile.height_cm)} cm</small></div></section>

    <section class="card goal">
      <div class="row"><span>${fmt(profile.start_weight, 1)} kg</span><b>${fmt(progress * 100)} %</b><span>${fmt(profile.target_weight, 1)} kg</span></div>
      <div class="bar"><i style="width:${progress * 100}%"></i></div>
      <small>${t('Objectif visé le')} ${formatDate(profile.target_date, { day: 'numeric', month: 'long', year: 'numeric' })}</small>
    </section>

    <div class="tiles">
      ${tile(`${fmt(profile.weight, 1)} kg`, t('Poids actuel'))}
      ${tile(`${change > 0 ? '+' : ''}${fmt(change, 1)} kg`, t('Depuis le début'))}
      <div class="tile"><b>${fmt(bmi, 1)} <em class="status" style="background:${color}">${t(status)}</em></b><span>${t('IMC')}</span></div>
      ${tile(fmt(profile.kcal), t('kcal par jour'))}
      ${tile(`🔥 ${data.streak.count}`, t('Série (jours)'))}
      ${tile(data.logged_days, t('Jours saisis'))}
    </div>

    <section class="card daily">
      <div><b>${fmt(profile.kcal)} kcal</b><small>${profile.mode === 'gain' ? '💪 ' + t('Prise de masse') : '📉 ' + t('Perte de poids')} · ${profile.kcal_manual ? t('Objectif fixé à la main') : t('Objectif calculé automatiquement')}${profile.garmin ? ' · ' + t('+ activité Garmin') : ''}</small></div>
      <button class="link" data-action="goal">${t('Modifier')}</button>
    </section>

    <div class="title"><h2>${t('Évolution')}</h2></div>
    <section class="card evolution">
      <div class="segmented">${['D', 'M', 'Y'].map(m => html`<button data-action="mode" data-v="${m}">${m}</button>`)}</div>
      <div class="month-nav"><button class="round" data-action="prev" aria-label="${t('Période précédente')}">‹</button><b></b>
        <button class="round" data-action="next" aria-label="${t('Période suivante')}">›</button></div>
      <div class="plot" data-chart="weight"></div>
      <p class="tip muted"></p>
    </section>

    <div class="title"><h2>${t('Évolution de l’IMC')}</h2></div>
    <section class="card evolution">
      <div class="plot" data-chart="bmi"></div>
      <p class="tip muted"></p>
      <ul class="legend">${BMI_CLASSES.map(([, name, c]) => html`<li><i style="background:${c}"></i>${t(name)}</li>`)}</ul>
    </section>

    <button class="primary ghost" data-action="edit">${t('Modifier mes informations')}</button>
    <button class="link danger" data-action="logout">${t('Se déconnecter')}</button>
  </div>`);

  const draw = () => {
    const { title, points } = series(weights);
    view.querySelector('.month-nav b').textContent = title;
    // Les deux courbes partagent la période choisie (D/M/Y).
    const bmiPoints = points.map(p => ({ ...p, value: p.value === null ? null : bmiOf(p.value, profile.height_cm) }));
    view.querySelector('[data-chart=weight]').innerHTML = String(plot(points, { target: profile.target_weight, unit: ' kg' }));
    view.querySelector('[data-chart=bmi]').innerHTML = String(plot(bmiPoints, { colorOf: v => bmiClass(v)[2] }));
    view.querySelectorAll('.tip').forEach(tip => tip.textContent = t('Touchez un point pour voir la valeur.'));
    view.querySelectorAll('[data-action=mode]').forEach(b => b.classList.toggle('on', b.dataset.v === chart.mode));
    const now = new Date();
    const atEnd = chart.mode === 'Y' || (chart.cursor.getFullYear() >= now.getFullYear() && (chart.mode === 'M' || chart.cursor.getMonth() >= now.getMonth()));
    view.querySelector('[data-action=next]').disabled = atEnd;
    view.querySelector('[data-action=prev]').disabled = chart.mode === 'Y';
  };
  const move = step => {
    if (chart.mode === 'D') chart.cursor.setMonth(chart.cursor.getMonth() + step);
    else chart.cursor.setFullYear(chart.cursor.getFullYear() + step);
    draw();
  };
  onAction(view, {
    mode: button => { chart.mode = button.dataset.v; chart.cursor = new Date(); chart.cursor.setDate(1); draw(); },
    prev: () => move(-1),
    next: () => move(1),
    point: target => target.closest('.evolution').querySelector('.tip').textContent = target.dataset.tip,
    goal: () => openGoal(profile, () => loadProfile(root, username, onLogout)),
    edit: () => showSetup(null, profile, () => loadProfile(root, username, onLogout)),
    logout: guard(async () => { await forgetPush(); await api('POST', '/logout'); onLogout(); }),
  });
  root.replaceChildren(view);
  draw();
}

function openGoal(profile, onSaved) {
  const node = el(html`<div class="sheet"><div class="grip"></div><h3>${t('Objectif calorique par jour')}</h3>
    <div class="slot"></div>
    <p class="muted center-text">${t('Calcul automatique : {kcal} kcal', { kcal: fmt(profile.auto_kcal) })}</p>
    <p class="warning center-text" hidden>${t('Sous le minimum conseillé de {kcal} kcal.', { kcal: fmt(profile.min_kcal) })}</p>
    <button class="primary" data-action="save">${t('Enregistrer')}</button>
    ${profile.kcal_manual ? html`<button class="link" data-action="auto">${t('Revenir au calcul automatique')}</button>` : ''}
  </div>`);
  const warning = node.querySelector('.warning');
  const value = dial({ value: profile.kcal, min: 800, max: 4000, step: 1, nudge: 50, unit: 'kcal', label: t('Objectif'),
    onChange: v => warning.hidden = v >= profile.min_kcal });
  node.querySelector('.slot').replaceWith(value.node);
  const close = openLayer(node, { sheet: true });
  const save = guard(async kcal => {
    await api('PUT', '/goal', { kcal, today: today() });
    close();
    toast(t('Objectif enregistré'));
    await onSaved();
  });
  onAction(node, { save: () => save(value.value), auto: () => save(null) });
}
