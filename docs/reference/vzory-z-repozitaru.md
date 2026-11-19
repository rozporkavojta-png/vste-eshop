# Vzory z referenčních repozitářů pro VŠTE Shop

Výtah konkrétních vzorů ze zdrojového kódu 12 repozitářů v `C:\Users\vojta\eshop-reference`.
U každého vzoru je **co to je**, **kde to je** (repo + soubor) a **doporučení** pro náš vanilla HTML/CSS/JS web
(`produkt.html`, `katalog.html`, `kosik.html`, `css/styl.css`, `js/app.js`, `js/data.js`).

Zkratky repozitářů: **Dawn** = Shopify_dawn, **Saleor** = saleor_storefront, **Medusa** = medusajs_nextjs-starter-medusa,
**Vercel** = vercel_commerce, **YNS** = yournextstore_yournextstore, **Hydrogen** = Shopify_hydrogen (examples/hydrogen),
**EverShop** = evershopcommerce_evershop, **Polaris** = Shopify_polaris, **M3** = material-components_material-web.

---

## 1. Detail produktu (PDP)

### 1.1 Galerie – struktura

**Hlavní snímek + pruh náhledů, na mobilu posuvník s počítadlem „1 / 5“**
- Kde: Dawn `snippets/product-media-gallery.liquid`, `assets/media-gallery.js`; Saleor `src/ui/components/ui/image-carousel.tsx`, `src/ui/components/pdp/product-gallery.tsx`
- Dawn: `<media-gallery role="region" aria-label="…">` obsahuje `<ul class="slider">` se snímky (`data-media-id`) a druhý `<ul>` náhledů (`data-target`). Náhledy se zobrazují jen když je víc než 1 snímek; při ≤ 3 náhledech se vypne posouvání (`thumbnail-slider--no-slide`). Na mobilu místo náhledů šipky a počítadlo `slider-counter--current / --total`.
- Saleor: hlavní plocha má pevný poměr **`aspect-[4/5]`**, náhledy jsou volitelně `below` nebo `start` (svisle vlevo od `md`).
- **Doporučení:** `<div class="galerie">` s `<ul class="galerie__snimky">` (CSS `scroll-snap-type: x mandatory`, `aspect-ratio: 4/5`) a `<ul class="galerie__nahledy">` s `<button aria-current="true">`. Na mobilu náhledy schovat a ukázat „2 / 5“. První snímek `loading="eager"` + `fetchpriority="high"`, ostatní `loading="lazy"` (Dawn `lazy_load: false` jen pro pozici 1).

**Přepnutí náhledu: `aria-current` + živý region pro čtečky**
- Kde: Dawn `assets/media-gallery.js` (`setActiveThumbnail`, `announceLiveRegion`)
- Aktivní náhled dostane `aria-current="true"`, skrytý `<div role="status" class="visually-hidden">` oznámí „Obrázek 3 načten“ a po 2 s se zase skryje. Pokud hlavní snímek není ve výřezu, galerie na něj plynule odroluje (`scrollTo({behavior:'smooth'})`), jinak neskáče.
- **Doporučení:** stejný `role="status"` element u galerie; při kliku na náhled `scrollTo({left: snimek.offsetLeft})` v kontejneru a `aria-current` přesunout.

**Výběr varianty přeskočí na její fotku, ale nefiltruje galerii**
- Kde: YNS `app/product/[slug]/media-gallery.tsx` (komentář: „we don't filter the list — that would hide the other thumbnails — we just jump the active image to that variant's first photo“); Dawn `assets/product-info.js` řádek ~318 volá `media-gallery.setActiveMedia(id, prepend=true)` – fotku varianty přesune na první místo.
- **Doporučení:** v `data.js` u varianty pole `foto: 2` (index snímku). Po změně barvy zavolat `galerie.ukaz(index)`; galerii nepromazávat.

**Zoom: hover lupa na desktopu, celoobrazovkový prohlížeč (pinch) na mobilu**
- Kde: Dawn `assets/magnify.js` (`enableZoomOnHover(zoomRatio)`): po kliku překryje obrázek `div.image-magnify-full-size` s `background-image` plného rozlišení, `background-size = šířka * zoomRatio`, `background-position` podle myši v %, `mouseleave` překryv zruší. Saleor `src/ui/components/pdp/gallery-zoom-layer.tsx` + `product-image-viewer.tsx`: lazy načtený fullscreen viewer s pinch-zoomem, otevře se na indexu kliknutého snímku.
- **Doporučení:** desktop (`@media (hover:hover)`) – lupa přes `background-position` (cca 20 řádků JS, `zoomRatio = 2`); mobil – klik otevře `<dialog>` s obrázkem a `touch-action: pinch-zoom`. Kurzor `zoom-in`.

**Rozvržení galerie jako přepínatelná šablona**
- Kde: Saleor `src/templates/pdp/registry.ts` (`standard`, `mosaic`, `columns`, `immersive`); Dawn `section.settings.gallery_layout` (`stacked`, `columns`, `thumbnail`, `thumbnail_slider`) a `media_size` (velký 65 % / střední 55 % / malý 45 % šířky).
- **Doporučení:** pro merch stačí „thumbnail“ (hlavní + náhledy) s poměrem galerie : info = 55 : 45; u produktů s 1 fotkou galerii bez náhledů (`--single`).

**Jaké snímky dodat (z toho, co šablony počítají):**
Dawn řadí: 1) snímek vybrané varianty (`featured_media`), 2) ostatní fotky, 3) video/3D (`product__media-item--full`, `deferred-media` se spustí až při aktivaci). Medusa/Saleor fixtures mají 4–6 fotek. Pro VŠTE navrhuji **5 typů**: packshot na bílé/šedé (`bg-secondary`), detail materiálu/potisku (logo VŠTE zblízka), „v použití“ (student v mikině na kampusu), měřítko/velikost (v ruce, vedle notebooku), zadní strana nebo balení. Alt text každého typu jiný („Mikina VŠTE – detail výšivky loga“).

### 1.2 Výběr variant

**Barva = swatch (kolečko), velikost = tlačítko (pill), mnoho hodnot = select**
- Kde: Dawn `snippets/product-variant-options.liquid` (`picker_type`: `swatch`, `button`, `dropdown`); Saleor `src/ui/components/pdp/variant-selection/resolve-group-control.ts` + `src/config/variants.ts`
- Saleor pravidlo: barvy jako čipy do **12** hodnot, pak combobox; text do **10** = čipy, do **24** = nativní `<select>`, víc = combobox.
- **Doporučení:** `<fieldset><legend>Velikost: <span>M</span></legend>` + `<input type="radio" class="sr-only">` + `<label>`; vybraná hodnota vidět v legendě (Saleor `format-variant-selection-summary.ts`: „Velikost: M · Barva: Navy“).

**Vyprodaná varianta: přeškrtnutá, ale stále vybratelná**
- Kde: Dawn `assets/component-product-variant-picker.css` ř. 115–120 (`text-decoration: line-through; color: … 0.6`), `assets/component-swatch-input.css` ř. 66–80 (swatch `opacity: .4` + diagonální čára přes `::after`, délka `size * 1.414`); Dawn používá třídu `visually-disabled` místo `disabled`, aby šla hodnota vybrat a tlačítko pak ukázalo „Vyprodáno“. Hydrogen `app/components/ProductForm.tsx`: nedostupné `opacity: .3`, neexistující kombinace `disabled`. Vercel `components/product/variant-selector.tsx`: přeškrtnutí přes `before:` pseudo-element s `-rotate-45`.
- Saleor `renderers/button-option.tsx` rozlišuje 4 stavy: normální, vybraný (inverzní: tmavé pozadí, světlý text), **nekompatibilní** (ztlumený, klik změní ostatní volby, `title` to vysvětlí), vyprodaný (přeškrtnutý). Pro čtečky přidává do `aria-label` „vyprodáno“.
- **Doporučení:** `input.vyprodano + label { text-decoration: line-through; opacity: .5 }`, uvnitř `<span class="sr-only">vyprodáno</span>`; vybrat jde, ale CTA se přepne na „Vyprodáno – hlídat dostupnost“ (YNS `restock-notify.tsx`: dialog s e-mailem „Dáme vědět, až bude skladem“).

**Změna varianty mění URL, cenu, fotku i stav tlačítka**
- Kde: Dawn `assets/product-info.js` `updateURL()` → `history.replaceState({}, '', url + '?variant=' + id)`; Vercel `components/product/variant-selector.tsx` (každá volba jako parametr `?barva=navy&velikost=m`), Vercel `components/product/gallery.tsx` (`?image=2`); Hydrogen `ProductForm.tsx` (`replace` + `preventScrollReset`).
- **Doporučení:** `produkt.html?id=mikina&barva=navy&velikost=m`; při změně `history.replaceState` (ne `pushState` – tlačítko Zpět má vést z produktu pryč), přepočítat `#cena`, `#mobil-cena`, aktivní foto. Při načtení stránky číst parametry → sdílený odkaz otevře správnou variantu.

### 1.3 Množství a tlačítko „Do košíku“

**Množství −/+ s min/max a vypnutým mínusem na minimu**
- Kde: Dawn `assets/global.js` `validateQtyRules()` (ř. ~266: `buttonMinus.classList.toggle('disabled', value <= min)`), `snippets/quantity-input.liquid`
- **Doporučení:** `<input type="number" inputmode="numeric" min="1" max="99">` mezi dvěma `<button aria-label="Snížit množství">`; mínus `disabled` při 1. Tlačítka min. 44×44 px (M3 `button/internal/_touch-target.scss`: neviditelná dotyková plocha `height: max(48px, 100%)`).

**Stavy CTA: výchozí → „Přidávám…“ (spinner, aria-disabled) → otevřený košík / chyba**
- Kde: Dawn `assets/product-form.js` (`aria-disabled="true"`, třída `loading`, `.loading__spinner`; chyba do `.product-form__error-message-wrapper`; vyprodáno → text `.sold-out-message`); Saleor `src/ui/components/pdp/add-to-cart.tsx` (text podle stavu: `adding` / `addToBag` / `outOfStock` / `selectOptions`, ikona `scale-90` při čekání, tlačítko `h-14 w-full`, pod ním „Bezpečný nákup“); Vercel `components/cart/add-to-cart.tsx` (bez vybrané varianty: disabled + `aria-label="Please select an option"`).
- **Doporučení:** 4 texty CTA: „Vyberte velikost“ (disabled), „Přidat do košíku“, „Přidávám…“ (`aria-disabled`, ne `disabled`, aby neztratilo fokus), „Vyprodáno“. Po úspěchu otevřít košíkový drawer (Dawn) nebo 2 s ukázat „✓ Přidáno“. Používat `aria-disabled` + kontrolu v handleru, aby se nedalo kliknout dvakrát.

### 1.4 Přilepená nákupní lišta na mobilu

- Kde: Saleor `src/ui/components/pdp/sticky-bar.tsx` (fixní dole, `md:hidden`, název `truncate` + cena + tlačítko, zobrazí se po 500 px scrollu, `translate-y-full` → `translate-y-0`, `duration-300`, scroll throttle 100 ms); Medusa `src/modules/products/components/product-actions/index.tsx` (`useIntersection(actionsRef)` – lišta `MobileActions` se ukáže, **až když hlavní tlačítko zmizí z obrazovky**).
- **Doporučení:** Medusa varianta je lepší: `IntersectionObserver` na `#hlavni-cta`; když `!isIntersecting && boundingClientRect.top < 0`, přidat `.mobil-lista--viditelna`. CSS `transform: translateY(100%)` → `0`, `transition: transform 300ms var(--ease-out)`, `padding-bottom: env(safe-area-inset-bottom)`. Na stránce pak `body { padding-bottom: výška lišty }`, ať lišta nezakrývá patičku.

### 1.5 Co produkt umí: přínosy, parametry, akordeony

**Ikona + krátký přínos (3 body)**
- Kde: Dawn blok `icon-with-text` v `sections/main-product.liquid` (ř. 1523+, `icon_1..3`, `heading_1..3`, rozvržení vodorovně/svisle) a `snippets/icon-with-text.liquid`; YNS `app/product/[slug]/product-features.tsx` (3 sloupce, ikona v kruhu 56 px, nadpis + 1 věta) a `trust-badges.tsx` (pruh 3 položek pod CTA: „Doprava zdarma / Záruka / Vrácení 30 dní“, `text-xs` + popisek `10px`).
- **Doporučení:** přímo pod CTA pruh 3 trust ikon (Osobní odběr v budově A zdarma · Výroba v jižních Čechách · Vrácení do 14 dnů); níže sekce „Proč tenhle produkt“ ze `stitky` v `data.js` (`region`, `dilna`, `3d`, `eko` → ikona + věta).

**Parametry jako dvousloupcová tabulka „název / hodnota“**
- Kde: Medusa `src/modules/products/components/product-tabs/index.tsx` (`ProductInfoTab`: Materiál, Země původu, Typ, Hmotnost, Rozměry; chybějící hodnota „-“)
- **Doporučení:** `<dl class="parametry">` v `grid-template-columns: 1fr 1fr`; pole v `data.js`: `material`, `gramaz`, `rozmery`, `pece`, `puvod`.

**Akordeony: Popis · Materiál a péče · Doprava a vrácení**
- Kde: Dawn blok `collapsible_tab` (`sections/main-product.liquid` ř. 1017+, ikona u nadpisu, obsah z textu/stránky), `assets/component-accordion.css`; Medusa `product-tabs` (`Accordion type="multiple"` – více otevřených zároveň; „Shipping & Returns“ = ikona + tučný nadpis + 1 věta).
- **Doporučení:** nativní `<details><summary>` (bez JS, přístupné), první otevřený (`open`). Šipku točit `transform: rotate(180deg)` v `details[open]`.

**Dostupnost osobního odběru přímo na PDP**
- Kde: Dawn `sections/pickup-availability.liquid`, `assets/pickup-availability.js`, texty `locales/en.default.json` ř. 156–159 („Pickup available at **X**“, „Usually ready in 24 hours“, „Check availability at other stores“ → drawer).
- **Doporučení:** pod CTA řádek „✓ K vyzvednutí na recepci budovy A, obvykle do 2 pracovních dnů“ – hodí se pro školní e-shop víc než doprava.

### 1.6 Doporučení a „doplňte“

- Kde: Dawn `sections/main-product.liquid` ř. 537 blok `complementary` (`?intent=complementary`, malý seznam přímo v informacích o produktu, volitelně jako akordeon, s rychlým přidáním) vs. `sections/related-products.liquid` (samostatná sekce pod produktem, „Mohlo by se vám líbit“, `limit` 4); YNS `related-products.tsx`.
- **Doporučení:** dvě úrovně: (1) v pravém sloupci „Hodí se k tomu“ – 2–3 malé řádky (obrázek 64 px, název, cena, tlačítko „+“), definované ručně v `data.js` (`doplnky: ["kslitovka","lahev"]`); (2) pod produktem mřížka 4 karet ze stejné `kat`.

**Další PDP drobnosti:** drobečková navigace nad galerií (YNS `page.tsx` ř. 151: Domů › Produkty › Kategorie › Název); sloupec s informacemi `position: sticky; top: …` na desktopu (Dawn `enable_sticky_info`, Medusa `small:sticky small:top-48`).

---

## 2. Katalog (výpis produktů)

### 2.1 Mřížka

- Kde: Dawn `sections/main-collection-product-grid.liquid` (výchozí **4 sloupce desktop / 2 mobil**, 16 produktů na stránku, rozsah 8–36); Saleor `src/ui/components/plp/product-grid.tsx` (`grid-cols-2 gap-4 lg:gap-6`, desktop 3 nebo 4); Vercel `components/layout/product-grid-items.tsx` (`sizes="(min-width:768px) 33vw, (min-width:640px) 50vw, 100vw"`, `animate-fadeIn`).
- **Doporučení:** `grid-template-columns: repeat(2,1fr)` → od 990 px `repeat(4,1fr)`, `gap: 16px / 24px`. Na mobilu 2 sloupce (ne 1) – merch se porovnává očima.

### 2.2 Anatomie karty

**Poměr obrázku a druhá fotka při najetí**
- Kde: Saleor `src/ui/components/plp/product-card-base.tsx` (ř. 28–50: `aspect-[3/4]`, pozadí `bg-secondary`, hover `scale-105` za `500ms ease-out`, druhá fotka `opacity-0 → 100`, jen od `md`); Dawn `snippets/card-product.liquid` (`show_secondary_image`, poměr `adapt | portrait | square`) + `assets/component-card.css` ř. 383–402 (jen `min-width: 990px`: první obrázek `opacity: 0`, druhý `opacity: 1; transform: scale(1.03)`, `--duration-long` 500 ms).
- **Doporučení:** `.karta__media { aspect-ratio: 3/4 }` se dvěma `<img>` přes sebe; `@media (hover:hover) and (min-width:990px) { .karta:hover img+img { opacity:1 } }`. Jednotný poměr pro všechny produkty (jinak mřížka „skáče“).

**Štítky, cena, barevné tečky**
- Kde: Dawn `card-product.liquid` ř. 131–145 (štítek „Vyprodáno“ má přednost před „Akce“, pozice `badge--bottom-left`); Saleor `product-card-base.tsx` (štítky Sale / Bestseller / New vlevo nahoře; max **4 barevné tečky 16 px + „+N“**; cena `font-semibold tabular-nums`, původní cena `line-through text-sm muted`, vedle `−20 %`).
- **Doporučení:** max. 1–2 štítky na kartu v pořadí Vyprodáno > Novinka > Jihočeská výroba (`stitky` z `data.js`). Ceny `font-variant-numeric: tabular-nums` a formát `Intl.NumberFormat('cs-CZ',{style:'currency',currency:'CZK',maximumFractionDigits:0})` → „1 290 Kč“.

**Celá karta jako jeden odkaz, rychlé přidání zvlášť**
- Kde: Dawn `card-product.liquid` (`quick_add: none | standard | bulk`; produkt s variantami → otevře `quick-add-modal` s výběrem, bez variant → rovnou přidá); Saleor `quick-add-overlay.tsx`, `product-card-with-quick-add.tsx`.
- **Doporučení:** odkaz na nadpisu + `::after { position:absolute; inset:0 }` (celá karta klikací, jeden tab-stop); tlačítko „+ Do košíku“ nad tímto překryvem (`z-index`). Pro mikiny (velikosti) otevřít malý dialog s velikostmi, pro hrnek přidat rovnou.

### 2.3 Filtry a řazení

- Kde: Dawn `assets/facets.js` (změna formuláře → debounce → `history.pushState` s `URLSearchParams(formData)`, cache už načtených výsledků `filterData`, `popstate` obnoví stav, `#ProductCount` aktualizuje počet); Dawn `snippets/facets.liquid` (u každé hodnoty počet „(12)“, hodnota s 0 výsledky `disabled`, nad výpisem **čipy aktivních filtrů** s ✕ a „Zrušit vše“); Saleor `src/ui/components/plp/filter-bar.tsx` (lišta `sticky top-16`, na mobilu tlačítko „Filtry“ s odznakem počtu aktivních → boční panel zleva 280 px, řazení: Doporučené, Nejnovější, Cena ↑, Cena ↓, Nejprodávanější).
- **Doporučení:** filtry jako `<form>` s checkboxy, při `input` 300 ms debounce → přefiltrovat z `data.js` a zapsat do URL (`katalog.html?kat=obleceni&cena=0-500&razeni=cena-asc`). Text „Zobrazeno 14 produktů“ v `aria-live="polite"`. Čipy aktivních filtrů nad mřížkou. Na mobilu `<dialog>` s filtry a tlačítkem „Zobrazit 14 produktů“.

### 2.4 Prázdný stav a stránkování

- Kde: Dawn `main-collection-product-grid.liquid` ř. 130–143 („Nic nenalezeno. Použijte méně filtrů nebo **zrušte všechny**“ – odkaz); Saleor `plp-empty-filter-results.tsx` (věta + tlačítko „Zrušit vše“); Dawn `snippets/pagination.liquid` (čísla stránek, `aria-current="page"`); YNS `components/listing-pagination.tsx`.
- **Doporučení:** prázdný stav vždy s akcí (zrušit filtry / přejít na Novinky). Pro ~50 produktů stránkování nepotřebujeme; pokud ano, „Načíst další (zobrazeno 16 z 48)“ + stav v URL (`&strana=2`).

---

## 3. Košík (drawer) a pokladna

### 3.1 Anatomie košíkového draweru

- Kde: Dawn `snippets/cart-drawer.liquid` + `assets/cart-drawer.js`; Saleor `src/ui/components/cart/cart-drawer.tsx`; Vercel `components/cart/modal.tsx`.
- Struktura (Saleor): **hlavička** „Košík (3 položky)“ + zavřít → **lišta dopravy zdarma** → **posuvný seznam položek** (`flex-1 overflow-y-auto`) → **patička** (Mezisoučet, Doprava „zdarma“ / „spočítáme v pokladně“, Celkem) → CTA „Pokračovat k pokladně“ + „Pokračovat v nákupu“ → **pruh důvěry** (doprava zdarma od X, vrácení).
- A11y (Dawn): `role="dialog" aria-modal="true" aria-label="Košík"`, `Escape` zavře, klik na overlay zavře, `trapFocus` po `transitionend`, po zavření fokus zpět na tlačítko, které drawer otevřelo; `body.overflow-hidden`; ikona košíku v hlavičce dostane `role="button" aria-haspopup="dialog"`.
- Vercel: drawer se **otevře sám, když se zvýší počet kusů** (`quantityRef` porovnává `totalQuantity`), vjezd 300 ms / odjezd 200 ms.
- **Doporučení:** nativní `<dialog>` + `showModal()` (fokus trap a Escape zdarma), `dialog::backdrop`, vjezd `transform: translateX(100%) → 0` 300 ms. Prázdný košík: nadpis „Košík je prázdný“, věta, tlačítko „Prohlédnout katalog“ (Saleor `cart.empty.title/body/ctaLabel`; Dawn navíc umí ukázat kolekci).

### 3.2 Lišta „do dopravy zdarma zbývá …“

- Kde: Saleor `cart-drawer.tsx` ř. 170–220: jeden práh řídí lištu i souhrn; `progress = min(subtotal/threshold*100, 100)`; text „Přidejte ještě **240 Kč** a máte dopravu zdarma“ → po dosažení zelené „Máte dopravu zdarma“; lišta výška 6 px, `transition-all duration-500 ease-out`, po splnění barva `success`. Dawn má `snippets/progress-bar.liquid`.
- **Doporučení:** `<div role="progressbar" aria-valuenow="…" aria-valuemin="0" aria-valuemax="1500">`; práh dát do konstanty v `data.js` (`DOPRAVA_ZDARMA_OD`). U školního e-shopu může být text i „Osobní odběr ve škole je vždy zdarma“.

### 3.3 Úprava položek

- Kde: Saleor `cart-drawer.tsx` ř. 282–360 (miniatura → odkaz na produkt s `?variant=`; varianta pod názvem „● Navy | Velikost M“ s barevnou tečkou 12 px; ikona koše vpravo nahoře s `sr-only` „Odebrat Mikina VŠTE“; −/+ s `disabled` při 1; cena řádku vpravo, pod ní přeškrtnutá původní); Dawn `assets/cart.js` (změna množství s **debounce 300 ms** `ON_CHANGE_DEBOUNCE_TIMER`, `enableLoading(line)` – spinner jen u měněné položky, chyba do `#CartDrawer-CartErrors`, oznámení přes `#cart-live-region-text`).
- **Doporučení:** při změně množství: okamžitě přepsat číslo i ceny (optimisticky, data máme v `localStorage`), uložit s 300 ms debounce, ohlásit „Množství změněno na 2, celkem 1 580 Kč“ do `aria-live`. Při odebrání nabídnout 5 s „Vrátit zpět“.

### 3.4 Volba doručení (Zásilkovna / Balíkovna / osobní odběr)

- Kde: Medusa `src/modules/checkout/components/shipping/index.tsx` (ř. 195–330): metody rozdělené na `pickup` a doručení; každá je **celá klikací karta** (`RadioGroup` → `Radio`): vlevo kulatý radio + název, vpravo cena (nebo loader, nebo „-“ když nejde spočítat → karta `disabled`); vybraná karta má zvýrazněný rámeček; po volbě „Vyzvednout“ se pod tím rozbalí výběr pobočky („Store – Choose a store near you“). Krok má stav v URL `?step=delivery` a hotové kroky ukazují souhrn + „Upravit“.
- **Doporučení:** `<fieldset>` s `<label class="doruceni-karta"><input type="radio" name="doprava">…</label>` pro: Osobní odběr – recepce VŠTE (0 Kč, „obvykle do 2 dnů“), Zásilkovna – výdejní místo (cena), Balíkovna (cena), Kurýr na adresu. `label:has(input:checked) { border-color: var(--text); }`. U Zásilkovny/Balíkovny po výběru tlačítko „Vybrat výdejní místo“ (widget nebo pro ukázku `<select>` poboček) a pod kartou pak „Vybráno: Z-BOX České Budějovice, Okružní 517 · Změnit“. Pokračovat jde až po zvolení místa.

### 3.5 Souhrn objednávky v pokladně

- Kde: EverShop `packages/evershop/src/modules/checkout/pages/frontStore/checkout/Checkout.tsx` (desktop: `grid-cols-[1fr_400px]` – formulář vlevo, souhrn vpravo; mobil: souhrn jako **sbalitelný sticky pruh nahoře** `MobileOrderSummary` „Zobrazit souhrn · 1 290 Kč“); Medusa `src/modules/checkout/templates/checkout-summary/index.tsx` (sticky souhrn); Saleor `src/checkout/views/saleor-checkout/mobile-sticky-action.tsx` (hlavní tlačítko kroku fixně dole na mobilu) a `src/checkout/components/payment/payment-trust-signals.tsx` (zámek + „Bezpečná platba“).
- **Doporučení:** `kosik.html` = dvousloupec 1fr / 380px se sticky souhrnem (položky, mezisoučet, doprava podle zvolené karty, celkem s DPH, slevový kód sbalený v `<details>` – YNS `app/cart/discount-code-field.tsx`); na mobilu souhrn v `<details>` nahoře a CTA fixně dole.

---

## 4. Hlavička, navigace, vyhledávání, patička

**Hlavička, která se schová při scrollu dolů a ukáže při scrollu nahoru**
- Kde: Dawn `sections/header.liquid` (`sticky_header_type`: `none | on-scroll-up | always | reduce-logo-size`, třída `scrolled-past-header`, `reveal()` přes `requestAnimationFrame`); galerie Dawn před skokem na fotku volá `preventHeaderReveal`, aby hlavička nepřekryla obrázek.
- **Doporučení:** `position: sticky; top: 0` + JS, který porovná `scrollY` s předchozím a přepne `.hlavicka--skryta { transform: translateY(-100%) }`; obsah posunovat `scroll-margin-top`.

**Mega menu**
- Kde: Dawn `snippets/header-mega-menu.liquid`, `assets/component-mega-menu.css`; menu je postavené na `<details>/<summary>` (`details-disclosure.js`), animace `animateMenuOpen var(--duration-default)`, a v `prefers-reduced-motion` se animace ruší (`base.css` ř. ~2793).
- **Doporučení:** sloupce podkategorií (máme `podkat` v `KATEGORIE`) + 1 propagační obrázek vpravo; otevírat klikem i `focus-within`, zavírat `Escape`.

**Našeptávač (predictive search)**
- Kde: Dawn `snippets/header-search.liquid` (input `role="combobox" aria-expanded aria-controls="predictive-search-results" aria-haspopup="listbox"`), `assets/predictive-search.js` (debounce, **cache výsledků podle dotazu** `cachedResults`, šipky ↑/↓ s `aria-activedescendant`, `Escape` zavře), `sections/predictive-search.liquid` (výsledky ve skupinách s `<h2>`: **Návrhy dotazů + Kategorie** | **Produkty** (obrázek, název, cena) | **Stránky**; dole tlačítko „Hledat ‚…‘“); Hydrogen `app/components/SearchFormPredictive.tsx` (Enter → `/search?q=`).
- **Doporučení:** filtrovat `PRODUKTY` z `data.js` lokálně (bez debounce stačí `requestAnimationFrame`), max 5 produktů + 3 kategorie, zvýraznit shodu `<mark>`, porovnávat bez diakritiky (`normalize('NFD').replace(/\p{Diacritic}/gu,'')`), poslední řádek „Zobrazit všechny výsledky (12)“ → `katalog.html?q=`. Prázdný výsledek: „Nic jsme nenašli – zkuste ‚mikina‘ nebo ‚hrnek‘“.

**Patička**
- Kde: Dawn `sections/footer.liquid` (bloky `link_list`, `brand_information`, `text`, `image`; přepínače `newsletter_enable`, `show_social`, `enable_country_selector`, `payment_enable` = ikony plateb); Vercel `components/layout/footer.tsx`, `footer-menu.tsx`; Saleor `src/ui/components/footer.tsx`.
- **Doporučení:** 4 sloupce (Nakupování · Zákaznický servis: doprava, vrácení, velikosti · O škole · Kontakt + mapa/recepce), pod tím newsletter, sociální sítě, ikony plateb, © VŠTE. Na mobilu sloupce jako `<details>`.

---

## 5. Design systém: tokeny, fokus, pohyb, přístupnost

### 5.1 Mezery a typografie

- Kde: Polaris `polaris-tokens/src/size.ts` (škála na 4 px: `100`=4, `200`=8, `300`=12, `400`=16, `500`=20, `600`=24, `800`=32, `1000`=40, `1200`=48, `1600`=64, `2000`=80, `2400`=96 px), `polaris-tokens/src/themes/base/space.ts` (sémantické aliasy: `space-card-padding` = `space-400`, `space-button-group-gap` = `space-200`, `space-table-cell-padding` = `space-150`), `themes/base/text.ts` (`text-heading-3xl … xs`: velikost + váha + line-height + letter-spacing jako jeden balík; větší nadpisy mají hustší proklad, `densest` → `normal`).
- **Doporučení** do `css/styl.css`:
  ```css
  :root{
    --s-1:4px; --s-2:8px; --s-3:12px; --s-4:16px; --s-5:20px; --s-6:24px;
    --s-8:32px; --s-10:40px; --s-12:48px; --s-16:64px; --s-20:80px;
    --karta-padding:var(--s-4); --mezera-tlacitek:var(--s-2);
  }
  ```
  Typografii definovat jako třídy `.t-nadpis-xl` apod. se všemi čtyřmi vlastnostmi najednou (Polaris), ne jen `font-size`.

### 5.2 Fokus

- Kde: Dawn `assets/base.css` ř. 11–13 a 733 (`*:focus-visible { outline: 2px solid rgba(fg,.5); outline-offset: 3px; box-shadow: 0 0 0 3px bg, 0 0 .5rem .4rem rgba(fg,.3) }` – dvojitý kroužek viditelný na světlém i tmavém), ř. 1303 (`:focus:not(:focus-visible)` bez obrysu pro myš), varianty `.focus-inset` / `.focus-offset`; Polaris `themes/base/color.ts` ř. 947 `color-border-focus` (jedna barva pro fokus všech prvků); M3 `tokens/_md-comp-focus-ring.scss` (šířka **3 px**, odsazení **2 px**, při objevení krátce naroste na 8 px a smrští se – `focus/internal/_focus-ring.scss`).
- **Doporučení:** `--fokus: 3px solid var(--fokus-barva); outline-offset: 2px;` na `:focus-visible` globálně; u radio/checkbox skrytých přes `sr-only` dát fokus na `input:focus-visible + label` (Dawn `component-product-variant-picker.css` ř. 126).

### 5.3 Pohyb

- Kde: Dawn `assets/base.css` ř. 594–605 (`--duration-short:100ms`, `--duration-default:200ms`, `--duration-long:500ms`, `--duration-extra-long:600ms`, `--ease-out-slow: cubic-bezier(0,0,.3,1)`; vjezd sekcí `slideIn 600ms`); Polaris `polaris-tokens/src/themes/base/motion.ts` (kroky 50–500 ms po 50; `motion-ease-out: cubic-bezier(.19,.91,.38,1)`, `motion-ease-in: cubic-bezier(.42,0,1,1)`); M3 `tokens/versions/v0_192/_md-sys-motion.scss` (short 50–200, medium 250–400, long 450–600 ms; `easing-standard: cubic-bezier(.2,0,0,1)`, `emphasized-decelerate: cubic-bezier(.05,.7,.1,1)` pro vjezd, `emphasized-accelerate: cubic-bezier(.3,0,.8,.15)` pro odjezd).
- **Doporučení:**
  ```css
  :root{
    --d-rychle:100ms; --d-zakladni:200ms; --d-panel:300ms; --d-obrazek:500ms;
    --ease-standard:cubic-bezier(.2,0,0,1);
    --ease-vjezd:cubic-bezier(.05,.7,.1,1); --ease-odjezd:cubic-bezier(.3,0,.8,.15);
  }
  @media (prefers-reduced-motion:reduce){*,*::before,*::after{transition-duration:1ms!important;animation-duration:1ms!important}}
  ```
  Hover tlačítek 100–200 ms, drawer 300 ms (odjezd o něco kratší – Vercel 300/200), zoom obrázku v kartě 500 ms.

### 5.4 Stavy a přístupnost

- **Stavové vrstvy (M3 `_md-sys-state.scss`):** hover 8 %, fokus 12 %, stisk 12 % překryv barvy textu → `button::after{background:currentColor;opacity:0}` a `:hover::after{opacity:.08}` – jednotný hover pro světlá i tmavá tlačítka.
- **Dotyková plocha (M3 `button/internal/_touch-target.scss`):** min. 48 px přes neviditelný `::before`, i když je ikona menší (koš, −/+, zavřít).
- **Neaktivní vs. nedostupné (Dawn, Saleor):** `aria-disabled="true"` u prvků, které mají zůstat fokusovatelné a vysvětlit proč (CTA „Vyberte velikost“), `disabled` jen u úplně nefunkčních.
- **Skrytý text pro čtečky:** Dawn `visually-hidden` („vyprodáno“, „z“ v počítadle 1 z 5), Saleor `sr-only` u ikonových tlačítek s názvem produktu („Odebrat Mikina VŠTE“).
- **Živé regiony:** galerie (Dawn `GalleryStatus`), košík (`cart-live-region-text`), počet výsledků filtru.
- **Přeskočení galerie:** Dawn `skip-to-content-link` „Přejít na informace o produktu“ před galerií (`product-media-gallery.liquid`).

### 5.5 Kam se podívat dál

- `alexpate_awesome-design-systems/README.md` a `gztchan_awesome-design/README.md` jsou jen seznamy odkazů (bez kódu) – užitečné odkazy na Polaris, Material, Carbon, GOV.UK Design System (vzor pro formuláře pokladny a chybové hlášky).
- `Shopify_skeleton-theme` je minimální kostra bez hotových komponent – pro nás nepřináší nic navíc oproti Dawn.

---

## Priority pro VŠTE Shop (co udělat nejdřív)

1. PDP galerie: 4/5, náhledy s `aria-current`, lupa na desktopu, dialog na mobilu, 5 typů fotek.
2. Varianty: swatch / pill, přeškrtnuté vyprodané, výběr v legendě, `replaceState` do URL.
3. CTA se 4 stavy + otevření košíkového draweru po přidání.
4. Mobilní lišta přes `IntersectionObserver` na hlavním CTA.
5. Pruh důvěry pod CTA + „K vyzvednutí na recepci“ + akordeony `<details>`.
6. Karta v katalogu: 3/4, druhá fotka na hover, max. 2 štítky, `tabular-nums`, celá klikací.
7. Filtry v URL, čipy aktivních filtrů, počet v `aria-live`, prázdný stav s akcí.
8. Drawer: `<dialog>`, lišta dopravy zdarma, −/+ s debounce, „Vrátit zpět“.
9. Doručení jako klikací karty (osobní odběr / Zásilkovna / Balíkovna / kurýr) + výběr výdejního místa.
10. Tokeny mezer, pohybu a fokusu v `:root` + `prefers-reduced-motion`.
