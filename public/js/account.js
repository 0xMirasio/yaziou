import { VERSION, api, addDays, closeAll, dial, el, fmt, formatDate, guard, html, onAction, openLayer, parseDate, iso, today, icons } from './core.js';
import { lang, setLang, t } from './i18n.js';

// Champ mot de passe avec un œil pour l'afficher.
const passwordField = (name, label, autocomplete) => html`<div class="password">
  <input name="${name}" type="password" placeholder="${label}" aria-label="${label}" autocomplete="${autocomplete}" autocapitalize="none" spellcheck="false" required>
  <button type="button" data-action="reveal" aria-label="${t('Afficher le mot de passe')}" aria-pressed="false">${icons.eye}</button></div>`;

export function showAuth(root, onDone) {
  let mode = localStorage.getItem('yaziou.known') ? 'login' : 'register';
  const draw = () => {
    const register = mode === 'register';
    root.replaceChildren(el(html`<main class="auth">
      <img src="/icons/icon-192.png" alt="" class="logo">
      <h1>Yaziou</h1><span class="version">v${VERSION}</span>
      <p class="muted">${register ? t('Créez votre compte pour commencer.') : t('Content de vous revoir.')}</p>
      <form novalidate>
        <input name="username" placeholder="${t('Identifiant ou e-mail')}" autocomplete="username" autocapitalize="none" spellcheck="false" required>
        ${passwordField('password', register ? t('Mot de passe (8 caractères min.)') : t('Mot de passe'), register ? 'new-password' : 'current-password')}
        ${register ? passwordField('confirm', t('Confirmez le mot de passe'), 'new-password') : ''}
        <p class="form-error" role="alert"></p>
        <button class="primary">${register ? t('Créer mon compte') : t('Se connecter')}</button>
      </form>
      <button class="link" data-action="switch">${register ? t('J’ai déjà un compte') : t('Créer un compte')}</button>
      <button class="link" data-action="lang">${lang === 'fr' ? 'English' : 'Français'}</button>
    </main>`));
    const main = root.firstElementChild;
    onAction(main, {
      reveal: button => {
        const input = button.previousElementSibling, show = input.type === 'password';
        input.type = show ? 'text' : 'password';
        button.innerHTML = String(show ? icons.eyeOff : icons.eye);
        button.setAttribute('aria-pressed', show);
      },
      switch: () => { mode = register ? 'login' : 'register'; draw(); },
      lang: () => { setLang(lang === 'fr' ? 'en' : 'fr'); draw(); },
    });
    main.querySelector('form').addEventListener('submit', async event => {
      event.preventDefault();
      const form = event.target, button = form.querySelector('.primary');
      const { confirm, ...fields } = Object.fromEntries(new FormData(form));
      if (register && confirm !== fields.password) {
        form.querySelector('.form-error').textContent = t('Les deux mots de passe sont différents.');
        return;
      }
      button.disabled = true;
      try {
        await api('POST', '/' + mode, { ...fields, lang });
        localStorage.setItem('yaziou.known', '1');
        await onDone();
      } catch (error) {
        form.querySelector('.form-error').textContent = error.message;
        button.disabled = false;
      }
    });
  };
  draw();
}

// Assistant de configuration ; sert aussi à modifier un profil existant (dans un calque).
export function showSetup(root, profile, onDone) {
  const nextYear = () => { const d = new Date(); d.setFullYear(d.getFullYear() + 1); return iso(d); };
  const data = profile ? {
    mode: profile.mode, sex: profile.sex, age: profile.age, height_cm: profile.height_cm, weight: profile.weight,
    target_weight: profile.target_weight, deficit: profile.deficit,
    target_date: profile.target_date > today() ? profile.target_date : nextYear(),
  } : { mode: null, sex: null, age: 30, height_cm: 170, weight: 70, target_weight: null, deficit: 300, target_date: nextYear() };

  const number = (key, options) => () => dial({ ...options, value: data[key], onChange: v => data[key] = v }).node;
  const gain = () => data.mode === 'gain';
  const steps = [
    { title: t('Votre but ?'), body: () => {
      const node = el(html`<div class="choices">${[['loss', '📉', t('Perdre du poids')], ['gain', '💪', t('Prise de masse')]].map(([v, i, text]) =>
        html`<button class="choice ${data.mode === v ? 'on' : ''}" data-action="mode" data-v="${v}"><span>${i}</span>${text}</button>`)}</div>`);
      onAction(node, { mode: button => {
        if (data.mode !== button.dataset.v) data.target_weight = profile && profile.mode === button.dataset.v ? profile.target_weight : null;
        data.mode = button.dataset.v;
        go(1);
      } });
      return node;
    } },
    { title: t('Vous êtes…'), hint: t('Pour estimer votre métabolisme.'), body: () => {
      const node = el(html`<div class="choices">${[['f', '👩', t('Femme')], ['m', '👨', t('Homme')]].map(([v, i, text]) =>
        html`<button class="choice ${data.sex === v ? 'on' : ''}" data-action="sex" data-v="${v}"><span>${i}</span>${text}</button>`)}</div>`);
      onAction(node, { sex: button => { data.sex = button.dataset.v; go(1); } });
      return node;
    } },
    { title: t('Votre âge'), body: number('age', { min: 15, max: 100, unit: t('ans'), label: t('Âge') }) },
    { title: t('Votre taille'), body: number('height_cm', { min: 120, max: 220, unit: 'cm', label: t('Taille') }) },
    { title: t('Votre poids actuel'), body: number('weight', { min: 35, max: 200, step: 0.1, unit: 'kg', label: t('Poids') }) },
    { title: t('Votre objectif de poids'), body: () => {
      data.target_weight ??= Math.min(200, Math.max(35, Math.round(data.weight + (gain() ? 5 : -5))));
      return number('target_weight', { min: 35, max: 200, step: 0.1, nudge: 0.5, unit: 'kg', label: t('Objectif') })();
    } },
    { get title() { return gain() ? t('Surplus souhaité') : t('Déficit souhaité'); },
      get hint() { return gain() ? t('Calories ajoutées chaque jour. 250 à 500 kcal limitent la prise de gras.') : t('Calories retirées chaque jour. 300 kcal est un rythme doux.'); },
      body: () => number('deficit', { min: 0, max: 1000, step: 50, unit: 'kcal', label: gain() ? t('Surplus') : t('Déficit') })() },
    { title: t('Objectif pour quand ?'), body: () => {
      const node = el(html`<div><input type="date" class="big-date" min="${addDays(today(), 1)}" value="${data.target_date}" aria-label="${t('Date cible')}">
        <p class="muted pace"></p></div>`);
      const input = node.querySelector('input');
      const pace = () => {
        const days = Math.round((parseDate(data.target_date) - parseDate(today())) / 86400000);
        const needed = Math.round((gain() ? data.target_weight - data.weight : data.weight - data.target_weight) * 7700 / days);
        node.querySelector('.pace').textContent = needed > 0
          ? t(gain() ? 'Pour atteindre {weight} kg le {date}, il faut un surplus moyen d’environ {needed} kcal par jour (vous avez choisi {chosen}).'
              : 'Pour atteindre {weight} kg le {date}, il faut un déficit moyen d’environ {needed} kcal par jour (vous avez choisi {chosen}).', { weight: fmt(data.target_weight, 1), date: formatDate(data.target_date, { day: 'numeric', month: 'long', year: 'numeric' }), needed: fmt(needed), chosen: fmt(data.deficit) })
          : '';
      };
      input.addEventListener('change', () => { data.target_date = input.value || nextYear(); pace(); });
      pace();
      return node;
    } },
  ];

  let index = 0;
  const node = el(html`<main class="setup">
    <header><button class="round" data-action="back" aria-label="${t('Retour')}">‹</button>
      <div class="progress"><i></i></div><span class="version">v${VERSION}</span></header>
    <section></section>
    <p class="form-error" role="alert"></p>
    <button class="primary" data-action="next"></button>
  </main>`);
  const draw = direction => {
    const step = steps[index];
    const slide = el(html`<div class="slide ${direction < 0 ? 'from-left' : ''}"><h2>${step.title}</h2><p class="muted">${step.hint || ''}</p></div>`);
    slide.append(step.body());
    node.querySelector('section').replaceChildren(slide);
    node.querySelector('.progress i').style.width = `${(index + 1) / steps.length * 100}%`;
    node.querySelector('[data-action=back]').style.visibility = index || profile ? '' : 'hidden';
    node.querySelector('[data-action=next]').textContent = index < steps.length - 1 ? t('Continuer') : t('Calculer mon objectif');
    node.querySelector('.form-error').textContent = '';
  };
  const go = delta => { index += delta; draw(delta); };

  let close;
  const finish = result => {
    const summary = el(html`<main class="setup done">
      <div class="burst">🎯</div>
      <h2>${t('Votre objectif')}</h2>
      <p class="huge">${fmt(result.kcal)}</p><p class="muted">${t('kcal par jour')}</p>
      <p class="muted">${t('Métabolisme de base {bmr} · dépense estimée {tdee} (activité légère) · {word} {deficit}',
        { bmr: fmt(result.bmr), tdee: fmt(result.tdee), deficit: fmt(result.deficit), word: gain() ? t('surplus') : t('déficit') })}</p>
      ${result.floored ? html`<p class="warning">${t('Objectif relevé au minimum conseillé de {kcal} kcal.', { kcal: fmt(result.kcal) })}</p>` : ''}
      <button class="primary">${t('C’est parti')}</button>
    </main>`);
    node.replaceWith(summary);
    summary.querySelector('button').addEventListener('click', guard(async () => { close?.(); await onDone(); }));
  };
  onAction(node, {
    back: () => index ? go(-1) : close?.(),
    next: guard(async button => {
      const error = message => node.querySelector('.form-error').textContent = message;
      if ((index === 0 && !data.mode) || (index === 1 && !data.sex)) return error(t('Choisissez une option.'));
      if (index < steps.length - 1) return go(1);
      button.disabled = true;
      try { finish(await api('PUT', '/profile', { ...data, today: today() })); }
      catch (failure) { error(failure.message); }
      finally { button.disabled = false; }
    }),
  });

  if (profile) close = openLayer(node);
  else { closeAll(); root.replaceChildren(node); }
  draw(1);
}
