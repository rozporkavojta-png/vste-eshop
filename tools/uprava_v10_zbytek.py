"""Jednorázová úprava (v10): patička, hledání a testy podle nové Kolekce VŠTE (bez 3D tisku)."""
import os
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def uprav(soubor, zameny):
    p = os.path.join(K, soubor); s = open(p, encoding="utf-8").read()
    for a, b in zameny:
        assert a in s, (soubor, a[:60]); s = s.replace(a, b, 1)
    open(p, "w", encoding="utf-8").write(s)
uprav("js/app.js", [
 ('<a href="index.html#top">Top 10 produktů</a><a href="katalog.html?stitek=klicovy">Top z dotazníku</a><a href="katalog.html?kat=tymy">Fanshop Black Dogs</a><a href="katalog.html?kat=tisk3d">3D tisk ze školy</a><a href="katalog.html?stitek=novinka">Novinky</a>',
  '<a href="index.html#top">Celá kolekce</a><a href="katalog.html?stitek=klicovy">Top z dotazníku</a><a href="katalog.html?kat=tymy">Fanshop Black Dogs</a><a href="katalog.html?stitek=region">Z jižních Čech</a>'),
 ('"Termohrnek", "3D tisk", "Klíčenka"]', '"Termohrnek", "Lahev", "Taška"]'),
])
uprav("docs/testy/regrese.html", [
 ('ok(hledej("black dogs").length >= 3,', 'ok(hledej("black dogs").length >= 1,'),
 ('''d.querySelector('.nav [data-kat="tisk3d"]').click();''', '''d.querySelector('.nav [data-kat="obleceni"]').click();'''),
 ('"mega menu 3D tisk se otevře"', '"nabídka Oblečení se otevře"'),
 ('"Top 10 produktů první fáze"', '"celá kolekce: 10 produktů"'),
 ('d.querySelectorAll(".scena").length === 6 && d.querySelectorAll(".scena a.scena-odkaz, .scena .dvojice a").length >= 8, "úvod: 6 scén s odkazy na produkty"',
  'd.querySelectorAll(".scena").length === 10 && d.querySelectorAll(".scena a.scena-odkaz").length === 10, "úvod: 10 scén, každá s odkazem na produkt"'),
])
uprav("docs/testy/odkazy.html", [
 ('"katalog.html?kat=tisk3d", "katalog.html?kat=obleceni", "produkt.html?id=mikina", "produkt.html?id=dres-black-dogs", "produkt.html?id=organizer",',
  '"katalog.html?kat=piti", "katalog.html?kat=obleceni", "produkt.html?id=mikina", "produkt.html?id=dres-black-dogs", "produkt.html?id=termohrnek", "produkt.html?id=zkouskove",'),
])
print("ok")
