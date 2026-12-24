// Lecture d'un code-barres avec l'appareil photo (ZXing compilé en WebAssembly, servi par Yaziou).
import { el, guard, html, onAction, openLayer } from './core.js';
import { t } from './i18n.js';

const OPTIONS = { formats: ['EAN13', 'EAN8', 'UPCA', 'UPCE'], tryHarder: true, maxNumberOfSymbols: 1 };
let library;

function loadLibrary() {
  library ??= new Promise((resolve, reject) => {
    const script = document.createElement('script');
    script.src = '/vendor/zxing-reader.js';
    script.onload = () => {
      // Sans cela la librairie télécharge son module sur un CDN tiers.
      window.ZXingWASM.prepareZXingModule({ overrides: { locateFile: (path, prefix) =>
        path.endsWith('.wasm') ? '/vendor/zxing_reader.wasm' : prefix + path } });
      resolve(window.ZXingWASM);
    };
    script.onerror = () => { library = undefined; script.remove(); reject(new Error(t('Impossible de charger le lecteur.'))); };
    document.head.append(script);
  });
  return library;
}

async function decode(source, width, height, canvas) {
  const scale = Math.min(1, 1600 / Math.max(width, height));
  canvas.width = Math.round(width * scale);
  canvas.height = Math.round(height * scale);
  const context = canvas.getContext('2d', { willReadFrequently: true });
  context.drawImage(source, 0, 0, canvas.width, canvas.height);
  const [result] = await (await loadLibrary()).readBarcodes(context.getImageData(0, 0, canvas.width, canvas.height), OPTIONS);
  return result?.isValid ? result.text : null;
}

export function openScanner(onCode) {
  const node = el(html`<div class="page scanner">
    <header class="bar-top"><button class="round" data-action="back" aria-label="${t('Retour')}">‹</button>
      <h3>${t('Scanner un code-barres')}</h3><span></span></header>
    <div class="viewport"><video playsinline muted autoplay></video><i></i></div>
    <p class="muted center-text status">${t('Démarrage de l’appareil photo…')}</p>
    <button class="primary ghost" data-action="photo">${t('Choisir une photo')}</button>
    <input type="file" accept="image/*" capture="environment" hidden>
  </div>`);
  const video = node.querySelector('video'), status = node.querySelector('.status'), input = node.querySelector('input');
  const canvas = document.createElement('canvas');
  let stream, timer, done = false;

  const stop = () => {
    done = true;
    clearTimeout(timer);
    stream?.getTracks().forEach(track => track.stop());
  };
  const close = openLayer(node, { onClose: stop });
  const found = code => {
    if (done) return;
    stop();
    navigator.vibrate?.(80);
    // Attendre la fermeture avant d'ouvrir autre chose (historique du navigateur).
    addEventListener('popstate', () => onCode(code), { once: true });
    close();
  };

  const loop = async () => {
    if (done) return;
    try {
      const code = video.readyState >= 2 && await decode(video, video.videoWidth, video.videoHeight, canvas);
      if (code) return found(code);
    } catch (error) {
      status.textContent = error.message;
      return;
    }
    timer = setTimeout(loop, 150);
  };

  onAction(node, { back: () => close(), photo: () => input.click() });
  input.addEventListener('change', guard(async () => {
    const file = input.files[0];
    input.value = '';
    if (!file) return;
    const image = await createImageBitmap(file);
    const code = await decode(image, image.width, image.height, canvas);
    if (code) found(code);
    else status.textContent = t('Aucun code-barres lisible sur cette photo.');
  }));

  (async () => {
    try {
      if (!navigator.mediaDevices?.getUserMedia) throw new Error('unsupported');
      const media = await navigator.mediaDevices.getUserMedia({ audio: false,
        video: { facingMode: { ideal: 'environment' }, width: { ideal: 1280 }, height: { ideal: 720 } } });
      if (done) return media.getTracks().forEach(track => track.stop());
      stream = media;
      video.srcObject = media;
      await video.play();
      status.textContent = t('Placez le code-barres dans le cadre.');
      loop();
    } catch (error) {
      console.error(error);
      status.textContent = error.name === 'NotAllowedError'
        ? t('Accès à l’appareil photo refusé : autorisez-le dans les réglages, ou choisissez une photo.')
        : t('Appareil photo indisponible : choisissez une photo.');
    }
  })();
}
