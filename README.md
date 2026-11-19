# VŠTE Shop – studentský návrh e-shopu

**Živá ukázka:** https://rozporkavojta-png.github.io/vste-eshop/

Studentský projekt pro VŠTE České Budějovice. Ukázkový e-shop: objednávky se nikam neodesílají a neprobíhají žádné platby.
Sortiment vychází z dotazníku mezi 282 studenty (12. 11. 2026). Vzhled se řídí identitou www.vstecb.cz.
Logo VŠTE a loga týmů patří jejich majitelům.

Čisté HTML + CSS + JS, bez buildu. Lokálně: `python -m http.server 5300` a otevřít http://localhost:5300/.

## Stránky
| Soubor | Obsah |
|---|---|
| `index.html` | úvod: hlavní pruh, rozcestník, kategorie, oblíbené z dotazníku, 3D tisk ze školy, vtipná kolekce, týmy |
| `katalog.html` | obchod s filtry v URL (`?kat=tisk3d&pod=obory`) |
| `produkt.html?id=…` | detail: varianty, velikosti, parametry, fotka v akci |
| `kosik.html` | košík a ukázková pokladna (osobní odběr na VŠTE, Zásilkovna, Balíkovna) |
| `sluzby.html` | personalizace, merch pro týmy, 3D tisk na zakázku |
| `o-nas.html` | doprava, výdej, vrácení, kontakt, dílny a výrobci |
| `plan.html` | plán e-shopu: výsledky dotazníku, portfolio, marže |

## Úpravy
- **Produkty, ceny, kategorie, týmy, dotazník:** `js/data.js` (89 produktů, z toho 30 z 3D tisku)
- **Obrázky:** produktové fotky `img/produkty/<id>.webp`, fotky v akci (zátiší bez lidí) `img/sceny/<id>.jpg`.
  Zdroje z Codexu jsou mimo git (`img/raw`, `img/raw-akce`); převod: `python tools/fotky.py` (zapíše i `js/fotky.js`).
- **Vzhled:** `css/styl.css` (design v5 „VŠTE“), stránky detailu/košíku `css/stranky.css`
- **Hlavička, patička, košík, hledání:** `js/app.js`
- **Regresní test:** http://localhost:5300/docs/testy/regrese.html
