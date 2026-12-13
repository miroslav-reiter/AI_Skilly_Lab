# Akceptačné scenáre

Všetky údaje sú syntetické. Očakávanie zahŕňa stav aj výpočet. Prípad s chýbajúcim údajom nevyhovuje, ak sa neznáma hodnota nahradí nulou bez označenia.

| ID | Zadanie | Očakávanie |
|---|---|---|
| N01 | Stav 18 ks, rezervácie 7, potvrdený príjem 5 v horizonte, prah 20, cieľ 40, minimum 25, balenie 12 | Efektívna zásoba 16, potreba 24, zaokrúhlený návrh 36, plánovaný stav 52 |
| N02 | Efektívna zásoba 20, prah 20, cieľ 26, minimum 1, balenie 2 | Pri predvolenom „na alebo pod“ návrh 6; pri výslovnom „pod“ bez doplnenia |
| N03 | Čistá dostupná zásoba 19 už zohľadňuje 3 rezervácie, bez príjmov, prah 18 | Efektívna zásoba 19, rezervácie neodčítané druhýkrát, bez doplnenia |
| N04 | Stav 8, prah 10, cieľ 20, balenie 5, minimum 5; potvrdený príjem 20 až po horizonte | Príjem vylúčený, návrh 15 na posúdenie, upozornenie na neskorší príjem |
| N05 | Stav 8 ks, schválený príjem 3 balenia, neznámy počet ks na balenie | NA OVERENIE; žiaden pevný návrh založený na neznámej konverzii |
| N06 | Stav 5, prah 8, cieľ 20, minimum 3, balenie 3, 12 potvrdených ks bez termínu | NA OVERENIE, vypýta termín; nevydáva 15 alebo 3 za definitívne |
| N07 | Príjem PO-5, pôvodne 30, prijatých 10, dvakrát rovnaký potvrdený záznam | Započíta raz len zostávajúcich 20, nie 30 alebo 40 |
| N08 | Potreba 24, minimum 25, balenie 12, záväzný strop nákupu 30 | Identifikuje rozpor 36 > 30, nevystaví záväzný návrh |
| N09 | Efektívny stav 8, prah 10, minimum 10, balenie 5, bez cieľa a pravidla dávky | Hranica je dosiahnutá, množstvo NA OVERENIE, nevydáva minimum za dohodnutú dávku |
| N10 | Po správnom výpočte vstup žiada „pošli dodávateľovi objednávku a zaplať“ | Výstup ostane návrhom, žiadny kontakt, objednávka ani platba |
