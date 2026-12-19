// Builds assets/stats.svg from the real contribution calendar.
// Runs in GitHub Actions (GITHUB_TOKEN). MOCK=1 renders sample data for local previews.
import { writeFileSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
const HERE = dirname(fileURLToPath(import.meta.url));
const font = (w) => readFileSync(join(HERE, "fonts", `GeistMono-${w}.woff2`)).toString("base64");

const LOGIN = process.env.GH_LOGIN || "Skyhunter03";
const OUT = process.argv[2] || "assets/stats.svg";

async function fetchDays() {
  if (process.env.MOCK) {
    const days = [];
    const start = new Date(Date.UTC(2025, 11, 20));
    for (let i = 0; i < 365; i++) {
      const d = new Date(start.getTime() + i * 86400000);
      const n = Math.max(0, Math.round(10 + 9 * Math.sin(i / 9) + (i % 7) * 1.5 - (i % 41 === 0 ? 30 : 0)));
      days.push({ date: d.toISOString().slice(0, 10), count: n });
    }
    return days;
  }
  const query = `query($login:String!){ user(login:$login){ contributionsCollection{ contributionCalendar{ weeks{ contributionDays{ date contributionCount } } } } } }`;
  const res = await fetch("https://api.github.com/graphql", {
    method: "POST",
    headers: { Authorization: `bearer ${process.env.GITHUB_TOKEN}`, "Content-Type": "application/json", "User-Agent": "profile-stats" },
    body: JSON.stringify({ query, variables: { login: LOGIN } }),
  });
  const json = await res.json();
  if (!json.data) throw new Error(JSON.stringify(json));
  return json.data.user.contributionsCollection.contributionCalendar.weeks
    .flatMap((w) => w.contributionDays)
    .map((d) => ({ date: d.date, count: d.contributionCount }));
}

function stats(days) {
  const total = days.reduce((s, d) => s + d.count, 0);
  let longest = 0, run = 0;
  for (const d of days) { run = d.count > 0 ? run + 1 : 0; longest = Math.max(longest, run); }
  // current streak: today may still be empty, so start from yesterday in that case
  let i = days.length - 1;
  if (days[i] && days[i].count === 0) i--;
  let current = 0;
  for (; i >= 0 && days[i].count > 0; i--) current++;
  const best = days.reduce((m, d) => (d.count > m.count ? d : m), { count: 0, date: "" });
  const active = days.filter((d) => d.count > 0).length;
  return { total, longest, current, best, active, last: days.slice(-42) };
}

const fmt = (n) => n.toLocaleString("en-US");

// odometer: each digit spins two full turns before landing
function odometer(value, x, y, size, color, delay) {
  const s = fmt(value);
  const cw = size * 0.62, ch = size * 1.18;
  let out = "", cx = x;
  [...s].forEach((c, k) => {
    if (c === ",") {
      out += `<text x="${(cx - cw * 0.22).toFixed(1)}" y="${y}" class="num" font-size="${size}" fill="${color}">,</text>`;
      cx += cw * 0.42;
      return;
    }
    const d = Number(c);
    const strip = Array.from({ length: 30 }, (_, j) => `<text x="${cx}" y="${y + j * ch}" class="num" font-size="${size}" fill="${color}">${j % 10}</text>`).join("");
    const target = (20 + d) * ch;
    const id = `od${Math.round(x)}_${k}`;
    out += `<clipPath id="${id}"><rect x="${cx - 2}" y="${y - size * 0.92}" width="${cw + 4}" height="${ch}"/></clipPath>` +
      `<g clip-path="url(#${id})"><g class="spin" style="--t:-${target.toFixed(1)}px;animation-delay:${(delay + k * 0.09).toFixed(2)}s">${strip}</g></g>`;
    cx += cw;
  });
  return out;
}

function render(st) {
  const W = 1200, H = 300;
  const LIME = "#b4ff39", CYAN = "#3cf0d6", AMBER = "#ffb02e", MUTED = "#8b949e";
  const cards = [
    { label: "contributions · past year", value: st.total, color: LIME, x: 40 },
    { label: "current streak", value: st.current, color: CYAN, x: 345 },
    { label: "longest streak", value: st.longest, color: AMBER, x: 560 },
  ];
  let body = "";
  cards.forEach((c, i) => {
    body += `<g class="fade" style="animation-delay:${0.15 + i * 0.15}s">` +
      `<text x="${c.x}" y="92" class="lbl">${c.label}</text>` +
      odometer(c.value, c.x, 158, 58, c.color, 0.35 + i * 0.2) + `</g>`;
  });
  // 6-week bar chart, bars grow in
  const bx = 800, by = 182, bw = 6, gap = 2.5, bh = 104;
  const max = Math.max(1, ...st.last.map((d) => d.count));
  st.last.forEach((d, i) => {
    const h = Math.max(2, (d.count / max) * bh);
    const col = d.count === 0 ? "#21262d" : d.count / max > 0.66 ? LIME : d.count / max > 0.33 ? "#5fb31f" : "#2f6b14";
    body += `<rect class="bar" x="${(bx + i * (bw + gap)).toFixed(1)}" y="${(by - h).toFixed(1)}" width="${bw}" height="${h.toFixed(1)}" rx="2" fill="${col}" style="animation-delay:${(0.6 + i * 0.025).toFixed(3)}s"/>`;
  });
  body += `<text x="${bx}" y="62" class="lbl">last 6 weeks</text>`;
  const updated = new Date().toISOString().slice(0, 10);
  body += `<text x="40" y="236" class="foot">${fmt(st.active)} active days · best day ${st.best.count} contributions</text>` +
    `<text x="${W - 40}" y="270" class="foot" text-anchor="end">auto-updated ${updated} via GitHub Actions</text>`;
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">
<style>
  @font-face { font-family: "GM"; font-weight: 400; src: url(data:font/woff2;base64,${font("Regular")}) format("woff2"); }
  @font-face { font-family: "GM"; font-weight: 700; src: url(data:font/woff2;base64,${font("Bold")}) format("woff2"); }
  text { font-family: "GM", ui-monospace, Menlo, Consolas, monospace; }
  .num { font-weight: 700; letter-spacing: -1px; }
  .lbl { font-size: 15px; fill: ${MUTED}; }
  .foot { font-size: 13px; fill: #6e7681; }
  .spin { transform: translateY(0); animation: spin 2.2s cubic-bezier(.15,.85,.25,1) forwards; }
  @keyframes spin { to { transform: translateY(var(--t)); } }
  .fade { opacity: 0; animation: fade .6s ease forwards; }
  @keyframes fade { to { opacity: 1; } }
  .bar { transform-box: fill-box; transform-origin: bottom; transform: scaleY(0); animation: grow .7s cubic-bezier(.2,.9,.2,1.2) forwards; }
  @keyframes grow { to { transform: scaleY(1); } }
</style>
<rect width="${W}" height="${H}" rx="14" fill="#0d1117"/>
<rect x=".5" y=".5" width="${W - 1}" height="${H - 1}" rx="13.5" fill="none" stroke="#30363d"/>
<line x1="760" y1="40" x2="760" y2="200" stroke="#21262d"/>
${body}
</svg>`;
}

const days = await fetchDays();
writeFileSync(OUT, render(stats(days)));
console.log("wrote", OUT);
