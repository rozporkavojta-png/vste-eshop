"""Zadání pro Codex: rendery nové Kolekce VŠTE (Terka, 27. 11.) – každý produkt a jeho barvy, průhledné pozadí.
Spuštění: python docs/zadani/kolekce_rendery.py  → docs/zadani/kolekce-1..4.txt"""
import os
TU = os.path.dirname(os.path.abspath(__file__))
SPOL = """CÍL: Vygeneruj funkcí image_generation obrázky produktů nové Kolekce VŠTE ve stylu špičkového 3D renderu. Každý obrázek ZVLÁŠŤ, ulož PŘESNĚ do uvedené cesty
(zkopíruj z ~/.codex/generated_images, existující soubor přepiš). Pracovní složka C:/Users/vojta/vste-eshop. NEMĚŇ žádné HTML/CSS/JS ani jiné soubory.

PŘEDLOHY (závazné): složka img/terka2 obsahuje schválené návrhy kolekce (u01–u26.jpg). U každého obrázku je uvedena jeho předloha – OTEVŘI SI JI a dodrž tvar výrobku,
umístění a velikost loga a hlavně průběh VLNY. Pravidla kolekce:
- Malé logo VŠTE (písmena VŠTE zaříznutá kruhem + oblouček vlevo nahoře, přesně podle img/logo/vste-logo-ref.png): na textilu 6–7 cm, na kšiltovce 4 cm, na hrnku a lahvi 3 cm. Žádné velké nápisy.
- VLNA je samostatný prvek: tenká plynulá linka, NIKDY se nedotýká loga. Mikina: vede od manžety po rukávu přes rameno až přes záda. Kšiltovka: po boku od kšiltu k zadnímu pásku. Taška: tenká přes celou šířku dole. Lahev: jemná obíhající linka dole. Termohrnek: vlna tvoří hranici mezi dvěma barvami.
- Barvy kolekce: vínová #A31B1F, černá #1d1d1f, krémová #EFE6D6, šedý melír #9a9a9c (u termohrnku navíc šalvějová, petrolejová, okrová, pudrová růžová, lahvově zelená).

STYL RENDERU (stejný pro všechny):
- Špičkový CGI / 3D produktový render: měkké studiové světlo zleva shora, jemné protisvětlo po obvodu, plastické stíny. Textil má objem jako na neviditelné figuríně (ghost mannequin), ne položený naplocho. Detailní struktura materiálu.
- PRŮHLEDNÉ POZADÍ (transparentní PNG, RGBA), čtverec 1024×1024, výrobek celý, vycentrovaný, zabírá asi 82 %, bez podlahy a bez stínu na zemi, bez rekvizit. Pohled rovně zepředu (pokud není uvedeno jinak).
- ŽÁDNÍ LIDÉ: žádná postava, obličej ani ruce. Žádný text mimo výrobek.
- BAREVNÉ VARIANTY téhož výrobku musí mít STEJNOU polohu, velikost a úhel jako první (hlavní) barva – liší se jen barvou.

Po uložení každý obrázek otevři a zkontroluj: RGBA s průhlednými rohy (ověř PIL), žádná část člověka, logo malé a správné, vlna vede správně a nedotýká se loga, varianta sedí polohou na hlavní barvu. Jinak vygeneruj znovu.
NA KONEC NAPIŠ: seznam uložených souborů a výhrady.

OBRÁZKY (cesta – popis – předloha):
"""
U = {
 "1": [("img/raw/mikina.png", "mikina přes hlavu s kapucí a klokaní kapsou VÍNOVÁ, malé bílé logo na hrudi, bílá vlna od manžety po rukávu přes rameno; zepředu", "u02.jpg"),
       ("img/raw/mikina-zada.png", "táž vínová mikina ZEZADU: bílá vlna vede z rukávu přes rameno a přes celá záda, žádný jiný potisk", "u03.jpg"),
       ("img/raw/mikina-cerna.png", "stejná mikina ČERNÁ, vínové logo a vínová vlna; zepředu", "u02.jpg"),
       ("img/raw/mikina-kremova.png", "stejná mikina KRÉMOVÁ, vínové logo a vínová vlna; zepředu", "u02.jpg"),
       ("img/raw/mikina-seda.png", "stejná mikina ŠEDÝ MELÍR, vínové logo a vínová vlna; zepředu", "u02.jpg"),
       ("img/raw/sala.png", "pletená šála VÍNOVÁ se dvěma krémovými pruhy a třásněmi, malé krémové pletené logo dole nad třásněmi, bez vlny; přeložená napůl, visí svisle", "u09.jpg"),
       ("img/raw/sala-kremova.png", "stejná šála KRÉMOVÁ se dvěma vínovými pruhy, vínové logo; stejná poloha", "u09.jpg")],
 "2": [("img/raw/ksiltovka.png", "bavlněná kšiltovka ČERNÁ, malé vínové logo vpředu, vínová vyšitá vlna po boku od kšiltu k zadnímu pásku; pohled 3/4 zboku, aby byla vlna vidět", "u05.jpg"),
       ("img/raw/ksiltovka-vinova.png", "stejná kšiltovka VÍNOVÁ, krémové logo a krémová vlna; stejná poloha", "u05.jpg"),
       ("img/raw/ksiltovka-kremova.png", "stejná kšiltovka KRÉMOVÁ, vínové logo a vínová vlna; stejná poloha", "u05.jpg"),
       ("img/raw/taska.png", "plátěná taška REŽNÁ s dlouhými uchy, malé vínové logo nahoře, tenká vínová vlna přes celou šířku dole; zepředu, visí", "u07.jpg"),
       ("img/raw/taska-cerna.png", "stejná taška ČERNÁ, krémové logo a krémová vlna; stejná poloha", "u07.jpg"),
       ("img/raw/starterpack.png", "startovací balíček: otevřená KRÉMOVÁ krabice s vínovým logem VŠTE a jemnou vlnou na víku, uvnitř vínový zápisník s logem, propiska, pouzdro na ISIC se šňůrkou, krémová lahev, samolepky a kartička s nápisem Vítej na VŠTE; pohled shora 3/4", "u11.jpg"),
       ("img/raw/powerbanka.png", "tenká matná powerbanka ČERNÁ s USB-C, malé gravírované logo VŠTE a krátká vlnka vedle něj; leží, pohled 3/4 shora", "u15.jpg")],
 "3": [("img/raw/powerbanka-vinova.png", "stejná powerbanka VÍNOVÁ, krémové logo a vlnka; stejná poloha", "u15.jpg"),
       ("img/raw/powerbanka-kremova.png", "stejná powerbanka KRÉMOVÁ, vínové logo a vlnka; stejná poloha", "u15.jpg"),
       ("img/raw/lahev.png", "nerezová lahev 750 ml s matným lakem VÍNOVÁ, malé krémové gravírované logo, jemná krémová obíhající vlna dole; nastojato", "u20.jpg"),
       ("img/raw/lahev-kremova.png", "stejná lahev KRÉMOVÁ, vínové logo a vlna; stejná poloha", "u20.jpg"),
       ("img/raw/lahev-cerna.png", "stejná lahev ČERNÁ, krémové logo a vlna; stejná poloha", "u20.jpg"),
       ("img/raw/zkouskove.png", "karetní hra: krémová výsuvná krabička s černým nápisem ZKOUŠKOVÉ, podtitulem karetní hra, čtyřmi barevnými kartami na obálce (vínová, petrolejová, okrová, zelená), údaji 2–5 hráčů • 20 min • 15+ a malým logem VŠTE; vysunutý balíček vínových karet s krémovou vlnou na rubu", "u24.jpg"),
       ("img/raw/zkouskove-deskova.png", "desková hra: krémová čtvercová krabice s nápisem ZKOUŠKOVÉ a podtitulem Nezlob se, je zkouškové!, na obálce barevný křížový herní plán (vínová, zelená, petrolejová, okrová), údaje 2–4 hráči • 30 min • 15+, malé logo VŠTE; vedle krabice čtyři figurky z 3D tisku ve tvaru absolventské čepice (vínová, zelená, petrolejová, okrová) a kostka", "u21.jpg a u23.jpg")],
 "4": [("img/raw/termohrnek.png", "dvoubarevný kelímek to go s víčkem: horní část krémová s malým vínovým logem, dolní část VÍNOVÁ, hranici mezi barvami tvoří jemná vlna; nastojato, zepředu", "u18.jpg a u16.jpg"),
       ("img/raw/termohrnek-cerna.png", "stejný kelímek, dolní část ČERNÁ; stejná poloha a velikost", "u16.jpg"),
       ("img/raw/termohrnek-seda.png", "stejný kelímek, dolní část ŠEDÝ MELÍR (světle šedá)", "u16.jpg"),
       ("img/raw/termohrnek-salvejova.png", "stejný kelímek, dolní část ŠALVĚJOVÁ (šedozelená)", "u16.jpg"),
       ("img/raw/termohrnek-petrolejova.png", "stejný kelímek, dolní část PETROLEJOVÁ (tmavě modrozelená)", "u16.jpg"),
       ("img/raw/termohrnek-okrova.png", "stejný kelímek, dolní část OKROVÁ (hořčicově žlutá)", "u16.jpg"),
       ("img/raw/termohrnek-ruzova.png", "stejný kelímek, dolní část PUDROVÁ RŮŽOVÁ", "u16.jpg"),
       ("img/raw/termohrnek-zelena.png", "stejný kelímek, dolní část LAHVOVĚ ZELENÁ (tmavě zelená)", "u16.jpg")],
}
for k, pol in U.items():
    t = SPOL + "".join(f"{i}. {c} – {p} – předloha img/terka2/{pr}\n" for i, (c, p, pr) in enumerate(pol, 1))
    open(os.path.join(TU, f"kolekce-{k}.txt"), "w", encoding="utf-8").write(t)
print("ok", sum(len(v) for v in U.values()))
