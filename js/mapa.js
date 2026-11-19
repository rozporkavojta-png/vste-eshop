/* Zjednodušená mapka Jihočeského kraje s místy výroby (orientační). */
function mapaKraje() {
  // [x, y] v rámci 400×300 (přibližně podle zeměpisné polohy)
  const obrys = "M120,30 L175,22 L230,40 L290,28 L345,52 L372,98 L360,150 L330,190 L305,250 L260,282 L210,270 L170,286 L120,262 L70,214 L36,170 L48,120 L80,96 L92,58 Z";
  const mista = [
    { x: 228, y: 175, n: "České Budějovice", t: "VŠTE · 3D tisk", c: "var(--modra)", velke: true },
    { x: 222, y: 150, n: "Hluboká", t: "puzzle, magnety", c: "var(--zelena)" },
    { x: 205, y: 222, n: "Český Krumlov", t: "kůže, keramika", c: "var(--med)" },
    { x: 262, y: 70,  n: "Tábor", t: "textil", c: "var(--med)" },
    { x: 160, y: 98,  n: "Písek", t: "tisk her", c: "var(--zelena)" },
    { x: 108, y: 140, n: "Strakonice", t: "pletení", c: "var(--med)" },
    { x: 128, y: 200, n: "Prachatice", t: "dřevo, šachovnice", c: "var(--zelena)" },
    { x: 318, y: 140, n: "Jindřichův Hradec", t: "med", c: "var(--zelena)" },
    { x: 160, y: 255, n: "Lipno", t: "", c: "var(--text-2)" },
    { x: 82,  y: 228, n: "Šumava", t: "balíček na výlet", c: "var(--text-2)" },
  ];
  const body = mista.map(m => `
    <circle cx="${m.x}" cy="${m.y}" r="${m.velke ? 9 : 5}" fill="${m.c}" stroke="#fff" stroke-width="2"/>
    ${m.velke ? `<circle cx="${m.x}" cy="${m.y}" r="16" fill="none" stroke="${m.c}" stroke-opacity=".35" stroke-width="2"/>` : ""}
    <text x="${m.x + (m.velke ? 20 : 9)}" y="${m.y + 4}">${m.n}</text>
    ${m.t ? `<text x="${m.x + (m.velke ? 20 : 9)}" y="${m.y + 17}" style="font-weight:500;fill:var(--text-2);font-size:10px">${m.t}</text>` : ""}`).join("");
  return `<svg viewBox="0 0 400 300" role="img" aria-label="Mapa Jihočeského kraje s místy výroby">
    <path d="${obrys}" fill="#eef1e8" stroke="#bfc8b4" stroke-width="2" stroke-linejoin="round"/>
    <path d="M70,214 C110,236 140,262 170,286" fill="none" stroke="#9db58f" stroke-width="10" stroke-opacity=".35" stroke-linecap="round"/>
    <path d="M150,262 q14,-8 30,-4" fill="none" stroke="#7fa7c9" stroke-width="5" stroke-linecap="round"/>
    <path d="M228,175 C230,140 236,110 262,70" fill="none" stroke="#7fa7c9" stroke-width="2" stroke-dasharray="3 4"/>
    ${body}
  </svg>
  <p class="mali" style="margin:8px 0 0">Orientační mapa – místa výroby jsou návrh, dodavatele je potřeba oslovit.</p>`;
}
