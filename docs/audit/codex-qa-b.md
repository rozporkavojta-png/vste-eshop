# Vizuální QA — směr B / Klubový fanshop

Zdroj pravdy: `img/navrhy/smer-b.png` (1024 × 1536). Důkazy: dodané `docs/audit/b-home.png`, `b-katalog.png`, `b-detail.png` (desktop 1440 px) a `b-mobil.png` (500 px). Kontrola podle refero-design: `references/visual-workflow.md`, Visual QA, a `references/anti-ai-slop.md`. Ověřeny také selektory v `css/styl.css`, struktura `index.html` a pravidla detailu v `css/stranky.css`.

**Výsledek: neprošlo shodou s návrhem — otevřené P1/P2. P0 na dodaných snímcích nezjištěno.** Jde o audit snímků a zdrojů, nikoli test funkčnosti. Hover, focus, otevřená navigace, filtry a mobilní detail nejsou na snímcích doložené. Katalog, detail ani mobil nemají vlastní návrhovou předlohu: jejich nálezy níže jsou odvozené z vizuálního jazyka homepage, nikoli tvrzené pixelové odchylky.

Zámek reference: bílé plátno, černé velmi tučné kondenzované verzálky, velké fotografie až ke krajům, červená jako klubový pás a značka, bílé hero CTA, produkty bez rámečků. Porovnávat poměry, ne stejné absolutní pixely mezi šířkami 1024 a 1440. Doporučené CSS hodnoty jsou konkrétní výchozí opravy pro následný render a kontrolu; v tomto auditu nebyly aplikovány ani renderově ověřeny. Všechny navrhované override patří na konec sekce **SMĚR B** v `css/styl.css`; u detailu použít uvedenou vyšší specificitu kvůli později načtenému `css/stranky.css`.

## P1 — velký odklon

### B01 — Homepage / hero: tři řádky titulku místo dvou

**Co:** Reference má „NOSÍM SVOU / ŠKOLU“, implementace „NOSÍM / SVOU / ŠKOLU“. Výsledkem je vysoký levý textový sloupec a podstatně jiné rozložení fotografie. Kondenzace i tučnost už jsou správným směrem; příčinou není nutnost vyměnit Archivo, ale především `max-width: 9ch` a vyvažování řádků zděděné z globálních nadpisů.

**Přesná oprava:** desktop `.b-hero h1 { font-size: clamp(96px, 9.4vw, 136px); width: 4.6em; max-width: 100%; text-wrap: initial; line-height: .92; text-shadow: none; }`. Cíl kontroly na 1024 i 1440 px: přesně dva řádky a levý spodní blok. Pokud metrika načteného fontu řádek nezajistí, použít v HTML explicitní zalomení za „svou“; CSS samo není záruka napříč fallback fonty. Nenechat titulek překrývat obličeje.

### B02 — Homepage / hero: příliš nízký formát a jiná režie fotografie

**Co:** Reference má fotografický blok přibližně 598/1024 = 0,58 šířky; snímek implementace přibližně 700/1440 = 0,49. `64vh` navíc mění kompozici podle výšky okna. Referenční postavy hledí různými směry, krajní hokejisté mají helmy; implementace ukazuje jinak aranžovanou skupinu s podobnými tvářemi. To je odchylka assetu, kterou pouhý posun výřezu neopraví.

**Přesná oprava:** nad 860 px `.b-hero { height: auto; aspect-ratio: 1024 / 598; }`, `.b-hero .obal { padding-bottom: 32px; }`, `.b-hero img { object-position: 50% 50%; }`. Fotku `img/foto/hero.jpg` nahradit samostatným obrazem podle reference: dva odlišní hokejisté v helmách na krajích, tři studenti uprostřed, dole vlevo prostor pro text. Při zachování současného assetu zůstává B02 částečně otevřené; CSS nedoplní chybějící helmy ani nezmění postavy. Neřešit vložením celého návrhu s již zapečeným textem.

## P2 — střední odchylky

### B03 — Homepage / přechod kolekcí do produktů: slabší typografická hierarchie a příliš velká mezera

**Co:** Reference začíná „NEJŽÁDANĚJŠÍ“ asi 32 px pod kolekcemi a nadpis má cca 46 px při šířce 1024. Implementace má přibližně 80 px mezery a nadpis nejvýše 48 px při šířce 1440. Produkty se tak odpojují od silného klubového úvodu a přechod působí jako běžná katalogová šablona.

**Přesná oprava:** `.b-kolekce + .sekce { padding-top: clamp(32px, 3.125vw, 45px); }`, `.b-hlava h2 { font-size: clamp(42px, 4.5vw, 64px); line-height: .95; }`, `.b-hlava { margin-bottom: 16px; }`. Pro mobil do 520 px `.b-hlava h2 { font-size: 30px; }`, `.b-hlava { gap: 12px; }`, `.b-hlava a { font-size: 14px; white-space: nowrap; }`. Nezvětšovat globálně všechny `h2`, aby se nerozbily dialogy a obsahové stránky.

### B04 — Homepage / kolekce: nižší panely a menší titulky než v předloze

**Co:** Reference má panel přibližně 340 × 410, implementace zhruba 477 × 512. Při přepočtu na stejnou šířku je reference vyšší. Název Black Dogs má v předloze přibližně 48 px při 1024 px, ale implementace končí na 56 px při 1440 px. Přidané podtitulky u všech tří panelů a šipka u každého vytvářejí uniformní marketingový komponent.

**Přesná oprava:** nad 860 px `.b-kolekce a { aspect-ratio: 340 / 410; }`, `.b-kolekce b { font-size: clamp(44px, 4.7vw, 68px); }`, `.b-kolekce span { left: 26px; right: 20px; bottom: 20px; }`. `.b-kolekce a:not(:first-child) small { display: none; }`; u prvního panelu zkrátit text na „Fanshop“ (textová změna HTML, CSS ji korektně nenahradí). `.b-kolekce a:last-child b svg { display: none; }`. Stávající bílé spáry 4 px zachovat. Rozdíly scén kolekcí evidovat jako aproximaci assetů; ořez nenahradí jiné pózy.

### B05 — Homepage / produkty: menší objekt, větší množství doprovodné grafiky

**Co:** V návrhu produkty téměř vyplňují sloupec a krátké názvy jsou centrované. Implementace používá 86% obraz, levé názvy, podkategorie, ceny, srdce a odznaky. Ceny jsou užitečné rozšíření skutečného e-shopu; jejich existence sama není chyba. Ve spojení s malým produktem však oslabují jednoduchý merchandising předlohy.

**Přesná oprava pouze pro homepage:** `#top .karta-obr img { width: 96%; height: 96%; }`, `#top .karta-text { text-align: center; }`, `#top .karta-text h3 { font-size: 18px; font-weight: 600; }`, `#top .karta-text .pod { display: none; }`, `#top .cena { margin-top: 2px; font-size: 14px; }`. Odznaky ponechat jen pro skutečně významný atribut; nejprve vyhodnotit render s většími produkty, jejich překrytí se srdcem. Neaplikovat centrování automaticky na katalog. Do 520 px vrátit `#top .karta-obr img { width: 90%; height: 90%; }` a `#top .karta-text h3 { font-size: 16px; }`.

### B06 — Mobil / kolekce a produktová mřížka: ztracené obličeje, přebitý mobilní gap

**Co:** Skládání kolekcí do jednoho sloupce a produktů do dvou je vhodné. Fotky kolekcí však při poměru 4:3 řežou hokejistovu hlavu a obličeje studentů. Nejde o rozbitou funkci, ale o ztrátu lidského motivu reference. Navíc závěrečná `.mrizka { gap: 40px 24px; }` přebíjí dřívější mobilní `24px 12px`, takže mobilní sloupce zbytečně zužuje.

**Přesná oprava:** do 860 px `.b-kolekce a { aspect-ratio: 1 / 1; }`, `.b-kolekce img { object-position: 50% 20%; }`, `.b-kolekce span { left: 24px; bottom: 24px; }`, `.b-kolekce b { font-size: 36px; }`; do 520 px `.mrizka { gap: 28px 12px; }`. Ověřit výřez každé fotografie zvlášť; výchozí 20 % není náhrada kontroly tváří. Hero na mobilu ponechat samostatně na 520 px výšky; nevynucovat desktopové dva řádky. Pro něj do 860 px `.b-hero h1 { width: 3em; font-size: clamp(64px, 12.8vw, 88px); }` a zkontrolovat 360, 390 a 500 px. Mobilní předloha nebyla dodána, jde o doporučenou adaptaci.

### B07 — Detail / nadpis a galerie: návrat k jiné vizuální řeči

**Co:** „Mikina VŠTE“ má smíšenou velikost písmen, přestože směr B staví hlavní titulky na verzálkách. Příčina je doložená: `.stranka h1 { text-transform: none; }` v `css/stranky.css`. Velký šedý čtverec pod produktem dále přerušuje bílé plátno, na kterém jsou produkty v návrhu i katalogu. Dvousloupcová struktura, černé nákupní CTA a 44px volby jsou funkčně rozumné a nevyžadují odstranění.

**Přesná oprava:** `.stranka .nakup-panel h1 { text-transform: uppercase; font-size: clamp(40px, 3.6vw, 52px); font-weight: 900; font-stretch: 62%; line-height: .95; }`, `.stranka .hlavni-render { background: #fff; border-radius: 0; }`; do 860 px `.stranka .nakup-panel h1 { font-size: 36px; }`. Produkt ponechat na současných 88 %, nezvětšovat zároveň s rušením pozadí bez kontroly. Toto je sjednocení systému, nikoli oprava proti neexistujícímu návrhu detailu. Vybrané varianty již mají pravidlo `[aria-pressed="true"]`; jejich chybějící zvýraznění na výchozím snímku není doložený bug.

## P3 — doladění a odchylky vyžadující rozhodnutí

### B08 — Hlavička / logo a utilitární pás

**Co:** Návrh má jediný bílý řádek, výraznější logo a ikonu účtu; implementace přidává šedý 32px pás a oblíbené místo účtu. Logo je relativně menší: 32 px při 1440 proti zhruba 36–40 px při 1024 v předloze. Pás je legitimní doplněk studentského dema, proto jeho přítomnost nehodnotím jako P1. Upozornění na demo se nemá bez náhrady ztratit.

**Přesná oprava:** nad 1180 px `.logo { font-size: 40px; }`, `.hl-radek { gap: 24px; }`; do 1180 px ponechat 32 px, do 860 px 28 px. `.utilita .obal { height: 26px; }` zkompaktní informaci bez jejího odstranění. Pro přísnou shodu by následně bylo nutné přesunout upozornění do jiné viditelné části a pás zrušit; to je obsahové rozhodnutí. Účet nelze vytvořit přestylováním srdce, vyžaduje existující funkci a změnu HTML/JS. Nepředstírat neexistující účet. Vyhledávání a navigace už drží správný vodorovný charakter.

### B09 — Hero CTA / běžné široké UI písmo místo klubového titulku

**Co:** Bílé tlačítko i černý text mají správnou barevnou roli, ale nápis je proti předloze méně kondenzovaný a méně výrazný. Totéž není důvod přebarvit nákupní CTA na červenou.

**Přesná oprava:** `.b-hero .tl { font-size: 22px; font-stretch: 62%; font-weight: 900; letter-spacing: 0; border-radius: 3px; padding-inline: 24px; gap: 16px; }`, `.b-hero .tl svg { width: 26px; height: 26px; }`. Zachovat minimální výšku 52 px. Na mobilu stejná typografie, zkontrolovat šířku CTA při 360 px.

## Barva, katalog a riziko „AI šablony“

- **Barva prochází:** `--cervena: #b5121b`, bílá a téměř černá odpovídají klubovému směru. Červený pás, logo, dresy a drobné významové odznaky mají jasnou roli. Není důvod přidávat červené pozadí kartám ani přebarvovat všechna tlačítka. Gradienty přes fotky jsou prostředek čitelnosti, nejsou samoúčelná abstraktní dekorace.
- **Katalog je věrohodné rozšíření:** čtyři sloupce, produkty na bílé, tučný kondenzovaný „SPORT“, funkční chipy a jemné oddělovače. Samotná pravidelná produktová mřížka není AI slop. Není doložen důvod ji lámat asymetrií nebo odstranit filtry kvůli jednoduššímu návrhu homepage. Na desktopovém snímku není vidět překrytí ani rozbitý ořez produktu.
- **Konkrétní generičnost přetrvává:** ztrojený levý hero titulek nad výrazným plošným ztmavením; identicky sestavené kolekce se stejnými šipkami a podtitulky; velká univerzální mezera před katalogem; metadata a odznaky soutěžící s malými produkty. Řeší B01, B03–B06 a B09. Neodstraňovat obsahem odůvodněné komponenty jen proto, že jsou pravidelné.
- **Nejsilnější dojem syntetického obsahu je ve fotce:** velmi podobné tváře a účesy mužů, aranžovaný skupinový úsměv a rozdíl proti výraznějším hokejistům v referenci. Vizuálně to zvyšuje dojem generovaného reklamního balíčku; ze snímku nelze prokázat původ fotografie. Oprava je výběr/art direction assetu v B02, nikoli další stín nebo gradient.
- **Silné vlastní prvky už fungují:** konkrétní město, VŠTE na oblečení a produktech, Black Dogs, červený klubový pás, ostré hrany, kondenzované titulky a absence stínovaných univerzálních karet. Web proto nepůsobí jako generická SaaS landing page; nejde o úplné selhání identity.

## Před uzavřením QA

Po opravách znovu zachytit homepage při 1024 a 1440 px a stejné výšce viewportu; srovnat dvouřádkový titulek, poměr hero, začátek produktů a velikost objektů. Mobil zkontrolovat na 360/390/500 px včetně tváří a šířky nadpis + odkaz. Detail a katalog navíc ověřit s aktivní variantou, otevřenými filtry, klávesovým focusem a mobilním nákupním panelem. Tyto stavy z dodaných snímků nelze schválit ani označit jako rozbité.

Sporné zůstává: přesná shoda fotografií bez nových assetů, zachování utilitárního pásu a oblíbených místo účtu, míra metadat v homepage a rozsah obsahu pod první řadou produktů (zdrojový návrh zde končí). Nic z toho nelze poctivě vyřešit samotným CSS. Audit pouze zapisuje doporučení; implementace nebyla změněna.
