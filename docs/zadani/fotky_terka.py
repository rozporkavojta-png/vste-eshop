"""Zadání pro Codex: produktové fotky podle Terčiných vizualizací (img/terka). Spuštění: python docs/zadani/fotky_terka.py"""
import os
TU = os.path.dirname(os.path.abspath(__file__))
SPOL = """CÍL: Vygeneruj funkcí image_generation produktové fotky pro e-shop VŠTE. Každý obrázek ZVLÁŠŤ, ulož PŘESNĚ do uvedené cesty
(zkopíruj z ~/.codex/generated_images, existující soubor přepiš). Pracovní složka: C:/Users/vojta/vste-eshop. NEMĚŇ žádné HTML/CSS/JS ani jiné soubory.

PŘEDLOHY: ve složce img/terka jsou schválené vizualizace produktů (t01–t15.jpg). Každý produkt musí vypadat PŘESNĚ jako na své předloze
(tvar, barva, materiál, umístění a velikost loga, jemná vlnka). Před generováním si předlohu otevři a prohlédni.
LOGO VŠTE: malé a decentní, přesně podle img/logo/vste-logo-ref.png (písmena VŠTE zaříznutá kruhem + oblouček vlevo nahoře). Nevymýšlej jiné logo.

TYP A – FOTKA BEZ POZADÍ (img/raw/<id>.png): realistická studiová produktová fotografie, měkké světlo, PRŮHLEDNÉ POZADÍ (transparentní PNG, RGBA),
bez stínu na zemi, bez podlahy, bez rekvizit. Čtverec 1024×1024, produkt celý, vycentrovaný, zabírá asi 80 %. Žádný text kolem.
Oblečení foť zepředu naplocho / na neviditelné figuríně (ghost mannequin), ne složené.
TYP B – FOTKA S POZADÍM (img/raw-akce/<id>.png): fotografie 1536×1024 ve stejném teplém stylu jako předlohy (dřevěný stůl, kampus, podzimní světlo).
ŽÁDNÍ LIDÉ: žádný člověk, ruce, prsty, nohy, silueta ani odraz. Produkt hlavní a ostrý, přesně jako na předloze.

Po uložení každý obrázek otevři a zkontroluj: typ A je RGBA s průhlednými rohy (ověř PIL), typ B nemá žádnou část člověka, logo je malé. Jinak vygeneruj znovu.
NA KONEC NAPIŠ: seznam uložených souborů a výhrady.

OBRÁZKY:
"""
U = {
 "1": [("A", "img/raw/mikina.png", "mikina s kapucí přes hlavu VÍNOVÁ podle img/terka/t01.jpg a t06.jpg: klokaní kapsa, vínové šňůrky s kovovými koncovkami, malé BÍLÉ vyšité logo VŠTE na hrudi, jemná bílá vlnka na rukávu; zepředu"),
       ("A", "img/raw/mikina-cerna.png", "stejná mikina ČERNÁ podle t06.jpg, malé VÍNOVÉ vyšité logo VŠTE, vínová vlnka na rukávu; zepředu"),
       ("A", "img/raw/mikina-kremova.png", "stejná mikina KRÉMOVÁ podle t06.jpg, malé VÍNOVÉ vyšité logo VŠTE, vínová vlnka na rukávu; zepředu"),
       ("A", "img/raw/mikina-zada.png", "vínová mikina ZEZADU podle img/terka/t04.jpg: pod kapucí malý bílý nápis České Budějovice s obloučkem, jinak čistá záda"),
       ("B", "img/raw-akce/mikina.png", "vínová mikina přehozená přes opěradlo dřevěné lavičky na podzimním kampusu před moderní budovou školy, vedle notebook a hrnek kávy; BEZ LIDÍ (náhrada za t03.jpg)")],
 "2": [("A", "img/raw/ksiltovka.png", "černá bavlněná kšiltovka podle img/terka/t07.jpg: malé vínové vyšité logo VŠTE vpředu, drobná vínová vlnka na boku; pohled 3/4 zepředu"),
       ("A", "img/raw/taska.png", "plátěná taška z režné bavlny s dlouhými uchy podle img/terka/t08.jpg: malé vínové logo VŠTE a pod ním vlnka; zepředu, prázdná, visící"),
       ("B", "img/raw-akce/taska.png", "plátěná taška podle t08.jpg opřená o lavičku na kampusu, vykukují z ní skripta, vínová láhev a jablko; BEZ LIDÍ"),
       ("A", "img/raw/powerbanka.png", "tenká matně černá powerbanka podle img/terka/t13.jpg s malým vínovým logem VŠTE a vlnkou, USB-C port; pohled 3/4"),
       ("A", "img/raw/lahev.png", "nerezová láhev 750 ml matně BÍLÁ s vínovým logem VŠTE a vlnkou, nerezový uzávěr, podle img/terka/t15.jpg; nastojato")],
 "3": [("A", "img/raw/dres-black-dogs.png", "hokejový dres ZEPŘEDU ve stylu img/terka/t09.jpg: černý s vínovými a bílými pruhy na rukávech a dole, vínový límec, na hrudi logo Black Dogs podle img/logo/black-dogs.png, malé logo VŠTE na rameni"),
       ("A", "img/raw/dres-black-dogs-zada.png", "stejný hokejový dres ZEZADU přesně podle img/terka/t09.jpg: bílé jméno NOVÁK a velké číslo 17 s vínovým obrysem"),
       ("A", "img/raw/sala-black-dogs.png", "pletená fanouškovská šála podle img/terka/t10.jpg: černá a vínová s bílými proužky, bílý nápis BLACK DOGS, malé logo VŠTE u třásní; složená do tvaru U"),
       ("A", "img/raw/termohrnek.png", "nerezový termohrnek 400 ml VÍNOVÝ s černým víčkem podle img/terka/t14.jpg, gravírované logo VŠTE a vlnka; nastojato"),
       ("B", "img/raw-akce/termohrnek.png", "vínový termohrnek podle t14.jpg stojí na dřevěné lavičce před moderní budovou školy, stoupá z něj pára, vedle sešit; BEZ LIDÍ")],
 "4": [("A", "img/raw/starterpack.png", "startovací balíček podle img/terka/t11.jpg: otevřená vínová krabice s logem VŠTE na víku, uvnitř zápisník, propiska, samolepky VŠTE, pouzdro na ISIC s karabinou, bílá láhev a kartička s nápisem Vítej na VŠTE; pohled shora 3/4"),
       ("A", "img/raw/zkouskove.png", "karetní hra podle img/terka/t12.jpg: vínová krabička s bílým nápisem ZKOUŠKOVÉ a malým logem VŠTE, před ní vějíř čtyř karet (káva, budík, kalkulačka, skripta) a kostka"),
       ("B", "img/raw-akce/zkouskove.png", "rozehraná karetní hra Zkouškové na dřevěném stole na koleji podle t12.jpg: vínová krabička, rozložené karty lícem nahoru, balíček rubem nahoru, kostka, hrnek; BEZ LIDÍ a bez rukou")],
}
for k, pol in U.items():
    t = SPOL + "".join(f"{i}. TYP {typ} → {c} – {p}\n" for i, (typ, c, p) in enumerate(pol, 1))
    open(os.path.join(TU, f"fotky-terka-{k}.txt"), "w", encoding="utf-8").write(t)
print("ok")
