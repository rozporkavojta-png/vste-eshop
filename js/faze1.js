/* =====================================================================
   FÁZE 1 (26. 11. 2026) – výběr deseti produktů od Terky (Produkty_VSTE.html) + 3D tisk ze školy.
   Všude malé decentní logo a jemná vlnka z oblouku v logu. Ostatní sortiment zůstává v PRODUKTY_VSE
   pro další fáze, v obchodě se zatím neukazuje. Načítá se hned po js/data.js.
   galerie = další fotky na detailu ({ src, popis, typ: "produkt" = bez pozadí | "foto" = s pozadím })
   ===================================================================== */
const TABULKY_VELIKOSTI = {
  mikina: { hlava: ["Velikost", "Šířka hrudi (A)", "Délka (B)", "Délka rukávu (C)"],
    pozn: "Měřeno naplocho v cm, odchylka ± 2 cm. Střih je volnější unisex – mezi dvěma velikostmi ber menší. Návrh rozměrů, potvrdí dodavatel textilu.",
    radky: [["XS", 51, 64, 60], ["S", 54, 67, 62], ["M", 57, 70, 64], ["L", 60, 73, 66], ["XL", 63, 76, 68], ["XXL", 66, 79, 70]] },
  dres: { hlava: ["Velikost", "Šířka hrudi (A)", "Délka (B)", "Výška postavy"],
    pozn: "Hokejový střih je široký, počítá s vrstvou pod dresem. Na běžné nošení ber o velikost menší. Návrh rozměrů, potvrdí výrobce dresů.",
    radky: [["S", 60, 74, "165–175"], ["M", 63, 77, "172–180"], ["L", 66, 80, "178–186"], ["XL", 69, 83, "184–192"], ["XXL", 72, 86, "190–198"]] },
};
const FAZE1 = {
  mikina: { nazev: "Mikina přes hlavu VŠTE", poradi: 1, stitky: ["klicovy"], slogan: "Nejžádanější oblečení.",
    popis: "Mikina s kapucí a klokaní kapsou, volnější unisex střih. Na hrudi je malé vyšité logo, na rukávu jemná vlnka a na zádech pod límcem nápis České Budějovice.",
    vlastnosti: ["Malé vyšité logo a jemná vlnka na rukávu", "Bavlna počesaná uvnitř – hřeje a drží tvar", "Jméno nebo ročník na rukáv na přání"],
    parametry: { "Materiál": "bavlna s příměsí polyesteru, počesaná uvnitř", "Střih": "unisex, volnější", "Logo": "výšivka na hrudi, nápis České Budějovice na zádech", "Praní": "30 °C naruby" },
    vyroba: "Hotové mikiny od textilního dodavatele, výšivka loga externě, jména potiskneme ve škole lisem.",
    dodavatel: "Návrh: textilní dodavatel + vyšívací dílna, potisk jmen ve škole.",
    varianty: ["Vínová", "Černá", "Krémová"], variantyNazev: "Barva", velikosti: ["XS", "S", "M", "L", "XL", "XXL"], tabulka: "mikina",
    personalizace: "Jméno nebo ročník na rukáv (+99 Kč)", fotoVarianty: { "Černá": "mikina-cerna", "Krémová": "mikina-kremova" },
    galerie: [{ src: "img/produkty/mikina-zada.webp", popis: "Záda", typ: "produkt" }, { src: "img/terka/t02.jpg", popis: "Složená na stole", typ: "foto" },
      { src: "img/terka/t05.jpg", popis: "Detail výšivky", typ: "foto" }, { src: "img/terka/t06.jpg", popis: "Tři barvy", typ: "foto" },
      { src: "img/terka/t04.jpg", popis: "Záda na věšáku", typ: "foto" }] },
  powerbanka: { nazev: "Powerbanka 10 000 mAh", poradi: 2, stitky: ["klicovy"],
    popis: "Tenká matná černá powerbanka s USB-C. Nabije telefon zhruba dvakrát, vejde se do kapsy.",
    vlastnosti: ["Nabije telefon zhruba dvakrát", "USB-C", "Tenká – vejde se do kapsy"],
    parametry: { "Kapacita": "10 000 mAh", "Konektor": "USB-C", "Barva": "matná černá" },
    vyroba: "Reklamní dodavatel, logo vygravírujeme laserem ve škole.", dodavatel: "Návrh: dodavatel reklamní elektroniky s certifikací CE.",
    varianty: [], variantyNazev: undefined, galerie: [{ src: "img/terka/t13.jpg", popis: "Při nabíjení", typ: "foto" }] },
  starterpack: { poradi: 3, stitky: ["klicovy"],
    popis: "Krabice na začátek studia: zápisník, propiska, samolepky, pouzdro na ISIC s karabinou, láhev a kartička „Vítej na VŠTE“.",
    vlastnosti: ["Šest věcí na první týden", "Levnější než po kusech", "Dárková krabice s logem"],
    parametry: { "Obsah": "zápisník, propiska, samolepky, pouzdro na ISIC s karabinou, láhev, kartička „Vítej na VŠTE“" },
    vyroba: "Kompletace balíčků v chráněné dílně, prodej při zápisu a na dni otevřených dveří.", dodavatel: "Návrh: kompletace v chráněné dílně.",
    galerie: [{ src: "img/terka/t11.jpg", popis: "Obsah balíčku", typ: "foto" }] },
  zkouskove: { nazev: "Karetní hra Zkouškové", poradi: 4, kat: "skola", podkat: "hry", stitky: ["klicovy"],
    popis: "Vtipná karetní hra o přežití zkouškového pro 2–6 hráčů. Karty s kávou, budíkem, kalkulačkou a skripty.",
    vlastnosti: ["2–6 hráčů", "Karty s kávou, budíkem, kalkulačkou a skripty", "Ilustrace kreslí studenti"],
    parametry: { "Hráčů": "2–6", "Doba hry": "15–25 min" },
    vyroba: "Ilustrace nakreslí studenti, tisk v české tiskárně her.", dodavatel: "Návrh: česká tiskárna her." },
  ksiltovka: { nazev: "Kšiltovka VŠTE", poradi: 5, slogan: "Na kampus i na výlet.",
    popis: "Černá bavlněná kšiltovka s nastavitelným zapínáním vzadu. Vepředu malé vyšité vínové logo, na boku drobná vlnka.",
    vlastnosti: ["Nastavitelné zapínání vzadu", "Malé vyšité vínové logo", "Drobná vlnka na boku"],
    parametry: { "Materiál": "100 % bavlna", "Velikost": "univerzální (obvod hlavy 54–61 cm)", "Barva": "černá" },
    vyroba: "Hotové kšiltovky + výšivka loga u dodavatele.", dodavatel: "Návrh: dodavatel textilu s výšivkou.",
    varianty: [], variantyNazev: undefined, galerie: [{ src: "img/terka/t07.jpg", popis: "Na stole", typ: "foto" }] },
  taska: { nazev: "Plátěná taška VŠTE", poradi: 6, stitky: [], slogan: "Na skripta, notebook i nákup.",
    popis: "Taška z režné bavlny na skripta, notebook i nákup. Malé logo a pod ním vlnka.",
    vlastnosti: ["Unese skripta i notebook", "Dlouhá ucha přes rameno", "Malé logo a vlnka"],
    parametry: { "Materiál": "režná bavlna", "Rozměr": "38 × 42 cm, ucha 70 cm" },
    vyroba: "Může šít chráněná dílna, logo potiskneme ve škole lisem.", dodavatel: "Návrh: chráněná dílna (šití), potisk ve škole.",
    varianty: [], variantyNazev: undefined },
  "dres-black-dogs": { nazev: "Dres Black Dogs", poradi: 7, stitky: ["tym", "predobjednavka"], slogan: "Staň se součástí smečky.",
    popis: "Hokejový dres univerzitního týmu, černý s vínovými a bílými pruhy. Jméno a číslo na zádech podle přání.",
    vlastnosti: ["Jméno a číslo na zádech podle tebe", "Na předobjednávku před sezónou", "Hokejový volný střih"],
    parametry: { "Materiál": "100 % polyester, prodyšný", "Střih": "hokejový, volný", "Dodání": "předobjednávka před sezónou" },
    vyroba: "Na předobjednávku před sezónou, nic se nevyrábí do zásoby.", dodavatel: "Návrh: výrobce dresů týmu (ověřit s Black Dogs).",
    velikosti: ["S", "M", "L", "XL", "XXL"], tabulka: "dres", personalizace: "Jméno a číslo na záda (v ceně)",
    galerie: [{ src: "img/produkty/dres-black-dogs-zada.webp", popis: "Záda se jménem a číslem", typ: "produkt" }, { src: "img/terka/t09.jpg", popis: "V šatně", typ: "foto" }] },
  "sala-black-dogs": { nazev: "Šála Black Dogs", poradi: 8, stitky: ["tym", "predobjednavka"], slogan: "Fandíme nahlas.",
    popis: "Pletená fanouškovská šála v černé a vínové s nápisem BLACK DOGS a malým logem VŠTE.",
    vlastnosti: ["Černá a vínová s bílými proužky", "Nápis BLACK DOGS, malé logo VŠTE", "Na každý domácí zápas"],
    parametry: { "Materiál": "akryl", "Rozměr": "150 × 18 cm" },
    vyroba: "Předobjednávka a prodej na domácích zápasech.", dodavatel: "Návrh: česká pletárna šál.",
    galerie: [{ src: "img/terka/t10.jpg", popis: "Na tribuně", typ: "foto" }] },
  termohrnek: { nazev: "Termohrnek VŠTE", poradi: 9, stitky: [],
    popis: "Nerezový hrnek 400 ml na kávu s sebou, dvojitá stěna, víčko proti vylití. Gravírované logo a vlnka.",
    vlastnosti: ["Dvojitá stěna – drží teplo", "Víčko proti vylití", "Gravír loga, na přání i jméno"],
    parametry: { "Objem": "400 ml", "Materiál": "nerez, dvojitá stěna", "Barva": "vínová" },
    vyroba: "Reklamní dodavatel, gravírování laserem ve škole (i se jménem).", dodavatel: "Návrh: dodavatel termonádobí, gravír ve škole.",
    varianty: [], variantyNazev: undefined, personalizace: "Gravír jména (+49 Kč)" },
  lahev: { nazev: "Nerezová lahev VŠTE", poradi: 10, stitky: [],
    popis: "Lahev 750 ml, nápoj drží studený i teplý. Matně bílá s vínovým logem.",
    vlastnosti: ["Drží studené i teplé", "Matně bílá s vínovým logem", "750 ml na celý den"],
    parametry: { "Objem": "750 ml", "Materiál": "nerez, dvojitá stěna", "Barva": "matně bílá" },
    vyroba: "Reklamní dodavatel, logo potiskem nebo gravírem.", dodavatel: "Návrh: velkoobchod s lahvemi + gravír ve škole.",
    varianty: [], variantyNazev: undefined, galerie: [{ src: "img/terka/t15.jpg", popis: "U řeky", typ: "foto" }] },
};
const PRODUKTY_VSE = PRODUKTY.slice();
for (const p of PRODUKTY_VSE) if (FAZE1[p.id]) { Object.assign(p, FAZE1[p.id]); p.faze1 = true; }
PRODUKTY.splice(0, PRODUKTY.length, ...PRODUKTY_VSE.filter(p => p.faze1 || p.kat === "tisk3d").sort((a, b) => (a.poradi || 99) - (b.poradi || 99)));
const TOP10 = PRODUKTY.filter(p => p.faze1);
STITKY.predobjednavka = STITKY.predobjednavka || "Předobjednávka";

/* kategorie první fáze */
const upravKat = (id, zmeny) => Object.assign(KATEGORIE.find(k => k.id === id), zmeny);
upravKat("obleceni", { popis: "Mikina, kšiltovka a plátěná taška s decentním logem a jemnou vlnkou.", podkat: [["mikiny", "Mikiny"], ["doplnky", "Kšiltovka a taška"]] });
upravKat("skola", { nazev: "Do školy a dárky", kratce: "Do školy", hlavni: "starterpack", popis: "Startovací balíček pro prváky a karetní hra Zkouškové.", podkat: [["start", "Pro prváky"], ["hry", "Hry"]] });
upravKat("elektro", { popis: "Powerbanka, která vydrží celý den výuky.", podkat: [["nabijeni", "Nabíjení"]] });
upravKat("piti", { hlavni: "termohrnek", popis: "Termohrnek na kávu s sebou a nerezová lahev.", podkat: [["kava", "Na kávu a čaj"], ["lahve", "Lahve"]] });
upravKat("tymy", { nazev: "Fanshop Black Dogs", kratce: "Black Dogs", popis: "Dres a šála univerzitního hokejového týmu. Na předobjednávku.", podkat: [["black-dogs", "Black Dogs Budweis"]] });
KATEGORIE.splice(0, KATEGORIE.length, ...["obleceni", "tymy", "skola", "elektro", "piti", "tisk3d"].map(id => KATEGORIE.find(k => k.id === id)));
/* balíčky jen z produktů, které jsou v nabídce */
BALICKY.splice(0, BALICKY.length, ...BALICKY.filter(b => b.produkty.every(id => PRODUKTY.some(p => p.id === id))));

/* 3D modely k otáčení na detailu produktu (modely/<id>.glb, vyrobené v Blenderu – tools/blender) */
const MODELY_3D = new Set(["klicenka-jmeno", "stojanek-mobil", "organizer"]);
