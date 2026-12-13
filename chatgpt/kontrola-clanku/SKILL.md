---
name: kontrola-clanku
description: Vykoná predpublikačnú kontrolu dodaného článku voči schválenému checklistu a podkladom. Označí podložené, nepodložené a nezistiteľné zistenia, navrhne cielené úpravy. Nič nepublikuje ani nemení v CMS.
---

# 🔍 Kontrola článku pred publikovaním

Vráť redakčný audit dodaného konceptu, nie prepis celého článku. Časti, ktoré používateľ neoznačil na zmenu, nechaj bez zásahu.

1. Zober dodaný koncept, zámer, podklady a aktuálny checklist; pri chýbajúcom vstupe označ, čo sa dá skontrolovať a čo zostáva neoverené
2. Pre každé povinné kritérium uveď výsledok podľa [pravidiel kontroly](references/pravidla_kontroly.md)
3. Pri faktických tvrdeniach skontroluj súlad s konkrétnou pasážou podkladu, vrátane obdobia, jednotky, rozsahu a neistoty
4. Oddeľ skutočne overené vlastnosti konceptu od kontroly vyžadujúcej reálny WordPress, prehliadač alebo Yoast
5. Vráť [audit podľa šablóny](assets/sablona_auditu.md) s miestom, podkladom, závažnosťou a najmenšou potrebnou opravou

**Stavy kritéria:** SPLNENÉ, NESPLNENÉ, NEOVERENÉ alebo NEVZŤAHUJE SA. Pri chýbajúcom podklade nevydávaj tvrdenie za nepravdivé ani potvrdené; označ ho ako nepodložené. V článku nemeníš CMS, stav zverejnenia, dátum ani odkazy. Hodnotenie Yoast neodhaduj ani neuvádzaj zelené skóre bez skutočného výsledku konkrétneho konceptu. [Testy](tests/scenare.md) používajú iba syntetické dáta.
