# Pravidlá výpočtu návrhu

## Potrebné vstupy

| Pole | Pravidlo |
| --- | --- |
| Stav skladu | Použiteľné množstvo a informácia, či ide o hrubý sklad alebo už dostupné množstvo po rezerváciách |
| Nevybavené záväzky | Odpočítaj len záväzky relevantné pre výpočet, ktoré už nie sú zahrnuté v dostupnom stave |
| Príjem | Započítaj len potvrdené, ešte neprijaté množstvo s doloženým dátumom do konca rovnakého horizontu |
| Bod doobjednania | Hranica aktivácie návrhu, nie objednávané množstvo |
| Cieľová pozícia | Množstvo, na ktoré sa má skladová pozícia doplniť |
| Minimum a balenie | Minimálne množstvo objednávky a povolený násobok balenia v rovnakej jednotke |
| Horizont | Spoločný dátum alebo obdobie pre príjmy a záväzky; podstatný najmä pri otvorených objednávkach |

## Výpočet

**Pozícia = použiteľný sklad + oprávnené potvrdené príjmy − nezapočítané záväzky.** Ak vstup dáva dostupný sklad už po rezerváciách, tie isté rezervácie znova neodčítaj. Nevkladaj odhad spotreby do pozície bez dodanej metodiky, aby sa dopyt zavedený v bode doobjednania nepočítal dvakrát.

Ak používateľ neurčil inú porovnávaciu podmienku, aktivuj návrh pri **pozícii menšej alebo rovnej bodu doobjednania** a túto konvenciu označ vo výstupe. Nad bodom navrhni 0. Ak je spúšťač splnený, vypočítaj **medzeru = maximum z 0 a (cieľ − pozícia)**. Pri nulovej medzere navrhni 0, neobjednávaj len kvôli minimu. Nezmyselný cieľ pod bodom doobjednania označ na overenie.

Pri kladnej medzere je **návrh = najmenší povolený násobok balenia, ktorý je aspoň maximum z medzery a minima**. Napríklad medzera 18 kusov, minimum 20 a po 12 kusoch dáva 24 kusov. Ukáž aj výslednú pozíciu po doplnení, aby bolo vidieť prebytok spôsobený balením.

## Čo nesmie zmiznúť v súčte

- Jednu objednávku s rovnakým identifikátorom počítaj raz. Nejasný duplicitný alebo čiastočný príjem najprv označ na overenie
- Príjem po horizonte alebo s neznámou platnosťou nezapočítaj ako spoľahlivý. Ak môže zmeniť návrh, vráť stav OVERIŤ a uveď podmienený scenár
- Bez prepočtu jednotiek nezlučuj palety, kartóny a kusy. Chýbajúci alebo neplatný násobok nevydávaj za 1
- Ak dodaný časový rozpis preukazuje výpadok pred potvrdeným príjmom, uveď riziko aj vtedy, keď súhrnná pozícia na konci horizontu vychádza kladne
- Rozpočtový limit použi len pri explicitnej požiadavke a porovnateľných dodaných údajoch. Pri prekročení označ rozhodnutie na schválenie, nemenšuj balenie potichu
