/* Pravidla karetní hry Zkouškové (podle Terčina souboru z 28. 11. 2026). Ukazují se na detailu produktu „zkouskove“. */
const PREDMETY_HRY = [
  ["Matematika", "všichni", 9, 6], ["Pružnost a pevnost", "stavaři, strojaři", 8, 6], ["Statika", "stavaři", 7, 5], ["Strojnictví", "strojaři", 7, 5],
  ["Programování", "ajťáci", 7, 5], ["Mikroekonomie", "ekonomové", 7, 5], ["Účetnictví", "ekonomové", 6, 4], ["Fyzika", "stavaři, strojaři", 6, 4],
  ["Právo", "ekonomové, logistici", 6, 4], ["Stavební materiály", "stavaři", 6, 4], ["Logistika", "logistici", 5, 3], ["Dopravní systémy", "logistici", 5, 3],
  ["Marketing", "ekonomové", 5, 3], ["Databáze", "ajťáci", 5, 3], ["Angličtina", "všichni", 4, 3], ["Informatika", "všichni", 4, 2], ["Seminář", "všichni", 3, 2], ["Tělocvik", "všichni", 3, 2],
];
const PRAVIDLA_HRY = `
<section class="pravidla" aria-labelledby="pravidla-nadpis">
  <div class="pravidla-uvod">
    <div>
      <p class="nadpisek">Karetní hra · 2–5 hráčů · 18+ · 30 min</p>
      <h2 id="pravidla-nadpis">Přežiješ zkouškové?</h2>
      <p class="pravidla-lead">Zapiš si předměty, nauč se je a slož je dřív než ostatní. Kdo první nasbírá <b>20 kreditů</b>, vyhrává. Těžké předměty dávají víc kreditů, ale snadno na nich pohoříš.</p>
    </div>
    <img src="img/terka3/hra-2-karty.jpg" alt="Pět typů karet: předmět, učení, útok, obrana a akce" width="1200" height="900" loading="lazy">
  </div>
  <div class="pravidla-telo">
    <div class="akordeony">
      <details open><summary>1. Příprava – obor</summary>
        <p>Každý si vylosuje <b>kartu oboru</b> (Ekonom, Stavař, Strojař, Logistik, Ajťák). Předměty svého oboru se učíš snáz: potřebují o <b>1 bod méně</b>.</p></details>
      <details><summary>2. Zápis předmětů</summary>
        <ol><li>Na stůl se vyloží předměty lícem nahoru: <b>dvakrát tolik, kolik je hráčů, + 1</b>.</li>
          <li>Hráči si berou po jednom <b>hadovitě</b> (1–2–3–3–2–1…), dokud nemá každý <b>3 předměty</b>.</li>
          <li>Zbylé předměty tvoří <b>nabídku</b> – odtud si později bereš nové.</li></ol>
        <p>Tady se rozhoduje: vzít Matematiku za 6 kreditů, která potřebuje 9 bodů, nebo „bonbónek“ Tělocvik za 2? Sebrat soupeři předmět jeho oboru?</p></details>
      <details><summary>3. Předměty – body a kredity</summary>
        <div class="tabulka-obal"><table><thead><tr><th>Předmět</th><th>Obor</th><th>Bodů</th><th>Kreditů</th></tr></thead>
          <tbody>${PREDMETY_HRY.map(r => `<tr><th>${r[0]}</th><td>${r[1]}</td><td class="cislo">${r[2]}</td><td class="cislo">${r[3]}</td></tr>`).join("")}</tbody></table></div></details>
      <details><summary>4. Tah</summary>
        <ol><li><b>Lízni 2 karty</b> (v ruce max. 6).</li>
          <li><b>Zahraj až 2 karty</b>: učení pod svůj předmět, útok na soupeře, obranu nebo akci.</li>
          <li><b>Jdi na termín</b> s jedním předmětem, který má dost bodů, a hoď kostkou. Lehký předmět (3–5 bodů): neuspěješ jen na <b>1</b>. Střední (6–7 bodů): neuspěješ na <b>1–2</b>. Těžký (8–9 bodů): neuspěješ na <b>1–3</b>. Každý bod učení <b>navíc</b> ti hranici sníží o 1.</li>
          <li><b>Splněno:</b> předmět si dáš stranou (kredity), učení odhodíš a z nabídky si <b>zapíšeš nový předmět</b>.</li>
          <li><b>Nesplněno:</b> opravný termín – odhoď nejvyšší kartu učení z předmětu. Při druhém neúspěchu předmět <b>propadá</b> a zapíšeš si jiný z nabídky.</li></ol></details>
      <details><summary>5. Útoky, obrany, akce</summary>
        <ul><li><b>Párty na koleji</b> – soupeř příští tah zahraje jen 1 kartu. <i>„Jen na jedno.“</i></li>
          <li><b>Prokrastinace</b> – soupeř odhodí 1 kartu učení. <i>„Nejdřív si uklidím stůl. A celý byt.“</i></li>
          <li><b>Ztracený ISIC</b> – soupeř nesmí příští tah na termín. <i>„Byl v bundě. Nebo v jiné bundě.“</i></li>
          <li><b>Přetažení předmětu</b> – vezmi si soupeřův předmět, na kterém nemá žádné učení. <i>„Kapacita naplněna.“</i></li>
          <li><b>Výpisky</b> (obrana) – zruš útok. <i>„Polovině nerozumíš, ale berou se.“</i></li>
          <li><b>Káva</b> (akce) – zahraj v tahu o kartu víc. <i>„Třetí dnes. Ale kdo to počítá.“</i></li>
          <li><b>Konzultace</b> (akce) – opakuj hod na termínu. <i>„Šel ses jen zeptat. Odcházíš se dvěma úkoly navíc.“</i></li></ul></details>
      <details><summary>6. Konec hry</summary>
        <p>Kdo první dosáhne <b>20 kreditů</b>, vyhrává. Kdo to zvládne bez jediného opravného termínu, vyhrává <b>s vyznamenáním</b> (a smí se tím chlubit do konce semestru).</p></details>
      <details><summary>Co je v krabičce</summary>
        <p><b>93 karet:</b> 5 oborů · 18 předmětů · 36 učení (+1 ×14, +2 ×14, +3 ×8) · 16 útoků · 10 obran · 8 akcí. K tomu kostka a žetony Splněno.</p>
        <p>Pro firmy a střední školy umíme zakázkovou edici s vlastními předměty a hláškami.</p></details>
    </div>
    <img src="img/terka3/hra-5-tah.jpg" alt="Hrací plocha jednoho hráče: tři předměty s kartami učení a karta oboru" width="1200" height="900" loading="lazy">
  </div>
</section>`;
