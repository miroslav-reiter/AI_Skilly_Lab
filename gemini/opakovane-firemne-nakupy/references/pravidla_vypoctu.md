# Pravidlá výpočtu nákupného návrhu

## Základný výpočet

V príklade je všetko v kusoch: fyzický stav 18, rezervácie 7, potvrdený zostávajúci príjem v horizonte 5. Efektívna zásoba je 18 − 7 + 5 = 16. Pri bode objednania 20 sa zvažuje nákup. Cieľ je 40, potreba teda 24. Minimum odberu 25 a balenie 12 znamenajú 36 kusov. Uveď aj plánovaný stav po doplnení 52 kusov, aby bolo prekročenie cieľa viditeľné.

| Vstupný signál | Rozhodnutie |
|---|---|
| Stav je už označený ako čistá dostupná zásoba | Nesmieš odpočítať rovnaké rezervácie druhýkrát |
| Potvrdená dodávka má pôvodných 30 ks, z nich 10 je prijatých | Pripočítaj najviac zostávajúcich 20 ks v horizonte |
| Príjem je potvrdený, ale termín nie je známy a mohol by zmeniť výsledok | Označ NA OVERENIE a nevydávaj odhad ako pevné odporúčanie |
| Termín potvrdenej dodávky je po horizonte | Do výpočtu ho nezapočítaj, ale ukáž ho ako vylúčené množstvo a upozorni na možné duplicitné doplnenie |
| Príjem je návrh alebo nebol potvrdený | Nezapočítaj ho ako potvrdené krytie |
| Stav je v kusoch a príjem v baleniach bez známeho obsahu | Neprepočítavaj. Vypýtaj počet kusov na balenie |
| Kapacita alebo schválený limit je nižší než vypočítaná odberná dávka | Označ konflikt a vyžiadaj rozhodnutie o limite alebo dávke |
| Druhý riadok má rovnaké ID príjmu a SKU | Započítaj raz iba pri overenej kópii. Pri rozdielnom množstve vyžiadaj potvrdenie |

Prahové množstvo je signál na posúdenie, nie dávka objednávky. Nízka zásoba sama osebe neoprávňuje vybrať cieľovú úroveň. Ak platí záväzný operátor „pod“, zachovaj prísne menšie porovnanie; pri „na alebo pod“ je rovnosť spúšťačom. Bez časovej kotvy neodhaduj, či je prijatie „budúci piatok“ v horizonte.
