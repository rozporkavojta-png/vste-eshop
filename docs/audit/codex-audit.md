# Nezávislý UX a e-commerce audit e-shopu VŠTE

Datum: 16. 10. 2026. Podklad: čtyři dodané screenshoty a čtení `index.html`, `katalog.html`, `produkt.html`, `kosik.html`, `sluzby.html`, `o-nas.html`, `plan.html`, `css/styl.css`, `js/app.js`, `js/data.js`. Jde o expertní audit, nikoliv o uživatelský test nebo měření konverzí. Mobilní závěry vycházejí z CSS a pořadí obsahu, nejsou výsledkem testu na telefonu. Během auditu se ve sdílené složce začaly měnit kategorie v datech; hodnocení současného stavu je ukotvené v dodaných screenshotech a prvním čtení kódu. Návrh níže je nezávislý, nepopisuje průběžné úpravy kolegy.

**Verdikt:** web má použitelný základ značky a produktové obrázky, ale působí jako prezentace podnikatelského záměru. Zákazník potřebuje obchod: najít věc, ověřit variantu a termín, znát provozovatele a bezpečně dokončit nákup. Větší logo, nová písma ani animace nevyřeší chybějící dostupnost, nevhodné třídění a simulovanou objednávku.

### Referenční základ a zvolený směr

Přečten skill `refero-design` a jeho `anti-ai-slop.md`, `craft-details.md`, `copywriting.md`; použity dodané screenshoty a živé vyhledání stylů i produktových obrazovek v Refero. Plně prostudované stylové reference:

- [Counterprint](https://www.counter-print.co.uk): hlavní směr. Bílá plocha, kompaktní bezpatková typografie, jemné dělicí linky, produktové obrázky jako hlavní nositel barvy. Převzít katalogovou přehlednost; nekopírovat plnou šířku ani malé klikací plochy.
- [Baggu](https://baggu.com): doplňkově pouze seskupování souvisejících informací a produktové fotografie ukazující použití/měřítko. Nepřebírat jeho béžovou paletu, zelený akcent ani značkové písmo.
- [ASOS – produktový detail v Refero](https://refero.design/pages/896e2f9b-9bf9-4d57-8691-f21c0fe7c46d): vyhledaný vzor pro galerii, volbu velikosti a nákupní panel. [Peak Performance – rychlý výběr](https://refero.design/pages/8f32bf67-0a5d-442c-ac76-088c25419c7d): vyhledaný vzor pro výběr variant před vložením do košíku. U těchto dvou byly posouzeny popisy výsledků, nikoliv celý interaktivní průchod.

**Zámek směru pro následný návrh:** funkční univerzitní obchod, bílý podklad, tmavý text, produktová mřížka, jednotné bezpatkové UI, červená VŠTE jako značka a hlavní nákupní akce. Zachovat siluety produktů a regionální identitu. Odmítnout dekorativní kurzívu u ceny, béžové přechody pod každým produktem, pohyblivý pás sloganů a dlouhou marketingovou homepage před nabídkou. Nejde o schválený finální grafický návrh, ale o konkrétní doporučení pro koordinátora.

## 1. Top 15 problémů podle dopadu

Pořadí vyjadřuje odhad dopadu na nalezení a úspěšné objednání, nikoli naměřenou ztrátu tržeb. P0 = před skutečným prodejem, P1 = hlavní nákupní cesta, P2 = následné zlepšení.

### 1. P0 — Objednávka a poptávka předstírají úspěšné odeslání

**Co:** `kosik.html` ukládá objednávku jen do localStorage, vymaže košík a zobrazí „Potvrzení pošleme…“. Platba kartou není napojená. `sluzby.html` po submitu jen nahradí formulář textem „poptávku máme“. Malé upozornění na ukázkovou verzi předtím tento rozpor neodstraňuje.

**Dopad:** člověk čeká na e-mail, výrobu nebo vyzvednutí, které nikdo nezpracuje. To je závažnější než jakákoli vizuální nedokonalost.

**Oprava:** v demonstraci viditelně uvést „Ukázkový e-shop — nákup ani platba neproběhnou“ a konečný stav „Ukázka objednávky dokončena, nic jsme neodeslali“. Před ostrým prodejem skutečné přijetí objednávky, potvrzení a dostupné platební metody. Košík mazat až po potvrzeném přijetí; při chybě zachovat položky i formulář. Stejná pravdivost u poptávky.

### 2. P0 — Značka tvrdí víc, než má ověřeno

**Co:** homepage říká „oficiální e-shop“, „každý nákup podporuje chráněné dílny“ a „peníze zůstávají v kraji“. Dodavatelé jsou přitom v datech „Návrh“, „oslovit“, „ověřit“. `o-nas.html` uvádí 5 % z tržby, homepage část zisku, košík počítá přibližně 5 % ceny zboží. Veřejné `plan.html` ukazuje odhady nákladů a marží.

**Dopad:** návštěvník nerozliší záměr od existující nabídky. Rozpor podrývá i důvěru ve školu.

**Oprava:** dokud není provoz a oprávnění potvrzené, označit projekt jako studentský návrh. Uvádět jen ověřené partnery a doložené místo výroby; rozlišit „vyrobeno v kraji“ od „potištěno/kompletováno v kraji“. Jeden schválený mechanismus podpory, nebo žádné procento. Plán a kalkulace přesunout mimo zákaznickou navigaci do školní dokumentace.

### 3. P0 — Lze objednat nesprávnou nebo neurčitou variantu

**Co:** `js/app.js` rychlým „+“ přidává `p.varianty[0]`. Dres tak skončí v košíku ve velikosti XS bez rozhodnutí zákazníka. Mikina má jen barvu, nikoliv velikost. „iPhone“/„Samsung“ není přesný model krytu. Personalizované jméno se odkládá do společné poznámky až v košíku. Balíčky nemají volbu variant součástí.

**Dopad:** nesedící oblečení, nekompatibilní kryt, nevyrobitelná zakázka; zákazník nemusí chybu poznat.

**Oprava:** oddělit barvu, velikost, kompatibilitu a personalizaci do pojmenovaných voleb. Velikost a model vyžadovat výslovně. Na kartě variantového produktu „Vybrat variantu“, u jednoduchého produktu „Do košíku“. Jméno/číslo zadat u konkrétní položky s limitem a příplatkem. Balíček musí mít konfiguraci součástí před přidáním.

### 4. P1 — Hlavní navigace neukazuje, co se prodává

**Co:** „Domů / Obchod / Služby / Z jihu Čech / Plán e-shopu“. Celý sortiment se skrývá za jedním obecným odkazem. Na produktovém detailu nejsou kategorie přímo v hlavičce.

**Dopad:** člověk hledající mikinu nebo hrnek musí nejdřív otevřít obchod a učit se jeho strukturu. Plán zabírá místo zákaznické pomoci.

**Oprava:** logo jako návrat domů; pod hlavičkou přímé odkazy na šest produktových skupin dle části 2. „O projektu“, služby a pomoc do užitkové navigace. Desktop kategorie otevírá přímo výpis; rozbalení podkategorií je samostatné tlačítko, ne povinná mezistránka.

### 5. P1 — Hledání existuje jen uvnitř katalogu

**Co:** na homepage, detailu a v košíku není vyhledávací pole. Katalog hledá řetězec v názvu/popisu/sloganu; nemá našeptávač, cílená synonyma ani hledání podle atributů.

**Dopad:** hledání „hrnek“ nebo „mikina“ vyžaduje zbytečnou navigaci. Zákazník s jasným záměrem se musí chovat jako návštěvník bez cíle.

**Oprava:** společné pole „Hledat produkty…“ na všech stránkách; mobil druhý řádek přes dostupnou šířku. Lokální našeptávač nad 46 produkty, návrhy s obrázkem, názvem a cenou, Enter do plného výsledku. Zachovat již existující ignorování diakritiky.

### 6. P1 — Kategorie míchají účel a výrobu

**Co:** figurky a Čtyři v řadě patří pod „3D tisk“, šachovnice pod „Hry“, šála pod „Sport“, přesto ji slibuje popis „Oblečení“. Termoska je „Na cesty“, lahev „Sport“. „Pro muže / Pro ženy“ na homepage přiděluje i med či hrnek podle stereotypu.

**Dopad:** zákazník musí znát způsob výroby a interní rozhodnutí správce. Nenalezený výrobek může považovat za neexistující.

**Oprava:** primární třídění podle druhu zboží; 3D tisk, Black Dogs, Šumava a chráněné dílny jako průřezové kolekce. Střih jen jako relevantní filtr oblečení. Úplné zařazení všech produktů v části 2.

### 7. P1 — U ceny a CTA chybí rozhodující údaje

**Co:** detail mikiny nabízí slogan a výrobu, ale ne sklad po velikostech, konkrétní termín vyzvednutí/odeslání ani tabulku velikostí. Sklad a dodací doba nejsou produktová pole v původních datech. Popis slibuje bio bavlnu bez přesného složení a údržby.

**Dopad:** student neví, zda dárek nebo dres dostane včas; bojí se špatné velikosti.

**Oprava:** nákupní panel: název → užitečný parametr → jednotková cena → dostupnost vybrané varianty a termín → barva/velikost → CTA → odběr a doprava. „Skladem“ pouze z reálných zásob; jinak „Na objednávku“ s ověřenou lhůtou. Tabulka rozměrů přímo u velikosti, materiál a péče pod panelem. Žádné vymyšlené termíny.

### 8. P1 — Chybí dosažitelný člověk a praktická pomoc

**Co:** patička má značku, obchodní odkazy a adresu, nikoliv kontaktní e-mail, telefon, provozní dobu a konkrétní postup vyzvednutí. Neobsahuje samostatnou pomoc pro dopravu, výměnu velikosti a reklamaci. Dvě kategorie se do patičky nevejdou kvůli `slice(0, 6)`.

**Dopad:** zákazník nemá kam napsat před nákupem a neví, kdo řeší problém.

**Oprava:** patička „Kontakt a výdej“, „Nákup a pomoc“, „Kategorie“, „O projektu“. Doplnit skutečného provozovatele, ověřené kontakty, místo/časy výdeje a postup po oznámení připravenosti. Kontaktní odkaz také u personalizace a v košíku. Podmínky a ochranu údajů připravit podle skutečného provozu před spuštěním.

### 9. P1 — Mobil posílá nákupní panel pod velké reklamní obrázky

**Co:** při ≤960 px se detail skládá do jednoho sloupce. Celý levý blok (produktový čtverec i reklamní scéna) předchází názvu, ceně a volbám. Filtry se rozbalují do toku stránky nad výsledky. Rychlé „+“ má při ≤560 px jen 36 × 36 px.

**Dopad:** před možností koupit je dlouhé scrollování; po otevření filtrů se ztratí produkty. Malý ovladač vede k překlepům.

**Oprava:** mobil: drobečky → název a cena → jedna galerie → dostupnost/varianty/CTA; reklamní scénu až za panel. Filtry v přístupném panelu s „Zobrazit N produktů“. Spodní sticky lišta na detailu až po odscrollování hlavní akce; bez variant „Vybrat velikost“, po výběru cena a „Do košíku“. Dotykové cíle navrhnout minimálně 44 × 44 px.

### 10. P1 — Filtry nejsou čitelné jako aktuální výběr

**Co:** chybí aktivní čipy, změny se nezapisují do URL; při návratu/obnovení se neobnoví průběžný dotaz a výběr. Počty kategorií jsou stále za celý katalog. Sekce „Původ a výroba“ obsahuje i „Novinka“ a interní „Klíčový produkt“. Více štítků se spojuje OR: region + dílna neznamená obě podmínky.

**Dopad:** zákazník neví, proč něco nevidí, a ztratí práci při návratu z produktu. Filtr původu může vracet jiné zboží, než čeká.

**Oprava:** aktivní čipy pod titulkem, „Vymazat vše“, počet výsledků a stav v URL včetně hledání a řazení. Počty podle ostatních aktivních filtrů. OR uvnitř velikostí, AND mezi nezávislými vlastnostmi „regionální“ a „chráněná dílna“. Interní štítek odstranit. Cenu doplnit o editovatelnou číselnou hranici.

### 11. P1 — Košík slučuje příliš mnoho rozhodnutí do úzkého souhrnu

**Co:** doprava, kontakty, adresa, poznámka i platba jsou v pravém `.souhrn`. „Adresa / výdejní box“ je jedno volné pole. Hotovost při odběru je nabízena i s doručením. Detail při změně množství přepisuje velkou cenu na součet, aniž rozliší cenu za kus.

**Dopad:** výběr boxu není jednoznačný, člověk může zvolit nepoužitelnou kombinaci a špatně si vyložit cenu.

**Oprava:** košík s editací položek → doprava a platba → kontakty a rekapitulace; bez povinného účtu. Formulář v hlavním sloupci, vpravo stručný souhrn s konečnou částkou. Skutečný výběr pobočky/boxu, adresní pole po částech a platební možnosti podle dopravy. Na detailu zachovat „890 Kč / ks“, případný součet zvlášť. Při osobním odběru zdůraznit již bezplatný odběr, netlačit doplnění do limitu dopravy.

### 12. P2 — Homepage je dlouhý výklad místo rozcestníku

**Co:** hero s čísly, benefity, osm kategorií, patnáct klíčových produktů, pás sloganů, lookbook, balíčky, služby, příběh a rozdělení podle pohlaví. „Klíčové portfolio“ a „e-shop vydělává i službami“ jsou jazyk prezentace projektu. CTA „Startovací balíček pro prváky“ vede na celou kategorii studium.

**Dopad:** dlouhé opakování bez jasné hierarchie, pozdní přístup k balíčkům; konkrétní tlačítko nesplní slib.

**Oprava:** hlavička s kategoriemi/hledáním → kompaktní produktový banner → šest kategorií → 4–8 vybraných produktů → dva konkrétní balíčky → krátký ověřený příběh → patička. Přesné odkazy na starterpack nebo konfigurovatelný balíček podle názvu tlačítka. „Vybrali jsme pro tebe“ místo domnělých bestsellerů bez prodejních dat. Služby jen jako odkaz pro jiný nákupní záměr.

### 13. P2 — Každý produkt vypadá jako dekorativní reklamní vizualizace

**Co:** béžový gradient, dodatečný `drop-shadow`, rotace při hoveru a barevné štítky opakované na většině karet. Render šachů je červenobílý, ale varianty v datech přírodní/černá a modrá/bílá. Lahev na obrázku červená, v datech zelená/modrá/bílá.

**Dopad:** zhoršené porovnávání a nejistota, zda kupuji vyobrazenou věc. Žádná změna stylu nenahradí shodu zboží a dat.

**Oprava:** sjednotit pozadí, měřítko a světlo, zrušit rotaci a nadbytečné stíny. Render použít jako konzistentní náhled; ověřit shodu se skutečnou variantou a doplnit skutečnou fotku vzorku s měřítkem. Ukázkové vizualizace přiznat. V kartě nejvýše jeden důležitý štítek, ostatní vlastnosti jako textové údaje.

### 14. P2 — Typografie a drobný text dávají přednost náladě před výběrem

**Co:** Fraunces v hlavních nadpisech, zelená kurzíva sloganu u nákupu, množství drobných verzálek a nízká hierarchie parametrů vůči sloganům. Samotné názvy karet už jsou správně bezpatkové; není nutné měnit vše jen kvůli novosti.

**Dopad:** web působí jako regionální magazín, zatímco chybějí snadno skenovatelné údaje o produktu. Na dvousloupcovém mobilu štítky zabírají cennou plochu obrázku.

**Oprava:** jednotná rodina Manrope pro prodejní UI; přesné stupně v části 4. Pod názvem místo „Drží to“ uvést „Pro telefon i malý tablet · PETG“. Slogan ponechat na jednom značkovém místě. Kritické údaje nikdy neskrývat na mobilu; zkrátit dekorativní copy.

### 15. P2 — Drobné interakční a chybové stavy nejsou dotažené

**Co:** tlačítko rychlého přidání je uvnitř odkazu karty; menu přepíná jen CSS třídu, ne `aria-expanded`. Hledání má placeholder bez samostatného labelu. Katalog a košík používají pro název stránky H2. Neznámé produktové ID tiše otevře první produkt; neznámý štítek z URL může při čtení názvu vyvolat chybu. Nulový výsledek nabízí zakázkový tisk i pro dotaz na textil.

**Dopad:** nejednoznačné ovládání klávesnicí, nesrozumitelná chyba a nesouvisející pomoc. Rozbitý odkaz může přivést na jiné zboží.

**Oprava:** oddělit odkaz a tlačítko; viditelný `:focus-visible`, popsané hledání, H1 každé stránky, stav a zavírání menu/panelu klávesou Escape. Neznámé ID → „Produkt jsme nenašli“ s hledáním. Validovat parametry URL. Prázdný výpis musí nabídnout zrušení konkrétních filtrů a úpravu dotazu. Již existující `role="status"` toastu zachovat a doplnit jméno varianty.

## 2. Navržená informační architektura

### Hlavička a menu

**První řádek:** logo → výrazné hledání → „Kontakt a výdej“ → košík s počtem. **Druhý řádek:** Oblečení | Sport a týmy | Hry a puzzle | Studium a elektronika | Domov a dárky | Na cesty. Vedlejší odkazy „Všechny produkty“, „Balíčky“, „3D tisk ze školy“ mohou být v nabídce „Všechny kategorie“. Služby a příběh přesunout do užitkové navigace/patičky. Účet zatím nepřidávat.

Pro 46 položek není nutné velké mega menu s bannery. Doporučuji malý dvouúrovňový panel: všechny skupiny a jejich textové podkategorie na jednom místě. Název kategorie je vždy přímý odkaz do výpisu, šipka vedle něj rozbalí panel klikem; funguje i klávesnicí. Mobil ukáže stejných šest kategorií jako odkazy, podkategorie se rozbalují samostatně. Nevyžadovat otevření tří úrovní accordionu před zobrazením zboží.

### Kompletní primární zařazení 46 produktů

Každé produktové ID je v tabulce právě jednou. Podkategorie jsou rychlé odkazy/filtry v rámci výpisu, nikoliv povinné další mezistránky. I podkategorie s jednou položkou může být rychlý odkaz; nemá dostat prázdnou marketingovou landing page.

| Hlavní kategorie | Podkategorie | Produkty — existující ID |
|---|---|---|
| Oblečení (9) | Mikiny | `mikina` |
| | Trička | `funkcni-triko-m`, `funkcni-triko-z` |
| | Pyžama | `pyzamo-m`, `pyzamo-z` |
| | Čepice a ponožky | `ksiltovka`, `ponozky` |
| | Pantofle a tašky | `pantofle`, `platenka` |
| Sport a týmy (3) | Dresy | `dres-hokej`, `dres-esport` |
| | Fanouškovské doplňky | `sala` |
| Hry a puzzle (11) | Deskové a vědomostní hry | `monopoly-vste`, `monopoly-jih`, `vedomostni`, `ctyri-v-rade` |
| | Karetní hry | `karty`, `zkouskove` |
| | Šachy | `sachy-3d`, `sachovnice` |
| | Puzzle | `puzzle-hluboka`, `puzzle-sumava`, `puzzle-vez` |
| Studium a elektronika (10) | Startovací balíček | `starterpack` |
| | Psací a studijní potřeby | `pravitka`, `tabulky`, `drzak-tuzky` |
| | Na pracovní stůl | `stojanek`, `podlozka` |
| | Kryty a obaly | `kryt-telefon`, `penezenka-kryt`, `obal-notebook`, `obal-tablet` |
| Domov a dárky (6) | Hrnky a podtácky | `hrnek`, `podtacky` |
| | Med | `med` |
| | Drobné dárky | `klicenka`, `magnety` |
| | Osvětlení | `lampicka` |
| Na cesty (7) | Lahve a shakery | `lahev`, `shaker` |
| | Termosky a plecháčky | `termoska`, `plechacek` |
| | Kempování | `sumava-balicek`, `otvirak` |
| | Na kolo | `drzak-lahev` |

Kontrola: 9 + 3 + 11 + 10 + 6 + 7 = **46**. „Sport a týmy“ je vědomě malá, ale výrazná skupina pro týmovou identitu. Není nutné doplňovat ji nesouvisejícími produkty jen kvůli stejným počtům.

**Průřezové kolekce** zobrazují stejné produkty bez nových ID: Black Dogs (dres, šála), E-sport, 3D tisk ze školy (9 produktů podle štítku v původních datech), Jihočeské výrobky, Chráněné dílny, Pro prváky, Na Šumavu, Dárky do 300 Kč. Například plátěnka se ukáže také v kolekci Na cesty, funkční trika ve Sportu a hrnky při hledání „na kávu“. Kanonické drobečky však mají jednu stabilní kategorii. Původ výrobků a ceny v těchto kolekcích potvrdit před zveřejněním.

**Balíčky:** samostatná kolekce zahrne dva produkty `starterpack` a `sumava-balicek` i čtyři složené nabídky z `BALICKY`. Tyto čtyři nabídky nejsou další čtyři produkty v součtu 46. Rozlišit „Startovací sada VŠTE“ a „Rozšířený balíček pro prváka“ podle skutečného obsahu; zkontrolovat, zda se lahev neopakuje v sadě i samostatně. U Camping balíčku ověřit rozpor batohu na renderu a tašky v popisu. Každý set musí mít jasný obsah, varianty, cenu celkem a ověřenou úsporu.

### Filtry a řazení

- Ve všech výpisech: cena od/do, doložená dostupnost, počet výsledků. Původ a technologie v oddělených filtrech; nevydávat „Eko“ bez konkrétního doloženého významu.
- Oblečení a dresy: velikost, barva, střih; velikosti jsou dostupné kombinace SKU, ne textový seznam možných voleb. Šálu nezatěžovat filtrem střihu.
- Kryty a obaly: typ zařízení, přesný model, rozměr. „Samsung“ není dostatečně konkrétní možnost.
- Hry: druh hry; počet hráčů a věk teprve po doplnění ověřených údajů. Puzzle může mít počet dílků.
- Lahve a hrnky: typ a objem, pokud to má při malém počtu výsledků smysl. Materiál nepřidávat automaticky všude.
- Řazení „Doporučené / Cena vzestupně / Cena sestupně / Název“. „Nejprodávanější“ až po skutečných prodejích. Doporučené je ruční pořadí, které musí odpovídat cíli kategorie, ne náhodně původnímu pořadí dat.

Základní logika: OR mezi velikostmi, AND mezi cenou, dostupností a původem. Ukázat aktivní filtry jako odstranitelné čipy. Změny uložit do URL; návrat z detailu zachová výběr i pozici ve výpisu. U 46 produktů stačí vykreslit celý výpis s odloženým načítáním obrázků; není důvod zavádět nekonečné scrollování či složitou virtualizaci.

### Hledání a našeptávač

Lokální index může zůstat v čistém JS. Pole má label, tlačítko vymazání a odešle Enterem dotaz na katalog. Našeptávat od dvou znaků, nejvýše 5 produktů + 2 relevantní kategorie a „Zobrazit všechny výsledky (N)“. Produktový návrh otevře rovnou detail. Podporovat šipky, Enter, Escape a čtečky; obrázky mají pevné rozměry.

Pořadí shod: přesný název → začátek slova v názvu → synonyma → popis. Normalizovat diakritiku, velikost písmen a mezery. Ručně doplnit malý slovník: „hrníček“ → hrnek/plecháček, „šachy“ → figurky i šachovnice, „obal mobil“ → kryty, „prvák/starter“ → starterpack a rozšířený balíček, „Black Dogs“ → dres a šála, „flaška“ → lahev. Nevkládat sponzorované návrhy ani fiktivní populární dotazy.

Nula výsledků: „Pro ‚[dotaz]‘ jsme nic nenašli.“ Nabídnout opravu/podobný výraz a odstranění filtrů. Nevnucovat 3D zakázku pro každý dotaz. Návrhy zpracovat jako text, ne vkládat uživatelský dotaz neescapovaně do HTML.

### Drobečky a nejvýše dva kliky

Detail: `Domů / Hry a puzzle / Šachové figurky VŠTE`; podkategorii vložit jen pokud pomáhá orientaci. Odkaz „Zpět na výsledky“ obnoví původní dotaz/filtry; nenahrazuje stabilní drobečky.

Desktop: **klik 1 „Hry a puzzle“ → klik 2 konkrétní produkt**. Stejně z dlaždice kategorie na homepage. Vyhledávání: napsat dotaz → klik na našeptaný produkt. Nepřidávat povinné „vstoupit do obchodu“ ani další kategorizační landing page.

Na mobilu otevření hamburgeru přidává interakci. Dvouklikovou cestu z homepage zajistí šest přímých kategoriových odkazů pod hledáním, nikoliv tvrzení, že se otevření menu nepočítá. Z hlubší stránky přes hamburger mohou být nutné tři klepnutí; pokud je limit striktní všude, ponechat přímou vodorovnou lištu kategorií i tam. Čitelnost a objevení produktu mají přednost před formálním počtem kliků.

## 3. Co profesionální školní e-shop skutečně potřebuje

### Před otevřením skutečného prodeje

| Oblast | Konkrétní minimum pro VŠTE | Současný základ |
|---|---|---|
| Provozovatel a kontakt | Skutečný subjekt, ověřený e-mail/telefon, kontaktní osoba nebo tým, adresa a časy výdeje | Adresa a školní příběh již jsou; kontaktní pomoc chybí |
| Sklad a termíny | Stav po variantách; rozlišit sklad, výrobu na objednávku a předprodej, reálný termín odběru/odeslání | V datech chybí |
| Produktová specifikace | Rozměry, materiál, velikosti a péče; u techniky kompatibilita, u hry obsah/pravidla | Částečně obecné popisy |
| Doprava | Zachovat osobní odběr 0 Kč; box 69 Kč a adresa 119 Kč pouze pokud potvrzeno. Konkrétní místo a postup výdeje | Ceník a limit 1 500 Kč již existují |
| Objednávka | Odeslání provozovateli, potvrzení přijetí, skutečné platební možnosti, chyby a opakování bez duplicity | Jen simulace v localStorage |
| Nákupní pomoc | Výměna velikosti, postup vrácení/reklamace, podmínky a ochrana údajů odpovídající provozu | Krátký odstavec v detailu nestačí |
| Fotky a pravdivost | Shoda obrázku, barvy, obsahu a dodavatele; skutečné vzorky alespoň pilotního sortimentu | Silné rendery, ale zjevné rozpory s variantami |

Nepředepisovat nové právní formulace z tohoto auditu; provozovatel musí potvrdit konkrétní obchodní a právní podmínky. Zobrazené údaje nesmějí působit jako schválené, pokud nejsou.

### Součást dobré nákupní zkušenosti

- **Lišta výhod už existuje.** Zkrátit ji na ověřené praktické informace „Odběr na VŠTE zdarma · Doprava od 69 Kč · Výroba vybraných produktů ve škole“. Na mobilu jeden klíčový údaj a odkaz na dopravu, bez automatického přepínání. Vynechat neověřenou univerzální dobročinnost.
- **Po přidání:** název, obrázek, konkrétní varianta, množství a cena; „Pokračovat ve výběru“ / „Přejít do košíku“. Současný toast je základ, ale chybí mu varianta a po 3,2 s mizí. Automaticky nepřesměrovávat pryč z výpisu.
- **Sticky nákup na mobilu:** ano, na detailu po odscrollování hlavní akce, s výběrem potřebných voleb a bezpečným odstupem od systémového okraje. **Sticky souhrn na desktopu už je**; nezaměňovat ho s chybějící mobilní nákupní lištou. Celý vysoký formulář nemá být sticky.
- **Prázdné stavy už jsou**, ale dopracovat je: prázdný košík + jeden návrat do katalogu; žádné výsledky + reset filtrů; nenalezený produkt; dočasně nedostupná varianta; selhání odeslání. Při odebrání poslední položky nabídnout krátké „Vrátit zpět“.
- **Související produkty podle účelu:** figurky → šachovnice, dres → šála, termoska → plecháček. Současné sdílení obecného štítku a `slice(0,4)` může doporučovat nesouvisející regionální výrobky. Přednost mají ručně spravovaná smysluplná spojení.
- **Rychlý náhled není podmínka profesionality.** Nejdřív bezpečné přidání jednoduchých produktů a dobrý detail. Pro dresy lze později malý výběr velikosti; pro zakázkový kryt vést na úplný detail. Nevyvíjet duplicitní nákupní formulář bez potřeby.
- **Hodnocení až z reálných zkušeností.** Žádné vymyšlené hvězdy, studentské citace ani počty objednávek. Při malém provozu pomůže více fotka skutečného vzorku, jméno ověřené dílny a jasný kontakt. Později krátké ověřené recenze hlavních produktů, bez prázdných „0/5“ u každé položky.
- **Výkon a přístupnost:** hlavní produktový obrázek načítat hned, nižší obsah lazy; rezervovat rozměry, vhodné velikosti obrázků pro mobil. Zachovat klávesnici, čitelný focus a zoom; nevnímat `overflow-x: clip` jako důkaz, že nic nepřetéká. Počty výsledků oznamovat nenásilně čtečkám.

**Zatím vynechat:** povinné registrace, věrnostní program, wishlist, porovnávač, chatbota, push notifikace, slevová kola a newsletterový modal. Malému školnímu obchodu více pomůže spolehlivý odběr než mechaniky velkého marketplace.

### Pořadí práce a ověření

1. P0: sjednotit pravdivost dema/provozu, varianty a přijetí objednávek. Potvrdit nabídku s dodavateli.
2. P1: hlavní kategorie, globální hledání, produktový nákupní panel a mobilní pořadí, kontakty a dostupnost.
3. P2: kratší homepage, jednotná produktová mřížka, dopracované prázdné stavy a typografie.

Ověřit na 5–6 studentech konkrétní úkoly: najít bílou mikinu velikosti M, objednat dres L s odběrem, najít šachy včetně podložky, vybrat kryt pro přesný model telefonu, koupit dárek do 300 Kč. Výsledek: bez nápovědy najdou správnou věc a před odesláním správně řeknou variantu, konečnou cenu a způsob/termín převzetí. Otestovat 360/390 px a desktop, klávesnici, návrat z detailu, nulové výsledky a chybu při odesílání. Dvouklikovou cestu ověřit pro všech 46 ID, ne pouze pro mikinu.

## 4. Vizuální doporučení

### Rozhodovací pravidla

| Rozhodnutí | Podklad | Role a důvod |
|---|---|---|
| Bílý základ, tmavá typografie, jemné linky | Counterprint, anti-ai-slop | Plocha pro snadné porovnávání barevných produktů; žádné dekorativní přechody |
| Kompaktní názvy, cena a parametry | Counterprint, copywriting | Informace pro nákup dostanou přednost před slogany |
| Produkt jako hlavní obraz | Counterprint; omezeně Baggu | Render pro orientaci, skutečný vzorek pro důvěru a měřítko |
| Červená jen značka a hlavní nákupní akce | Zadání VŠTE | Nepřebírá se jiná barva reference; vlastní jasná role značky |
| Varianty před vložením | Chyba v kódu; vzory ASOS/Peak Performance | Neobjednat omylem první velikost |
| Focus, URL stav, dotykové cíle | craft-details | Provozní kvalita i pro mobil a klávesnici |

### Typografie — konkrétní volba

**Doporučení: ponechat Google Font Manrope** a použít jej i pro obchodní nadpisy. Váhy 400, 600, 700, 800. Je již zavedený, podporuje české znaky a změna role přinese více než stahování třetí rodiny. Fraunces vyřadit z nákupního UI a nepoužívat zelenou kurzívu jako mezivrstvu mezi názvem a cenou. Alternativní celková náhrada je [IBM Plex Sans](https://fonts.google.com/specimen/IBM+Plex+Sans), pokud má značka zdůraznit technickou školu; nemíchat obě rodiny. [Manrope](https://fonts.google.com/specimen/Manrope) je hlavní návrh.

| Prvek | Desktop | Mobil | Poznámka |
|---|---|---|---|
| H1 homepage | 44/48 px, 700 | 30/34 px | Nejvýše 2–3 řádky |
| H1 kategorie/detail | 32/38 px, 700 | 26/32 px | Název před sloganem |
| H2 sekce | 24/30 px, 700 | 22/28 px | Konkrétní názvy kategorií |
| Tělo a vstupy | 16/24 px, 400 | 16/24 px | Nesnižovat formuláře kvůli hustotě |
| Název karty | 16/22 px, 600 | 14/20 px | Až dva řádky, bez oříznutí zásadního rozlišení |
| Cena karty | 18/24 px, 800 | 16/22 px | Stejná pozice napříč řádkem |
| Cena detailu | 28/34 px, 800 | 24/30 px | Jasně cena za kus |
| Parametry, dostupnost | 14/20 px | 14/20 px | Ne světle šedá drobotina |

Nepoužívat verzálkové mikroštítky před každým nadpisem. Číselné souhrny zarovnat tabulárními číslicemi, ceny držet pohromadě s Kč. Nadpisy zalamovat podle skutečných šířek, nikoli přidávat ruční `<br>` pro jeden monitor.

### Mřížka a hustota

- Obsah maximálně 1 280 px, okraje 32 px desktop / 16 px mobil. Jedna konzistentní levá hrana titulku, filtrů a výpisu.
- Katalog: filtry 224 px + mezera 24 px; v hlavním sloupci 4 produkty, pokud zbude alespoň přibližně 220 px na kartu, jinak 3. Tablet 3, mobil 2. Řádky 24–32 px od sebe; mezery na mobilu 12 px. Nelámat čtyři karty do příliš úzkých sloupců.
- Homepage bez filtrů čtyřsloupcová nabídka, kategorie 6 v jednom řádku nebo 3 × 2 podle šířky; mobil 2 × 3. Kategorie nepotřebují popis na tři řádky a vlastní bílé panely.
- Katalogový titulek, počet, aktivní filtry a řazení v kompaktním záhlaví. První řádek produktů nesmí odsouvat velký úvodní banner.
- Detail přibližně 55 % galerie / 45 % nákupní panel, mezera 40 px; mobil přeskládat obsah podle bodu 9. Sekce 40–56 px od sebe; nepřidávat všude automaticky 64 px.

### Produktová karta a obrázky

Karta = klikací obrázek a název, užitečný parametr, cena, dostupnost a samostatné tlačítko. Bez obalu s dalším stínem. Obrázek 1:1 na jednotné velmi světlé šedé `#F5F5F5`, 6–8 px zaoblení; zbytek karty bílý. Plocha obrázku není tlačítko pro okamžité přidání.

Použít existující průhledné `img/produkty/*.webp` s `object-fit: contain`; cílová optická velikost objektu přibližně 78–86 % plochy, s individuální korekcí podle tvaru. Nekropovat lahev ani rukávy. Přestat automaticky přidávat stín pod už vystínovaný render a odstranit rotaci při hoveru. Hover pouze zvýrazní název/okraj, bez posunu rozložení.

Příklad karty: **Mikina VŠTE** / „Unisex · bavlna · 2 barvy“ / **890 Kč** / ověřený stav / **Vybrat velikost**. Materiál v tomto příkladu musí odpovídat schválenému výrobku. Jednoduchý plecháček může mít „Do košíku“. Označení „Novinka“ pouze po určenou dobu od uvedení, nikoliv jako trvalá ozdoba.

Na detail přidat galerii bez textu zapečeného do reklamní grafiky: zepředu, zezadu, detail loga/materiálu a skutečná fotka na člověku či stole. Zvětšení dovolí zkontrolovat detail. Reklamní scény mohou zůstat níže jako inspirace, ne jako náhrada dokumentace produktu.

### Barvy a ovladače

Základ: bílá `#FFFFFF`, text `#1C2330`, sekundární text `#5B6372`, hranice `#D9DDE2`. Zelená může znamenat **ověřeně skladem**, ale stav musí mít i text. Barevné vzorky reprezentují skutečnou barvu výrobku, nejsou dekorativní akcent.

**#B5121B použít pouze na:** schválenou značku/logo, hlavní nákupní CTA („Do košíku“, pokračování objednávky) a konzistentní indikaci aktivní nákupní volby, pokud je doplněná tvarem/textem. Na jedné komponentě má být jeden dominantní červený cíl. Ztmavení při hoveru může být `#93101A`.

**Nepoužívat #B5121B na:** celou permanentní informační lištu, všechny štítky 3D tisku, plošné sekce, ceny, řadové odkazy a dekorativní tečky. Chybový stav odlišit textem a ikonou, ne samotnou značkovou červenou. Barva produktu v obrázku není omezena tímto pravidlem.

Hlavní tlačítko 48 px vysoké, na mobilu plná dostupná šířka. Sekundární akce bílé s jemným okrajem nebo podtržený text; žádné další syté barvy pro konkurenční tlačítka. Z reference Counterprint zachovat pilulková nákupní tlačítka, vstupy se zaoblením přibližně 15 px; jemné kulaté rohy nejsou samy o sobě problém, problém je chybějící hierarchie. Ikony jednotné SVG, ne emoji. Focus viditelný na světlém i červeném povrchu; neodstraňovat standardní obrys bez náhrady.

## 5. Co zachovat

1. **VŠTE a jihočeskou identitu.** „Z jihu Čech. Z VŠTE. Pro tebe.“ může zůstat jako jeden značkový podpis. Je konkrétní; není nutné přidávat deset dalších sloganů.
2. **Červenou #B5121B a barevnost produktů.** Omezit červený UI šum, ne odbarvit školní merch. Skutečné školní logo ověřit s pravidly značky; samostatné „V“ není automaticky oficiální identita.
3. **Osobní odběr ve škole zdarma.** Nejsilnější praktická výhoda pro studenty, pokud je opravdu zajištěný. Doplnit konkrétní místo a čas.
4. **Existující průhledné produktové rendery.** Jsou užitečnější než generické ilustrační ikony. Opravit shodu variant a postupně přidat skutečné vzorky, ne celý obrazový fond zahodit.
5. **Přímé produktové odkazy, základ drobečků a lokální hledání bez diakritiky.** Dobré základy pro rychlý statický katalog.
6. **Košík uchovaný v prohlížeči, úpravu množství, cenový souhrn a výpočet dopravy.** Zachovat pohodlí, doplnit validaci a skutečné zpracování. LocalStorage může uchovat rozpracovaný košík, nemůže nahradit evidenci objednávek.
7. **Balíčky pro prváky a konkrétní příležitosti.** Smysluplné pro školu, pokud je obsah, cena a výběr variant jednoznačný. Čtyři dobře vysvětlené balíčky jsou lepší než plošné „Pro něj / Pro ni“.
8. **Studenty, 3D tisk a dílny jako důkaz původu.** Po ověření ukázat konkrétního člověka, produkt a výrobu. Podnikatelské kalkulace ponechat pro výuku.
9. **Jednoduchý HTML/CSS/JS provoz bez buildu a datový katalog.** Pro tento rozsah není potřeba přepis do frameworku. Skutečný prodej však vyžaduje důvěryhodné zpracování objednávek a plateb mimo samotný prohlížeč.

**Otevřené otázky pro koordinátora:** je cílem kvalitní školní demonstrace, nebo ostrý obchod; kdo je provozovatel a kdo smí použít označení „oficiální“; které výrobky/dodavatelé skutečně existují; jaké jsou zásoby, velikosti, lhůty a odběr; jak přesně funguje podpora dílen. Tyto odpovědi určují pravdivý obsah. Architekturu, bezpečný výběr variant, hierarchii a mobilní rozložení lze připravit už nyní.
