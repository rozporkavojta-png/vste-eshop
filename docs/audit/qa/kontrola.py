from pathlib import Path
from urllib.parse import urlencode
import json,sys
from playwright.sync_api import sync_playwright
qa=Path(__file__).resolve().parent
stage=sys.argv[1]
out=qa/stage
out.mkdir(exist_ok=True)
edge=r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
base="http://127.0.0.1:5322/docs/audit/qa/iframe.html?"
products=["mikina","dres-black-dogs","organizer"]
pages={"index":"index.html","katalog":"katalog.html",**{"katalog-"+k:"katalog.html?kat="+k for k in ["tisk3d","obleceni"]},**{k:"produkt.html?id="+k for k in products},"kosik-prazdny":"kosik.html","kosik-plny":"kosik.html",**{k:k+".html" for k in ["sluzby","o-nas","plan"]}}
metrics=[]
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=edge,args=["--headless=new","--disable-gpu","--hide-scrollbars"])
    for w,h in [(375,812),(768,1024),(1280,800),(1920,1080)]:
        page=browser.new_page(viewport={"width":max(500,w),"height":h},device_scale_factor=1)
        for name,url in pages.items():
            page.close()
            page=browser.new_page(viewport=dict(width=max(500,w),height=h),device_scale_factor=1)
            for attempt in range(4):
                try:
                    page.goto(base+urlencode(dict(w=w,h=h,page=url)),wait_until='domcontentloaded')
                    page.frame_locator('iframe').locator('.hl-misto').wait_for(timeout=10000)
                    f=page.frame_locator('iframe').locator('html').element_handle().owner_frame()
                    f.wait_for_function("""getComputedStyle(document.documentElement).getPropertyValue('--r-s').trim()==='0px'""")
                    break
                except Exception:
                    if attempt==3: raise
            f.evaluate("document.fonts.ready")
            if name=="kosik-plny":
                f.evaluate("""localStorage.setItem('vste-eshop-kosik',JSON.stringify([{typ:'p',id:'mikina',varianta:'Vínová',velikost:'M',ks:1,pozn:''}]))""")
                f.goto(f.url,wait_until="domcontentloaded")
                f.wait_for_selector(".hl-misto")
            def shot(label):
                f.evaluate("document.fonts.ready")
                f.evaluate("()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))")
                row=f.evaluate("""()=>{let rect=e=>{let r=e.getBoundingClientRect();return [r.x,r.y,r.width,r.height].map(Math.round)}, all=[...document.querySelectorAll('body *')], vis=e=>e.checkVisibility({checkVisibilityCSS:true,checkOpacity:true})&&e.clientWidth&& !e.closest('.supl:not(.otevrene),.sr,.preskoc');return {sw:document.documentElement.scrollWidth,header:rect(document.querySelector('.hl-misto')),outside:[...new Set(all.filter(e=>vis(e)&&e.getBoundingClientRect().right>innerWidth+1).map(e=>e.tagName+'.'+e.className).filter(x=>!x.includes('object')).slice(0,25))],small:[...new Set(all.filter(e=>vis(e)&&e.children.length===0&&e.textContent.trim()&&parseFloat(getComputedStyle(e).fontSize)<14).map(e=>e.tagName+'.'+e.className))],touch:[...new Set(all.filter(e=>vis(e)&&e.matches('a,button,input,select,summary')&&((rect(e)[2]<44||rect(e)[3]<44) && !Array.from(e.labels||[]).some(l=>rect(l)[2]>=44 && rect(l)[3]>=44))).map(e=>e.tagName+'.'+e.className))]}}""")
                metrics.append(dict(name=label,w=w,**row))
                if '--merit' in sys.argv: return
                page.screenshot(path=out/f"{label}-{w}.png",clip=dict(x=0,y=0,width=w,height=h),timeout=20000)
            if name=="index":
                for i in range(6):
                    for frac,label in [(0,"zacatek"),(.5,"stred"),(1,"konec")]:
                        f.evaluate("""([i,t])=>{let s=document.querySelectorAll('.scena')[i];scrollTo({top:scrollY+s.getBoundingClientRect().top+t*(s.offsetHeight-innerHeight),behavior:'instant'});}""",[i,frac])
                        f.wait_for_timeout(1100 if i==0 else 400)
                        shot(f"index-{i+1}-{label}")
                for i in range(2):
                    f.evaluate("""i=>scrollTo({top:scrollY+document.querySelectorAll('.vse')[i].getBoundingClientRect().top-document.querySelector('.hl-misto').offsetHeight,behavior:'instant'})""",i)
                    f.wait_for_timeout(350)
                    shot("index-mrizka-"+str(i+1))
            else: shot(name)
            if w in [375,1280] and name=="katalog":
                actions=[("filtry","#otevrit-filtry"),("supl","[data-otevrit-supl]"),("hledani","#hledat-pole"),("menu" if w==375 else "kategorie",".menu-tl" if w==375 else ".nav [data-kat]")]
                for state,selector in actions:
                    f.locator(selector).first.click()
                    if state=="hledani": f.locator(selector).fill("mik")
                    f.wait_for_timeout(500)
                    shot(state)
                    if state=="menu":
                        f.locator(".nav [data-kat]").first.click()
                        f.wait_for_url("**/katalog.html?kat=*",wait_until="domcontentloaded")
                        shot("kategorie")
                    else: f.locator("body").press("Escape")
            if w in [375,1280] and name=="mikina":
                f.locator("[data-tabulka]").click()
                shot("velikosti")
        page.close()
        print(w,flush=True)
        (qa/(stage+"-mereni.json")).write_text(json.dumps(metrics,ensure_ascii=False,indent=1),encoding="utf8")
    browser.close()

