"""Jednorázová úprava (v9): první scéna – mikina se posunem otáčí o 360° (sekvence z videa Google Flow), pak mění barvy."""
import os
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(K, "index.html"); s = open(p, encoding="utf-8").read()
assert "otocka-platno" not in s, "už upraveno"

a = '''<span class="rozliti" id="rozliti" aria-hidden="true"></span>'''
assert a in s
s = s.replace(a, '''<canvas class="otocka-platno" id="otocka-platno" width="1280" height="720" aria-hidden="true"></canvas>''' + a, 1)

# barvy podle posunu: první část scény patří otáčení vínové mikiny
a = '''    obleceni: t => nastavBarvu(barvy[Math.min(barvy.length - 1, Math.floor(t * barvy.length))]),'''
assert a in s
s = s.replace(a, '''    obleceni: t => { nastavBarvu(t < .5 ? barvy[0] : t < .75 ? barvy[1] : barvy[2]); otoc(Math.min(1, t / .46)); },''', 1)
a = '''  let aktBarva = "";'''
assert a in s
s = s.replace(a, '''  /* otáčení mikiny: 48 snímků z videa (img/mikina-otocka), kreslí se na plátno přes celou scénu */
  const op = $("#otocka-platno"), octx = op.getContext("2d"), ON = 48, osn = []; let oposl = -1, onacteno = 0;
  const otoc = u => { const i = Math.round(u * (ON - 1)) % ON, im = osn[i]; if (!im || !im.complete || !im.naturalWidth || i === oposl) return; oposl = i; octx.drawImage(im, 0, 0, 1280, 720); };
  for (let i = 0; i < ON; i++) { const im = new Image(); im.src = `img/mikina-otocka/f${String(i + 1).padStart(2, "0")}.webp`;
    im.onload = () => { if (++onacteno === ON) s1.classList.add("ma-otocku"); if (i === 0) { oposl = -1; otoc(0); } }; osn.push(im); }
  let aktBarva = "";''', 1)
# kolečka barev: nové polohy skoku
s = s.replace('data-skok="0.1" style="--b:#8a181b"', 'data-skok="0.05" style="--b:#8a181b"').replace('data-skok="0.5" style="--b:#1b1b1f"', 'data-skok="0.62" style="--b:#1b1b1f"').replace('data-skok="0.9" style="--b:#e6dac6"', 'data-skok="0.9" style="--b:#e6dac6"')
open(p, "w", encoding="utf-8").write(s)

c = os.path.join(K, "css", "sceny.css"); t = open(c, encoding="utf-8").read()
t += '''

/* ---------- v9: otáčení mikiny posunem (sekvence z videa přes celou scénu) ---------- */
.s-obleceni { height: 380vh; }
.otocka-platno { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; object-position: 50% 50%; z-index: 0; opacity: 0; transition: opacity .5s; pointer-events: none; transform: translateX(14%) scale(1.12); transform-origin: 50% 50%; }
.s-obleceni.ma-otocku[data-barva="Vínová"] .otocka-platno { opacity: 1; }
/* když běží otáčení, výřezy mikin se schovají (vínová je na plátně) */
.s-obleceni.ma-otocku[data-barva="Vínová"] .mikiny { opacity: 0; }
.mikiny { transition: opacity .4s; }
.s-obleceni.ma-otocku[data-barva="Vínová"] { --bg: #6c1017 !important; }
.s-obleceni.ma-otocku[data-barva="Vínová"] .scena-lepiva::after { display: none; }
@media (max-width: 860px) {
  .s-obleceni { height: 340vh; }
  .otocka-platno { transform: translateY(-14%) scale(1.5); }
}
@media (prefers-reduced-motion: reduce) { .s-obleceni { height: auto; } }
'''
open(c, "w", encoding="utf-8").write(t)
print("ok")
