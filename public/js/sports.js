// Sports : ajout d'une activité et estimation des calories.
import { api, el, fmt, guard, html, onAction, openLayer, toast } from './core.js';
import { lang, t } from './i18n.js';

// [clé, icône, MET, nom français, nom anglais] — MET indicatifs d'après le Compendium of Physical Activities.
const SPORTS = [
  ['walking', '🚶', 3.5, 'Marche', 'Walking'], ['brisk_walking', '🚶', 4.8, 'Marche rapide', 'Brisk walking'],
  ['nordic_walking', '🥢', 5.5, 'Marche nordique', 'Nordic walking'], ['hiking', '🥾', 6, 'Randonnée', 'Hiking'],
  ['jogging', '🏃', 7, 'Footing', 'Jogging'], ['running', '🏃', 9.8, 'Course à pied', 'Running'],
  ['sprint', '💨', 12.5, 'Course rapide / fractionné', 'Fast running / intervals'], ['trail', '⛰️', 9, 'Trail', 'Trail running'],
  ['cycling', '🚴', 7.5, 'Vélo', 'Cycling'], ['cycling_easy', '🚲', 4, 'Vélo tranquille', 'Leisurely cycling'],
  ['road_cycling', '🚴', 10, 'Vélo de route', 'Road cycling'], ['mtb', '🚵', 8.5, 'VTT', 'Mountain biking'],
  ['exercise_bike', '🚲', 7, 'Vélo d’appartement', 'Exercise bike'], ['spinning', '🚲', 8.5, 'Spinning / RPM', 'Spinning'],
  ['elliptical', '🌀', 5, 'Vélo elliptique', 'Elliptical'], ['rowing_machine', '🚣', 7, 'Rameur', 'Rowing machine'],
  ['stairs', '🪜', 8.8, 'Montée d’escaliers', 'Stair climbing'], ['jump_rope', '🪢', 11.8, 'Corde à sauter', 'Jump rope'],
  ['weights', '🏋️', 5, 'Musculation', 'Weight training'], ['weights_light', '🏋️', 3.5, 'Musculation légère', 'Light weight training'],
  ['crossfit', '🏋️', 8, 'CrossFit', 'CrossFit'], ['hiit', '🔥', 8, 'HIIT / circuit training', 'HIIT / circuit training'],
  ['bodyweight', '🤸', 4, 'Poids du corps (pompes, abdos)', 'Bodyweight exercises'], ['calisthenics', '🤸', 6, 'Street workout', 'Calisthenics'],
  ['fitness', '💪', 5.5, 'Fitness / cardio', 'Fitness / cardio'], ['aerobics', '🤾', 7.3, 'Aérobic / step', 'Aerobics / step'],
  ['zumba', '💃', 6.5, 'Zumba', 'Zumba'], ['dance', '💃', 5, 'Danse', 'Dancing'], ['ballet', '🩰', 5, 'Danse classique', 'Ballet'],
  ['yoga', '🧘', 2.5, 'Yoga', 'Yoga'], ['pilates', '🧘', 3, 'Pilates', 'Pilates'], ['stretching', '🙆', 2.3, 'Étirements', 'Stretching'],
  ['tai_chi', '☯️', 3, 'Tai-chi', 'Tai chi'], ['swimming', '🏊', 6, 'Natation', 'Swimming'], ['swimming_fast', '🏊', 9.8, 'Natation intensive', 'Vigorous swimming'],
  ['aquagym', '💦', 5.3, 'Aquagym', 'Water aerobics'], ['water_polo', '🤽', 10, 'Water-polo', 'Water polo'],
  ['diving', '🤿', 7, 'Plongée', 'Scuba diving'], ['surfing', '🏄', 3, 'Surf', 'Surfing'], ['paddle_board', '🏄', 6, 'Stand up paddle', 'Stand-up paddling'],
  ['windsurf', '🏄', 5, 'Planche à voile', 'Windsurfing'], ['kitesurf', '🪁', 7, 'Kitesurf', 'Kitesurfing'], ['sailing', '⛵', 3, 'Voile', 'Sailing'],
  ['kayak', '🛶', 5, 'Canoë / kayak', 'Canoe / kayak'], ['rowing', '🚣', 6, 'Aviron', 'Rowing'],
  ['football', '⚽', 8, 'Football', 'Football (soccer)'], ['futsal', '⚽', 8, 'Futsal / foot à 5', 'Futsal / 5-a-side'],
  ['basketball', '🏀', 6.5, 'Basket-ball', 'Basketball'], ['handball', '🤾', 8, 'Handball', 'Handball'], ['volleyball', '🏐', 4, 'Volley-ball', 'Volleyball'],
  ['beach_volley', '🏐', 8, 'Beach-volley', 'Beach volleyball'], ['rugby', '🏉', 8.3, 'Rugby', 'Rugby'],
  ['american_football', '🏈', 8, 'Football américain', 'American football'], ['baseball', '⚾', 5, 'Baseball / softball', 'Baseball / softball'],
  ['cricket', '🏏', 4.8, 'Cricket', 'Cricket'], ['field_hockey', '🏑', 7.8, 'Hockey sur gazon', 'Field hockey'],
  ['ice_hockey', '🏒', 8, 'Hockey sur glace', 'Ice hockey'], ['ultimate', '🥏', 8, 'Ultimate frisbee', 'Ultimate frisbee'],
  ['tennis', '🎾', 7.3, 'Tennis', 'Tennis'], ['padel', '🎾', 6, 'Padel', 'Padel'], ['table_tennis', '🏓', 4, 'Tennis de table', 'Table tennis'],
  ['badminton', '🏸', 5.5, 'Badminton', 'Badminton'], ['squash', '🎾', 7.3, 'Squash', 'Squash'], ['pelota', '🤾', 8, 'Pelote basque', 'Basque pelota'],
  ['golf', '⛳', 4.8, 'Golf', 'Golf'], ['petanque', '🎯', 3, 'Pétanque', 'Pétanque'], ['bowling', '🎳', 3.8, 'Bowling', 'Bowling'],
  ['archery', '🏹', 4.3, 'Tir à l’arc', 'Archery'], ['boxing', '🥊', 7.8, 'Boxe', 'Boxing'], ['punching_bag', '🥊', 5.5, 'Sac de frappe', 'Punching bag'],
  ['kickboxing', '🥋', 10, 'Kickboxing / boxe thaï', 'Kickboxing / Muay Thai'], ['mma', '🤼', 10, 'MMA', 'MMA'],
  ['judo', '🥋', 10, 'Judo / jiu-jitsu', 'Judo / jiu-jitsu'], ['karate', '🥋', 10, 'Karaté / taekwondo', 'Karate / taekwondo'],
  ['wrestling', '🤼', 6, 'Lutte', 'Wrestling'], ['fencing', '🤺', 6, 'Escrime', 'Fencing'],
  ['climbing', '🧗', 7.5, 'Escalade', 'Climbing'], ['bouldering', '🧗', 8, 'Bloc', 'Bouldering'],
  ['horse_riding', '🏇', 5.5, 'Équitation', 'Horse riding'], ['gymnastics', '🤸', 3.8, 'Gymnastique', 'Gymnastics'],
  ['athletics', '🏅', 6, 'Athlétisme', 'Athletics'], ['triathlon', '🏅', 9, 'Triathlon', 'Triathlon'],
  ['skiing', '⛷️', 7, 'Ski alpin', 'Downhill skiing'], ['cross_country_ski', '🎿', 9, 'Ski de fond', 'Cross-country skiing'],
  ['snowboard', '🏂', 5.3, 'Snowboard', 'Snowboarding'], ['snowshoeing', '❄️', 5.3, 'Raquettes à neige', 'Snowshoeing'],
  ['ice_skating', '⛸️', 7, 'Patin à glace', 'Ice skating'], ['rollerblading', '🛼', 7.5, 'Roller', 'Rollerblading'],
  ['skateboard', '🛹', 5, 'Skateboard', 'Skateboarding'], ['scooter', '🛴', 3.5, 'Trottinette (sans moteur)', 'Kick scooter'],
  ['gardening', '🌱', 3.8, 'Jardinage', 'Gardening'], ['housework', '🧹', 3.3, 'Ménage intensif', 'Heavy housework'],
  ['other', '🏆', 5, 'Autre activité', 'Other activity'],
];

const byKey = Object.fromEntries(SPORTS.map(s => [s[0], s]));
const nameOf = sport => sport[lang === 'en' ? 4 : 3];
export const sportInfo = key => {
  const sport = byKey[key] || byKey.other;
  return { icon: sport[1], name: nameOf(sport) };
};
export const durationText = minutes => minutes < 60 ? `${minutes} min` : `${Math.floor(minutes / 60)} h ${String(minutes % 60).padStart(2, '0')}`;

// Calories en plus du repos (MET − 1), déjà compté dans l'objectif du jour.
const estimate = (met, weight, minutes) => Math.round((met - 1) * weight * minutes / 60);

export function openSportForm(key, { weight, garmin, initial, onSave }) {
  const sport = byKey[key] || byKey.other;
  const start = initial?.minutes ?? 30;
  let manual = Boolean(initial) && initial.kcal !== estimate(sport[2], weight, initial.minutes);
  const node = el(html`<div class="sheet"><div class="grip"></div>
    <div class="food-head"><em>${sport[1]}</em><span><strong>${nameOf(sport)}</strong><small>${t('Durée')}</small></span></div>
    <form novalidate>
      <div class="duration">
        <label><input name="hours" inputmode="numeric" value="${Math.floor(start / 60)}" aria-label="${t('Heures')}"> h</label>
        <label><input name="minutes" inputmode="numeric" value="${start % 60}" aria-label="${t('Minutes')}"> min</label>
      </div>
      <label class="burn">${t('Calories brûlées (estimation modifiable)')}
        <input name="kcal" inputmode="numeric" value="${initial?.kcal ?? estimate(sport[2], weight, start)}"></label>
      ${garmin ? html`<p class="muted">${t('Garmin est connecté : n’ajoutez pas une activité déjà enregistrée par votre montre, elle serait comptée deux fois.')}</p>` : ''}
      <p class="form-error" role="alert"></p>
      <button class="primary">${initial ? t('Enregistrer') : t('Ajouter')}</button>
    </form></div>`);
  const close = openLayer(node, { sheet: true });
  const form = node.querySelector('form');
  const read = name => Number(form[name].value.trim() || 0);
  const duration = () => read('hours') * 60 + read('minutes');
  form.addEventListener('input', event => {
    if (event.target.name === 'kcal') manual = event.target.value.trim() !== '';
    else if (!manual && Number.isFinite(duration())) form.kcal.value = estimate(sport[2], weight, duration());
  });
  form.addEventListener('submit', async event => {
    event.preventDefault();
    const button = form.querySelector('.primary');
    button.disabled = true;
    try {
      await onSave({ sport: sport[0], minutes: duration(), kcal: read('kcal') });
      close();
      toast(initial ? t('Modifié') : t('Ajouté'));
    } catch (error) {
      node.querySelector('.form-error').textContent = error.message;
      button.disabled = false;
    }
  });
}

const simplify = text => text.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();

export function openSports({ date, weight, garmin, onChange }) {
  const node = el(html`<div class="page"><header class="bar-top"><button class="round" data-action="back" aria-label="${t('Retour')}">‹</button>
    <h3>${t('Activité sportive')}</h3><span></span></header>
    <input type="search" placeholder="${t('Rechercher un sport')}" autocomplete="off" aria-label="${t('Rechercher un sport')}">
    <ul class="foods"></ul></div>`);
  const input = node.querySelector('input'), list = node.querySelector('.foods');
  const draw = () => {
    const query = simplify(input.value.trim());
    const found = SPORTS.filter(s => simplify(nameOf(s)).includes(query) || s[0] === 'other');
    list.innerHTML = String(html`${found.map(s => html`<li><button data-action="pick" data-key="${s[0]}"><em>${s[1]}</em>
      <span><strong>${nameOf(s)}</strong><small>${t('environ {kcal} kcal / h', { kcal: fmt(estimate(s[2], weight, 60)) })}</small></span></button></li>`)}`);
  };
  const close = openLayer(node);
  input.addEventListener('input', draw);
  onAction(node, {
    back: () => close(),
    pick: button => openSportForm(button.dataset.key, { weight, garmin, onSave: async values => {
      await api('POST', '/sports', { date, ...values });
      // Après la fermeture de la feuille, revenir à l'accueil.
      addEventListener('popstate', () => { close(); guard(onChange)(); }, { once: true });
    } }),
  });
  draw();
}
