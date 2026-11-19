/* =====================================================================
   E-shop VŠTE – společné části všech stránek
   hlavička (mega menu, hledání s našeptávačem), košík v šuplíku, oblíbené,
   produktová karta, patička. Data jsou v js/data.js, obrázky v js/fotky.js.
   ===================================================================== */

const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => [...el.querySelectorAll(s)];
const kc = n => n.toLocaleString("cs-CZ") + " Kč";
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const produkt = id => PRODUKTY.find(p => p.id === id);
const kategorie = id => KATEGORIE.find(k => k.id === id);
const podkategorie = (katId, podId) => (kategorie(katId)?.podkat || []).find(([id]) => id === podId)?.[1] || "";
const bezDiakritiky = s => String(s).normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase();
const tvar = (n, a, b, c) => n === 1 ? a : n > 1 && n < 5 ? b : c;   // 1 produkt, 2 produkty, 5 produktů

const IK = {
  hledat: '<svg class="ik" viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>',
  srdce: '<svg viewBox="0 0 24 24"><path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/></svg>',
  kosik: '<svg viewBox="0 0 24 24"><path d="M5 8h14l-1.2 11.2a1 1 0 0 1-1 .8H7.2a1 1 0 0 1-1-.8z"/><path d="M9 8V7a3 3 0 0 1 6 0v1"/></svg>',
  zavrit: '<svg class="ik" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6 6 18"/></svg>',
  menu: '<svg viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
  sipka: '<svg class="ik" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
};

/* ---------- obrázky ---------- */
function fotoId(p, varianta = "") {
  const v = p.fotoVarianty && p.fotoVarianty[varianta];
  if (v && typeof FOTKY !== "undefined" && FOTKY.has(v)) return v;
  return typeof FOTKY !== "undefined" && FOTKY.has(p.id) ? p.id : null;
}
function obrazek(p, varianta = "", lazy = true) {
  const f = fotoId(p, varianta);
  return f ? `<img src="img/produkty/${f}.webp" alt="${esc(p.nazev)}"${lazy ? ' loading="lazy"' : ""} width="800" height="800">` : ikona(p.ikona);
}
function pozadi() { return "var(--karta)"; }           // zpětná kompatibilita

/* ---------- uložená data (košík, oblíbené) ---------- */
function nacti(klic, vychozi) { try { return JSON.parse(localStorage.getItem(klic)) ?? vychozi; } catch { return vychozi; } }
function uloz(klic, h) { try { localStorage.setItem(klic, JSON.stringify(h)); } catch {} }

const KOSIK_KLIC = "vste-eshop-kosik";
const MAX_KS = 99;
/* košík z localStorage – vždy ověřit: neplatné nebo cizí záznamy zahodit, počty omezit na 1–99 */
function nactiKosik() {
  const k = nacti(KOSIK_KLIC, []);
  if (!Array.isArray(k)) return [];
  return k.filter(x => x && typeof x === "object" && (x.typ === "p" ? produkt(x.id) : x.typ === "b" && BALICKY.some(b => b.id === x.id)))
    .map(x => ({ typ: x.typ, id: x.id, varianta: String(x.varianta || ""), velikost: String(x.velikost || ""),
      pozn: String(x.pozn || "").slice(0, 30), ks: Math.min(MAX_KS, Math.max(1, Math.floor(+x.ks) || 1)) }));
}
function ulozKosik(k) { uloz(KOSIK_KLIC, k); obnovPocty(); vykresliSupl(); document.dispatchEvent(new CustomEvent("kosik-zmena")); }
/* položka: { typ: "p" | "b", id, varianta, velikost, pozn, ks }
   varianta = barva/model/provedení (p.varianty), velikost = p.velikosti, pozn = personalizace (jméno, číslo…) */
function pridej(typ, id, varianta = "", ks = 1, otevrit = true, extra = {}) {
  const k = nactiKosik();
  const velikost = extra.velikost || "", pozn = (extra.pozn || "").trim();
  const ex = k.find(x => x.typ === typ && x.id === id && x.varianta === varianta && (x.velikost || "") === velikost && (x.pozn || "") === pozn);
  ks = Math.max(1, Math.floor(+ks) || 1);
  if (ex) ex.ks = Math.min(MAX_KS, ex.ks + ks); else k.push({ typ, id, varianta, velikost, pozn, ks: Math.min(MAX_KS, ks) });
  ulozKosik(k);
  if (otevrit) otevriSupl();
}
function cenaBalicku(b) {
  const plna = b.produkty.reduce((s, id) => s + produkt(id).cena, 0);
  return { plna, cena: Math.round(plna * (1 - b.sleva) / 10) * 10 - 1 };
}
function cenaPolozky(x) {
  if (x.typ === "b") return cenaBalicku(BALICKY.find(b => b.id === x.id)).cena;
  const p = produkt(x.id);
  let c = p.cena;
  const m = /\+(\d+) Kč/.exec(x.varianta || "");
  if (m) c += +m[1];
  if (x.pozn && p.personalizace) c += +(/\+(\d+) Kč/.exec(p.personalizace)?.[1] || 0);
  return c;
}
/* potřebuje produkt před přidáním do košíku výběr (velikost, barva, model…)? */
const potrebujeVyber = p => !!(p.velikosti?.length || p.varianty.length > 1);
function popisPolozky(x) {
  const p = produkt(x.id);
  return [x.varianta && `${p.variantyNazev || "Varianta"}: ${x.varianta}`, x.velikost && `Velikost: ${x.velikost}`, x.pozn && `Potisk: ${x.pozn}`].filter(Boolean).join(" · ");
}
const mezisoucet = (k = nactiKosik()) => k.reduce((s, x) => s + cenaPolozky(x) * x.ks, 0);

const OBL_KLIC = "vste-eshop-oblibene";
const oblibene = () => new Set(nacti(OBL_KLIC, []));
function prepniOblibene(id) {
  const o = oblibene();
  o.has(id) ? o.delete(id) : o.add(id);
  uloz(OBL_KLIC, [...o]); obnovPocty();
  $$(`[data-oblibene="${id}"]`).forEach(b => { b.classList.toggle("ano", o.has(id)); b.setAttribute("aria-pressed", o.has(id)); });
  toast(o.has(id) ? "Přidáno do oblíbených" : "Odebráno z oblíbených");
}
function obnovPocty() {
  const n = nactiKosik().reduce((s, x) => s + x.ks, 0);
  $$(".pocet-kosik").forEach(el => { el.textContent = n || ""; el.dataset.n = n; });
  const o = oblibene().size;
  $$(".pocet-oblibene").forEach(el => { el.textContent = o || ""; el.dataset.n = o; });
}

/* ---------- toast ---------- */
let toastCas;
function toast(text) {
  let t = $(".toast");
  if (!t) { t = document.createElement("div"); t.className = "toast"; t.setAttribute("role", "status"); document.body.append(t); }
  t.textContent = text;
  requestAnimationFrame(() => t.classList.add("videt"));
  clearTimeout(toastCas); toastCas = setTimeout(() => t.classList.remove("videt"), 2200);
}

/* ---------- produktová karta ---------- */
function odznakyProduktu(p) {
  const o = [];
  if (p.stitky.includes("klicovy")) o.push('<span class="odznak top">Top z dotazníku</span>');
  if (p.stitky.includes("novinka")) o.push('<span class="odznak novinka">Novinka</span>');
  if (p.stitky.includes("dilna")) o.push('<span class="odznak">Chráněná dílna</span>');
  else if (p.stitky.includes("3d")) o.push('<span class="odznak">3D tisk VŠTE</span>');
  else if (p.stitky.includes("region")) o.push('<span class="odznak">Z jižních Čech</span>');
  return o.slice(0, 2).join("");
}
/* fotka „v akci“ (co produkt dělá) – img/sceny/<id>.jpg, seznam v js/fotky.js */
const maAkci = p => typeof SCENY !== "undefined" && !!SCENY[p.id];
const akceFoto = p => maAkci(p) ? `<img class="akce-foto" src="img/sceny/${SCENY[p.id]}.jpg" alt="" loading="lazy">` : "";
function kartaProduktu(p) {
  const obl = oblibene().has(p.id);
  return `<article class="karta">
    <div class="karta-obr">
      <div class="odznaky">${odznakyProduktu(p)}</div>
      ${obrazek(p)}${akceFoto(p)}
      <button class="oblibene-tl${obl ? " ano" : ""}" data-oblibene="${p.id}" aria-pressed="${obl}" aria-label="Oblíbené: ${esc(p.nazev)}">${IK.srdce}</button>
      <button class="rychle-tl" data-pridat="${p.id}">${potrebujeVyber(p) ? (p.velikosti ? "Vybrat velikost" : "Vybrat " + (p.variantyNazev || "variantu").toLowerCase()) : "Přidat do košíku"}</button>
    </div>
    <div class="karta-text">
      <h3>${esc(p.nazev)}</h3>
      <span class="pod">${esc(podkategorie(p.kat, p.podkat))}</span>
      ${p.zajem >= 50 ? `<span class="zajem">Chce ${p.zajem} % studentů</span>` : ""}
      <span class="cena">${kc(p.cena)}</span>
    </div>
    <a class="plocha" href="produkt.html?id=${p.id}" aria-label="${esc(p.nazev)}"></a>
  </article>`;
}
function kartaBalicku(b) {
  const { plna, cena } = cenaBalicku(b);
  const ps = b.produkty.map(produkt);
  return `<article class="balicek">
    <div class="balicek-obr">${ps.map(p => `<span>${obrazek(p)}</span>`).join("")}</div>
    <div class="balicek-text">
      <span class="usetris">Ušetříš ${kc(plna - cena)}</span>
      <h3>${esc(b.nazev)}</h3>
      <p class="mali">${ps.map(p => esc(p.nazev) + (b.pevne?.[p.id] ? ` (${esc(b.pevne[p.id].toLowerCase())})` : "")).join(" · ")}</p>
      <div class="radek-mezi" style="align-items:center;margin-top:8px">
        <span class="cena">${kc(cena)}<s>${kc(plna)}</s></span>
        <button class="tl tl-cerne" data-balicek="${b.id}">Do košíku</button>
      </div>
    </div>
  </article>`;
}

/* ---------- hledání ---------- */
let INDEX;
function indexHledani() {
  if (INDEX) return INDEX;
  INDEX = PRODUKTY.map(p => ({
    p, nazev: bezDiakritiky(p.nazev),
    vse: bezDiakritiky([p.nazev, p.slogan, p.popis, kategorie(p.kat).nazev, podkategorie(p.kat, p.podkat),
      ...p.stitky.map(s => STITKY[s].nazev), ...(p.varianty || [])].join(" ")),
  }));
  return INDEX;
}
/* ruční slovník synonym: co lidé napíšou → co máme v názvech */
const SYNONYMA = { hrnicek: "hrnek", hrnecek: "hrnek", flaska: "lahev", lahvicka: "lahev", pero: "propiska", propisku: "propiska",
  nabijecka: "powerbanka", baterka: "powerbanka", flashka: "flashdisk", usb: "flashdisk", isicu: "isic", karticka: "isic",
  prvak: "startovaci", starter: "startovaci", cepice: "ksiltovka", tricko: "tricko", tricka: "tricko", mikiny: "mikina",
  hokej: "dogs", fanshop: "dogs", volejbal: "minotaurs", darky: "darek", kafe: "kava", kaficko: "kava", pivo: "pullitr" };
function hledat(dotaz) {
  const slova = bezDiakritiky(dotaz).split(/\s+/).filter(Boolean).map(s => SYNONYMA[s] || s);
  if (!slova.length) return [];
  return indexHledani().map(r => {
    let skore = 0;
    for (const s of slova) {
      if (r.nazev.startsWith(s)) skore += 6;
      else if (new RegExp("\\b" + s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")).test(r.nazev)) skore += 4;
      else if (r.nazev.includes(s)) skore += 3;
      else if (r.vse.includes(s)) skore += 1;
      else return null;                                  // každé slovo musí sedět
    }
    return { p: r.p, skore };
  }).filter(Boolean).sort((a, b) => b.skore - a.skore || a.p.cena - b.p.cena).map(r => r.p);
}
function zvyrazni(text, dotaz) {
  const s = bezDiakritiky(dotaz).trim(); if (!s) return esc(text);
  const i = bezDiakritiky(text).indexOf(s);
  return i < 0 ? esc(text) : esc(text.slice(0, i)) + "<mark>" + esc(text.slice(i, i + s.length)) + "</mark>" + esc(text.slice(i + s.length));
}
const OBLIBENA_HLEDANI = ["Propiska", "Mikina", "Powerbanka", "ISIC", "Kelímek", "Black Dogs"];

function vykresliNaseptavac(dotaz) {
  const box = $("#naseptavac");
  const d = dotaz.trim();
  if (!d) {
    const nove = PRODUKTY.filter(p => p.stitky.includes("novinka")).slice(0, 4);
    box.innerHTML = `<div class="nas-skupina"><span class="popisek">Lidé často hledají</span>
        <div class="nas-chipy">${OBLIBENA_HLEDANI.map(h => `<button class="chip" data-hledat="${esc(h)}">${esc(h)}</button>`).join("")}</div></div>
      <div class="nas-skupina"><span class="popisek">Novinky</span></div>
      ${nove.map(p => radekNaseptavace(p, "")).join("")}`;
    return;
  }
  const vysl = hledat(d);
  const sd = bezDiakritiky(d);
  const kat = [];
  KATEGORIE.forEach(k => {
    if (bezDiakritiky(k.nazev).includes(sd)) kat.push([`katalog.html?kat=${k.id}`, k.nazev]);
    k.podkat.forEach(([id, n]) => { if (bezDiakritiky(n).includes(sd)) kat.push([`katalog.html?kat=${k.id}&pod=${id}`, n]); });
  });
  box.innerHTML = (kat.length ? `<div class="nas-skupina"><span class="popisek">Kategorie</span>
      <div class="nas-chipy">${kat.slice(0, 5).map(([h, n]) => `<a class="chip" href="${h}">${esc(n)}</a>`).join("")}</div></div>` : "")
    + (vysl.length
      ? `<div class="nas-skupina"><span class="popisek">Produkty</span></div>${vysl.slice(0, 6).map(p => radekNaseptavace(p, d)).join("")}
         <a class="nas-vse" href="katalog.html?q=${encodeURIComponent(d)}">Zobrazit ${vysl.length} ${tvar(vysl.length, "výsledek", "výsledky", "výsledků")} pro „${esc(d)}“</a>`
      : `<p class="nas-prazdno">Pro „${esc(d)}“ jsme nic nenašli. Zkus třeba <button class="odkaz" data-hledat="mikina">mikina</button> nebo <a class="odkaz" href="sluzby.html">nech si to vytisknout na zakázku</a>.</p>`);
}
function radekNaseptavace(p, d) {
  return `<a class="nas-produkt" href="produkt.html?id=${p.id}">
    <span class="nas-obr">${obrazek(p, "", false)}</span>
    <span><b>${zvyrazni(p.nazev, d)}</b><span>${esc(kategorie(p.kat).nazev)} · ${esc(podkategorie(p.kat, p.podkat))}</span></span>
    <span class="cena">${kc(p.cena)}</span></a>`;
}
function zapojHledani() {
  const obal = $(".hledani"), input = $("#hledat-pole");
  if (!obal) return;
  const q = new URLSearchParams(location.search).get("q");
  if (q && location.pathname.endsWith("katalog.html")) { input.value = q; obal.classList.add("ma-text"); }
  let vyber = -1;
  const otevri = () => { vykresliNaseptavac(input.value); obal.classList.add("otevrene"); input.setAttribute("aria-expanded", "true"); input.removeAttribute("aria-activedescendant"); vyber = -1;
    $$(".nas-produkt", obal).forEach((r, i) => { r.id = "nas-" + i; }); };
  const zavri = () => { obal.classList.remove("otevrene"); input.setAttribute("aria-expanded", "false"); input.removeAttribute("aria-activedescendant"); };
  obal.addEventListener("focusout", e => { if (!obal.contains(e.relatedTarget)) zavri(); });
  input.addEventListener("focus", otevri);
  input.addEventListener("input", () => { obal.classList.toggle("ma-text", !!input.value); otevri(); });
  input.addEventListener("keydown", e => {
    const radky = $$(".nas-produkt", obal);
    if (e.key === "ArrowDown" || e.key === "ArrowUp") {
      e.preventDefault();
      if (!radky.length) return;
      const dolu = e.key === "ArrowDown";
      vyber = vyber < 0 ? (dolu ? 0 : radky.length - 1) : (vyber + (dolu ? 1 : -1) + radky.length) % radky.length;
      radky.forEach((r, i) => { r.classList.toggle("vybrany", i === vyber); r.setAttribute("aria-selected", i === vyber); });
      input.setAttribute("aria-activedescendant", radky[vyber].id);
      radky[vyber].scrollIntoView({ block: "nearest" });
    } else if (e.key === "Enter") {
      e.preventDefault();
      if (vyber >= 0 && radky[vyber]) location.href = radky[vyber].href;
      else if (input.value.trim()) location.href = "katalog.html?q=" + encodeURIComponent(input.value.trim());
    } else if (e.key === "Escape") { zavri(); input.blur(); }
  });
  $(".smazat", obal).addEventListener("click", () => { input.value = ""; obal.classList.remove("ma-text"); input.focus(); otevri(); });
  obal.addEventListener("click", e => {
    const h = e.target.closest("[data-hledat]");
    if (h) { e.preventDefault(); input.value = h.dataset.hledat; obal.classList.add("ma-text"); input.focus(); otevri(); }
  });
  document.addEventListener("click", e => { if (!obal.contains(e.target)) zavri(); });
  document.addEventListener("keydown", e => {
    if (e.key === "/" && !/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName)) { e.preventDefault(); input.focus(); }
  });
}

/* ---------- mega menu ---------- */
function megaObsah(k) {
  const ps = PRODUKTY.filter(p => p.kat === k.id);
  const tip = produkt(k.hlavni);
  const kolekce = [["novinka", "Novinky"], ["region", "Z jižních Čech"], ["dilna", "Z chráněných dílen"], ["3d", "3D tisk ze školy"]]
    .map(([s, n]) => [s, n, ps.filter(p => p.stitky.includes(s)).length]).filter(x => x[2]);
  const top = ps.filter(p => p.stitky.includes("klicovy")).concat(ps.filter(p => !p.stitky.includes("klicovy"))).slice(0, 5);
  return `<div class="obal mega-obsah">
    <div><h4>${esc(k.nazev)}</h4><ul>
      ${k.podkat.map(([id, n]) => `<li><a href="katalog.html?kat=${k.id}&pod=${id}">${esc(n)}<span>${ps.filter(p => p.podkat === id).length}</span></a></li>`).join("")}
      <li><a href="katalog.html?kat=${k.id}"><b>Vše v kategorii</b><span>${ps.length}</span></a></li></ul></div>
    <div><h4>Kolekce</h4><ul>
      ${kolekce.map(([s, n, c]) => `<li><a href="katalog.html?kat=${k.id}&stitek=${s}">${n}<span>${c}</span></a></li>`).join("")}</ul></div>
    <div><h4>Doporučujeme</h4><ul>
      ${top.map(p => `<li><a href="produkt.html?id=${p.id}">${esc(p.nazev)}<span>${kc(p.cena)}</span></a></li>`).join("")}</ul></div>
    <a class="mega-tip" href="produkt.html?id=${tip.id}">${obrazek(tip, "", false)}
      <span class="mali">Tip z kategorie</span><b>${esc(tip.nazev)}</b><span class="cena">${kc(tip.cena)}</span></a>
  </div>`;
}
function zapojMenu() {
  const mega = $("#mega"), zast = $(".zastinit");
  let otevreno = null, cas;
  const zavri = () => { mega.classList.remove("otevrene"); if (!panel) zast.classList.remove("videt"); $$(".nav [data-kat]").forEach(b => b.setAttribute("aria-expanded", "false")); otevreno = null; };
  window.zavriMegaMenu = zavri;
  const otevri = btn => {
    clearTimeout(cas);
    if (otevreno === btn.dataset.kat) return;
    $$(".nav [data-kat]").forEach(b => b.setAttribute("aria-expanded", String(b === btn)));
    mega.innerHTML = megaObsah(kategorie(btn.dataset.kat));
    if (panel) zavriPanel(false);
    mega.classList.add("otevrene"); zast.classList.add("videt"); otevreno = btn.dataset.kat;
  };
  $$(".nav [data-kat]").forEach(b => {
    b.addEventListener("mouseenter", () => { if (matchMedia("(hover: hover) and (min-width: 861px)").matches) { clearTimeout(cas); cas = setTimeout(() => otevri(b), 90); } });
    b.addEventListener("click", () => {
      if (!matchMedia("(min-width: 861px)").matches) { location.href = "katalog.html?kat=" + b.dataset.kat; return; }
      otevreno === b.dataset.kat ? zavri() : otevri(b);
    });
  });
  $(".hlavicka").addEventListener("mouseleave", () => { clearTimeout(cas); cas = setTimeout(zavri, 160); });
  $(".hlavicka").addEventListener("mouseenter", () => clearTimeout(cas));
  $$(".nav > a").forEach(a => a.addEventListener("mouseenter", () => { clearTimeout(cas); zavri(); }));
  zast.addEventListener("click", () => { zavri(); zavriPanel(); });
  document.addEventListener("keydown", e => { if (e.key === "Escape" && otevreno) { const b = $(`.nav [data-kat="${otevreno}"]`); zavri(); b?.focus(); } });
  $(".menu-tl").addEventListener("click", e => { panel === $(".nav") ? zavriPanel() : otevriPanel($(".nav"), e.currentTarget); });
}

/* ---------- panely (košík, filtry, mobilní menu): vždy jen jeden, s pastí na focus ---------- */
let panel = null, panelZpet = null;
const ZAMERITELNE = 'a[href], button:not([disabled]), input:not([disabled]), select:not([disabled]), textarea, [tabindex="0"]';
function otevriPanel(el, zpet) {
  if (!el) return;
  if (panel && panel !== el) zavriPanel(false);
  window.zavriMegaMenu?.();
  panel = el; panelZpet = zpet || document.activeElement;
  el.classList.add(el.classList.contains("nav") ? "mob-otevrene" : "otevrene");
  el.setAttribute("aria-modal", "true");
  $(".zastinit")?.classList.add("videt");
  document.documentElement.classList.add("zamceno");
  if (el.id) $$(`[aria-controls="${el.id}"]`).forEach(b => b.setAttribute("aria-expanded", "true"));
  (el.tabIndex >= 0 ? el : $(ZAMERITELNE, el))?.focus();
}
function zavriPanel(vratitFocus = true) {
  if (!panel) return;
  const el = panel; panel = null;
  el.classList.remove("otevrene", "mob-otevrene");
  el.removeAttribute("aria-modal");
  $(".zastinit")?.classList.remove("videt");
  document.documentElement.classList.remove("zamceno");
  if (el.id) $$(`[aria-controls="${el.id}"]`).forEach(b => b.setAttribute("aria-expanded", "false"));
  if (vratitFocus && panelZpet?.isConnected) panelZpet.focus();
  panelZpet = null;
}
document.addEventListener("keydown", e => {
  if (!panel) return;
  if (e.key === "Escape") { e.preventDefault(); zavriPanel(); return; }
  if (e.key !== "Tab") return;
  const f = $$(ZAMERITELNE, panel).filter(x => x.offsetParent !== null);
  if (!f.length) return;
  const prvni = f[0], posledni = f[f.length - 1];
  if (e.shiftKey && (document.activeElement === prvni || document.activeElement === panel)) { e.preventDefault(); posledni.focus(); }
  else if (!e.shiftKey && document.activeElement === posledni) { e.preventDefault(); prvni.focus(); }
});
matchMedia("(min-width: 861px)").addEventListener?.("change", () => { if (panel?.classList.contains("nav")) zavriPanel(false); });

/* ---------- košík v šuplíku ---------- */
function infoPolozky(x) {
  if (x.typ === "b") {
    const b = BALICKY.find(b => b.id === x.id);
    return { nazev: b.nazev, pod: b.produkty.map(id => produkt(id).nazev + (b.pevne?.[id] ? ` (${b.pevne[id].toLowerCase()})` : "")).join(", "), obr: obrazek(produkt(b.produkty[0])), odkaz: "index.html#balicky" };
  }
  const p = produkt(x.id);
  return { nazev: p.nazev, pod: popisPolozky(x) || podkategorie(p.kat, p.podkat), obr: obrazek(p, x.varianta), odkaz: "produkt.html?id=" + p.id };
}
function htmlPolozky(x, i) {
  const inf = infoPolozky(x);
  return `<div class="polozka">
    <a class="polozka-obr" href="${inf.odkaz}">${inf.obr}</a>
    <div><a href="${inf.odkaz}"><b>${esc(inf.nazev)}</b></a><div class="mali">${esc(inf.pod)}</div>
      <div class="pocet-ovl"><button data-ks="${i}" data-z="-1" aria-label="Ubrat">−</button><span aria-live="polite">${+x.ks}</span><button data-ks="${i}" data-z="1" aria-label="Přidat"${x.ks >= MAX_KS ? " disabled" : ""}>+</button></div>
      <button class="odebrat" data-odebrat="${i}">Odebrat</button></div>
    <b>${kc(cenaPolozky(x) * x.ks)}</b></div>`;
}
function htmlDopravaZdarma(soucet) {
  const chybi = DOPRAVA_ZDARMA_OD - soucet;
  return `<div class="doprava-postup"><span>${chybi > 0 ? `Do dopravy zdarma ti chybí <b>${kc(chybi)}</b>` : "<b>Máš dopravu zdarma</b>"}</span>
    <div class="postup"><i style="width:${Math.min(100, soucet / DOPRAVA_ZDARMA_OD * 100)}%"></i></div></div>`;
}
function vykresliSupl() {
  const s = $("#supl"); if (!s) return;
  const k = nactiKosik(), soucet = mezisoucet(k);
  $(".supl-telo", s).innerHTML = k.length ? k.map(htmlPolozky).join("")
    : `<div class="prazdny-stav"><b style="color:var(--text);font-size:18px">Košík je zatím prázdný</b><span>Mrkni na novinky nebo nejprodávanější produkty.</span><a class="tl tl-cerne" href="katalog.html">Prohlédnout obchod</a></div>`;
  $(".supl-pata", s).style.display = k.length ? "" : "none";
  $(".supl-pata", s).innerHTML = `${htmlDopravaZdarma(soucet)}
    <div class="radek-mezi"><span>Mezisoučet</span><b>${kc(soucet)}</b></div>
    <a class="tl tl-cerne tl-velke tl-plne" href="kosik.html">K pokladně</a>
    <button class="tl tl-obrys tl-plne" data-zavrit-supl>Pokračovat v nákupu</button>`;
}
function otevriSupl(zpet) { vykresliSupl(); otevriPanel($("#supl"), zpet); }
function zavriSupl() { if (panel && panel === $("#supl")) zavriPanel(); }
function upravKosik(e) {
  const k = nactiKosik();
  const z = e.target.closest("[data-ks]");
  const obal = e.target.closest("#supl, main") || document;
  if (z) {
    const i = +z.dataset.ks, x = k[i]; if (!x) return true;
    x.ks = Math.min(MAX_KS, x.ks + +z.dataset.z);
    const smazano = x.ks < 1; if (smazano) k.splice(i, 1);
    ulozKosik(k);
    (smazano ? $(`[data-ks="${Math.min(i, k.length - 1)}"]`, obal) : $(`[data-ks="${i}"][data-z="${z.dataset.z}"]`, obal))?.focus();
    return true;
  }
  const o = e.target.closest("[data-odebrat]");
  if (o) { const i = +o.dataset.odebrat; if (!k[i]) return true; k.splice(i, 1); ulozKosik(k);
    ($(`[data-odebrat="${Math.min(i, k.length - 1)}"]`, obal) || $(".supl-hlava button", obal))?.focus(); return true; }
  return false;
}

/* ---------- globální kliknutí ---------- */
document.addEventListener("click", e => {
  const ob = e.target.closest("[data-oblibene]");
  if (ob) { e.preventDefault(); prepniOblibene(ob.dataset.oblibene); return; }
  const tp = e.target.closest("[data-pridat]");
  if (tp) {
    e.preventDefault();
    const p = produkt(tp.dataset.pridat);
    if (potrebujeVyber(p)) location.href = "produkt.html?id=" + p.id;   // velikost/barvu vybrat na detailu
    else pridej("p", p.id, p.varianty[0] || "");
    return;
  }
  const tb = e.target.closest("[data-balicek]");
  if (tb) { e.preventDefault(); pridej("b", tb.dataset.balicek); return; }
  const os = e.target.closest("[data-otevrit-supl]");
  if (os) { e.preventDefault(); otevriSupl(os); return; }
  if (e.target.closest("[data-zavrit-supl]")) { zavriSupl(); return; }
  if (e.target.closest("#supl")) upravKosik(e);
});

/* ---------- hlavička a patička ---------- */
/* oficiální logo VŠTE (img/logo/vste-logo.svg, převzato z vstecb.cz) + „Shop“ */
const LOGO = (bile = false) => `<img src="img/logo/vste-logo${bile ? "-bila" : ""}.svg" alt="VŠTE" width="40" height="35"><span class="logo-shop">Shop</span>`;
function hlavicka() {
  const str = location.pathname.split("/").pop() || "index.html";
  const katUrl = new URLSearchParams(location.search).get("kat");
  return `<a class="skip" href="#obsah">Přeskočit na obsah</a>
  <div class="hl-misto"><header class="hl-karta hlavicka">
    <div class="utilita"><nav aria-label="Rychlé odkazy"><a href="sluzby.html">Personalizace a služby</a><a href="o-nas.html#doprava">Doprava a výdej ve škole</a><a href="o-nas.html">O e-shopu</a><a href="plan.html">Plán e-shopu</a></nav><span>Studentský projekt · ukázkový e-shop, objednávky se neodesílají</span></div>
    <div class="hl-radek">
      <a class="logo" href="index.html" aria-label="VŠTE Shop – domů">${LOGO()}</a>
      <div class="hledani" role="search">
        <label class="hledani-pole">${IK.hledat}<span class="sr">Hledat</span>
          <input id="hledat-pole" type="search" autocomplete="off" placeholder="Hledat" aria-controls="naseptavac" aria-expanded="false" aria-autocomplete="list">
          <button class="smazat" type="button" aria-label="Smazat hledání">${IK.zavrit}</button></label>
        <div class="naseptavac" id="naseptavac"></div>
      </div>
      <div class="hl-akce">
        <a class="ikona-tl" href="katalog.html?oblibene=1" aria-label="Oblíbené">${IK.srdce}<span class="pocet-odznak pocet-oblibene"></span></a>
        <button class="kosik-tl" data-otevrit-supl aria-label="Košík" aria-controls="supl" aria-expanded="false">${IK.kosik}<span class="kosik-text">Košík</span><span class="pocet-odznak pocet-kosik"></span></button>
        <button class="ikona-tl menu-tl" aria-label="Menu" aria-controls="hlavni-nav" aria-expanded="false">${IK.menu}</button>
      </div>
    </div>
    <nav class="nav" id="hlavni-nav" aria-label="Kategorie">
      ${KATEGORIE.map(k => `<button data-kat="${k.id}" aria-expanded="false" class="${k.id === katUrl ? "aktivni" : ""}">${esc(k.kratce || k.nazev)}</button>`).join("")}
      <a class="jen-mobil" href="katalog.html?darky=1">Dárky</a>
      <a class="jen-mobil" href="sluzby.html">Personalizace a služby</a>
      <a class="jen-mobil" href="o-nas.html">O e-shopu</a>
    </nav>
    <div class="mega" id="mega"></div>
  </header></div>
  <div class="zastinit"></div>
  <aside class="supl" id="supl" tabindex="-1" role="dialog" aria-label="Košík">
    <div class="supl-hlava"><h3>Košík</h3><button class="ikona-tl" data-zavrit-supl aria-label="Zavřít košík">${IK.zavrit}</button></div>
    <div class="supl-telo"></div><div class="supl-pata"></div>
  </aside>`;
}
function paticka() {
  return `<footer class="paticka"><div class="obal">
    <div class="pat-vyhody">
      <div><b>Osobní odběr ve škole zdarma</b>Okružní 517/10 – chce ho ${DOTAZNIK.doprava.osobne} % studentů</div>
      <div><b>Zásilkovna a Balíkovna</b>Od 59 Kč, nad ${kc(DOPRAVA_ZDARMA_OD)} zdarma</div>
      <div><b>Decentní logo</b>Jak si přálo ${DOTAZNIK.logo.decentni} % z ${DOTAZNIK.respondentu} studentů</div>
      <div><b>Z jižních Čech</b>Místní výrobci a chráněné dílny (návrh)</div>
    </div>
    <div class="pat-mrizka">
      <div><a class="logo" href="index.html" aria-label="VŠTE Shop – domů">${LOGO(true)}</a>
        <p style="margin-top:16px;max-width:300px">Studentský návrh e-shopu Vysoké školy technické a ekonomické v Českých Budějovicích. Sortiment podle dotazníku mezi ${DOTAZNIK.respondentu} studenty.</p>
        <form class="newsletter" onsubmit="event.preventDefault();this.innerHTML='<b>Ukázka: e-mail jsme nikam neuložili, odběr zatím nefunguje.</b>'">
          <input type="email" required placeholder="Tvůj e-mail" aria-label="E-mail pro novinky"><button class="tl tl-cerne">Odebírat</button></form></div>
      <div><h4>Obchod</h4>${KATEGORIE.map(k => `<a href="katalog.html?kat=${k.id}">${esc(k.nazev)}</a>`).join("")}</div>
      <div><h4>Kolekce</h4><a href="katalog.html?stitek=klicovy">Top z dotazníku</a><a href="katalog.html?stitek=novinka">Novinky</a><a href="katalog.html?kat=tymy">Týmy VŠTE</a><a href="katalog.html?stitek=region">Z jižních Čech</a><a href="katalog.html?darky=1">Dárky</a></div>
      <div><h4>Nákup a pomoc</h4><a href="o-nas.html#doprava">Doprava a platba</a><a href="o-nas.html#vydej">Výdej na VŠTE</a><a href="o-nas.html#vraceni">Vrácení a výměna velikosti</a><a href="o-nas.html#kontakt">Kontakt</a><a href="kosik.html">Košík</a></div>
      <div><h4>O projektu</h4><a href="o-nas.html">O e-shopu</a><a href="o-nas.html#dilny">Chráněné dílny a výrobci</a><a href="sluzby.html">Služby a zakázky</a><a href="plan.html">Plán e-shopu (pro školu)</a></div>
    </div>
    <div class="pat-spodek"><span>© 2026 studentský projekt · logo VŠTE a loga týmů patří jejich majitelům</span><span>Okružní 517/10, 370 01 České Budějovice</span></div>
  </div></footer>`;
}

document.addEventListener("DOMContentLoaded", () => {
  const h = $("#hlavicka"); if (h) { h.outerHTML = hlavicka(); zapojHledani(); zapojMenu(); vykresliSupl();
    /* výška plovoucí hlavičky → CSS proměnná --hl-v (červený pruh pod hlavičkou) */
    const hm = $(".hl-misto"), vyska = () => document.documentElement.style.setProperty("--hl-v", hm.offsetHeight + "px");
    vyska(); if (window.ResizeObserver) new ResizeObserver(vyska).observe(hm); }
  const f = $("#paticka"); if (f) f.outerHTML = paticka();
  obnovPocty();
});
