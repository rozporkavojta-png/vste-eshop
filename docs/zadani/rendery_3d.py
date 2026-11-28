"""Zadání pro Codex: produkty ve stylu „3D render“ podle videa Konig Urban (jednobarevný svět, studiové světlo).
Spuštění: python docs/zadani/rendery_3d.py  → docs/zadani/rendery-1..4.txt"""
import os
TU = os.path.dirname(os.path.abspath(__file__))
SPOL = """CÍL: Vygeneruj funkcí image_generation obrázky produktů pro e-shop VŠTE ve stylu špičkového 3D renderu. Každý obrázek ZVLÁŠŤ, ulož PŘESNĚ do uvedené cesty
(zkopíruj z ~/.codex/generated_images, existující soubor přepiš). Pracovní složka C:/Users/vojta/vste-eshop. NEMĚŇ žádné HTML/CSS/JS ani jiné soubory.

STYL (stejný pro všechny, dodrž přesně):
- Špičkový CGI / 3D produktový render (vzhled jako z Blenderu/Octane): měkké studiové světlo zleva shora, jemné protisvětlo po obvodu (rim light), plastické stíny v záhybech,
  látka má objem a váhu – oblečení je „nafouknuté“ jako na neviditelné figuríně (ghost mannequin), NE položené naplocho. Detailní struktura materiálu (úplet, šev, výšivka).
- Barevný svět VŠTE: vínová #8a181b, černá/antracit, krémová, bílá. Žádné jiné barvy.
- Produkt musí zůstat TÝMŽ výrobkem jako na předloze (tvar, barva, umístění a velikost loga, jemná vlnka) – předlohy jsou stávající fotky v img/archiv-rendery/<id>.png, před generováním si je otevři.
- LOGO VŠTE malé a decentní, přesně podle img/logo/vste-logo-ref.png. Nevymýšlej jiné logo ani další nápisy.
- ŽÁDNÍ LIDÉ: žádná postava, obličej, ruce. Jen výrobek.

TYP A – PRODUKT BEZ POZADÍ (img/raw/<id>.png): PRŮHLEDNÉ POZADÍ (transparentní PNG, RGBA), čtverec 1024×1024, produkt celý, vycentrovaný, zabírá asi 82 %, pohled zepředu mírně z 3/4 (pokud není uvedeno jinak), bez podlahy a bez stínu na zemi.
TYP C – ZÁBĚR S POZADÍM (img/raw-hero/<id>.png): 1536×1024, pozadí jednolitá tmavě vínová stěna #5a0f13 s jemným světelným kuželem a lehkou mlhou, produkt ve vínovém světě tón v tónu, filmové světlo. Žádný text v obraze.

Po uložení každý obrázek otevři a zkontroluj: typ A je RGBA s průhlednými rohy (ověř PIL), žádná část člověka, logo malé, stejný výrobek jako předloha. Jinak vygeneruj znovu.
NA KONEC NAPIŠ: seznam uložených souborů a výhrady.

OBRÁZKY:
"""
U = {
 "1": [("A", "img/raw/mikina.png", "mikina s kapucí přes hlavu VÍNOVÁ, malé bílé vyšité logo na hrudi, bílá vlnka na rukávu; zepředu, rukávy mírně od těla"),
       ("A", "img/raw/mikina-cerna.png", "stejná mikina ČERNÁ, malé vínové logo, vínová vlnka; stejná poloha a velikost jako vínová"),
       ("A", "img/raw/mikina-kremova.png", "stejná mikina KRÉMOVÁ, malé vínové logo, vínová vlnka; stejná poloha a velikost jako vínová"),
       ("A", "img/raw/mikina-zada.png", "vínová mikina ZEZADU, pod kapucí malý bílý nápis České Budějovice s obloučkem")],
 "2": [("C", "img/raw-hero/mikina-hero.png", "velký polodetail vínové mikiny s nasazenou kapucí na neviditelné figuríně (uvnitř kapuce je jen tma, žádný obličej), z podhledu, monumentální, logo VŠTE na hrudi čitelné"),
       ("C", "img/raw-hero/mikina-detail-vysivka.png", "makro detail bílé výšivky loga VŠTE na vínovém úpletu, mělká hloubka ostrosti"),
       ("C", "img/raw-hero/mikina-detail-latka.png", "makro detail vínové látky: žebrovaný lem rukávu a bílá vyšitá vlnka"),
       ("A", "img/raw/ksiltovka.png", "černá bavlněná kšiltovka, malé vínové vyšité logo vpředu, drobná vlnka na boku; pohled 3/4"),
       ("A", "img/raw/taska.png", "plátěná taška z režné bavlny s dlouhými uchy, malé vínové logo a vlnka; lehce naplněná, stojí, ucha nahoře")],
 "3": [("A", "img/raw/dres-black-dogs.png", "hokejový dres ZEPŘEDU: černý, vínové a bílé pruhy na rukávech a dole, vínový límec, na hrudi logo Black Dogs podle img/logo/black-dogs.png, malé logo VŠTE na rameni; rovně zepředu (ne 3/4)"),
       ("A", "img/raw/dres-black-dogs-zada.png", "stejný dres rovně ZEZADU: bílé jméno NOVÁK a velké číslo 17 s vínovým obrysem"),
       ("A", "img/raw/dres-black-dogs-zada-cisty.png", "stejný dres rovně ZEZADU ve STEJNÉ poloze a velikosti jako předchozí, ale BEZ jména a čísla – čistá černá záda (jméno doplní web)"),
       ("A", "img/raw/sala-black-dogs.png", "pletená fanouškovská šála černá a vínová s bílými proužky, bílý nápis BLACK DOGS, malé logo VŠTE u třásní; volně složená do U")],
 "4": [("A", "img/raw/termohrnek.png", "nerezový termohrnek 400 ml VÍNOVÝ matný s černým víčkem, gravírované logo VŠTE a vlnka; nastojato, pohled 3/4"),
       ("A", "img/raw/lahev.png", "nerezová láhev 750 ml matně BÍLÁ s vínovým logem VŠTE a vlnkou, nerezový uzávěr; nastojato"),
       ("A", "img/raw/powerbanka.png", "tenká matně černá powerbanka s malým vínovým logem VŠTE a vlnkou, USB-C port, čtyři LED diody; pohled 3/4 shora"),
       ("A", "img/raw/starterpack.png", "otevřená vínová dárková krabice s logem VŠTE na víku, uvnitř zápisník, propiska, samolepky VŠTE, pouzdro na ISIC s karabinou, bílá láhev a kartička s nápisem Vítej na VŠTE; pohled shora 3/4"),
       ("A", "img/raw/zkouskove.png", "vínová krabička karetní hry s bílým nápisem ZKOUŠKOVÉ a malým logem VŠTE, před ní vějíř čtyř karet (káva, budík, kalkulačka, skripta) a hrací kostka")],
}
for k, pol in U.items():
    t = SPOL + "".join(f"{i}. TYP {typ} → {c} – {p}\n" for i, (typ, c, p) in enumerate(pol, 1))
    open(os.path.join(TU, f"rendery-{k}.txt"), "w", encoding="utf-8").write(t)
print("ok")
