"""Jednorázová úprava (v12): otáčení jako video převíjené posunem / tažením (plynulé, ostré), videa i pro další barvy."""
import os
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def mezi(s, a, b, nove):
    i = s.index(a); j = s.index(b, i); return s[:i] + nove + s[j:]
p = os.path.join(K, "index.html"); s = open(p, encoding="utf-8").read()
assert "smycka" not in s
VID = '<video class="otocka-platno" muted playsinline preload="auto" tabindex="-1" aria-hidden="true"></video>'
for a, b in [
 ('video = OTOCKY.has(p.id) && !dres, od =', 'klic0 = fotoId(p) || p.id, video = OTOCKY.has(klic0) && !dres, od ='),
 ('${video ? `<canvas class="otocka-platno" width="720" height="720" aria-hidden="true"></canvas>` : ""}', '${video ? `' + VID + '` : ""}'),
 ('data-id="${p.id}" id="scena-${p.id}"', 'data-id="${p.id}" data-klic="${klic0}" id="scena-${p.id}"'),
 ('s.style.setProperty("--t", t.toFixed(4)); kresli(s, t);', 's.style.setProperty("--t", t.toFixed(4)); { const o = stav.get(s); if (o) o.cil = t; }'),
]:
    assert a in s, a[:60]; s = s.replace(a, b, 1)
s = mezi(s, "  /* ---- otáčení: snímky se načtou", "  function krok() {", '''  /* ---- otáčení: čtvercové video se převíjí podle posunu; čas se k cíli dotahuje plynule (žádné skoky po snímcích) ---- */
  const stav = new Map();
  const nastavVideo = (s, k) => { const v = s.querySelector(".otocka-platno"); if (!v || v.dataset.klic === k) return; v.dataset.klic = k; s.classList.remove("bezi");
    if (OTOCKY_BG[k]) s.style.setProperty("--video-bg", OTOCKY_BG[k]); v.src = `img/otocky/${k}.mp4`; v.load(); };
  const nacti = s => { if (stav.has(s) || !s.classList.contains("ma-video")) return; const v = s.querySelector(".otocka-platno"), o = { v, cil: 0, akt: 0 }; stav.set(s, o);
    v.addEventListener("seeked", () => s.classList.add("bezi")); v.addEventListener("loadeddata", () => { v.currentTime = Math.max(.001, o.akt); });
    nastavVideo(s, s.dataset.klic); };
  const smycka = () => { for (const [, o] of stav) { const v = o.v; if (!v.duration || v.readyState < 2) continue;
      const cil = o.cil * (v.duration - .07); o.akt += (cil - o.akt) * .22; if (Math.abs(cil - o.akt) < .004) o.akt = cil;
      if (!v.seeking && Math.abs(v.currentTime - o.akt) > .012) v.currentTime = o.akt; }
    requestAnimationFrame(smycka); };
  requestAnimationFrame(smycka);

''')
s = mezi(s, "  /* ---- barvy: jiná než hlavní barva", "  /* ---- dres: vlastní jméno", '''  /* ---- barvy: barva s vlastním videem se otáčí dál, jinak se ukáže její fotka ---- */
  $("#sceny").addEventListener("click", e => { const b = e.target.closest("[data-barva]"); if (!b) return;
    const s = b.closest(".scena"), p = produkt(s.dataset.id), barva = b.dataset.barva, k = fotoId(p, barva) || p.id, maVideo = s.classList.contains("ma-video") && OTOCKY.has(k);
    s.querySelectorAll("[data-barva]").forEach(x => x.setAttribute("aria-pressed", x === b)); s.querySelector(".barva-nazev").textContent = barva;
    s.querySelector(".scena-foto").src = `img/produkty/${k}.webp`;
    s.classList.toggle("jina-barva", !maVideo); if (maVideo) { nacti(s); nastavVideo(s, k); }
    s.querySelector(".scena-odkaz").href = `produkt.html?id=${p.id}&v=${encodeURIComponent(barva)}`; });

''')
s = s.replace('const mene = matchMedia("(prefers-reduced-motion: reduce)").matches, N = 48;', 'const mene = matchMedia("(prefers-reduced-motion: reduce)").matches;')
open(p, "w", encoding="utf-8").write(s)

p = os.path.join(K, "produkt.html"); s = open(p, encoding="utf-8").read()
for a, b in [
 ('if (typeof OTOCKY !== "undefined" && OTOCKY.has(p.id)) fotky.splice(1, 0, { src: `img/otocky/${p.id}/f01.webp`, popis: "360°", typ: "otocka" });',
  'const otKlic = () => { const k = fotoId(p, v) || p.id; return OTOCKY.has(k) ? k : (fotoId(p) || p.id); };\n  if (typeof OTOCKY !== "undefined" && OTOCKY.has(fotoId(p) || p.id)) fotky.splice(1, 0, { src: pack(fotoId(p) || p.id), popis: "360°", typ: "otocka" });'),
 ('`<canvas class="otocka-detail" id="otocka-detail" width="720" height="720" aria-label="${esc(p.nazev)} – otáčení"></canvas>',
  '`<video class="otocka-detail" id="otocka-detail" muted playsinline preload="auto" src="img/otocky/${otKlic()}.mp4" aria-label="${esc(p.nazev)} – otáčení"></video>'),
]:
    assert a in s, a[:60]; s = s.replace(a, b, 1)
s = mezi(s, "  const otocka = { sn: [], i: 0", "  const ukazFoto = i =>", '''  const zapojOtocku = () => { const c = $("#otocka-detail"); if (!c) return; const o = { akt: 0, cil: 0, cas: 0 }, klid = matchMedia("(prefers-reduced-motion: reduce)").matches;
    let tah = null; c.style.touchAction = "pan-y"; c.style.cursor = "grab";
    c.addEventListener("pointerdown", e => { tah = { x: e.clientX, c: o.cil }; c.setPointerCapture(e.pointerId); c.style.cursor = "grabbing"; });
    c.addEventListener("pointermove", e => { if (!tah) return; o.cil = tah.c - (e.clientX - tah.x) / 420; o.cas = performance.now(); });   // 420 px tahu = celá otočka
    const konec = () => { tah = null; c.style.cursor = "grab"; }; c.addEventListener("pointerup", konec); c.addEventListener("pointercancel", konec);
    const samo = () => { if (!document.body.contains(c)) return; const d = c.duration;
      if (d && c.readyState >= 2) { if (!tah && !klid && performance.now() - o.cas > 2500) o.cil += .0022;
        o.akt += (o.cil - o.akt) * .25; const t = (((o.akt % 1) + 1) % 1) * (d - .07); if (!c.seeking && Math.abs(c.currentTime - t) > .012) c.currentTime = t; }
      requestAnimationFrame(samo); };
    requestAnimationFrame(samo); };
''')
open(p, "w", encoding="utf-8").write(s)
print("ok")
