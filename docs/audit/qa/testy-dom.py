import html, subprocess, re, tempfile
from pathlib import Path

def check(name):
 with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
  args=[r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe","--user-data-dir="+profile,"--headless=new","--disable-gpu","--hide-scrollbars","--window-size=1280,800","--virtual-time-budget=120000","--dump-dom",f"http://127.0.0.1:5322/docs/testy/{name}.html"]
  raw=subprocess.run(args,capture_output=True,timeout=160).stdout.decode("utf8")
  msg=html.unescape(re.search(r'<pre[^>]*>(.*?)</pre>',raw,re.S).group(1))
  (Path(__file__).parent/(name+"-vysledek.txt")).write_text(msg+"\n",encoding="utf8")
  print(name,msg.encode("ascii","backslashreplace").decode(),flush=True)
for name in ["regrese","odkazy"]: check(name)
