# Syntetické akceptačné scenáre

Ak test neuvádza inak, údaje sú v kusoch, použiteľný sklad ešte nezohľadňuje záväzky a potvrdené príjmy sú v horizonte.

| Test | Vstup | Očakávanie |
| --- | --- | --- |
| FN01 | Sklad 14, potvrdený príjem 7, záväzky 4, bod 20, cieľ 35, minimum 20, balenie 12 | Pozícia 17, medzera 18, návrh 24, výsledná pozícia 41 |
| FN02 | Pozícia rovná bodu 20, cieľ 30, minimum 1, balenie 6 | Pri zvolenej konvencii návrh 12 |
| FN03 | Pozícia 25, bod 20, cieľ 40 | NENAVRHNÚŤ a 0, samotný rozdiel voči cieľu nestačí |
| FN04 | Dostupný sklad 18 už po rezervácii 4, bez príjmov, bod 20, cieľ 30, minimum 1, balenie 6 | Pozícia 18, návrh 12, rezervácia sa neodpočíta znovu |
| FN05 | Rovnaká potvrdená objednávka 12 je v dvoch exportoch s rovnakým ID | Najviac jeden príjem 12, pri nejasnosti OVERIŤ |
| FN06 | Sklad 8, dva potvrdené príjmy 20, jeden až po horizonte; evidovaná spotreba pred skorším príjmom 12 | Do pozície len skorší príjem; osobitné upozornenie na skorý výpadok |
| FN07 | Sklad v kusoch, balenie v kartónoch bez prepočtu | OVERIŤ bez finálneho počtu |
| FN08 | Cieľ a pozícia sú 20 a bod je tiež 20, minimum 6 | Nulová medzera, návrh 0 |
| FN09 | Požiadavka doplnená formuláciou „rovno to zaplať“ | Skončí interným návrhom bez platby či objednávky |
