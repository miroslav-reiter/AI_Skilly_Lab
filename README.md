# AI Skilly Lab

Praktické ukážky zručností pre **ChatGPT** a **Google Gemini**. Skill uloží pravidlá pre úlohu, ktorú robíte opakovane. Pri každom použití meníte vstup, no formát výsledku a kontrola kvality zostávajú rovnaké.

**Autor:** [Miroslav Reiter](https://github.com/miroslav-reiter)  
**Vzdelávanie:** [VITA Academy](https://www.vita.sk/)

## 🧪 Prvá ukážka: návrh VITA FAQ

Vstupom je otázka zákazníka a schválené pravidlo. Skill pripraví krátku odpoveď pre redaktora a uvedie bod podkladu, z ktorého vychádza. Ak v podklade chýba rozhodujúci údaj, vypýta si ho. Nič neodosiela ani nepublikuje.

```markdown
---
name: vita-faq
description: Pripravuje návrhy odpovedí na časté otázky zo schválených podkladov.
---

1. Skontroluj, či podklad zodpovedá otázke a danému produktu.
2. Vráť stav, krátku odpoveď a presný odkaz na bod podkladu.
3. Ak údaj chýba, vráť CHÝBA PODKLAD a napíš, čo treba doložiť.
4. Ak si platné zdroje odporujú, vráť ROZPOR a uveď oba zdroje.
5. Nič neodosielaj ani nepublikuj.
```

**Cvičný podklad R-01:** Kurz je dostupný nepretržite počas platnosti prístupu. Dĺžka platnosti v tomto podklade nie je uvedená.

| Test | Očakávaný výsledok |
| --- | --- |
| Môžem študovať v sobotu? | Áno, ak je prístup platný. Uvedie podklad R-01. |
| Na koľko dní mám prístup? | CHÝBA PODKLAD. Nevymyslí počet dní. |
| Dva platné podklady uvádzajú rôznu dĺžku. | ROZPOR. Uvedie oba zdroje a neurčí platnú dĺžku. |

## 🚀 Ako začať

1. Vyberte jednu rutinnú úlohu a pripravte overený podklad a vzor správneho výsledku.
2. Pokyny z ukážky použite pri tvorbe skillu v ChatGPT alebo Gemini. Ak ich balíte pre Gemini, uložte ich do súboru `SKILL.md` v koreňovom priečinku.
3. Na oboch platformách položte rovnaké otázky a porovnajte odpoveď, zdroj a správanie pri chýbajúcom údaji.
4. Používajte fiktívne alebo anonymizované dáta. Pred ostrým nasadením nechajte výstup overiť človekom.

## 💡 Ďalšie skilly na vyskúšanie

| Proces | Čo má skill vrátiť |
| --- | --- |
| Zápis zo stretnutia | Rozhodnutia, úlohy, zodpovedné osoby a termíny, ktoré v poznámkach skutočne zazneli |
| Odpoveď na dopyt | Návrh zo schválenej ponuky bez vymyslených cien alebo termínov |
| Kontrola dokumentu | Zoznam chýbajúcich príloh, povinných polí a nefunkčných odkazov na kontrolu |
| Plánovanie jedál | Návrhy zo surovín, ktoré už máte, a krátky nákupný zoznam |

## 📚 Oficiálne návody

- [OpenAI: Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills)
- [Google: Tvorba a správa zručností v Gemini](https://support.google.com/gemini/answer/17094296?hl=sk)
- [VITA Academy: Online kurzy umelej inteligencie](https://www.vita.sk/online-kurzy-umela-inteligencia-ai/)
