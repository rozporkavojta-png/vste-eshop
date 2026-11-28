"""Jednorázová úprava index.html (v8): vlastní jméno a číslo na dresu, kruhové rozlití barvy u mikiny, nápověda k posunu."""
import os
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(K, "index.html"); s = open(p, encoding="utf-8").read()
assert "dres-jmeno" not in s, "už upraveno"

# dres: záda bez jména + živý text
a = '''        <img class="zada" src="img/produkty/dres-black-dogs-zada.webp" alt="Dres Black Dogs zezadu se jménem a číslem" width="900" height="900">'''
assert a in s
s = s.replace(a, '''        <div class="zada"><img src="img/produkty/dres-black-dogs-zada-cisty.webp" alt="Dres Black Dogs zezadu" width="900" height="900">
          <span class="dres-napis" id="dres-napis-jmeno" aria-hidden="true">NOVÁK</span><span class="dres-cislo" id="dres-napis-cislo" aria-hidden="true">17</span></div>''', 1)
a = '''        <p class="scena-cena" data-cena="dres-black-dogs"></p>'''
assert a in s
s = s.replace(a, '''        <div class="dres-pole"><label>Jméno<input id="dres-jmeno" maxlength="10" value="Novák" autocomplete="off" spellcheck="false"></label>
          <label>Číslo<input id="dres-cislo" inputmode="numeric" maxlength="2" value="17" autocomplete="off"></label></div>
''' + a, 1)

# mikina: vrstva pro rozlití barvy
a = '''    <div class="scena-lepiva"><div class="obal scena-obsah">
      <div class="scena-text">
        <span class="nadpisek">Oblečení</span>'''
assert a in s
s = s.replace(a, '''    <div class="scena-lepiva"><span class="rozliti" id="rozliti" aria-hidden="true"></span><div class="obal scena-obsah">
      <div class="scena-text">
        <span class="nadpisek">Oblečení</span>''', 1)
a = '''        <a class="scena-odkaz" id="mikina-odkaz" href="produkt.html?id=mikina">Vybrat velikost</a>
      </div>'''
assert a in s
s = s.replace(a, a + '''
      <span class="posun-napoveda" aria-hidden="true">posouvej</span>''', 1)

# skript: rozlití barvy + dres
a = '''    s1.dataset.barva = b; $("#barva-nazev").textContent = b;'''
assert a in s
s = s.replace(a, '''    rozlij(b); $("#barva-nazev").textContent = b;''', 1)
a = '''  let aktBarva = "";'''
assert a in s
s = s.replace(a, '''  /* barva pozadí se rozlije v kruhu zpod mikiny (místo prolnutí) */
  const BG = { "Vínová": "#8a181b", "Černá": "#232327", "Krémová": "#e6dac6" }, vrstva = $("#rozliti"); let prvni = true;
  const rozlij = b => { if (prvni || mene || !vrstva.animate) { prvni = false; s1.dataset.barva = b; return; }
    vrstva.style.background = BG[b]; vrstva.style.display = "block"; s1.dataset.text = b;
    const stred = innerWidth > 860 ? "66% 54%" : "50% 36%";
    vrstva.animate([{ clipPath: `circle(0% at ${stred})` }, { clipPath: `circle(150% at ${stred})` }], { duration: 750, easing: "cubic-bezier(.3,0,.2,1)" })
      .onfinish = () => { s1.dataset.barva = b; vrstva.style.display = "none"; }; };
  /* dres: vlastní jméno a číslo se píše rovnou na záda; při psaní se dres otočí zády */
  const s2 = $(".s-tymy"), pisDres = () => { const j = $("#dres-jmeno").value.trim().toUpperCase() || "TVOJE JMÉNO", c = $("#dres-cislo").value.replace(/\\D/g, "").slice(0, 2) || "00";
    $("#dres-napis-jmeno").textContent = j; $("#dres-napis-jmeno").style.setProperty("--zn", Math.max(5, j.length)); $("#dres-napis-cislo").textContent = c; };
  ["dres-jmeno", "dres-cislo"].forEach(id => { $("#" + id).addEventListener("input", pisDres);
    $("#" + id).addEventListener("focus", () => { const r = s2.getBoundingClientRect(), d = r.height - innerHeight; if (-r.top / d < .82) scrollTo({ top: scrollY + r.top + d * .9, behavior: mene ? "auto" : "smooth" }); }); });
  pisDres();
  let aktBarva = "";''', 1)
open(p, "w", encoding="utf-8").write(s)

c = os.path.join(K, "css", "sceny.css"); t = open(c, encoding="utf-8").read()
t += '''

/* ---------- v8: rozlití barvy, jméno na dresu, nápověda, papírové zrno ---------- */
.rozliti { position: absolute; inset: 0; z-index: 0; display: none; pointer-events: none; }
.scena-obsah { position: relative; z-index: 1; }
/* barva textu se přepne hned, pozadí až po dolití kruhu */
.s-obleceni[data-text="Vínová"], .s-obleceni[data-text="Černá"] { --ink: #fff; }
.s-obleceni[data-text="Krémová"] { --ink: #231a16; }
.scena-lepiva { transition: color .4s; }
/* jméno a číslo na zádech dresu (souřadnice v procentech fotky) */
.otocka-vnitrek .zada { position: absolute; inset: 0; transform: rotateY(180deg); backface-visibility: hidden; -webkit-backface-visibility: hidden; container-type: inline-size; }
.otocka-vnitrek .zada img { transform: none; }
.dres-napis, .dres-cislo { position: absolute; left: 50%; transform: translateX(-50%); color: #fff; font-family: var(--font-nadpis); text-transform: uppercase; white-space: nowrap; line-height: 1; pointer-events: none; }
.dres-napis { top: 20.5%; font-weight: 700; font-size: min(7.6cqw, calc(46cqw / var(--zn, 5))); letter-spacing: .05em; }
.dres-cislo { top: 31%; font-weight: 800; font-size: 31cqw; letter-spacing: -.02em; -webkit-text-stroke: 1.1cqw #8a181b; paint-order: stroke fill; text-shadow: 0 .4cqw .6cqw rgba(0, 0, 0, .35); }
.dres-pole { display: flex; gap: 18px; align-items: end; }
.dres-pole label { display: grid; gap: 4px; font-size: 12px; letter-spacing: .14em; text-transform: uppercase; opacity: .9; }
.dres-pole input { width: 190px; height: 46px; background: none; border: 0; border-bottom: 1px solid currentColor; border-radius: 0; color: inherit; font: 500 22px var(--font-nadpis); text-transform: uppercase; letter-spacing: .04em; padding: 0 2px; outline-offset: 4px; }
.dres-pole label + label input { width: 70px; }
.dres-pole input:focus { border-bottom-width: 2px; }
/* nápověda k posunu na první scéně */
.posun-napoveda { position: absolute; left: var(--okraj); bottom: 18px; font-size: 12px; letter-spacing: .2em; text-transform: uppercase; opacity: calc(.7 - var(--t) * 6); display: inline-flex; align-items: center; gap: 12px; }
.posun-napoveda::after { content: ""; width: 1px; height: 34px; background: currentColor; animation: posun 1.6s ease-in-out infinite; transform-origin: top; }
@keyframes posun { 0% { transform: scaleY(0); } 50% { transform: scaleY(1); } 100% { transform: scaleY(1) translateY(34px); opacity: 0; } }
/* jemné papírové zrno přes celou stránku (statické, neklikatelné) */
html[data-styl="volny"] body::after { content: ""; position: fixed; inset: 0; z-index: 60; pointer-events: none; opacity: .05; mix-blend-mode: multiply;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='220' height='220'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 .9 0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E"); }
@media (max-width: 860px) {
  .dres-pole input { width: 150px; height: 44px; font-size: 19px; }
  .posun-napoveda { display: none; }
}
'''
open(c, "w", encoding="utf-8").write(t)

# společné: přechody mezi stránkami, tečky barev na kartě
c = os.path.join(K, "css", "styl.css"); t = open(c, encoding="utf-8").read()
t += '''

/* ---------- v8: přechod mezi stránkami (fotka produktu přeletí z katalogu na detail) ---------- */
@view-transition { navigation: auto; }
::view-transition-group(*) { animation-duration: .42s; animation-timing-function: cubic-bezier(.3, 0, .2, 1); }
@media (prefers-reduced-motion: reduce) { ::view-transition-group(*), ::view-transition-old(*), ::view-transition-new(*) { animation: none !important; } }
/* tečky barev přímo na kartě (mikina) */
.tecky-barev { display: flex; gap: 8px; margin-top: 6px; position: relative; z-index: 2; grid-column: 1 / -1; }
.tecky-barev button { width: 26px; height: 26px; display: grid; place-items: center; }
.tecky-barev button::before { content: ""; width: 14px; height: 14px; border-radius: 50%; background: var(--b); box-shadow: 0 0 0 1px rgba(127, 127, 127, .55); transition: transform .15s; }
.tecky-barev button:hover::before, .tecky-barev button[aria-pressed="true"]::before { transform: scale(1.35); box-shadow: 0 0 0 1px var(--b), 0 0 0 3px var(--noc), 0 0 0 4px currentColor; }
'''
open(c, "w", encoding="utf-8").write(t)
print("ok")
