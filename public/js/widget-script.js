// Script Scriptable (iOS) généré pour un compte : reprend la carte « Résumé » de l'accueil.
export function widgetScript({ url, token, lang }) {
  const labels = lang === 'en'
    ? { eaten: 'Eaten', left: 'Remaining', over: 'Over', burned: 'Burned', carbs: 'Carbs', protein: 'Protein', fat: 'Fat',
        offline: 'offline', denied: 'Widget token refused: copy the script again from Yaziou.', unreachable: 'Yaziou is unreachable.' }
    : { eaten: 'Mangées', left: 'Restantes', over: 'En trop', burned: 'Brûlées', carbs: 'Glucides', protein: 'Protéines', fat: 'Lipides',
        offline: 'hors ligne', denied: 'Jeton du widget refusé : recopiez le script depuis Yaziou.', unreachable: 'Yaziou est injoignable.' };
  return `// Yaziou — widget Scriptable. Contient votre jeton (lecture seule) : ne le partagez pas.
const URL_YAZIOU = ${JSON.stringify(url)};
const TOKEN = ${JSON.stringify(token)};
const L = ${JSON.stringify(labels)};
` + String.raw`
const WHITE = new Color("#ffffff"), MUTED = new Color("#b9bcbe"), ACCENT = new Color("#73fbc8");
const RED = new Color("#ff5a5f"), TRACK = new Color("#5a5e60"), BACKGROUND = new Color("#272829");

const now = new Date();
const two = n => String(n).padStart(2, "0");
const today = now.getFullYear() + "-" + two(now.getMonth() + 1) + "-" + two(now.getDate());
const files = FileManager.local();
const cache = files.joinPath(files.cacheDirectory(), "yaziou-widget.json");

async function load() {
  let status = 0;
  try {
    const request = new Request(URL_YAZIOU + "/api/widget?date=" + today);
    request.headers = { Authorization: "Bearer " + TOKEN };
    request.timeoutInterval = 15;
    const data = await request.loadJSON();
    status = request.response.statusCode;
    if (status === 200) {
      files.writeString(cache, JSON.stringify(data));
      return { data };
    }
  } catch (error) {}
  if (status === 401) return { error: L.denied };
  // Sans réseau : dernières valeurs connues du jour.
  if (files.fileExists(cache)) {
    const data = JSON.parse(files.readString(cache));
    if (data.date === today) return { data, offline: true };
  }
  return { error: L.unreachable };
}

function text(dc, value, x, y, width, size, color, bold) {
  dc.setFont(bold ? Font.boldSystemFont(size) : Font.systemFont(size));
  dc.setTextColor(color);
  dc.setTextAlignedCenter();
  dc.drawTextInRect(String(value), new Rect(x, y, width, size * 1.35));
}

// Arc de 270° ouvert vers le bas, comme sur l'accueil.
function arc(dc, cx, cy, radius, ratio, color, width) {
  const point = i => {
    const angle = (135 + 270 * i) * Math.PI / 180;
    return new Point(cx + radius * Math.cos(angle), cy + radius * Math.sin(angle));
  };
  const points = [];
  for (let i = 0; i <= 90; i++) points.push(point(ratio * i / 90));
  const path = new Path();
  path.addLines(points);
  dc.addPath(path);
  dc.setStrokeColor(color);
  dc.setLineWidth(width);
  dc.strokePath();
  dc.setFillColor(color);
  for (const p of [points[0], points[90]]) dc.fillEllipse(new Rect(p.x - width / 2, p.y - width / 2, width, width));
}

function gauge(dc, data, cx, cy, radius) {
  const ratio = data.goal ? data.eaten / data.goal : 0;
  const over = data.left < 0, color = over ? RED : ACCENT;
  arc(dc, cx, cy, radius, 1, TRACK, 14);
  if (ratio > 0) arc(dc, cx, cy, radius, Math.min(ratio, 1), color, 14);
  text(dc, Math.abs(data.left).toLocaleString(), cx - radius, cy - 40, radius * 2, 48, over ? RED : WHITE, true);
  text(dc, over ? L.over : L.left, cx - radius, cy + 20, radius * 2, 21, MUTED);
}

function bar(dc, label, values, x, y, width) {
  const value = values[0], goal = values[1];
  const ratio = goal ? value / goal : 0;
  text(dc, label, x, y, width, 21, WHITE);
  const track = (length, color) => {
    const path = new Path();
    path.addRoundedRect(new Rect(x, y + 33, length, 12), 6, 6);
    dc.addPath(path);
    dc.setFillColor(color);
    dc.fillPath();
  };
  track(width, TRACK);
  track(Math.max(12, width * Math.min(ratio, 1)), ratio > 1 ? RED : ACCENT);
  text(dc, value + " / " + goal + " g", x, y + 52, width, 19, MUTED);
}

function draw(result, small) {
  const dc = new DrawContext();
  dc.size = new Size(small ? 340 : 720, 340);
  dc.opaque = false;
  dc.respectScreenScale = true;
  if (result.error) {
    text(dc, "Yaziou", 20, 90, dc.size.width - 40, 34, ACCENT, true);
    dc.setFont(Font.systemFont(22));
    dc.setTextColor(WHITE);
    dc.setTextAlignedCenter();
    dc.drawTextInRect(result.error, new Rect(30, 160, dc.size.width - 60, 140));
    return dc.getImage();
  }
  const data = result.data;
  if (small) {
    gauge(dc, data, 170, 165, 135);
    text(dc, result.offline ? L.offline : "Yaziou", 0, 300, 340, 20, MUTED);
    return dc.getImage();
  }
  gauge(dc, data, 360, 120, 100);
  for (const [x, value, label] of [[30, data.eaten, L.eaten], [500, data.burned, L.burned]]) {
    text(dc, value.toLocaleString(), x, 70, 190, 38, WHITE, true);
    text(dc, label, x, 120, 190, 21, MUTED);
  }
  bar(dc, L.carbs, data.carbs, 30, 235, 200);
  bar(dc, L.protein, data.protein, 260, 235, 200);
  bar(dc, L.fat, data.fat, 490, 235, 200);
  if (result.offline) text(dc, L.offline, 500, 10, 190, 17, MUTED);
  return dc.getImage();
}

const small = config.widgetFamily === "small";
const widget = new ListWidget();
widget.backgroundColor = BACKGROUND;
widget.setPadding(6, 6, 6, 6);
widget.addImage(draw(await load(), small)).centerAlignImage();
widget.url = URL_YAZIOU;
widget.refreshAfterDate = new Date(Date.now() + 15 * 60 * 1000);
Script.setWidget(widget);
if (!config.runsInWidget) await widget.presentMedium();
Script.complete();
`;
}
