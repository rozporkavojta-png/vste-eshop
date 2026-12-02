"""Vygeneruje js/kolekce.js z docs/zadani/kolekce.json (data vytažená z Terčina souboru Produkty_VSTE.html, 28. 11. 2026)
a doplní do js/app.js podporu „volby“ (provedení / velikost / verze s vlastní cenou).
Spuštění: python tools/kolekce_data.py"""
import os, json
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = json.load(open(os.path.join(K, "docs", "zadani", "kolekce.json"), encoding="utf-8"))

# id v Terčině souboru → id produktu v e-shopu, kategorie, přípony fotek barev, další nastavení
MAPA = {
 "mikina":  dict(id="mikina", kat="obleceni", podkat="mikiny", nazev="Mikina přes hlavu", foto={"Černá": "mikina-cerna", "Krémová": "mikina-kremova", "Šedý melír": "mikina-seda"},
                 velikosti=["XS", "S", "M", "L", "XL", "XXL"], tabulka="mikina", zada="mikina-zada", poradi=1),
 "ksilt":   dict(id="ksiltovka", kat="obleceni", podkat="doplnky", nazev="Kšiltovka", foto={"Vínová": "ksiltovka-vinova", "Krémová": "ksiltovka-kremova"}, poradi=5),
 "taska":   dict(id="taska", kat="obleceni", podkat="doplnky", nazev="Plátěná taška", foto={"Černá": "taska-cerna"}, poradi=6),
 "sala":    dict(id="sala", kat="obleceni", podkat="doplnky", nazev="Šála", foto={"Krémová": "sala-kremova"}, poradi=7),
 "dres":    dict(id="dres-black-dogs", kat="tymy", podkat="black-dogs", nazev="Dres Black Dogs", foto={}, velikosti=["S", "M", "L", "XL", "XXL"], tabulka="dres", zada="dres-black-dogs-zada", predobj=True, poradi=8),
 "balicek": dict(id="starterpack", kat="skola", podkat="start", nazev="Startovací balíček pro prváky", foto={}, poradi=3),
 "hra":     dict(id="zkouskove", kat="skola", podkat="hry", nazev="Karetní hra Zkouškové", foto={}, poradi=4),
 "hrnek":   dict(id="termohrnek", kat="piti", podkat="kava", nazev="Termohrnek", foto={"Černá": "termohrnek-cerna", "Šedý melír": "termohrnek-seda", "Šalvějová": "termohrnek-salvejova",
                 "Petrolejová": "termohrnek-petrolejova", "Okrová": "termohrnek-okrova", "Pudrová růžová": "termohrnek-ruzova", "Lahvově zelená": "termohrnek-zelena"}, poradi=9),
 "organizer": dict(id="organizer", kat="tisk3d", podkat="stul", nazev="Organizér Poskládej si svůj stůl", foto={}, poradi=2),
 "lahev":   dict(id="lahev", kat="piti", podkat="lahve", nazev="Nerezová lahev", foto={"Krémová": "lahev-kremova", "Černá": "lahev-cerna"}, poradi=10),
}
VLASTNOSTI = {
 "mikina": ["Malé logo na hrudi", "Výrazná vlna přes rukáv a záda", "Potisk nebo výšivka"],
 "ksiltovka": ["Malé logo vpředu", "Vyšitá vlna po boku", "Nastavitelný pásek"],
 "taska": ["100% bavlna, vnitřní kapsa", "Dlouhá ucha", "Tenká vlna přes celou šířku"],
 "sala": ["Pletená, s třásněmi", "Pruhy a malé pletené logo", "Česká pletárna"],
 "dres-black-dogs": ["Jméno a číslo v ceně", "Jen na předobjednávku", "Hokejový střih"],
 "starterpack": ["Zápisník, tužky, propiska", "Pouzdro na ISIC se šňůrkou", "Samolepky a kartička"],
 "zkouskove": ["2–5 hráčů, od 18 let", "Hra na 30 minut", "93 karet, kostka a žetony"],
 "termohrnek": ["Tři velikosti", "Vlna dělí dvě barvy", "Jméno na přání"],
 "lahev": ["Nerez, 820 ml", "Matný lak", "Gravírované logo a vlna"],
 "organizer": ["Moduly se zasouvají do sebe", "Tisk na školní 3D tiskárně", "Telefon na výšku i na šířku"],
}
GALERIE = {  # fotky z Terčina souboru z 28. 11. (img/terka3), jen ty bez lidí a rukou
 "mikina": [("e01-mikina-vinova", "Vínová"), ("e02-mikina-cerna", "Černá"), ("e03-mikina-kremova", "Krémová"), ("e04-mikina-seda", "Šedý melír"),
            ("60-mikina-zada", "Záda"), ("e05-mikina-cerna-zada", "Záda černá"), ("e06-mikina-detail", "Detail")],
 "ksiltovka": [("63-ksiltovka", "Černá"), ("e07-ksiltovka-vinova", "Vínová"), ("e08-ksiltovka-kremova", "Krémová"), ("e09-ksiltovka-zezadu", "Zezadu")],
 "taska": [("e11-taska-rezna", "Režná"), ("e12-taska-cerna", "Černá"), ("71-taska-jemna", "Obě")],
 "sala": [("65-sala", "Obě barvy"), ("e10-sala-detail", "Detail")],
 "dres-black-dogs": [],   # stará fotka ukazovala dřívější (vymyšlený) vzhled dresu
 "starterpack": [("e18-balicek-zavreny", "Zavřený"), ("e19-balicek-otevreny", "Otevřený"), ("e20-balicek-obsah", "Obsah")],
 "zkouskove": [("hra-1-krabicka", "Krabička"), ("hra-2-karty", "Pět typů karet"), ("hra-5-tah", "Hrací plocha hráče")],
 "termohrnek": [("84-termohrnek-barvy", "Barvy"), ("79-termohrnek-velikosti", "Velikosti")],
 "lahev": [("80-lahve", "Barvy"), ("e14-lahev-vinova", "Vínová"), ("e15-lahev-jmeno", "Se jménem")],
}
j = lambda v: json.dumps(v, ensure_ascii=False)
radky = []
hexy = {}
for tid, m in MAPA.items():
    t = T[tid]
    for n, h in t["barvy"]: hexy[n] = h
    barvy = [b[0] for b in t["barvy"]]
    volby = [{"nazev": n, "cena": c} for n, c in t["volby"]]
    pers = t["pers"]
    o = {
        "nazev": m["nazev"], "kat": m["kat"], "podkat": m["podkat"], "poradi": m["poradi"],
        "cena": min(v["cena"] for v in volby), "zajem": t["zajem"], "popis": t["popis"],
        "stitky": (["klicovy"] if (t["zajem"] or 0) >= 50 else []) + (["predobjednavka", "tym"] if m.get("predobj") else []) + (["region"] if t["stitek"] else []),
        "znacka": t["stitek"], "slogan": "",
        "vlastnosti": VLASTNOSTI[m["id"]],
        "parametry": {"Barvy": ", ".join(barvy), t["volbyNazev"] or "Provedení": ", ".join(f'{v["nazev"]} {v["cena"]} Kč' for v in volby)},
        "vyroba": t["dodavatel"].replace("Kdo to dodá: ", ""), "dodavatel": t["nakup"],
        "varianty": barvy if len(barvy) > 1 else [], "variantyNazev": "Barva",
        "fotoVarianty": m["foto"], "fotoVolby": m.get("fotoVolby", {}),
        "volby": volby if len(volby) > 1 else [], "volbyNazev": t["volbyNazev"] or "Provedení",
        "velikosti": m.get("velikosti"), "tabulka": m.get("tabulka"),
        "personalizace": (f'{pers["nazev"]} (+{pers["cena"]} Kč)' if pers and pers["cena"] else (f'{pers["nazev"]} (v ceně)' if pers else None)),
        "persMax": pers["max"] if pers else None, "persVzor": pers["vzor"] if pers else None,
        "galerie": ([{"src": f'img/produkty/{m["zada"]}.webp', "popis": "Zezadu", "typ": "produkt"}] if m.get("zada") else [])
                   + [{"src": f"img/terka3/{s}.jpg", "popis": p, "typ": "foto"} for s, p in GALERIE.get(m["id"], [])],
    }
    radky.append(f'  {j(m["id"])}: {j(o)},')

js = '''/* =====================================================================
   KOLEKCE VŠTE (2. 12. 2026) – jediný sortiment e-shopu: deset produktů podle reportu Report_eshop_VSTE_v4 (bez powerbanky).
   VYGENEROVÁNO skriptem tools/kolekce_data.py z docs/zadani/kolekce.json – neupravovat ručně, upravit skript nebo JSON.
   Pravidla kolekce: malé logo, výrazná vlna (nikdy se nedotýká loga), čtyři barvy, potisk nebo výšivka, personalizace od 1 kusu.
   Načítá se po js/data.js a js/faze1.js a nahrazuje jimi připravený sortiment (ostatní produkty zůstávají v PRODUKTY_VSE).
   volby = provedení / velikost / verze s vlastní cenou; varianty = barvy; fotoVarianty = fotka pro barvu.
   ===================================================================== */
const KOLEKCE = {
''' + "\n".join(radky) + '''
};
const BARVY_KOLEKCE = ''' + j(hexy) + ''';
if (typeof BARVY_TECEK !== "undefined") Object.assign(BARVY_TECEK, BARVY_KOLEKCE);
{
  const stare = Object.fromEntries(PRODUKTY_VSE.map(p => [p.id, p]));
  const nove = Object.entries(KOLEKCE).map(([id, k]) => Object.assign({ id, pro: "unisex", naklad: 0, ikona: "darek", velikosti: undefined }, stare[id] || {}, k, { id, faze1: true }));
  for (const p of nove) { if (!p.velikosti) delete p.velikosti; if (!p.tabulka) delete p.tabulka; if (!p.personalizace) delete p.personalizace; }
  PRODUKTY.splice(0, PRODUKTY.length, ...nove.sort((a, b) => a.poradi - b.poradi));
  TOP10.splice(0, TOP10.length, ...PRODUKTY);
  const uprav = (id, z) => Object.assign(KATEGORIE.find(k => k.id === id) || {}, z);
  uprav("obleceni", { nazev: "Oblečení", popis: "Mikina, kšiltovka, taška a šála.", hlavni: "mikina", podkat: [["mikiny", "Mikina"], ["doplnky", "Doplňky"]] });
  uprav("tymy", { nazev: "Fanshop Black Dogs", kratce: "Black Dogs", popis: "Hokejový dres na předobjednávku.", hlavni: "dres-black-dogs", podkat: [["black-dogs", "Black Dogs"]] });
  uprav("skola", { nazev: "Do školy a dárky", kratce: "Do školy", popis: "Startovací balíček a karetní hra Zkouškové.", hlavni: "starterpack", podkat: [["start", "Pro prváky"], ["hry", "Hra"]] });
  uprav("tisk3d", { nazev: "3D tisk ze školy", kratce: "3D tisk", popis: "Organizér Poskládej si svůj stůl.", hlavni: "organizer", podkat: [["stul", "Na pracovní stůl"]] });
  uprav("piti", { nazev: "Na pití", popis: "Termohrnek a lahev.", hlavni: "termohrnek", podkat: [["kava", "Termohrnek"], ["lahve", "Lahev"]] });
  KATEGORIE.splice(0, KATEGORIE.length, ...["obleceni", "tisk3d", "tymy", "skola", "piti"].map(id => KATEGORIE.find(k => k.id === id)).filter(Boolean));
  if (typeof MODELY_3D !== "undefined") MODELY_3D.clear();
  BALICKY.splice(0, BALICKY.length);
}
/* produkty s otáčením (sekvence 48 snímků v img/otocky/<id>/f01.webp …) – doplňuje tools/otocky.py */
const OTOCKY = new Set(typeof OTOCKY_HOTOVE !== "undefined" ? OTOCKY_HOTOVE : []);
'''
open(os.path.join(K, "js", "kolekce.js"), "w", encoding="utf-8").write(js)

# ---- js/app.js: volby s cenou v košíku ----
p = os.path.join(K, "js", "app.js"); s = open(p, encoding="utf-8").read()
if "x.volba" not in s:
    zam = [
     ('pozn: String(x.pozn || "").slice(0, 30), ks:', 'volba: String(x.volba || ""), pozn: String(x.pozn || "").slice(0, 30), ks:'),
     ('const velikost = extra.velikost || "", pozn = (extra.pozn || "").trim();', 'const velikost = extra.velikost || "", volba = extra.volba || "", pozn = (extra.pozn || "").trim();'),
     ('(x.velikost || "") === velikost && (x.pozn || "") === pozn);', '(x.velikost || "") === velikost && (x.volba || "") === volba && (x.pozn || "") === pozn);'),
     ('else k.push({ typ, id, varianta, velikost, pozn, ks:', 'else k.push({ typ, id, varianta, velikost, volba, pozn, ks:'),
     ('  let c = p.cena;\n', '  let c = (p.volby || []).find(v => v.nazev === x.volba)?.cena ?? p.cena;\n'),
     ('const potrebujeVyber = p => !!(p.velikosti?.length || p.varianty.length > 1);', 'const potrebujeVyber = p => !!(p.velikosti?.length || p.varianty.length > 1 || p.volby?.length > 1);'),
     ('x.velikost && `Velikost: ${x.velikost}`, x.pozn', 'x.velikost && `Velikost: ${x.velikost}`, x.volba && `${p.volbyNazev || "Provedení"}: ${x.volba}`, x.pozn'),
     ('${potrebujeVyber(p) ? (p.velikosti ? "Vybrat velikost"', '${potrebujeVyber(p) ? (p.velikosti ? "Vybrat velikost" : p.volby?.length > 1 ? "Vybrat " + (p.volbyNazev || "provedení").toLowerCase()'),
    ]
    for a, b in zam:
        assert a in s, a[:60]
        s = s.replace(a, b, 1)
    open(p, "w", encoding="utf-8").write(s)
print("ok", len(MAPA))
