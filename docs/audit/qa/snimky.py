"""Snímky přes Edge CLI a samostatné profily; mobilní výřez je přesně 375 px."""
from concurrent.futures import ThreadPoolExecutor
from tempfile import TemporaryDirectory
import subprocess
from PIL import Image
from audit import EDGE, ROOT, PAGES, urlencode
def capture(size):
    width,height=size
    states=PAGES.copy()
    if width in (375,1280):
        states.extend((s,"produkt.html?id=mikina" if s=="velikosti" else "katalog.html",s)
                      for s in ("menu" if width==375 else "kategorie","hledani","supl","filtry","velikosti"))
    with TemporaryDirectory(ignore_cleanup_errors=True) as profile:
        for name,page,state in states:
            path=ROOT/"po"/f"{name}-{width}.png"
            url="http://127.0.0.1:5322/docs/audit/qa/ramec.html?"+urlencode(dict(w=width,h=height,page=page,state=state))
            subprocess.run([str(EDGE),"--headless=new","--disable-gpu","--hide-scrollbars","--no-first-run",
                "--user-data-dir="+profile,f"--window-size={max(500,width)},{height}","--virtual-time-budget=9000",
                "--screenshot="+str(path),url],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=60)
            if width<500:
                with Image.open(path) as im: mobile=im.crop((0,0,width,height))
                mobile.save(path)
if __name__=="__main__":
    (ROOT/"po").mkdir(exist_ok=True)
    with ThreadPoolExecutor(4) as pool: list(pool.map(capture,[(375,740),(768,1024),(1280,800),(1920,1080)]))
