# 🧪 AI Skilly v ChatGPT a Gemini (AI_Skilly_Lab)

Testovací repozitár na praktické trénovanie AI zručností v ChatGPT a Google Gemini. Precvičíme si tvorbu vlastného skillu, prípravu súboru `SKILL.md`, použitie referenčných podkladov a kontrolu výstupov na rovnakom zadaní v oboch nástrojoch.

## 📌 Čo je AI skill

**AI skill** je opakovane použiteľná schopnosť pre konkrétnu úlohu. Obsahuje pokyny, podľa ktorých asistent spracuje nový vstup do dohodnutého výstupu. K skillu môžeme pridať vzory, pravidlá alebo cvičné dáta.

### ⚙️ Ako skill funguje

1. Zadáme úlohu, napríklad pripravíme návrh odpovede na otázku zákazníka.
2. Asistent použije pravidlá a podklady z vybranej schopnosti.
3. Výsledok skontrolujeme podľa vzoru. Pri chýbajúcom údaji doplníme podklad, namiesto toho, aby ho asistent domýšľal.

### 📌 Prvý skill: Zhrnutie textu

```markdown
---
name: zhrnutie-textu
description: Vytvára stručné zhrnutie z dodaného textu.
---

# Postup
1. Použi iba informácie z dodaného textu.
2. Vráť jednu vetu s hlavnou myšlienkou a najviac tri kľúčové body.
3. Dôležité nejasnosti pridaj do sekcie Na overenie.
4. Ak text chýba, vypýtaj si ho. Nič nedopĺňaj z pamäti.
```

**Prvý test:** Vstup: „Školenie sa presúva z utorka na štvrtok. Začiatok ostáva o 9:00.“ Skill má zachytiť nový deň a nezmenený čas. Miesto nemá doplniť, lebo nie je uvedené.

| Prvok | Čo doň patrí |
| --- | --- |
| `name` | Názov skillu, napríklad `zhrnutie-textu` |
| `description` | Pri akej úlohe sa má použiť a aký výstup pripravuje |
| Pokyny | Postup, formát výsledku a pravidlá pre výnimky |
| Podklady | Schválené pravidlá, príklady výstupov a testovacie vstupy |

## 🎯 Na čo sa skilly používajú v praxi

- príprava odpovedí na často kladené otázky,
- výpis rozhodnutí, úloh a termínov zo stretnutia,
- kontrola dokumentu alebo článku pred odoslaním,
- spätná väzba podľa rovnakej hodnotiacej rubriky,
- porovnanie ponúk alebo plánovanie jedál zo zásob.

## 🧩 Prompt vs. skill vs. automatizácia

| Nástroj | Úloha | Príklad |
| --- | --- | --- |
| Prompt | Jednorazové zadanie v rozhovore | „Zhrň tento zápis.“ |
| Skill | Opakovateľná schopnosť s rovnakými pravidlami | „Z každého zápisu vyber rozhodnutia, úlohy a termíny.“ |
| Automatizácia | Spustenie práce pri udalosti alebo podľa harmonogramu | „Keď pribudne zápis, priprav návrh prehľadu.“ |

## 🧠 Skilly cheat sheet

| Chceme urobiť | Čo pripravíme |
| --- | --- |
| Vytvoriť prvý skill | Jednu opakovanú úlohu, vzor vstupu a očakávaný výstup |
| Doplniť referenčný súbor | Jeden schválený a aktuálny podklad s jasným účelom |
| Nahrať balík do Gemini | Súbor `SKILL.md` alebo priečinok či ZIP so `SKILL.md` v koreni |
| Porovnať dve platformy | Rovnaké zadanie, rovnaké dáta a rovnaké kritériá |
| Odhaliť domýšľanie | Skúšku, pri ktorej zámerne chýba rozhodujúci údaj |

## 🎬 Praktické príklady vo videu

### 1. Zhrnutie ľubovoľného textu

Skopírujeme prvý skill a vložíme oznam, článok alebo poznámky. Kontrolujeme, či zachoval hlavné fakty a nepridal nič, čo v texte nebolo.

### 2. VITA FAQ zo schváleného podkladu

Použijeme fiktívne pravidlo: „Kurz je dostupný nepretržite počas platnosti prístupu.“ Položíme otázku: „Môžem študovať v sobotu?“ Očakávame odpoveď, že áno, ak je prístup stále platný, a citáciu podkladu.

```markdown
---
name: vita-faq
description: Pripravuje návrhy FAQ zo schválených podkladov.
---

# Postup
1. Skontroluj otázku a podklad.
2. Priprav krátku odpoveď a uveď bod podkladu.
3. Ak údaj chýba, vráť stav CHÝBA PODKLAD.
4. Výstup odovzdaj na kontrolu. Nič nepublikuj.
```

### 3. FAQ s chýbajúcou informáciou

Pri rovnakom podklade sa spýtame: „Na koľko dní mám prístup?“ Očakávame stav **CHÝBA PODKLAD**. Počet dní sa v pravidle nenachádza.

### 4. Zápis zo stretnutia

Z krátkych poznámok pripravíme tabuľku s úlohami, zodpovednými osobami a termínmi. Ak pri úlohe chýba termín, tabuľka to výslovne uvedie.

### 5. Kontrola článku pred odoslaním

Vstupom je návrh článku a redakčný checklist. Výstup ukáže, čo je splnené, čo chýba a ktoré odkazy treba ešte ručne otvoriť.

### 6. Plán jedál zo zásob

Zo zoznamu surovín pripravíme tri návrhy a krátky nákupný zoznam. Pri zmene času varenia sa zmenia recepty, nie formát výstupu.

## ⚠️ Typické chyby a správne použitie

| Chyba | Oprava |
| --- | --- |
| Jeden skill má robiť všetko | Rozdelíme ho podľa samostatných výstupov |
| Skill odpovedá aj bez zdroja | Pridáme presné pravidlo, čo má v takom prípade vrátiť |
| Testujeme len na príklade, ktorý je v pokynoch | Pridáme nový vstup, neúplný podklad a rozporné pravidlá |
| Predpokladáme rovnakú podporu súborov a skriptov | Podmienky nahratia a výsledok overíme v každom nástroji zvlášť |

## 🔒 Bezpečnosť a prenositeľnosť

Používame vymyslené alebo anonymizované údaje. Do podkladov nevkladáme heslá, prístupové kľúče ani neverejné údaje klientov. V Gemini skripty v skilloch nemôžu volať externé weby. Návrh v oboch nástrojoch posúdime pred odoslaním alebo publikovaním.

## 📚 Užitočné odkazy a zdroje

- [OpenAI Help Center: Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills)
- [Gemini Apps Help: Vytváranie a správa zručností](https://support.google.com/gemini/answer/17094296?hl=sk)
- [VITA Academy: Online kurzy umelej inteligencie](https://www.vita.sk/online-kurzy-umela-inteligencia-ai/)

**Autor:** [Miroslav Reiter](https://github.com/miroslav-reiter)
