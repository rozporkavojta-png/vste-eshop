"""Spustit při běžícím lokálním serveru: python audit.py pred|po."""
from pathlib import Path
import json, os, sys
from urllib.parse import urlencode
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
EDGE = Path(os.environ["ProgramFiles(x86)"])/"Microsoft/Edge/Application/msedge.exe"
PAGES = [(name, name+".html", "") for name in ("katalog","sluzby","o-nas","plan")]
PAGES += [("katalog-"+cat,"katalog.html?kat="+cat,"") for cat in ("tisk3d","obleceni")]
PAGES += [("produkt-"+pid,"produkt.html?id="+pid,"") for pid in ("mikina","dres-black-dogs","organizer")]
PAGES += [("kosik-"+state,"kosik.html",state) for state in ("prazdny","plny")]
PAGES += [(f"index-s{i}-{label}","index.html",f"scena-{i}-{t}") for i in range(1,7) for label,t in (("zacatek",0),("stred",0.5),("konec",1))]
PAGES += [(f"index-mrizka{i}","index.html",f"mrizka{i}") for i in (1,2)]
METRICS = """() => {
 const r=document.documentElement, seen = e=>e.checkVisibility({checkOpacity:true,checkVisibilityCSS:true}) && !e.closest('aside:not(.otevrene),.preskoc,.sr,.tecky.skryt');
 const name=e=>e.tagName.toLowerCase()+'.'+e.className;
 const small=(sel,test)=>[...new Set([...document.querySelectorAll(sel)].filter(e=>seen(e)&&test(e)).map(name))];
 return {width:innerWidth,scrollWidth:r.scrollWidth,
 smallType:small('main *,header *,footer *',e=>[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim())&&parseFloat(getComputedStyle(e).fontSize)<14),
 smallTarget:small('a,button,select,summary,input',e=>{const b=e.getBoundingClientRect();return b.width<44||b.height<44}),
 header:document.querySelector('.hl-misto').getBoundingClientRect().bottom,
 t:[...document.querySelectorAll('.scena')].map(e=>e.style.getPropertyValue('--t'))}
}"""
def audit(stage):
    out=ROOT/stage
    out.mkdir(exist_ok=True)
    results={}
    with sync_playwright() as p:
        browser=p.chromium.launch(executable_path=str(EDGE),args=["--headless=new","--disable-gpu","--hide-scrollbars"])
        for width,height in [(375,740),(768,1024),(1280,800),(1920,1080)]:
            if len(sys.argv)>2 and width not in map(int,sys.argv[2:]): continue
            page=browser.new_page(viewport={"width":max(500,width),"height":height})
            states=PAGES.copy()
            if width in (375,1280):
                extra=["menu" if width==375 else "kategorie","hledani","supl","filtry","velikosti"]
                states += [(s,"produkt.html?id=mikina" if s=="velikosti" else "katalog.html",s) for s in extra]
            last_path=None
            for name,path,state in states:
                url="http://127.0.0.1:5322/docs/audit/qa/ramec.html?"+urlencode(dict(w=width,h=height,page=path,state=state))
                if path=="index.html" and path==last_path:
                    page.evaluate("s=>nastav(s)",state)
                else:
                    for attempt in range(3):
                        try:
                            page.goto(url,wait_until="domcontentloaded")
                            page.wait_for_function("document.body.dataset.ready==='yes' && document.querySelector('iframe').contentDocument.querySelector('.hl-misto')",timeout=12000)
                            break
                        except Exception:
                            if attempt==2: raise
                last_path=path
                page.wait_for_selector("body[data-ready]",state="attached")
                page.frames[1].evaluate("document.fonts.ready")
                page.wait_for_timeout(750 if state else 100)
                key=f"{name}-{width}"
                results[key]=page.frames[1].evaluate(METRICS)
                page.screenshot(path=out/(key+".png"),clip={"x":0,"y":0,"width":width,"height":height})
            (ROOT/(stage+".json")).write_text(json.dumps(results,ensure_ascii=False,indent=1),encoding="utf-8")
            print(width,flush=True)
            page.close()
        browser.close()
    (ROOT/(stage+".json")).write_text(json.dumps(results,ensure_ascii=False,indent=1),encoding="utf-8")
if __name__=="__main__": audit(sys.argv[1])
