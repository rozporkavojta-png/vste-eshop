/* Organizér Poskládej si svůj stůl – tři 3D díly vedle sebe (kalíšek, stojánek na telefon, zásobník na bločky).
   Klik na díl sadu rozloží / složí (díly vyjedou z rybinového spoje stejně jako ve skutečnosti), tah do stran otáčí.
   Načítá se až ve chvíli, kdy je potřeba (import() z index.html a produkt.html); kreslí jen při změně a jen když je vidět.
   Model: modely/organizer-stul.glb (tools/blender/organizer_web.py, stejná geometrie jako tiskové STL). */
import * as THREE from "./vendor/three/three.module.min.js";
import { GLTFLoader } from "./vendor/three/GLTFLoader.js";

export const BARVY_STOLU = { "Krémová": "#E6D9C0", "Vínová": "#8A2334", "Šalvějová": "#8FA688" };
const MIX = { kalisek: "Krémová", stojanek: "Vínová", blocky: "Šalvějová" };
/* kam díl vyjede: nejdřív podél spoje (z), potom do strany (x) – v metrech */
const ROZLOZENI = { kalisek: { z: -0.07, x: -0.026 }, stojanek: { z: 0, x: 0 }, blocky: { z: 0.07, x: 0.026 } };
const hladce = t => t * t * (3 - 2 * t), omez = (t, a = 0, b = 1) => Math.min(b, Math.max(a, t));

export async function vytvorStul(el, { svetle = false, dalka: D = .96 } = {}) {
  const klid = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: "low-power" });
  renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 1.5));
  renderer.outputColorSpace = THREE.SRGBColorSpace; renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.15;
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  const platno = renderer.domElement; platno.setAttribute("role", "img");
  platno.setAttribute("aria-label", "3D model organizéru: kalíšek na tužky, stojánek na telefon a zásobník na bločky");
  el.append(platno);

  const scena = new THREE.Scene(), kamera = new THREE.PerspectiveCamera(26, 1, .05, 10);
  scena.add(new THREE.HemisphereLight(0xffffff, svetle ? 0xd8cfc2 : 0x6b3a3f, 1.25));
  const slunce = new THREE.DirectionalLight(0xffffff, 2.6); slunce.position.set(.35, .75, .55); slunce.castShadow = true;
  slunce.shadow.mapSize.set(1024, 1024); slunce.shadow.radius = 6; slunce.shadow.bias = -.0004;
  Object.assign(slunce.shadow.camera, { left: -.4, right: .4, top: .4, bottom: -.4, near: .1, far: 3 });
  const dopln = new THREE.DirectionalLight(0xfff1e6, .7); dopln.position.set(-.6, .3, -.3);
  scena.add(slunce, dopln);

  const sestava = new THREE.Group(); scena.add(sestava);
  const zem = new THREE.Mesh(new THREE.PlaneGeometry(3, 3), new THREE.ShadowMaterial({ opacity: svetle ? .16 : .34 }));
  zem.rotation.x = -Math.PI / 2; zem.receiveShadow = true; sestava.add(zem);

  const gltf = await new GLTFLoader().loadAsync(new URL("../modely/organizer-stul.glb", import.meta.url).href);
  const dily = {};
  gltf.scene.traverse(o => { if (!o.isMesh) return; const n = o.name.split(/[._]/)[0]; if (!(n in ROZLOZENI)) return;
    o.material = new THREE.MeshStandardMaterial({ color: BARVY_STOLU[MIX[n]], roughness: .78, metalness: 0 });
    o.castShadow = o.receiveShadow = true; dily[n] = { o, x0: o.position.x, z0: o.position.z, cil: new THREE.Color(BARVY_STOLU[MIX[n]]) }; });
  sestava.add(gltf.scene);

  try { await renderer.compileAsync(scena, kamera); } catch {}      // shadery se přeloží předem, první snímek pak nezasekne posun
  const s = { otoceni: -.42, cilOtoceni: -.42, posun: 0, roz: 0, cilRoz: 0, spinave: true, videt: true, zije: true };
  const kresli = () => { s.spinave = true; };

  function velikost() { const w = el.clientWidth || 300, h = el.clientHeight || 300; renderer.setSize(w, h, false);
    kamera.aspect = w / h; const dalka = Math.max(.7, D / (w / h));   // na úzkém displeji kamera couvne, aby se vešla celá sada
    kamera.position.set(0, dalka * .42, dalka); kamera.lookAt(0, .03, 0); kamera.updateProjectionMatrix(); kresli(); }
  new ResizeObserver(velikost).observe(el); velikost();
  new IntersectionObserver(([e]) => { s.videt = e.isIntersecting; if (s.videt) kresli(); }).observe(el);

  /* tah = otáčení, klik (bez tahu) na díl = rozložit / složit */
  const paprsek = new THREE.Raycaster(), mys = new THREE.Vector2();
  const zasah = e => { const r = platno.getBoundingClientRect(); mys.set((e.clientX - r.left) / r.width * 2 - 1, -(e.clientY - r.top) / r.height * 2 + 1);
    paprsek.setFromCamera(mys, kamera); return paprsek.intersectObjects(Object.values(dily).map(d => d.o), false).length > 0; };
  let tah = null;
  platno.style.touchAction = "pan-y";
  platno.addEventListener("pointerdown", e => { tah = { x: e.clientX, y: e.clientY, p: s.posun, pohyb: 0, na: zasah(e) }; platno.setPointerCapture(e.pointerId); });
  platno.addEventListener("pointermove", e => { if (!tah) { platno.style.cursor = zasah(e) ? "pointer" : "grab"; return; }
    tah.pohyb = Math.max(tah.pohyb, Math.abs(e.clientX - tah.x), Math.abs(e.clientY - tah.y));
    if (tah.pohyb > 5) { s.posun = tah.p + (e.clientX - tah.x) / 160; platno.style.cursor = "grabbing"; kresli(); } });
  const konec = e => { if (tah && tah.pohyb <= 5 && tah.na && e.type === "pointerup") prepni(); tah = null; platno.style.cursor = "grab"; };
  platno.addEventListener("pointerup", konec); platno.addEventListener("pointercancel", konec);
  platno.tabIndex = 0;
  platno.addEventListener("keydown", e => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); prepni(); }
    if (e.key === "ArrowLeft" || e.key === "ArrowRight") { s.posun += e.key === "ArrowLeft" ? -.3 : .3; kresli(); } });

  function prepni(stav) { s.cilRoz = stav === undefined ? (s.cilRoz ? 0 : 1) : +stav; el.classList.toggle("rozlozeno", !!s.cilRoz);
    el.dispatchEvent(new CustomEvent("rozlozeni", { detail: !!s.cilRoz })); kresli(); }

  function snimek() {
    if (!s.zije) return; requestAnimationFrame(snimek);
    if (!s.videt || !s.spinave) return;
    let hotovo = true;
    const cil = s.cilOtoceni + s.posun, dr = cil - s.otoceni;
    if (Math.abs(dr) > .0005) { s.otoceni += klid ? dr : dr * .16; hotovo = false; } else s.otoceni = cil;
    const dz = s.cilRoz - s.roz;
    if (Math.abs(dz) > .002) { s.roz += klid ? dz : Math.sign(dz) * Math.min(Math.abs(dz), .028); hotovo = false; } else s.roz = s.cilRoz;
    sestava.rotation.y = s.otoceni;
    for (const [n, d] of Object.entries(dily)) { const r = ROZLOZENI[n];
      d.o.position.z = d.z0 + r.z * hladce(omez(s.roz / .62)); d.o.position.x = d.x0 + r.x * hladce(omez((s.roz - .5) / .5));
      if (!d.o.material.color.equals(d.cil)) { d.o.material.color.lerp(d.cil, klid ? 1 : .14); hotovo = false;
        if (Math.abs(d.o.material.color.r - d.cil.r) + Math.abs(d.o.material.color.g - d.cil.g) + Math.abs(d.o.material.color.b - d.cil.b) < .004) d.o.material.color.copy(d.cil); } }
    renderer.render(scena, kamera); s.spinave = !hotovo;
  }
  requestAnimationFrame(snimek);

  return {
    platno,
    /* t = 0…1 (posun stránky) → jedna celá otočka */
    otoc(t) { const c = -.42 + t * Math.PI * 2; if (Math.abs(c - s.cilOtoceni) > .0005) { s.cilOtoceni = c; kresli(); } },
    rozloz: prepni,
    /* název barvy pro všechny díly, nebo cokoli jiného = každý díl jinou barvou */
    barva(nazev) { for (const [n, d] of Object.entries(dily)) d.cil.set(BARVY_STOLU[nazev] || BARVY_STOLU[MIX[n]]); kresli(); },
    znic() { s.zije = false; renderer.dispose(); platno.remove(); },
  };
}
