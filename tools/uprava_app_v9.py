"""Jednorázová úprava js/app.js (v9): výchozí vzhled Vínový + počítadlo při načtení úvodu."""
import os, re
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(K, "js", "app.js"); s = open(p, encoding="utf-8").read()
assert "data-svet" not in s and "dataset.svet" not in s, "už upraveno"

a = s.index("/* vzhled webu:"); b = s.index("\n\n", s.index("css/volny.css"))
s = s[:a] + '''/* vzhled webu (?vzhled=…, prohlížeč si ho pamatuje):
   "vino"   – výchozí: jednobarevný vínový svět, úzké verzálky (css/vino.css nad Volným)
   "volny"  – světlý papír bez dlaždic a bublin (css/volny.css nad světlým)
   "svetly" – světlý minimalistický, "sklo" – tmavý skleněný (starší návrhy) */
const VZHLED = (() => { const u = new URLSearchParams(location.search).get("vzhled");
  try { if (u) localStorage.setItem("vste-vzhled", u); return u || localStorage.getItem("vste-vzhled") || "vino"; } catch { return u || "vino"; } })();
document.documentElement.dataset.vzhled = VZHLED === "sklo" ? "sklo" : "svetly";
if (VZHLED !== "sklo" && VZHLED !== "svetly") document.documentElement.dataset.styl = "volny";
if (VZHLED !== "sklo" && VZHLED !== "svetly" && VZHLED !== "volny") document.documentElement.dataset.svet = "vino";
document.head.insertAdjacentHTML("beforeend", '<link rel="stylesheet" href="css/svetly.css"><link rel="stylesheet" href="css/volny.css"><link rel="stylesheet" href="css/vino.css">');''' + s[b:]

old = re.search(r'<a href="\?vzhled=\$\{VZHLED === "sklo"[^<]*</a>', s)
assert old
s = s.replace(old.group(0), '<a href="?vzhled=${VZHLED === "volny" ? "vino" : "volny"}" title="Přepnout vzhled">Vzhled: ${VZHLED === "volny" ? "světlý" : "vínový"} ⇄</a>')

a = 'document.addEventListener("DOMContentLoaded", () => {\n  const h = $("#hlavicka");'
assert a in s
s = s.replace(a, '''/* počítadlo 0–100 % při prvním načtení úvodu (jednou za návštěvu, ne při omezeném pohybu) */
function nacitani() {
  let videl = false; try { videl = sessionStorage.getItem("vste-nacteno") === "1"; sessionStorage.setItem("vste-nacteno", "1"); } catch {}
  if (videl || MENE_POHYBU || !document.body.classList.contains("uvod") || document.documentElement.dataset.svet !== "vino") return;
  const o = document.createElement("div"); o.className = "nacitani"; o.setAttribute("aria-hidden", "true");
  o.innerHTML = "<span>VŠTE Shop · načítám</span><b>0</b><i></i>"; document.body.append(o);
  const cislo = o.querySelector("b"), zacatek = performance.now(), delka = 1100;
  const tik = ted => { const t = Math.min(1, (ted - zacatek) / delka), p = Math.round((1 - Math.pow(1 - t, 3)) * 100);
    cislo.textContent = p; o.style.setProperty("--p", p);
    if (t < 1) requestAnimationFrame(tik); else { o.classList.add("pryc"); setTimeout(() => o.parentNode && o.parentNode.removeChild(o), 800); } };
  requestAnimationFrame(tik);
}

''' + a + "\n  nacitani();", 1)
open(p, "w", encoding="utf-8").write(s)
print("ok")
