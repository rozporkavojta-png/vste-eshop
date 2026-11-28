"""Jednorázově: do regresního testu krok s volbami (velikost hrnku, verze hry) a cenou."""
import os
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(K, "docs", "testy", "regrese.html"); s = open(p, encoding="utf-8").read()
assert "termohrnek" not in s.split("krok === 2")[1]
a = '''      f.src = B + "kosik.html";
    } else if (krok === 3) {
      krok = 4;'''
assert a in s
s = s.replace(a, '''      f.src = B + "produkt.html?id=termohrnek";
    } else if (krok === 3) {
      krok = 4;
      const cena = () => d.querySelector("#cena").textContent.replace(/\s/g, "");
      ok(cena().startsWith("299"), "termohrnek S stojí 299 Kč: " + cena());
      [...d.querySelectorAll("[data-volba]")].find(b => b.dataset.volba.startsWith("L")).click();
      ok(cena().startsWith("399"), "termohrnek L stojí 399 Kč: " + cena());
      ok(d.querySelectorAll("[data-v]").length === 8, "termohrnek má 8 barev");
      d.querySelector("#potisk").click(); d.querySelector("#potisk-text").value = "Tereza"; d.querySelector("#potisk-text").dispatchEvent(new Event("input", { bubbles: true }));
      ok(cena().startsWith("448"), "jméno na hrnek +49 Kč: " + cena());
      d.querySelector("#hlavni-cta").click();
      ok(kosik().some(x => x.id === "termohrnek" && x.volba.startsWith("L") && x.pozn === "Tereza"), "hrnek L se jménem v košíku");
      f.src = B + "kosik.html";
    } else if (krok === 4) {
      krok = 5;''', 1)
open(p, "w", encoding="utf-8").write(s)
print("ok")
