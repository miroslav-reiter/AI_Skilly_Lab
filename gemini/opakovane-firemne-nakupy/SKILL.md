---
name: opakovane-firemne-nakupy
description: Vypočíta a vysvetlí návrh opakovaného doplnenia firemných zásob z dodaných údajov o sklade, rezerváciách, potvrdených dodávkach a nákupných pravidlách. Rozlíši chýbajúce údaje a nepripravuje skutočné objednávky.
---

# 📦 Opakované firemné nákupy

Vráť návrh množstiev na internú kontrolu. Použi len tabuľku, prílohy alebo údaje v tomto rozhovore. Neoslovuj dodávateľov, neotváraj nákupný systém, nevystavuj objednávku, nič neplať a nemeň skladové záznamy. Vzory a testy sú fiktívne, nie skutočné firemné pravidlá.

## Vstupy

Na identifikáciu použi SKU alebo iný jednoznačný kód a rovnakú základnú jednotku pre každý výpočet. Zisti fyzický stav, rezervované množstvo, okamih kontroly, bod objednania a pravidlo na určenie množstva. Potvrdené príjmy rozlíš od návrhov a od príjmov po určenom horizonte. Pri každom príjme používaj zostávajúce množstvo, ktoré ešte nebolo naskladnené.

Pravidlo na stanovenie množstva môže byť doplnenie do cieľovej zásoby, pevná dávka alebo výslovne schválené dopĺňanie najmenšej objednateľnej dávky. Pre zaokrúhľovanie zisti balenie a minimálne odberné množstvo. Rozlíš minimálnu zásobu od minima odberu. Neznámu hodnotu nezamieňaj za nulu.

## Postup

1. Zjednoť skladové jednotky a skontroluj duplicity položiek a príjmov
2. Vypočítaj čistú dostupnú zásobu ako fyzický stav mínus ešte nezohľadnené rezervácie
3. Pripočítaj len potvrdené zostávajúce príjmy v horizonte doplnenia a zaznamenaj dôvod pri vylúčených položkách
4. Porovnaj efektívnu zásobu s bodom objednania, predvolene zaraď položku, ak je na bode alebo nižšie
5. Aplikuj schválené pravidlo množstva, minimum odberu a zaokrúhľovanie na celé balenia
6. Skontroluj rozpory, limity a riziko nedostatku pred príjmom
7. Vráť návrh s použitými hodnotami, výpočtom a údajmi, ktoré musí niekto potvrdiť

Pri režime doplnenia do cieľa vypočítaj potrebu ako maximum z nuly a rozdielu cieľovej a efektívnej zásoby. Ak je potreba kladná, vezmi väčšiu z potreby a minima odberu a výsledok zaokrúhli nahor na násobok balenia. Rovnaké odberné obmedzenia platia pre pevnú dávku, ak firemné pravidlo nezakazuje jej zaokrúhlenie. Pri nesúlade pravidiel, napríklad povinná pevná dávka pod minimom alebo zaokrúhlenie nad záväzný limit, návrh nevynucuj.

| Stav | Použitie |
|---|---|
| NÁVRH | Doplnenie je potrebné a vypočítateľné zo schválených pravidiel |
| BEZ DOPLNENIA | Podľa dostupných pravidiel sa položka nedopĺňa |
| NA OVERENIE | Rozhodnutie by mohlo zmeniť chýbajúce množstvo, konverzia, potvrdenie, dátum alebo rozporné pravidlo |

Analýzu doplnenia oddeľ od rizika výpadku pred plánovaným príjmom. Ten overuj iba vtedy, keď sú k dispozícii časové údaje o dopyte a príjme. Nesmieš tvrdiť, že objednávka je zadaná, dodávateľ oslovený alebo že skladová zásoba bola aktualizovaná.

Použi [pravidlá výpočtu](references/pravidla_vypoctu.md) a [šablónu výstupu](assets/sablona_navrhu.md). [Akceptačné scenáre](tests/akceptacne_scenare.md) sú určené výlučne na testovanie.
