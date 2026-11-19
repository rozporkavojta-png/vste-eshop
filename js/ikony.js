/* Kreslené ilustrace produktů (SVG, 120×120).
   Styl: tmavá linka + jedna akcentová plocha (třída "a").
   Až budou fotky, stačí do produktu v data.js přidat  foto: "img/nazev.jpg"  a použije se fotka. */

const IKONY = {
  sachy: `<path class="a" d="M42 96h36l-4-10H46z"/><path d="M38 100h44M46 86c2-10 4-18 4-26h20c0 8 2 16 4 26M48 60h24M52 60c-6-4-6-16 0-20 4-3 12-3 16 0 6 4 6 16 0 20M56 40v-12M64 40v-12M52 30h16M60 22v12"/>`,
  stojanek: `<path class="a" d="M48 24h28a4 4 0 0 1 4 4v52H44V28a4 4 0 0 1 4-4z"/><path d="M48 24h28a4 4 0 0 1 4 4v52H44V28a4 4 0 0 1 4-4zM58 74h8M30 96h60M40 96l12-16M80 96 70 80M36 80h48"/>`,
  klicenka: `<circle cx="44" cy="40" r="12"/><path class="a" d="M54 50h28v38H54z"/><path d="M54 50h28v38H54zM62 88V74h12v14M60 58h6M70 58h6M60 66h6M70 66h6M52 48l-2-2"/>`,
  magnet: `<path class="a" d="M30 30h26v26H30z"/><path d="M30 30h26v26H30zM64 30h26v26H64zM30 64h26v26H30zM64 64h26v26H64zM37 50V40l6-5 6 5v10M70 50l7-14 7 14M37 84h12v-8l-6-6-6 6zM70 84c0-8 14-8 14 0"/>`,
  tuzky: `<path class="a" d="M38 62h44v34H38z"/><path d="M38 62l6-6h32l6 6v34H38zM48 56V24l4-6 4 6v32M66 56V30h8v26M60 56V34"/>`,
  otvirak: `<path class="a" d="M50 60h20v40a10 10 0 0 1-20 0z"/><path d="M50 60h20v40a10 10 0 0 1-20 0zM46 60V36a14 14 0 0 1 28 0v24M54 36a6 6 0 0 1 12 0v6H54z"/>`,
  ctyrivrade: `<path d="M26 28h68v58H26zM20 94h80M32 86v8M88 86v8"/><g class="a"><circle cx="40" cy="74" r="6"/><circle cx="54" cy="60" r="6"/><circle cx="68" cy="46" r="6"/><circle cx="82" cy="32" r="0"/></g><circle cx="54" cy="74" r="6"/><circle cx="68" cy="74" r="6"/><circle cx="68" cy="60" r="6"/><circle cx="82" cy="74" r="6"/><circle cx="40" cy="60" r="6"/>`,
  dres: `<path class="a" d="M44 22l-24 14 8 16 10-6v52h44V46l10 6 8-16-24-14c-2 6-8 10-16 10s-14-4-16-10z"/><path d="M44 22l-24 14 8 16 10-6v52h44V46l10 6 8-16-24-14c-2 6-8 10-16 10s-14-4-16-10zM52 52h16M52 62h16M60 52v30"/>`,
  esport: `<path class="a" d="M30 50h60c8 0 12 12 12 24 0 10-8 14-14 8l-10-10H42L32 82c-6 6-14 2-14-8 0-12 4-24 12-24z"/><path d="M30 50h60c8 0 12 12 12 24 0 10-8 14-14 8l-10-10H42L32 82c-6 6-14 2-14-8 0-12 4-24 12-24zM38 60v12M32 66h12M80 60h0M86 66h0M60 50V36c0-6 8-6 8-12"/>`,
  triko: `<path class="a" d="M46 22 22 34l8 18 10-6v52h40V46l10 6 8-18-24-12c-2 6-8 10-14 10s-12-4-14-10z"/><path d="M46 22 22 34l8 18 10-6v52h40V46l10 6 8-18-24-12c-2 6-8 10-14 10s-12-4-14-10z"/><path d="M50 60h20" stroke-dasharray="4 4"/>`,
  lahev: `<path class="a" d="M46 44h28v50a6 6 0 0 1-6 6H52a6 6 0 0 1-6-6z"/><path d="M50 20h20v10H50zM52 30h16l6 14v50a6 6 0 0 1-6 6H52a6 6 0 0 1-6-6V44zM46 60h28M54 70l12 12M66 70 54 82"/>`,
  shaker: `<path class="a" d="M42 48h36l-4 50H46z"/><path d="M40 34h40v14H40zM42 48h36l-4 50H46zM44 28h32v6H44zM48 62h24M48 72h24M48 82h24"/>`,
  drzak: `<path d="M44 26v64a8 8 0 0 0 8 8h16a8 8 0 0 0 8-8V26"/><path class="a" d="M50 32h20v54H50z"/><path d="M44 44h32M44 64h32M44 84h32M36 54h8M36 74h8M30 50v28"/>`,
  ksiltovka: `<path class="a" d="M24 70c0-24 16-38 36-38s36 14 36 38z"/><path d="M24 70c0-24 16-38 36-38s36 14 36 38zM96 70c6 0 10 4 6 10H58M60 32v-4M60 70V40M42 70c0-14 6-26 18-30"/><circle cx="60" cy="27" r="3"/>`,
  sala: `<path class="a" d="M36 20h20v66H36z"/><path d="M36 20h20v66H36zM56 20c14 0 26 8 30 20v58H66V44c0-6-4-10-10-10M36 36h20M36 52h20M36 68h20M66 60h20M66 76h20M38 86v12M44 86v12M50 86v12M68 98v8M76 98v8M84 98v8"/>`,
  pyzamo: `<path class="a" d="M42 18 24 28l6 14 8-4v24h44V38l8 4 6-14-18-10c-2 4-6 6-10 6h-4c-4 0-8-2-10-6z"/><path d="M42 18 24 28l6 14 8-4v24h44V38l8 4 6-14-18-10c-2 4-6 6-10 6h-4c-4 0-8-2-10-6zM40 66h40l2 36H64l-4-24-4 24H38z"/><circle cx="60" cy="34" r="1.5"/><circle cx="60" cy="44" r="1.5"/>`,
  pantofle: `<path class="a" d="M22 74c0-10 8-16 20-16s16 8 16 14v14H30c-6 0-8-4-8-12z"/><path d="M22 74c0-10 8-16 20-16s16 8 16 14v14H30c-6 0-8-4-8-12zM22 80h36M62 64c0-10 8-16 20-16s16 8 16 14v14H70c-6 0-8-4-8-12zM62 70h36"/>`,
  ponozky: `<path class="a" d="M40 20h20v44l-20 30H28c-6 0-8-8-4-12l16-20z"/><path d="M40 20h20v44L40 94H28c-6 0-8-8-4-12l16-20zM40 30h20M66 26h20v44L72 92h-6c-4-2-4-8 0-10l0 0V26M66 36h20M46 42l4-6 4 6M46 50l4-6 4 6"/>`,
  starter: `<path class="a" d="M24 50h72v46H24z"/><path d="M24 50h72v46H24zM24 50l10-14h52l10 14M60 36v60M48 36l-6-14M72 36l6-14M36 64h12M72 64h12"/>`,
  pravitko: `<path class="a" d="M20 84 84 20l14 14-64 64z"/><path d="M20 84 84 20l14 14-64 64zM32 72l6 6M42 62l4 4M52 52l6 6M62 42l4 4M72 32l6 6M32 30l14 50M46 30 32 80M39 26v-6"/><circle cx="39" cy="28" r="3"/>`,
  tabulky: `<path class="a" d="M30 22h44l16 16v60H30z"/><path d="M30 22h44l16 16v60H30zM74 22v16h16M40 50h10v10H40zM50 50h10v10H50zM60 50h10v10H60zM70 50h10v10H70zM40 60h10v10H40zM70 60h10v10H70zM40 80h40"/>`,
  podlozka: `<rect class="a" x="16" y="38" width="88" height="52" rx="8"/><rect x="16" y="38" width="88" height="52" rx="8"/><path d="M72 52c0-6 4-10 10-10s10 4 10 10v14c0 6-4 10-10 10s-10-4-10-10zM82 42v12M26 76l12-10 10 6 14-14"/>`,
  monopoly: `<path class="a" d="M42 42h36v36H42z"/><path d="M20 20h80v80H20zM20 34h80M20 86h80M34 20v80M86 20v80M42 42h36v36H42zM50 66V54l10-6 10 6v12"/>`,
  karty: `<path class="a" d="M56 30l30 8-14 56-30-8z" transform="rotate(4 60 60)"/><path d="M28 34h32v52H28zM56 30l30 8-14 56-30-8zM38 46l6-6 6 6-6 6zM66 54c4-4 10 0 6 6l-8 8-4-12c0-2 2-4 6-2"/>`,
  otaznik: `<circle class="a" cx="60" cy="60" r="36"/><circle cx="60" cy="60" r="36"/><path d="M48 50c0-8 6-12 12-12s12 4 12 11c0 9-12 9-12 19M60 80v2"/>`,
  sachovnice: `<path d="M22 22h76v76H22z"/><g class="a"><path d="M22 22h19v19H22zM60 22h19v19H60zM41 41h19v19H41zM79 41h19v19H79zM22 60h19v19H22zM60 60h19v19H60zM41 79h19v19H41zM79 79h19v19H79z"/></g>`,
  puzzle: `<path class="a" d="M24 24h30v10a6 6 0 1 0 12 0V24h30v30H86a6 6 0 1 0 0 12h10v30H66V86a6 6 0 1 0-12 0v10H24V66h10a6 6 0 1 0 0-12H24z"/><path d="M24 24h30v10a6 6 0 1 0 12 0V24h30v30H86a6 6 0 1 0 0 12h10v30H66V86a6 6 0 1 0-12 0v10H24V66h10a6 6 0 1 0 0-12H24zM38 44l10-8 8 6 10-10 14 14"/>`,
  podtacek: `<circle class="a" cx="52" cy="66" r="28"/><circle cx="52" cy="66" r="28"/><circle cx="52" cy="66" r="20"/><circle cx="76" cy="44" r="22"/><path d="M68 50V38l8-6 8 6v12"/>`,
  med: `<path class="a" d="M36 48h48v44a6 6 0 0 1-6 6H42a6 6 0 0 1-6-6z"/><path d="M40 30h40v12H40zM36 42h48v50a6 6 0 0 1-6 6H42a6 6 0 0 1-6-6zM50 62l10-6 10 6v12l-10 6-10-6zM84 30c6 0 8 8 2 10"/>`,
  hrnek: `<path class="a" d="M30 36h46v50a10 10 0 0 1-10 10H40a10 10 0 0 1-10-10z"/><path d="M30 36h46v50a10 10 0 0 1-10 10H40a10 10 0 0 1-10-10zM76 48h6a10 10 0 0 1 0 20h-6M44 18c-4 6 4 8 0 14M58 18c-4 6 4 8 0 14"/>`,
  lampa: `<path class="a" d="M48 38h24v52H48z"/><path d="M48 38h24v52H48zM46 38l14-20 14 20M54 50h4M62 50h4M54 62h4M62 62h4M54 74h4M62 74h4M40 98h40M48 90v8M72 90v8"/>`,
  batoh: `<path class="a" d="M34 42c0-14 10-22 26-22s26 8 26 22v52a6 6 0 0 1-6 6H40a6 6 0 0 1-6-6z"/><path d="M34 42c0-14 10-22 26-22s26 8 26 22v52a6 6 0 0 1-6 6H40a6 6 0 0 1-6-6zM44 66h32v22H44zM44 74h32M50 20v-4h20v4M44 52l8-8 6 4 8-8 10 10"/>`,
  plechacek: `<path class="a" d="M30 40h46v46a8 8 0 0 1-8 8H38a8 8 0 0 1-8-8z"/><path d="M30 40h46v46a8 8 0 0 1-8 8H38a8 8 0 0 1-8-8zM28 40h50M76 50h8a8 8 0 0 1 0 16h-8M40 74l8-12 6 8 6-6 8 10"/>`,
  termoska: `<path class="a" d="M44 40h32v54a6 6 0 0 1-6 6H50a6 6 0 0 1-6-6z"/><path d="M48 18h24v14H48zM46 32h28v8H46zM44 40h32v54a6 6 0 0 1-6 6H50a6 6 0 0 1-6-6zM44 56h32M44 84h32"/>`,
  taska: `<path class="a" d="M28 46h64l-6 52H34z"/><path d="M28 46h64l-6 52H34zM44 46V36a16 16 0 0 1 32 0v10M48 76l12-10 12 10M60 66v18"/>`,
  telefon: `<rect class="a" x="38" y="16" width="44" height="88" rx="10"/><rect x="38" y="16" width="44" height="88" rx="10"/><circle cx="52" cy="30" r="5"/><path d="M50 72l10-12 10 12M60 60v20"/>`,
  penezenka: `<path class="a" d="M20 30h40v64H20z"/><path d="M20 30h40v64H20zM60 30h40v64H60zM66 44h28M66 54h28M66 64h20M30 40h20v40H30zM60 30v64"/><circle cx="40" cy="48" r="3"/>`,
  notebook: `<path class="a" d="M26 30h68v46H26z"/><path d="M26 30h68v46H26zM16 84h88l-6 10H22zM50 50l10-8 10 8M60 42v18"/>`,
  tablet: `<rect class="a" x="22" y="26" width="76" height="68" rx="8"/><rect x="22" y="26" width="76" height="68" rx="8"/><path d="M22 52h76M52 26v-6h16v6"/><path d="M32 70h56" stroke-dasharray="4 4"/>`,
  /* služby */
  "3d": `<path class="a" d="M44 72h32l-4 10H48z"/><path d="M22 20h76v80H22zM22 34h76M34 34v4h52v-4M60 38v10M54 48h12l-3 6h-6zM44 72h32l-4 10H48zM30 92h60"/>`,
  darek: `<path class="a" d="M26 50h68v14H26z"/><path d="M26 50h68v14H26zM32 64h56v34H32zM60 50v48M60 50c-6-14-24-18-24-6 0 6 12 6 24 6 12 0 24 0 24-6 0-12-18-8-24 6"/>`,
  jmeno: `<path class="a" d="M30 70 74 26l12 12-44 44-16 4z"/><path d="M30 70 74 26l12 12-44 44-16 4zM68 32l12 12M22 98h76"/>`,
  dilna: `<path class="a" d="M22 56h76v42H22z"/><path d="M22 56h76v42H22zM22 56l14-30h48l14 30M48 98V74h24v24M36 64h8M76 64h8"/>`,
  poukaz: `<path class="a" d="M18 38h84v18a6 6 0 0 0 0 12v18H18V68a6 6 0 0 0 0-12z"/><path d="M18 38h84v18a6 6 0 0 0 0 12v18H18V68a6 6 0 0 0 0-12zM78 38v48" stroke-dasharray="4 4"/><path d="M32 54h30M32 66h20"/>`,
};

function ikona(nazev, extraTrida = "") {
  const obsah = IKONY[nazev] || IKONY.starter;
  return `<svg class="ilu ${extraTrida}" viewBox="0 0 120 120" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">${obsah}</svg>`;
}
