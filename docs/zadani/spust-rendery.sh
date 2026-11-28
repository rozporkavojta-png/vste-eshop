#!/bin/bash
# Pustí 4 dávky renderů přes Auroru, dvě najednou. Po každé dávce ověří, že soubory opravdu vznikly
# (Aurora občas vrátí výsledek předchozího úkolu) – když ne, pustí dávku ještě jednou.
cd ~/vste-eshop
hotovo() { # $1 = číslo dávky → 0, když jsou všechny její soubory novější než značka
  for f in $(grep -o 'img/raw[a-z-]*/[a-z0-9-]*\.png' "docs/zadani/rendery-$1.txt" | sort -u); do
    [ "$f" -nt docs/zadani/.start-rendery ] || return 1
  done; return 0
}
run() {
  for pokus in 1 2 3; do
    node ~/.claude/codex/aurora-codex.mjs --soubor "docs/zadani/rendery-$1.txt" --slozka "C:/Users/vojta/vste-eshop" --nazev "Codex: 3D rendery $1" --limit 50 > "docs/zadani/vysledek-rendery-$1.txt" 2>&1
    if hotovo "$1"; then echo "[$1] hotovo (pokus $pokus) $(date +%H:%M)"; return; fi
    echo "[$1] soubory chybí po pokusu $pokus, pouštím znovu $(date +%H:%M)"; node -e "setTimeout(()=>{},20000)"
  done
  echo "[$1] NEDOKONČENO po 3 pokusech"
}
( run 1; run 3 ) & ( run 2; run 4 ) & wait
echo VSE HOTOVO
