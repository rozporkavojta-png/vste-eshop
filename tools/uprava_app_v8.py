"""Jednorázová úprava js/app.js (v8): let produktu do košíku, tečky barev na kartě, přechody mezi stránkami, plynulé rolování."""
import os
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(K, "js", "app.js"); s = open(p, encoding="utf-8").read()
assert "letDoKosiku" not in s, "už upraveno"

# 1) let do košíku + poskočení počitadla
a = "  ulozKosik(k);\n  if (otevrit) otevriSupl();\n}"
assert a in s
s = s.replace(a, "  ulozKosik(k);\n  letDoKosiku(id);\n  if (otevrit) setTimeout(otevriSupl, MENE_POHYBU ? 0 : 420);\n}", 1)
a = "function cenaBalicku(b) {"
s = s.replace(a, '''/* let fotky produktu do košíku (FLIP přes Web Animations API) + poskočení počitadla */
const MENE_POHYBU = matchMedia("(prefers-reduced-motion: reduce)").matches;
function letDoKosiku(id) {
  const cil = $(".kosik-tl"); if (!cil || MENE_POHYBU) return;
  const img = [...$$(`#render img, img[data-vt="${id}"]`)].find(i => { const r = i.getBoundingClientRect(); return r.width > 20 && r.bottom > 0 && r.top < innerHeight; });
  cil.animate([{ transform: "scale(1)" }, { transform: "scale(1.18)" }, { transform: "scale(1)" }], { duration: 380, delay: 380, easing: "ease-out" });
  if (!img) return;
  const a = img.getBoundingClientRect(), b = cil.getBoundingClientRect(), k = img.cloneNode();
  k.dataset.vt = ""; k.id = ""; k.className = "";
  k.style.cssText = `position:fixed;left:${a.left}px;top:${a.top}px;width:${a.width}px;height:${a.height}px;object-fit:contain;z-index:90;pointer-events:none;view-transition-name:none;filter:drop-shadow(0 20px 20px rgba(0,0,0,.2))`;
  document.body.append(k);
  const dx = b.left + b.width / 2 - (a.left + a.width / 2), dy = b.top + b.height / 2 - (a.top + a.height / 2);
  const let_ = k.animate([{ transform: "translate(0,0) scale(1)", opacity: 1 }, { transform: `translate(${dx * .5}px,${dy * .2 - 40}px) scale(.5)`, opacity: 1, offset: .5 },
    { transform: `translate(${dx}px,${dy}px) scale(.06)`, opacity: .2 }], { duration: 620, easing: "cubic-bezier(.5,0,.2,1)" });
  let_.onfinish = () => k.parentNode && k.parentNode.removeChild(k);
}
''' + a, 1)

# 2) karta: jméno pro přechod mezi stránkami, barevné tečky
a = "      ${obrazek(p)}${akceFoto(p)}"
assert a in s
s = s.replace(a, '''      ${obrazek(p).replace("<img ", `<img data-vt="${p.id}" style="view-transition-name:p-${p.id}" `)}${akceFoto(p)}''', 1)
a = "      <h3>${esc(p.nazev)}</h3>"
assert a in s
s = s.replace(a, a + '''
      ${p.fotoVarianty ? `<span class="tecky-barev" aria-label="Barvy">${p.varianty.map(b => `<button type="button" data-tecka="${esc(b)}" data-foto="${fotoId(p, b)}" style="--b:${BARVY_TECEK[b] || "#999"}" aria-label="${esc(b)}"></button>`).join("")}</span>` : ""}''', 1)
a = "function kartaProduktu(p) {"
assert a in s
s = s.replace(a, 'const BARVY_TECEK = { "Vínová": "#8a181b", "Černá": "#1b1b1f", "Krémová": "#e6dac6", "Tmavě šedá": "#3a3a3f", "Bílá": "#f2efe9" };\n' + a, 1)

# 3) delegace kliknutí: tečky barev na kartě přepnou fotku a odkaz
a = '  const tp = e.target.closest("[data-pridat]");'
assert a in s
s = s.replace(a, '''  const tb = e.target.closest("[data-tecka]");
  if (tb) { e.preventDefault(); const k = tb.closest(".karta"), im = k.querySelector(".karta-obr > img[data-vt]"), od = k.querySelector("a.plocha");
    if (im) im.src = `img/produkty/${tb.dataset.foto}.webp`;
    if (od) { const u = new URL(od.href); u.searchParams.set("v", tb.dataset.tecka); od.href = u.pathname.split("/").pop() + u.search; }
    k.querySelectorAll("[data-tecka]").forEach(t => t.setAttribute("aria-pressed", t === tb)); return; }
''' + a, 1)

# 4) plynulé rolování (Lenis) – jen na počítači s myší
a = 'document.addEventListener("DOMContentLoaded", () => {\n  const h = $("#hlavicka");'
assert a in s
s = s.replace(a, '''/* plynulé rolování kolečkem (Lenis, js/vendor) – jen myš/trackpad; dotyk nechává nativní. Při otevřeném panelu stojí. */
if (!MENE_POHYBU && matchMedia("(hover: hover) and (pointer: fine)").matches) {
  const sk = document.createElement("script"); sk.src = "js/vendor/lenis.min.js";
  sk.onload = () => { try { const l = window.lenis = new Lenis({ autoRaf: true, anchors: true, lerp: 0.11 });
    new MutationObserver(() => document.documentElement.classList.contains("zamceno") ? l.stop() : l.start()).observe(document.documentElement, { attributes: true, attributeFilter: ["class"] }); } catch {} };
  document.head.append(sk);
}

''' + a, 1)
open(p, "w", encoding="utf-8").write(s)
print("ok")
