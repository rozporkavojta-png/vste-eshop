# Vzájemná kontrola – Codex

Datum: 16. 10. 2026. Kontrola zdrojového kódu a běh čistých funkcí / katalogového skriptu v Node VM s náhradou DOM. Bez screenshotů a bez skutečného prohlížeče; závěry o layoutu a interakcích vycházejí z CSS a obsluh událostí. Nálezy jsou seřazené podle závažnosti. **OTEVŘENO** znamená předat Claudovi, **OPRAVENO** změnu v povolených souborech. Claudovy soubory nebyly editovány, commit nebyl vytvořen. Před začátkem již existovaly necommitované změny.

## Vysoká závažnost

1. **OTEVŘENO – `js/app.js:43`, `js/app.js:59`: nevalidovaný obsah localStorage rozbije košík i inicializaci webu.** `nacti` zachytí syntaktickou chybu JSON, nikoli nesprávné schéma. Reprodukováno: `{}` → `k.reduce is not a function`; položka s neexistujícím ID → čtení `cena` z undefined. Výjimka během `vykresliSupl()` přeruší společný DOMContentLoaded handler ještě před patičkou. Záporné množství mikiny dává záporný mezisoučet −1780 Kč. Návrh: na vstupu ověřit pole, typ p/b, existující ID, povolené varianty/velikosti, řetězcovou poznámku a celé kladné omezené množství; neplatné záznamy odstranit nebo migrovat. Stejně validovat `pridej` a indexy v `upravKosik`. Nevykreslovat `x.ks` jako neověřený HTML řetězec (`js/app.js:305`).

2. **OTEVŘENO – `js/app.js:325`, `js/app.js:326`, `katalog.html:199`: košík a filtry nejsou kompletně ovladatelné jako modální panely.** Otevření pouze přesune focus na aside; Tab odejde na obsah za překryvem, stránka dál scrolluje, zavření nevrací focus. Chybí dialogová sémantika a izolace pozadí. Návrh: společný správce panelů, dialog/aria-modal, focus trap nebo nativní dialog, inert pozadí, uzamčení scrollu a návrat na konkrétní otevírací prvek. Ověřit sekvenci otevřít → Tab/Shift+Tab → Escape na mobilu i desktopu.

3. **OTEVŘENO – `js/app.js:287`, `js/app.js:288`: Escape nezavře mobilní menu.** Handler volá jen zavření mega menu a košíku. Třída `mob-otevrene` zůstane, ale překryv se odstraní; chybí též aria-expanded/aria-controls hamburgeru a řízení focusu. Návrh: samostatné otevření/zavření mobilního menu se sjednoceným stavem překryvu a focusu, zavolat i při Escape a změně breakpointu.

4. **OTEVŘENO – `index.html:7`, `index.html:78`, `index.html:124`, `js/app.js:398`: protichůdná úroveň důvěryhodnosti nabídky.** Metadata tvrdí „Oficiální e-shop“, domovská stránka a patička tvrdí existující výrobu/spolupráci; `o-nas.html:31` a produktový detail uvádějí neověřené návrhy. Zákazník dostane neslučitelné informace. Návrh: sjednotit tvrzení na studentský návrh, výrobu a partnery označit jako plánované, dokud je provozovatel nepotvrdí. Před reálným prodejem doplnit ověřené kontakty, provozovatele a podmínky; jejich absence je nyní transparentně uvedená na stránce O e-shopu.

5. **OTEVŘENO – `js/app.js:404`: newsletter slibuje odběr, který nevznikl.** Submit pouze přepíše formulář na „Novinky ti budeme posílat“, nikam nic neukládá ani neodesílá. Návrh pro demo: výslovně potvrdit pouze ukázku bez registrace, shodně s pokladnou a poptávkou. Pro skutečné spuštění zajistit reálné přihlášení a odpovídající informace.

6. **OPRAVENO – `produkt.html:36`: smyšlená univerzální tabulka velikostí.** Původní rozměry se generovaly aritmeticky pro všechny výrobky, včetně ponožek s číselnými rozsahy. Ani upozornění na orientační údaje nepomáhalo správnému výběru. Oprava: odstraněny vymyšlené hodnoty; dialog říká, že ověřené rozměry musí doplnit provozovatel. Zbývá dodat skutečná produktová data.

## Střední závažnost

7. **OTEVŘENO – `katalog.html:178`, `katalog.html:239`: každá změna filtru zničí focusovaný prvek.** `vykresli()` přepíše celý obsah panelu, včetně právě použitého checkboxu, velikosti nebo ceny. Klávesnicový uživatel ztratí místo; při zadávání ceny po blur může být zamýšlený další ovladač nahrazen. Návrh: aktualizovat hodnoty a počty bez náhrady ovladačů, případně obnovit focus a caret podle stabilního identifikátoru. Samotné zavření panelu také musí vrátit focus.

8. **OTEVŘENO – `js/app.js:213`, `js/app.js:223`: našeptávač nemá úplný stav pro klávesnici a čtečku.** Po odtabování z celého vyhledávání zůstává otevřený, protože zavírá jen klik mimo nebo Escape. Zvýraznění šipkami je jen CSS; input nemá aria-expanded ani aria-activedescendant. ArrowUp z počátečního −1 vybere předposlední produkt, při nule výsledků vznikne NaN. Návrh: ošetřit nulový počet a první krok nahoru, zavírat při focusout mimo obal, doplnit konzistentní combobox/listbox sémantiku nebo použít běžnou navigaci odkazů a výsledky oznamovat. Zachovat přístupnost kategorií a populárních hledání.

9. **OTEVŘENO – `js/app.js:268`, `katalog.html:200`: více panelů sdílí překryv bez společného stavu.** Hlavička zůstává nad překryvem (`css/styl.css:81`, `css/styl.css:133`), takže lze z filtrů otevřít košík. Zavření jednoho panelu může skrýt překryv, přestože druhý zůstává otevřený. Obdobně `mouseleave` hlavičky zavírá mega menu a odstraňuje překryv bez ohledu na košík. Návrh: otevření jednoho panelu zavře ostatní a překryv se odvozuje od jediného aktivního panelu.

10. **OTEVŘENO – `js/app.js:327`: změna množství ve společném šuplíku zahodí focus a množství nemá limit.** Překreslení všech položek odstraní použité tlačítko; `ks` lze bez omezení zvyšovat, přestože detail nabízí nejvýše 99 kusů. Návrh: udržet focus na odpovídajícím ovladači / nejbližší zbývající položce, hlásit změnu a sjednotit limit množství s detailem. Vlastní pokladna návrat focusu nyní řeší, společný šuplík zůstává na Claudovi.

11. **OPRAVENO – `kosik.html:37`: ztráta focusu při změně nebo odebrání položky v pokladně.** Oprava: po synchronním překreslení se focus vrací na odpovídající tlačítko, po odebrání poslední položky na „Vrátit odebrané položky“, po obnovení na první položku.

12. **OPRAVENO – `kosik.html:39`: telefon mohl obsahovat jen oddělovače.** Původní regex počítal mezery a závorky jako platné znaky délky telefonu. Oprava: samostatně ověřit povolený zápis a 9–15 skutečných číslic. Nejde o ověření existence čísla.

13. **OPRAVENO – `kosik.html:33`, `kosik.html:36`: nesoulad ceny dopravy v nabídce a souhrnu.** Nad 1500 Kč souhrn ukazoval 0 Kč, ale radio volby stále 69/119 Kč. Oprava: ceny u způsobů dopravy se přepočítávají společně se souhrnem i po změně množství.

14. **OPRAVENO – `kosik.html:41`: potvrzení balíčku neuvádělo obsah ani pevné varianty.** Oprava: potvrzení používá escapovaný `infoPolozky(x).pod`, stejně jako seznam položek a společný šuplík. `BALICKY.pevne` se tak zobrazuje i po dokončení demo objednávky; žádná volba variant balíčků není nutná.

15. **OPRAVENO – `css/stranky.css:34`, `css/stranky.css:64`, `css/stranky.css:89`, `css/stranky.css:92`: sticky části a kotvy kolidovaly se sticky hlavičkou.** Hlavička má na desktopu 72 + 48 px, vlastní panely měly top 24 px a informační sekce scroll-margin-top 30 px. Oprava: sticky odstup i kotvy 144 px; stejný scroll-margin u formulářových ovladačů pro přesun na chybu. Na mobilu zůstávají vlastní panely statické. Konkrétní vzhled vyžaduje následné ověření v prohlížeči.

16. **OTEVŘENO – `katalog.html:62`, `katalog.html:64`: URL parametry nemají úplnou normalizaci.** `od/do` přijmou záporné hodnoty a Infinity, chybí řešení od > do; velikosti a řazení nejsou allowlistované. `STITKY[s]` přijímá zděděná jména jako `toString`. Reprodukováno `?do=Infinity&od=-5&stitek=toString`: nesmyslný stav bez výsledků. Návrh: Number.isFinite, nezáporné hranice, normalizace pořadí, allowlist velikostí/řazení a Object.hasOwn pro štítky; vyčištěný stav zapsat do URL. Není to doložené XSS: hledání i aktivní filtry používají esc/textContent a dotazy v odkazech encodeURIComponent.

## Nižší závažnost

17. **OTEVŘENO – `index.html:24`: stejný název označuje různý nákup.** Hero „Balíček pro prváky“ vede na samostatný `starterpack`, zatímco „Balíček pro prváka“ v sekci balíčků obsahuje starterpack a další produkty za jinou cenu. Návrh: odlišit názvy („Startovací sada“ vs. „Zvýhodněný set pro prváka“) nebo hero odkázat na odpovídající set.

18. **OTEVŘENO – `index.html:44`: neúplná sémantika záložek.** role tab/tablist bez počátečního aria-selected, tabpanel vazeb, roving tabindex a šipek. Návrh: buď implementovat tab pattern, nebo použít obyčejná filtrovací tlačítka s aria-pressed a skupinovým popiskem.

19. **OTEVŘENO – `css/styl.css:47`: odkaz „Přeskočit na obsah“ je skrytý i po focusu.** `.sr` stále ořezává jeho obsah. Návrh: přidat samostatnou třídu skip-link a její viditelný focus stav nad hlavičkou; zachovat skryté pomocné popisky.

20. **OPRAVENO – `css/stranky.css:30`: miniatury galerie se mohly stlačovat v úzké šířce.** Oprava: zalamování a pevný flex základ 76 px.

21. **OPRAVENO – `produkt.html:36`: detail sliboval pevnou výrobní lhůtu a příliš kategoricky odmítal vrácení personalizace.** Oprava: lhůta označena jako navržená v ukázce; podmínky nyní rozlišují běžné odstoupení a vady, shodně s informační stránkou. Závazné znění musí dodat provozovatel.

## Ověření bez nálezu a hranice kontroly

- Syntaxe všech JS souborů a inline skriptů všech sedmi HTML stránek prošla kompilací přes Node `vm.Script`.
- 132 lokálních cílů v reálně vygenerované hlavičce, patičce a kartách produktů/balíčků existuje. Samostatná kontrola doslovných src/href ve všech HTML neodhalila chybějící soubor.
- `o-nas.html#doprava`, `#vydej`, `#vraceni`, `#kontakt`, `#dilny` existují v generované šabloně. `index.html#balicky` existuje. `o-nas.html` ani `sluzby.html` nepotřebovaly změnu.
- Všechny produkty odkazují na existující kategorii/podkategorii a ceny jejich variant jsou konečná čísla. Čtyři balíčky mají existující produkty a všechny vícenásobné varianty pokryté platným `pevne`; žádný nevyžaduje velikost. Ceny v aktuálních datech: prvak 1059 Kč, sumava 1619 Kč, hracka 1199 Kč, absolvent 679 Kč.
- Katalogový skript proběhl v náhradním DOM pro `kat/pod`, `stitek=3d`, `darky=1`, `oblibene=1`, `q`, `do=300` i neexistující kategorii. `do=300` vrací 18 produktů, neznámá kategorie/podkategorie se odstraní. Prázdné oblíbené jsou ošetřené.
- Dotaz `<img src=x onerror=alert(1)>` se v aktivních filtrech nevložil jako element. Našeptávač escapuje názvy, zvýrazněné úseky i dotaz a sestavuje odkazy přes encodeURIComponent; regulární výraz ve vyhledávání escapuje metaznaky. Nebyla zjištěna přímá cesta pro XSS z q/vel. Neověřená uložená data ale vyžadují opravu bodu 1.
- Vlastní stránky používají stejné společné funkce ceny, přidání, řádků košíku a změnovou událost. CSS tokeny odpovídají společnému stylu; úpravy vlastních stránek nevyžadovaly změnu společného API. Poptávka je výslovně demo, připravované služby nejsou nabízené ve výběru.
- Náhradní DOM neprokazuje skutečné chování focusu, mobilního viewportu, čtečky, vykreslení ani nativní validace. Tyto části zůstávají k ručnímu ověření v dostupném prohlížeči; nejde o tvrzení, že proběhl end-to-end test.
