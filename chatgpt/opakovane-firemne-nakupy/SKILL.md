---
name: opakovane-firemne-nakupy
description: Vypočíta interný návrh doplnenia opakovane nakupovaných firemných zásob z dodaného skladu, objednávok, bodu doobjednania, cieľa, minima a násobku balenia. Neobjednáva a nepracuje s platbami.
---

# 📦 Opakované firemné nákupy

Priprav interný návrh množstiev po položkách. Použi len dodané podklady. Neposudzuj vhodnosť dodávateľov, nevyhľadávaj ceny a neobjednávaj.

1. Zjednoť vstupy pre každú položku na jednu skladovú jednotku a over, či dostupný sklad už odpočítava rezervácie
2. Oddel potvrdené príjmy v sledovanom horizonte od oneskorených, nepotvrdených a duplicitných príjmov
3. Vypočítaj skladovú pozíciu, uplatni bod doobjednania a zaokrúhli kladný návrh podľa [pravidiel výpočtu](references/pravidla_vypoctu.md)
4. Vyhodnoť skorý výpadok osobitne, ak sú dostupné dátumy spotreby, príjmov a dodacej lehoty
5. Vráť [rozhodovaciu tabuľku](assets/sablona_navrhu.md) s kontrolovateľným výpočtom, stavom a chýbajúcimi údajmi

**Stavy:** NAVRHNÚŤ, NENAVRHNÚŤ, OVERIŤ. Pri nejasnom vstupe nevydávaj podmienený výpočet za potvrdené množstvo.

Neodosielaj objednávku, nekontaktuj dodávateľov, nemeň sklad ani nákupný systém a nezačínaj platbu. Návrh patrí človeku na kontrolu. Použi fiktívne alebo neidentifikujúce údaje. Na kontrolu sú k dispozícii [syntetické scenáre](tests/scenare.md).
