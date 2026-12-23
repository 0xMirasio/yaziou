import { VERSION, api, addDays, closeAll, dial, el, fmt, formatDate, guard, html, onAction, openLayer, parseDate, iso, today } from './core.js';

export function showAuth(root, onDone) {
  let mode = localStorage.getItem('yaziou.known') ? 'login' : 'register';
  const draw = () => {
    const register = mode === 'register';
    root.replaceChildren(el(html`<main class="auth">
      <img src="/icons/icon-192.png" alt="" class="logo">
      <h1>Yaziou</h1><span class="version">v${VERSION}</span>
      <p class="muted">${register ? 'Créez votre compte pour commencer.' : 'Content de vous revoir.'}</p>
      <form novalidate>
        <input name="username" placeholder="Identifiant ou e-mail" autocomplete="username" autocapitalize="none" spellcheck="false" required>
        <input name="password" type="password" placeholder="Mot de passe${register ? ' (8 caractères min.)' : ''}" autocomplete="${register ? 'new-password' : 'current-password'}" required>
        <p class="form-error" role="alert"></p>
        <button class="primary">${register ? 'Créer mon compte' : 'Se connecter'}</button>
      </form>
      <button class="link" data-action="switch">${register ? 'J’ai déjà un compte' : 'Créer un compte'}</button>
    </main>`));
    const main = root.firstElementChild;
    onAction(main, { switch: () => { mode = register ? 'login' : 'register'; draw(); } });
    main.querySelector('form').addEventListener('submit', async event => {
      event.preventDefault();
      const form = event.target, button = form.querySelector('button');
      button.disabled = true;
      try {
        await api('POST', '/' + mode, Object.fromEntries(new FormData(form)));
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
    sex: profile.sex, age: profile.age, height_cm: profile.height_cm, weight: profile.weight,
    target_weight: profile.target_weight, deficit: profile.deficit,
    target_date: profile.target_date > today() ? profile.target_date : nextYear(),
  } : { sex: null, age: 30, height_cm: 170, weight: 70, target_weight: null, deficit: 300, target_date: nextYear() };

  const number = (key, options) => () => dial({ ...options, value: data[key], onChange: v => data[key] = v }).node;
  const steps = [
    { title: 'Vous êtes…', hint: 'Pour estimer votre métabolisme.', body: () => {
      const node = el(html`<div class="choices">${[['f', '👩', 'Femme'], ['m', '👨', 'Homme']].map(([v, i, t]) =>
        html`<button class="choice ${data.sex === v ? 'on' : ''}" data-action="sex" data-v="${v}"><span>${i}</span>${t}</button>`)}</div>`);
      onAction(node, { sex: button => { data.sex = button.dataset.v; go(1); } });
      return node;
    } },
    { title: 'Votre âge', body: number('age', { min: 15, max: 100, unit: 'ans', label: 'Âge' }) },
    { title: 'Votre taille', body: number('height_cm', { min: 120, max: 220, unit: 'cm', label: 'Taille' }) },
    { title: 'Votre poids actuel', body: number('weight', { min: 35, max: 200, step: 0.1, unit: 'kg', label: 'Poids' }) },
    { title: 'Votre objectif de poids', body: () => {
      data.target_weight ??= Math.max(35, Math.round(data.weight - 5));
      return number('target_weight', { min: 35, max: 200, step: 0.1, nudge: 0.5, unit: 'kg', label: 'Objectif' })();
    } },
    { title: 'Déficit souhaité', hint: 'Calories retirées chaque jour. 300 kcal est un rythme doux.',
      body: number('deficit', { min: 0, max: 1000, step: 50, unit: 'kcal', label: 'Déficit' }) },
    { title: 'Objectif pour quand ?', body: () => {
      const node = el(html`<div><input type="date" class="big-date" min="${addDays(today(), 1)}" value="${data.target_date}" aria-label="Date cible">
        <p class="muted pace"></p></div>`);
      const input = node.querySelector('input');
      const pace = () => {
        const days = Math.round((parseDate(data.target_date) - parseDate(today())) / 86400000);
        const needed = Math.round((data.weight - data.target_weight) * 7700 / days);
        node.querySelector('.pace').textContent = needed > 0
          ? `Pour atteindre ${fmt(data.target_weight, 1)} kg le ${formatDate(data.target_date, { day: 'numeric', month: 'long', year: 'numeric' })}, il faut un déficit moyen d’environ ${fmt(needed)} kcal par jour (vous avez choisi ${fmt(data.deficit)}).`
          : '';
      };
      input.addEventListener('change', () => { data.target_date = input.value || nextYear(); pace(); });
      pace();
      return node;
    } },
  ];

  let index = 0;
  const node = el(html`<main class="setup">
    <header><button class="round" data-action="back" aria-label="Retour">‹</button>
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
    node.querySelector('[data-action=next]').textContent = index < steps.length - 1 ? 'Continuer' : 'Calculer mon objectif';
    node.querySelector('.form-error').textContent = '';
  };
  const go = delta => { index += delta; draw(delta); };

  let close;
  const finish = result => {
    const summary = el(html`<main class="setup done">
      <div class="burst">🎯</div>
      <h2>Votre objectif</h2>
      <p class="huge">${fmt(result.kcal)}</p><p class="muted">kcal par jour</p>
      <p class="muted">Métabolisme de base ${fmt(result.bmr)} · dépense estimée ${fmt(result.tdee)} (activité légère) · déficit ${fmt(result.deficit)}</p>
      ${result.floored ? html`<p class="warning">Objectif relevé au minimum conseillé de ${fmt(result.kcal)} kcal.</p>` : ''}
      <button class="primary">C’est parti</button>
    </main>`);
    node.replaceWith(summary);
    summary.querySelector('button').addEventListener('click', guard(async () => { close?.(); await onDone(); }));
  };
  onAction(node, {
    back: () => index ? go(-1) : close?.(),
    next: guard(async button => {
      if (index === 0 && !data.sex) { node.querySelector('.form-error').textContent = 'Choisissez une option.'; return; }
      if (index < steps.length - 1) return go(1);
      button.disabled = true;
      try { finish(await api('PUT', '/profile', { ...data, today: today() })); }
      finally { button.disabled = false; }
    }),
  });

  if (profile) close = openLayer(node);
  else { closeAll(); root.replaceChildren(node); }
  draw(1);
}
