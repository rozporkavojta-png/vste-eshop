"""Jednorázová úprava produkt.html a js/app.js (v10): volby s cenou (provedení / velikost / verze), barvy jako tečky,
personalizace s vlastní délkou, otáčení produktu tažením (sekvence img/otocky/<id>)."""
import os
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(K, "produkt.html"); s = open(p, encoding="utf-8").read()
assert "data-volba" not in s, "už upraveno"

def nahrad(a, b, n=1):
    global s
    assert a in s, a[:70]
    s = s.replace(a, b, n)

# stav: zvolená volba (provedení); výchozí = první (nejlevnější)
nahrad('''  let v = p.varianty.includes(param.get("v")) ? param.get("v") : (p.varianty.length === 1 ? p.varianty[0] : ""),''',
       '''  const maVolby = (p.volby || []).length > 1;
  let volba = maVolby ? ((p.volby.find(x => x.nazev === param.get("volba")) || p.volby[0]).nazev) : "";
  let v = p.varianty.includes(param.get("v")) ? param.get("v") : (p.varianty.length ? p.varianty[0] : ""),''')

# otáčení jako první položka galerie
nahrad('''  /* 3D model k otáčení''', '''  /* otáčení produktu tažením (48 snímků z videa) */
  if (typeof OTOCKY !== "undefined" && OTOCKY.has(p.id)) fotky.splice(1, 0, { src: `img/otocky/${p.id}/f01.webp`, popis: "360° – otoč si ho", typ: "otocka" });
  /* 3D model k otáčení''')
nahrad('''  const hlavni = () => { const f = fotky[aktFoto];''', '''  const hlavni = () => { const f = fotky[aktFoto];
    if (f?.typ === "otocka") return `<canvas class="otocka-detail" id="otocka-detail" width="1280" height="720" aria-label="${esc(p.nazev)} – otáčení"></canvas><span class="napoveda-3d">Táhni do stran a otoč si ho</span>`;''')
nahrad('''class="${f.typ === "foto" ? "scena-mini" : f.typ === "3d" ? "mini-3d" : ""}" aria-label''',
       '''class="${f.typ === "foto" || f.typ === "otocka" ? "scena-mini" : f.typ === "3d" ? "mini-3d" : ""}${f.typ === "otocka" ? " mini-360" : ""}" aria-label''')

# volby (provedení s cenou) a barvy jako tečky
nahrad('''        ${p.velikosti ? volby("Velikost", p.velikosti, "vel") : ""}''',
       '''        ${maVolby ? `<fieldset id="volba-volba"><legend>${esc(p.volbyNazev || "Provedení")}</legend><div class="vybery volby-cena">${p.volby.map(x =>
          `<button class="chip" type="button" data-volba="${esc(x.nazev)}" aria-pressed="false">${esc(x.nazev)}<small>${kc(x.cena)}</small></button>`).join("")}</div></fieldset>` : ""}
        ${p.velikosti ? volby("Velikost", p.velikosti, "vel") : ""}''')
nahrad('''Text personalizace (nejvýše 12 znaků)<input id="potisk-text" maxlength="12"''',
       '''Text (nejvýše ${p.persMax || 12} znaků)<input id="potisk-text" maxlength="${p.persMax || 12}" placeholder="${esc(p.persVzor || "")}"''')
nahrad('''  const item = () => ({ typ: "p", id: p.id, varianta: v, velikost: vel, pozn:''', '''  const item = () => ({ typ: "p", id: p.id, varianta: v, velikost: vel, volba, pozn:''')
nahrad('''    for (const k of ["v", "vel"]) $$("[data-" + k + "]").forEach(b => b.setAttribute("aria-pressed", b.dataset[k] === (k === "v" ? v : vel)));''',
       '''    for (const k of ["v", "vel"]) $$("[data-" + k + "]").forEach(b => b.setAttribute("aria-pressed", b.dataset[k] === (k === "v" ? v : vel)));
    $$("[data-volba]").forEach(b => b.setAttribute("aria-pressed", b.dataset.volba === volba));''')
nahrad('''    const a = e.target.closest("[data-v]"), b = e.target.closest("[data-vel]"), f = e.target.closest("[data-foto]");''',
       '''    const a = e.target.closest("[data-v]"), b = e.target.closest("[data-vel]"), f = e.target.closest("[data-foto]"), vo = e.target.closest("[data-volba]");
    if (vo) { volba = vo.dataset.volba; const fv = p.fotoVolby?.[volba], cil = pack(fv || fotoId(p, v) || p.id), k = fotky.findIndex(x => x.src === cil); if (k >= 0) ukazFoto(k); aktualizuj(); }''')
nahrad('''    pridej("p", p.id, v, n, true, { velikost: vel, pozn: item().pozn });''', '''    pridej("p", p.id, v, n, true, { velikost: vel, volba, pozn: item().pozn });''')
nahrad('''    toast(`${p.nazev}${v ? " · " + v : ""}${vel ? " · " + vel : ""} – přidáno do košíku`);''',
       '''    toast(`${p.nazev}${v ? " · " + v : ""}${volba ? " · " + volba : ""}${vel ? " · " + vel : ""} – přidáno do košíku`);''')
# fotky pro volby (např. desková verze hry) do galerie
nahrad('''  for (const g of p.galerie || [])''', '''  for (const [nazevVolby, id] of Object.entries(p.fotoVolby || {})) if (FOTKY.has(id)) fotky.push({ src: pack(id), popis: nazevVolby, typ: "produkt" });
  for (const g of p.galerie || [])''')
# URL si pamatuje i volbu
nahrad('''    vel ? u.searchParams.set("vel", vel) : u.searchParams.delete("vel");''', '''    vel ? u.searchParams.set("vel", vel) : u.searchParams.delete("vel");
    maVolby && volba !== p.volby[0].nazev ? u.searchParams.set("volba", volba) : u.searchParams.delete("volba");''')
# otáčení: po vykreslení plátna načíst snímky a zapojit tažení
nahrad('''  const ukazFoto = i => { aktFoto = i; $("#render").innerHTML = hlavni();''', '''  /* otáčení tažením: 48 snímků, vodorovný tah = otáčení, bez tahu se pomalu točí samo */
  const otocka = { sn: [], i: 0, nacteno: false, cas: 0 };
  const kresliOtocku = () => { const c = $("#otocka-detail"), im = otocka.sn[((Math.round(otocka.i) % 48) + 48) % 48]; if (c && im && im.complete && im.naturalWidth) c.getContext("2d").drawImage(im, 0, 0, 1280, 720); };
  const zapojOtocku = () => { const c = $("#otocka-detail"); if (!c) return;
    if (!otocka.sn.length) for (let k = 0; k < 48; k++) { const im = new Image(); im.src = `img/otocky/${p.id}/f${String(k + 1).padStart(2, "0")}.webp`; im.onload = () => { if (k === 0) kresliOtocku(); }; otocka.sn.push(im); }
    let tah = null; c.style.touchAction = "pan-y"; c.style.cursor = "grab";
    c.addEventListener("pointerdown", e => { tah = { x: e.clientX, i: otocka.i }; c.setPointerCapture(e.pointerId); c.style.cursor = "grabbing"; });
    c.addEventListener("pointermove", e => { if (!tah) return; otocka.i = tah.i - (e.clientX - tah.x) / 9; otocka.cas = performance.now(); kresliOtocku(); });
    const konec = () => { tah = null; c.style.cursor = "grab"; }; c.addEventListener("pointerup", konec); c.addEventListener("pointercancel", konec);
    const samo = () => { if (!document.body.contains(c)) return; if (!tah && performance.now() - otocka.cas > 2500 && !matchMedia("(prefers-reduced-motion: reduce)").matches) { otocka.i += .12; kresliOtocku(); } requestAnimationFrame(samo); };
    kresliOtocku(); requestAnimationFrame(samo); };
  const ukazFoto = i => { aktFoto = i; $("#render").innerHTML = hlavni(); zapojOtocku();''')
open(p, "w", encoding="utf-8").write(s)

# js/app.js: barvy teček z kolekce
a = os.path.join(K, "js", "app.js"); t = open(a, encoding="utf-8").read()
x = 'style="--b:${BARVY_TECEK[b] || "#999"}"'
if x in t:
    t = t.replace(x, 'style="--b:${(typeof BARVY_KOLEKCE !== "undefined" && BARVY_KOLEKCE[b]) || BARVY_TECEK[b] || "#999"}"')
    open(a, "w", encoding="utf-8").write(t)

c = os.path.join(K, "css", "stranky.css"); t = open(c, encoding="utf-8").read()
t += '''

/* ---------- v10: volby s cenou, barvy jako tečky, otáčení tažením ---------- */
.volby-cena .chip { display: inline-grid; justify-items: start; gap: 1px; padding: 6px 4px 8px; line-height: 1.25; height: auto; text-align: left; }
.volby-cena .chip small { font-size: 13px; opacity: .7; font-weight: 400; }
.hlavni-render .otocka-detail { width: 100%; height: 100%; object-fit: cover; display: block; user-select: none; }
.miniatury .mini-360 { position: relative; }
.miniatury .mini-360::after { content: "360°"; position: absolute; top: 0; left: 0; font: 600 11px/1 "Outfit", sans-serif; color: #1a0709; background: #f6ecea; padding: 4px 6px; }
'''
open(c, "w", encoding="utf-8").write(t)
print("ok")
