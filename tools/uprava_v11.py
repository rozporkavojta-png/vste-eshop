"""Jednorázová úprava (v11): ostré otáčení – čtvercový výřez 720×720 jen s produktem, zobrazený nejvýš ve skutečné velikosti
ve sloupci produktu (ne roztažený přes celou scénu, takže nejde pod text); nadpisy s větším řádkováním."""
import os
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def uprav(soubor, zameny):
    p = os.path.join(K, soubor); s = open(p, encoding="utf-8").read()
    for a, b in zameny:
        assert a in s, (soubor, a[:70]); s = s.replace(a, b, 1)
    open(p, "w", encoding="utf-8").write(s)
uprav("tools/otocky.py", [
 ('scale=1280:720"', 'crop=720:720:280:0"'), ('"-quality", "78"', '"-quality", "92"'),
])
uprav("index.html", [
 ('<div class="scena-lepiva">${video ? `<canvas class="otocka-platno" width="1280" height="720" aria-hidden="true"></canvas>` : ""}', '<div class="scena-lepiva">'),
 ('`<div class="scena-produkt"><img class="scena-foto"', '`<div class="scena-produkt">${video ? `<canvas class="otocka-platno" width="720" height="720" aria-hidden="true"></canvas>` : ""}<img class="scena-foto"'),
 ('.drawImage(im, 0, 0, 1280, 720); s.classList.add("bezi");', '.drawImage(im, 0, 0, 720, 720); s.classList.add("bezi");'),
])
uprav("produkt.html", [
 ('id="otocka-detail" width="1280" height="720"', 'id="otocka-detail" width="720" height="720"'),
 ('c.getContext("2d").drawImage(im, 0, 0, 1280, 720);', 'c.getContext("2d").drawImage(im, 0, 0, 720, 720);'),
 ('popis: "360° – otoč si ho"', 'popis: "360°"'),
])
c = os.path.join(K, "css", "sceny.css"); t = open(c, encoding="utf-8").read()
assert "v11" not in t
t += '''

/* ---------- v11: ostré otáčení – čtverec 720 px ve sloupci produktu, nikdy větší než skutečná velikost ---------- */
html .s-prod.ma-video { --bg: var(--vino-2, #4d0f14) !important; }
html .s-prod .scena-produkt .otocka-platno, html .s-prod.ma-video:has(.naopak) .scena-produkt .otocka-platno {
  position: absolute; inset: auto; left: 50%; top: 50%; width: min(100%, 74vh, 720px); height: auto; aspect-ratio: 1; object-fit: contain;
  transform: translate(-50%, -50%); opacity: 0; transition: opacity .35s; pointer-events: none; z-index: 1;
  -webkit-mask-image: radial-gradient(closest-side, #000 80%, transparent 100%); mask-image: radial-gradient(closest-side, #000 80%, transparent 100%); }
html .s-prod.ma-video.bezi .scena-produkt .otocka-platno { opacity: 1; }
html .s-prod.ma-video.bezi.jina-barva .scena-produkt .otocka-platno { opacity: 0; }
html .s-prod:not(.s-tymy) .scena-foto { max-height: min(100%, 720px); }
/* nadpisy: verzálky s háčky a čárkami se nesmí dotýkat řádku nad sebou; dlouhá slova se vejdou */
html[data-svet="vino"] .scena.s-prod h2 { line-height: 1.08; font-size: clamp(44px, min(6.6vw, 13vh), 116px); overflow-wrap: normal; text-wrap: balance; padding-top: .08em; }
.s-prod .scena-text { min-width: 0; }
@media (max-width: 860px) {
  html .s-prod .scena-produkt .otocka-platno, html .s-prod.ma-video:has(.naopak) .scena-produkt .otocka-platno { width: min(100%, 46vh, 720px); transform: translate(-50%, -50%); }
  html[data-svet="vino"] .scena.s-prod h2 { font-size: clamp(34px, 10.5vw, 58px); line-height: 1.1; }
  .s-prod .scena-produkt { height: 100%; min-height: 0; }
  .s-prod .scena-text { gap: 10px; padding-bottom: 26px; }
}
'''
open(c, "w", encoding="utf-8").write(t)
c = os.path.join(K, "css", "stranky.css"); t = open(c, encoding="utf-8").read()
t += '''
/* v11: otáčení na detailu – čtverec, nikdy větší než 720 px (ostré) */
.hlavni-render .otocka-detail { width: min(100%, 720px); height: auto; aspect-ratio: 1; object-fit: contain; margin: auto; }
'''
open(c, "w", encoding="utf-8").write(t)
print("ok")
