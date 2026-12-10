"""Natočí krátká videa a snímky lokálního e-shopu pro prezentaci.

Spuštění (server musí běžet: python tools/server.py 5300):
    python tools/natoc_web.py            # všechno
    python tools/natoc_web.py scroll dres # jen vybrané (scroll, detail, dres, snimky)

Výstup: img/prezentace/web/ (web-scroll.mp4, web-detail.mp4, web-dres.mp4, shot-*.png)
Záznam: CDP screencast (JPEG snímky s časovými razítky) -> ffmpeg 30 fps, H.264 yuv420p crf 22.
Prohlížeč: Microsoft Edge (channel="msedge"), protože Chromium z Playwrightu neumí H.264 videa otáčení.
"""
import asyncio, base64, os, subprocess, sys, time
from pathlib import Path
from playwright.async_api import async_playwright

URL = os.environ.get("ESHOP_URL", "http://localhost:5300/")
KOREN = Path(__file__).resolve().parent.parent
VYSTUP = KOREN / "img" / "prezentace" / "web"
W, H, FPS = 1440, 900, 30

INIT = """try { localStorage.removeItem('vste-vzhled'); sessionStorage.removeItem('vste-vzhled'); } catch (e) {}"""


async def novy_kontext(browser):
    ctx = await browser.new_context(viewport={"width": W, "height": H}, device_scale_factor=1,
                                    reduced_motion="no-preference", locale="cs-CZ")
    await ctx.add_init_script(INIT)
    return ctx


async def pockej(page, navic=4.0):
    """Počká na načtení stránky, obrázků, videí a na zmizení úvodního počítadla."""
    await page.wait_for_load_state("load")
    try:
        await page.wait_for_load_state("networkidle", timeout=15000)
    except Exception:
        pass
    await page.wait_for_function("""() => [...document.images].every(i => i.complete || i.loading === 'lazy')""", timeout=20000)
    await page.wait_for_function("""() => !document.querySelector('.nacitani')""", timeout=20000)
    await asyncio.sleep(navic)


class Zaznam:
    """Záznam přes CDP Page.startScreencast – snímky s časem, potom složené do konstantních 30 fps."""

    def __init__(self, page):
        self.page, self.snimky, self.cdp = page, [], None

    async def start(self):
        self.cdp = await self.page.context.new_cdp_session(self.page)

        def na_snimek(p):
            self.snimky.append((p["metadata"]["timestamp"], p["data"]))
            asyncio.ensure_future(self.cdp.send("Page.screencastFrameAck", {"sessionId": p["sessionId"]}))

        self.cdp.on("Page.screencastFrame", na_snimek)
        await self.cdp.send("Page.startScreencast", {"format": "jpeg", "quality": 95, "maxWidth": W, "maxHeight": H, "everyNthFrame": 1})
        self.t0 = time.time()
        await asyncio.sleep(0.3)

    async def stop(self, cil: Path, od=0.0):
        await asyncio.sleep(0.2)
        await self.cdp.send("Page.stopScreencast")
        await asyncio.sleep(0.2)
        sn = sorted(self.snimky, key=lambda x: x[0])
        if not sn:
            raise RuntimeError("žádné snímky")
        konec = time.time()
        # první snímek může nést starší čas (stránka se dlouho neměnila) – začátek nejdřív při spuštění záznamu
        zac = max(sn[0][0], self.t0) + od
        konec_ts = max(sn[-1][0] + 0.3, konec)
        # konstantních 30 fps: pro každý výstupní snímek vezmi poslední zachycený snímek, který už existoval
        n = int((konec_ts - zac) * FPS)
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                               "-vf", f"scale={W}:{H}:flags=lanczos:in_range=pc:out_range=tv,format=yuv420p", "-pix_fmt", "yuv420p", "-an",
                               "-c:v", "libx264", "-preset", "slow", "-crf", "22", "-r", str(FPS), "-movflags", "+faststart", str(cil)],
                              stdin=subprocess.PIPE)
        j, cache = 0, {}
        for k in range(n):
            t = zac + k / FPS
            while j + 1 < len(sn) and sn[j + 1][0] <= t:
                j += 1
            if j not in cache:
                cache.clear(); cache[j] = base64.b64decode(sn[j][1])
            ff.stdin.write(cache[j])
        ff.stdin.close()
        if ff.wait() != 0:
            raise RuntimeError("ffmpeg selhal")
        print(f"  {cil.name}: {len(sn)} snímků, {konec - self.t0:.1f} s")


async def plynule_kolecko(page, celkem, trvani, krok_s=0.033):
    """Posouvá kolečkem po malých krocích tak, aby celkem px trvalo zhruba `trvani` s."""
    zac, poslano = time.time(), 0.0
    while poslano < celkem - 0.5:
        await asyncio.sleep(krok_s)
        chci = min(celkem, celkem * (time.time() - zac) / trvani)
        d = chci - poslano
        if d >= 1:
            await page.mouse.wheel(0, round(d))
            poslano += round(d)


async def natoc_scroll(browser):
    ctx = await novy_kontext(browser)
    page = await ctx.new_page()
    await page.goto(URL + "index.html")
    await pockej(page, 4.5)
    # do třetí produktové scény (balíček nemá otáčení, proto jen do zhruba poloviny jejího „lepivého“ úseku)
    cil = await page.evaluate("""() => { const s = [...document.querySelectorAll('#sceny .scena')][2]; const r = s.getBoundingClientRect();
        return Math.round(scrollY + r.top + (r.height - innerHeight) * 0.45); }""")
    nazvy = await page.evaluate("""() => [...document.querySelectorAll('#sceny .scena')].slice(0, 3).map(s => s.dataset.id)""")
    print(f"  scény {nazvy}, posun {cil} px")
    await page.mouse.move(W * 0.5, H * 0.55)
    z = Zaznam(page); await z.start()
    await asyncio.sleep(0.8)
    await plynule_kolecko(page, cil, 10.8)
    await asyncio.sleep(1.0)
    await z.stop(VYSTUP / "web-scroll.mp4")
    await ctx.close()


async def natoc_detail(browser):
    ctx = await novy_kontext(browser)
    page = await ctx.new_page()
    await page.goto(URL + "produkt.html?id=organizer")
    await page.wait_for_selector("#stul3d-detail.bezi canvas", timeout=30000)
    await pockej(page, 4.0)
    box = await page.locator("#stul3d-detail canvas").bounding_box()
    cx, cy = box["x"] + box["width"] / 2, box["y"] + box["height"] / 2
    await page.mouse.move(cx - 260, cy + 120)
    z = Zaznam(page); await z.start()
    await asyncio.sleep(0.5)
    # pohyb k canvasu a klik doprostřed – organizér se rozloží
    for i in range(1, 16):
        await page.mouse.move(cx - 260 + 260 * i / 15, cy + 120 - 120 * i / 15); await asyncio.sleep(0.02)
    await page.mouse.click(cx, cy)
    await asyncio.sleep(2.0)
    # tah vodorovně ~400 px – otočí se
    await page.mouse.move(cx - 200, cy); await asyncio.sleep(0.15)
    await page.mouse.down()
    for i in range(1, 91):
        await page.mouse.move(cx - 200 + 400 * i / 90, cy); await asyncio.sleep(0.025)
    await page.mouse.up()
    await asyncio.sleep(1.5)
    await z.stop(VYSTUP / "web-detail.mp4")
    await ctx.close()


async def natoc_dres(browser):
    ctx = await novy_kontext(browser)
    page = await ctx.new_page()
    await page.goto(URL + "index.html")
    await pockej(page, 4.0)
    # rychle ke scéně dresu (mimo záznam), aby se načetla
    cil = await page.evaluate("""() => { const s = document.querySelector('#scena-dres-black-dogs'), r = s.getBoundingClientRect(), d = r.height - innerHeight;
        return Math.round(scrollY + r.top + d * .9); }""")
    await page.evaluate(f"() => {{ if (window.lenis) window.lenis.scrollTo({cil}, {{ immediate: true }}); else scrollTo(0, {cil}); }}")
    await asyncio.sleep(2.5)
    z = Zaznam(page); await z.start()
    await asyncio.sleep(1.0)
    jm = page.locator("#dres-jmeno")
    await jm.click(); await asyncio.sleep(0.3)
    await page.keyboard.press("Control+A"); await page.keyboard.press("Backspace")
    await asyncio.sleep(0.4)
    await page.keyboard.type("KALINOVÁ", delay=230)
    await asyncio.sleep(0.6)
    c = page.locator("#dres-cislo")
    await c.click(); await asyncio.sleep(0.3)
    await page.keyboard.press("Control+A"); await page.keyboard.press("Backspace")
    await asyncio.sleep(0.3)
    await page.keyboard.type("27", delay=300)
    await asyncio.sleep(1.8)
    await z.stop(VYSTUP / "web-dres.mp4")
    await ctx.close()


async def natoc_snimky(browser):
    ctx = await novy_kontext(browser)
    page = await ctx.new_page()
    await page.goto(URL + "index.html"); await pockej(page, 4.0)
    await page.screenshot(path=str(VYSTUP / "shot-uvod.png"))
    await page.goto(URL + "katalog.html"); await pockej(page, 4.0)
    await page.screenshot(path=str(VYSTUP / "shot-katalog.png"))
    await page.goto(URL + "produkt.html?id=mikina"); await pockej(page, 4.0)
    await page.screenshot(path=str(VYSTUP / "shot-detail.png"))
    await page.goto(URL + "produkt.html?id=termohrnek"); await pockej(page, 3.0)
    await page.locator("#hlavni-cta").click(); await asyncio.sleep(1.5)
    await page.goto(URL + "kosik.html"); await pockej(page, 3.0)
    krok = page.locator("section.krok", has_text="Doprava a platba")
    if await krok.count():
        # výřez: nadpis, položka v košíku (krok 1) a krok 2 s volbou dopravy (osobní odběr ve škole)
        krok = page.locator("#obsah h1").first
        osobne = page.locator("[name=doprava][value=osobne]")
        if await osobne.count() and not await osobne.is_checked():
            await osobne.check()
        y = await krok.evaluate("e => e.getBoundingClientRect().top + scrollY - 84")
        await page.evaluate(f"() => {{ if (window.lenis) window.lenis.scrollTo({y}, {{ immediate: true }}); else scrollTo(0, {y}); }}")
        await asyncio.sleep(1.5)
    await page.screenshot(path=str(VYSTUP / "shot-kosik.png"))
    await ctx.close()
    print("  snímky hotové")


async def main(co):
    VYSTUP.mkdir(parents=True, exist_ok=True)
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel="msedge", headless=os.environ.get("HEADED") != "1",
                                          args=["--autoplay-policy=no-user-gesture-required", "--ignore-gpu-blocklist", "--enable-gpu-rasterization"])
        for jm, f in [("scroll", natoc_scroll), ("detail", natoc_detail), ("dres", natoc_dres), ("snimky", natoc_snimky)]:
            if not co or jm in co:
                print(jm); await f(browser)
        await browser.close()


if __name__ == "__main__":
    asyncio.run(main(sys.argv[1:]))
