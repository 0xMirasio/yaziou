import { lang, locale, t } from './i18n.js';

export const VERSION = document.querySelector('meta[name="version"]').content;
export const MEALS = {
  breakfast: { name: 'Petit déjeuner', icon: '⏳' },
  lunch: { name: 'Déjeuner', icon: '🍝' },
  dinner: { name: 'Dîner', icon: '🥗' },
  snack: { name: 'En-cas', icon: '🫐' },
};

// ---------- HTML échappé par défaut ----------
class Raw { constructor(value) { this.value = value; } toString() { return this.value; } }
const ENTITIES = { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' };
const render = v => v instanceof Raw ? v.value
  : Array.isArray(v) ? v.map(render).join('')
  : v === null || v === undefined || v === false ? ''
  : String(v).replace(/[&<>"']/g, c => ENTITIES[c]);
export const html = (strings, ...values) =>
  new Raw(strings.reduce((out, s, i) => out + render(values[i - 1]) + s));

export function el(markup) {
  const t = document.createElement('template');
  t.innerHTML = String(markup).trim();
  return t.content.firstElementChild;
}

export function onAction(node, handlers) {
  node.addEventListener('click', event => {
    const target = event.target.closest('[data-action]');
    if (target && node.contains(target)) handlers[target.dataset.action]?.(target, event);
  });
}

// ---------- API ----------
export class ApiError extends Error {
  constructor(status, message) { super(message); this.status = status; }
}

export async function api(method, path, body) {
  let response;
  try {
    response = await fetch('/api' + path, {
      method,
      headers: method === 'GET' ? { 'X-Lang': lang } : { 'X-Lang': lang, 'Content-Type': 'application/json', 'X-Requested-With': 'yaziou' },
      body: body ? JSON.stringify(body) : undefined,
    });
  } catch {
    throw new ApiError(0, t('Pas de connexion au serveur.'));
  }
  const data = await response.json().catch(() => ({}));
  if (!response.ok) {
    if (response.status === 401 && path !== '/login') dispatchEvent(new Event('yaziou:logout'));
    throw new ApiError(response.status, data.error || t('Erreur') + ' ' + response.status);
  }
  return data;
}

// ---------- dates (toujours locales) ----------
export const iso = d => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
export const parseDate = s => { const [y, m, d] = s.split('-').map(Number); return new Date(y, m - 1, d); };
export const today = () => iso(new Date());
export const addDays = (s, n) => { const d = parseDate(s); d.setDate(d.getDate() + n); return iso(d); };
export const formatDate = (s, options) => parseDate(s).toLocaleDateString(locale, options);
export function dayTitle(s) {
  if (s === today()) return t('Aujourd’hui');
  if (s === addDays(today(), -1)) return t('Hier');
  return formatDate(s, { weekday: 'short', day: 'numeric', month: 'short' });
}
export const fmt = (n, digits = 0) => Number(n).toLocaleString(locale, { maximumFractionDigits: digits });

// ---------- retours ----------
let toastTimer;
export function toast(message, error = false) {
  const node = document.getElementById('toast');
  node.textContent = message;
  node.className = 'show' + (error ? ' error' : '');
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => node.className = '', 2600);
}
export const guard = fn => async (...args) => {
  try { await fn(...args); } catch (error) { toast(error.message, true); console.error(error); }
};

// ---------- calques (vues plein écran et feuilles), fermés aussi par le bouton retour ----------
const layers = [];

export function openLayer(content, { sheet = false, onClose } = {}) {
  const node = el(html`<div class="layer ${sheet ? 'is-sheet' : 'is-view'}"></div>`);
  if (sheet) node.append(el('<div class="backdrop"></div>'));
  node.append(content);
  document.body.append(node);
  document.body.classList.add('locked');
  const layer = { node, onClose };
  layers.push(layer);
  history.pushState({ layer: layers.length }, '');
  node.querySelector('.backdrop')?.addEventListener('click', () => history.back());
  return () => { if (layers.includes(layer)) history.back(); };
}

function pop() {
  const layer = layers.pop();
  if (!layer) return;
  layer.node.classList.add('closing');
  setTimeout(() => layer.node.remove(), 220);
  if (!layers.length) document.body.classList.remove('locked');
  layer.onClose?.();
}
addEventListener('popstate', event => {
  const depth = event.state?.layer || 0;
  while (layers.length > depth) pop();
});
export function closeAll() { while (layers.length) pop(); }

// ---------- valeur réglable : grand chiffre, curseur et boutons ----------
export function dial({ value, min, max, step = 1, nudge = step, unit = '', label = t('Valeur'), onChange }) {
  const node = el(html`<div class="dial">
    <div class="dial-value">
      <button type="button" class="round" data-d="-1" aria-label="${t('Diminuer')}">−</button>
      <label><input type="number" inputmode="decimal" step="any" aria-label="${label}"><span>${unit}</span></label>
      <button type="button" class="round" data-d="1" aria-label="${t('Augmenter')}">+</button>
    </div>
    <input type="range" min="${min}" max="${max}" step="${step}" aria-label="${label}">
  </div>`);
  const field = node.querySelector('input[type=number]');
  const range = node.querySelector('input[type=range]');
  let current = value;
  const set = (next, from) => {
    current = Math.round(Math.min(Math.max(next, min), Math.max(max, next)) * 100) / 100;
    if (from !== field) field.value = current;
    if (from !== range) range.value = current;
    range.style.setProperty('--fill', `${Math.min(100, (current - min) / (max - min) * 100)}%`);
    onChange?.(current);
  };
  range.addEventListener('input', () => set(Number(range.value), range));
  field.addEventListener('input', () => {
    const typed = Number(field.value.replace(',', '.'));
    if (field.value !== '' && typed >= min) set(typed, field);
  });
  field.addEventListener('change', () => set(Number(field.value) || min));
  onAction(node, {});
  node.querySelectorAll('[data-d]').forEach(b => b.addEventListener('click', () => set(current + Number(b.dataset.d) * nudge)));
  set(value);
  return { node, get value() { return current; } };
}

export const icons = {
  calendar: new Raw('<svg viewBox="0 0 24 24"><path fill="currentColor" d="M7 2a1 1 0 0 1 1 1v1h8V3a1 1 0 1 1 2 0v1h.5A3.5 3.5 0 0 1 22 7.500V8H2v-.5A3.5 3.5 0 0 1 5.500 4H6V3a1 1 0 0 1 1-1ZM2 10h20v7.500a3.5 3.5 0 0 1-3.500 3.500h-13A3.5 3.5 0 0 1 2 17.500Z"/></svg>'),
  flame: new Raw('<svg viewBox="0 0 24 24"><path fill="currentColor" d="M12.500 2c.6 3.5 2.4 5 4 6.800 1.500 1.700 2.500 3.500 2.500 5.700a7 7 0 0 1-14 0c0-2.400 1.100-4.200 2.600-5.700.2 1.400.9 2.400 2 2.900C9 8 10 4.500 12.500 2Z"/></svg>'),
  home: new Raw('<svg viewBox="0 0 24 24"><path fill="currentColor" d="M10.700 3.200a2 2 0 0 1 2.600 0l7 6A2 2 0 0 1 21 10.700V19a2 2 0 0 1-2 2h-4v-6H9v6H5a2 2 0 0 1-2-2v-8.300a2 2 0 0 1 .7-1.500Z"/></svg>'),
  user: new Raw('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9.500"/><circle cx="12" cy="9.500" r="3.200"/><path d="M6 19c1.300-2.600 3.500-3.800 6-3.800s4.700 1.200 6 3.800"/></svg>'),
  settings: new Raw('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h9M19 7h1M4 17h1M11 17h9"/><circle cx="16" cy="7" r="2.6"/><circle cx="8" cy="17" r="2.6"/></svg>'),
  search: new Raw('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.8-3.8"/></svg>'),
  ai: new Raw('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M10 3l2 5.500 5.500 2-5.500 2-2 5.500-2-5.500-5.500-2 5.500-2zM18 15l1 2.500 2.500 1-2.500 1-1 2.500-1-2.500-2.500-1 2.500-1z"/></svg>'),
  eye: new Raw('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 12s3.500-7 10-7 10 7 10 7-3.500 7-10 7-10-7-10-7z"/><circle cx="12" cy="12" r="3"/></svg>'),
  eyeOff: new Raw('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 12s3.500-7 10-7 10 7 10 7-3.500 7-10 7-10-7-10-7z"/><circle cx="12" cy="12" r="3"/><path d="M4 3l16 18"/></svg>'),
  barcode: new Raw('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M3 8V5h4M17 5h4v3M21 16v3h-4M7 19H3v-3M7 9v6M10.5 9v6M14 9v6M17 9v6"/></svg>'),
  custom: new Raw('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 20l4-1L19 8a2.100 2.100 0 0 0-3-3L5 16Z"/><path d="M14 7l3 3M5 4v4M3 6h4"/></svg>'),
};

export const foodName = f => (lang === 'en' && f.name_en) || f.name;
