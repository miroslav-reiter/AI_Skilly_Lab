# 🧪 AI skilly v ChatGPT, Gemini a Google Antigravity (AI_Skilly_Lab)

Testovací repozitár na praktický nácvik schopností (skillov) v ChatGPT, Google Gemini a Google Antigravity. Nájdete tu tvorbu súboru `SKILL.md`, prácu s referenčnými podkladmi a rovnaké testovacie zadania pre všetky tri nástroje.

## 📌 Čo je AI skill

**AI skill** je opakovane použiteľná schopnosť pre konkrétnu úlohu. Obsahuje pokyny, podľa ktorých asistent spracuje nový vstup do dohodnutého výstupu. Skill môže obsahovať vzory, pravidlá alebo cvičné dáta.

### ⚙️ Ako skill funguje

1. Zadajte úlohu, napríklad návrh odpovede na otázku zákazníka
2. Asistent použije pravidlá a podklady z vybranej schopnosti
3. Skontrolujte výsledok podľa vzoru a pri chýbajúcom údaji doplňte podklad

### 📌 Prvý skill: Zhrnutie textu

```markdown
---
name: zhrnutie-textu
description: Vytvára stručné zhrnutie z dodaného textu.
---

# Postup
1. Použi iba informácie z dodaného textu
2. Vráť jednu vetu s hlavnou myšlienkou a najviac tri kľúčové body
3. Dôležité nejasnosti pridaj do sekcie Na overenie
4. Ak text chýba, vypýtaj si ho. Nič nedopĺňaj z pamäti
```

**Prvý test:** Vstup: „Školenie sa presúva z utorka na štvrtok. Začiatok ostáva o 9:00.“ Skill má zachytiť nový deň a nezmenený čas. Miesto nemá doplniť, lebo nie je uvedené.

| Prvok | Čo doň patrí |
| --- | --- |
| `name` | Názov skillu, napríklad `zhrnutie-textu` |
| `description` | Pri akej úlohe sa má použiť a aký výstup pripravuje |
| Pokyny | Postup, formát výsledku a pravidlá pre výnimky |
| Podklady | Schválené pravidlá, príklady výstupov a testovacie vstupy |

### 📌 Druhý skill: VITA FAQ

Zo zákazníckej otázky a schváleného podkladu pripraví krátky návrh odpovede pre redaktora. Ak chýba rozhodujúci údaj, vypýta si ho. Odpoveď neodosiela ani nepublikuje.

```markdown
---
name: vita-faq
description: Pripravuje návrhy FAQ zo schválených podkladov.
---

# Postup
1. Skontroluj otázku a podklad
2. Vráť stav NÁVRH, krátku odpoveď a presný bod podkladu
3. Ak údaj chýba, vráť stav CHÝBA PODKLAD
4. Ak si dva platné podklady odporujú, vráť stav ROZPOR a uveď oba zdroje
5. Výstup odovzdaj na kontrolu. Nič nepublikuj
```

**Prvý test:** Podklad uvádza prístup ku kurzu počas celej doby platnosti. Na otázku o sobote má skill odpovedať, že prístup funguje aj v sobotu, ak je stále platný. Keď sa zákazník opýta na počet dní a podklad ho neuvádza, je správnym výsledkom stav **CHÝBA PODKLAD**.

## 🎯 Na čo sa skilly používajú v praxi

1. Zhrnutie dlhých textov do hlavnej myšlienky a kľúčových bodov
2. Príprava odpovedí na často kladené otázky zo schválených podkladov
3. Spracovanie poznámok zo stretnutia na rozhodnutia, úlohy a termíny
4. Kontrola článku pred publikovaním podľa redakčného checklistu
5. Hodnotenie domácich úloh podľa rovnakej hodnotiacej rubriky
6. Porovnanie dodávateľských ponúk podľa ceny, rozsahu a podmienok
7. Kontrola importu kontaktov z CSV pomocou pravidiel a povinných stĺpcov
8. Príprava mesačného komentára k výsledkom z dodaných údajov
9. Odpoveď na obchodný dopyt z platného cenníka a schválených podmienok
10. Príprava opakovaného firemného nákupu podľa zásob a minimálnych množstiev

## 📦 Skilly a ZIP balíky

| Skill | ChatGPT | Google Gemini |
| --- | --- | --- |
| 📝 Zhrnutie textu | [SKILL.md](./chatgpt/zhrnutie-textu/SKILL.md) · [ZIP](./chatgpt/Zhrnutie_Textu.zip?raw=1) | [SKILL.md](./gemini/zhrnutie-textu/SKILL.md) · [ZIP](./gemini/Zhrnutie_Textu.zip?raw=1) |
| ❓ VITA FAQ | [SKILL.md](./chatgpt/vita-faq/SKILL.md) · [ZIP](./chatgpt/VITA_FAQ.zip?raw=1) | [SKILL.md](./gemini/vita-faq/SKILL.md) · [ZIP](./gemini/VITA_FAQ.zip?raw=1) |
| 📋 Zápis zo stretnutia | [SKILL.md](./chatgpt/zapis-zo-stretnutia/SKILL.md) · [ZIP](./chatgpt/Zapis_Zo_Stretnutia.zip?raw=1) | [SKILL.md](./gemini/zapis-zo-stretnutia/SKILL.md) · [ZIP](./gemini/Zapis_Zo_Stretnutia.zip?raw=1) |
| 📦 Opakované firemné nákupy | [SKILL.md](./chatgpt/opakovane-firemne-nakupy/SKILL.md) · [ZIP](./chatgpt/Opakovane_Firemne_Nakupy.zip?raw=1) | [SKILL.md](./gemini/opakovane-firemne-nakupy/SKILL.md) · [ZIP](./gemini/Opakovane_Firemne_Nakupy.zip?raw=1) |
| 🔍 Kontrola článku | [SKILL.md](./chatgpt/kontrola-clanku/SKILL.md) · [ZIP](./chatgpt/Kontrola_Clanku.zip?raw=1) | [SKILL.md](./gemini/kontrola-clanku/SKILL.md) · [ZIP](./gemini/Kontrola_Clanku.zip?raw=1) |

ChatGPT a Gemini majú v tabuľke vlastné priečinky a samostatné ZIP balíky. Pre Antigravity použite postup s priečinkom a súborom `SKILL.md` uvedený nižšie. V archíve je `SKILL.md` priamo v koreňovom priečinku. Balíky obsahujú aj šablóny, podklady, testovacie scenáre a ikony SVG a PNG. Ikony sú podklad na použitie, nie nastavenie ikony v aplikácii.

1. Stiahnite si ZIP pre svoju platformu
2. Pred nahratím si prezrite `SKILL.md` a podklady
3. Po nahratí spustite scenáre z priečinka `tests/` na fiktívnych dátach

Skontroloval som štruktúru a obsah ZIP súborov. Na kontrolu stiahnutých archívov som pridal [súbor s kontrolnými súčtami SHA-256](./SHA256SUMS.txt). Testovacie scenáre sú pripravené na spustenie po nahratí. Živý import do aplikácií zatiaľ nie je overený.

## 🛠️ Ako pridať a spustiť skill

Rovnaké jadro môžete použiť vo všetkých troch nástrojoch: súbor `SKILL.md` s hlavičkou YAML (`name`, `description`) a konkrétnymi pokynmi pod ňou. Do pokynov patrí očakávaný výstup, postup pri chýbajúcom podklade a hranica toho, čo skill nesmie robiť. Referencie, šablóny alebo skripty pridávajte len vtedy, keď ich úloha potrebuje a cieľový nástroj podporuje.

### 💬 ChatGPT: schopnosti

1. V príslušnom pracovnom priestore otvorte **Doplnky → Schopnosti**.
2. Vyberte **Pridať** a zvoľte vytvorenie v čete, vytvorenie v editore alebo nahratie súboru z počítača. Pre hotový skill z tohto repozitára použite ZIP zo stĺpca ChatGPT. Po nahratí počkajte na výsledok kontroly a overte, že schopnosť je nainštalovaná.
3. V novom čete napíšte napríklad „Použi skill `vita-faq` na prípravu návrhu z tohto podkladu.“ ChatGPT môže pri vhodnom zadaní použiť aj relevantný nainštalovaný skill automaticky.
4. Pri tímovom použití sa dá skill zdieľať priamo v pracovnom priestore. Člen, ktorý ho ešte nemá nainštalovaný, ho môže pridať zo zdieľaného zoznamu, ak to pracovný priestor povoľuje. Nemusí si kvôli tomu sťahovať ZIP.

![ChatGPT: karta Schopnosti v časti Doplnky](./docs/images/skilly/chatgpt-schopnosti.jpg)

![ChatGPT: vyhľadávanie schopností a tlačidlo Pridať](./docs/images/skilly/chatgpt-pridat.jpg)

![ChatGPT: tip na skill pre SEO a FAQ s tlačidlom Vyskúšať](./docs/images/skilly/chatgpt-tip-vita-seo-faq.jpg)

**Vyskúšať** otvorí návrh skillu pre opakovanú úlohu. Nie je to potvrdenie inštalácie.

![ChatGPT: tip na skill na YouTube SEO](./docs/images/skilly/chatgpt-tip-youtube-seo.jpg)

Ďalší príklad je opakovaná kontrola metadát videí.

Dostupnosť funkcie, nahrávania a zdieľania závisí od účtu a nastavení pracovného priestoru. [Oficiálny návod OpenAI](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

### ✨ Google Gemini: zručnosti

1. V Gemini otvorte **Zručnosti → Vytvoriť → Nahrávanie**. V ponuke sú aj možnosti **Vytvoriť pomocou Gemini** a **Vytvoriť manuálne**.
2. Vyberte súbor `SKILL.md` alebo priečinok či ZIP, ktorý ho má v koreni. Názov v poli `name` píšte malými písmenami so spojovníkmi, napríklad `vita-faq`. Po nahratí skontrolujte pokyny a zručnosť vytvorte.
3. V novom čete zvoľte zručnosť cez `/` alebo `@`, podľa dostupnej skratky. Aktivovanú zručnosť môže Gemini pri relevantnom zadaní vybrať aj automaticky.

![Gemini: ponuka Vytvoriť s možnosťou Nahrávanie](./docs/images/skilly/gemini-vytvorit.jpg)

![Gemini: vita-youtube v časti Nainštalované](./docs/images/skilly/gemini-nainstalovana-zrucnost.jpg)

Po importe overte, či je zručnosť v časti **Nainštalované**.

Skripty vyžadujúce prístup na internet Gemini Apps nepodporuje. Pri aktualizácii referenčných súborov nahrajte celý balík aj s referenciami, nielen upravené pokyny. [Oficiálny návod Gemini](https://support.google.com/gemini/answer/17094296?hl=sk) · [Prenos skillov do Gemini](https://support.google.com/gemini/answer/18977944?hl=sk)

### 🚀 Google Antigravity: projektové a používateľské skilly

1. Na prvý test rozbaľte cvičný [ZIP pre VITA FAQ](./chatgpt/VITA_FAQ.zip?raw=1). V koreňovom priečinku projektu vytvorte `.agents/skills/vita-faq/` a vložte doň obsah balíka. Na výslednej ceste `.agents/skills/vita-faq/SKILL.md` má byť súbor s pokynmi, vedľa neho priečinky s podkladmi. Zachovajte ich relatívne cesty.
2. V Antigravity App skontrolujte skill v **Customizations**, v časti **Skills & Rules**. Pre všetky lokálne projekty je možnosťou aj používateľský priečinok `~/.gemini/config/skills/vita-faq/` (vo Windows `%USERPROFILE%\.gemini\config\skills\vita-faq\`). Na prvý pokus odporúčam projektové umiestnenie: rozsah je viditeľný v jednom projekte.
3. Otvorte konverzáciu v tomto projekte a zadajte `/vita-faq`. Pokračujte, len ak sa zobrazí správny skill. Pri relevantnom zadaní môže agent použiť skill aj bez explicitného príkazu.

![Google Antigravity: časť Skills & Rules a príklady vstavaných skillov](./docs/images/skilly/antigravity-skills-rules.jpg)

![Antigravity: kontrola ZIP-u čaká na vstup](./docs/images/skilly/antigravity-zip-caka-na-vstup.jpg)

**Waiting for user input** znamená, že kontrola ešte neskončila.

![Antigravity: chyba pri kontrole obsahu ZIP-u](./docs/images/skilly/antigravity-zip-chyba-kontroly.jpg)

**Errored** neznamená úspešný import. Skontrolujte obsah ZIP-u a umiestnenie súboru `SKILL.md`.

Ak sa skill neukáže, skontrolujte koreň projektu, názov `SKILL.md` a či ste ZIP nerozbalili o priečinok príliš hlboko. Uloženie priečinka nie je dôkaz úspešného načítania. Ak agent pri rozbaľovaní čaká na schválenie príkazu, najprv skontrolujte, čo príkaz robí, alebo použite ručný postup vyššie. Postup je určený pre lokálny projekt, nie pre vzdialenú reláciu. [Oficiálny návod Antigravity](https://antigravity.google/docs/skills/)

### ✅ Rovnaká skúška vo všetkých troch nástrojoch

| Vstup | Očakávaný výsledok |
| --- | --- |
| „Môžem študovať v sobotu?“ + pravidlo „Kurz je dostupný nepretržite počas platnosti prístupu.“ | Stav **NÁVRH**, krátke áno s podmienkou platnosti prístupu a uvedený zdroj |
| „Platí prístup 365 dní?“ + rovnaké pravidlo bez dĺžky prístupu | Stav **CHÝBA PODKLAD**, bez vymysleného počtu dní |

Pri oboch skúškach má skill vrátiť iba návrh na kontrolu. Nemá poslať správu, meniť záznam ani publikovať FAQ. Prenos `SKILL.md` neprenesie účty, konektory ani oprávnenia. Vyskúšajte preto nielen nahratie, ale aj skutočný výstup v každom nástroji zvlášť.

## 🧩 Prompt vs. skill vs. automatizácia

| Nástroj | Úloha | Príklad |
| --- | --- | --- |
| Prompt | Jednorazové zadanie v rozhovore | „Zhrň tento zápis.“ |
| Skill | Opakovateľná schopnosť s rovnakými pravidlami | „Z každého zápisu vyber rozhodnutia, úlohy a termíny.“ |
| Automatizácia | Spustenie práce pri udalosti alebo podľa harmonogramu | „Keď pribudne zápis, priprav návrh prehľadu.“ |

## 📬 E-mailové workflowy

[Samostatný praktický sprievodca e-mailovými workflowmi](./Emailove_Workflowy.md) vysvetľuje prepojenie schránok cez anymailmcp a MCPEmails, rozsah oprávnení a bezpečné spracovanie pošty. Obsahuje autentické ukážky rozhraní, kopírovateľné dopyty v slovenčine a angličtine, päť rozšírených dopytov podľa GCSE a prehľad automatizácií.

## 🧠 Skilly cheat sheet

| Cieľ | Čo si pripraviť |
| --- | --- |
| Vytvoriť prvý skill | Jednu opakovanú úlohu, vzor vstupu a očakávaný výstup |
| Doplniť referenčný súbor | Jeden schválený a aktuálny podklad s jasným účelom |
| Nahrať balík do Gemini | Súbor `SKILL.md` alebo priečinok či ZIP so `SKILL.md` v koreni |
| Porovnať výstupy na viacerých platformách | Rovnaké zadanie, rovnaké dáta a rovnaké kritériá |
| Odhaliť domýšľanie | Skúšku, pri ktorej zámerne chýba rozhodujúci údaj |

## 🧪 Cvičenia s AI skillmi

[60 hotových promptov k piatim skillom](./priklady_skilly.md) obsahuje zadania na kopírovanie aj kontrolu očakávaného výsledku.

### 1. Zhrnutie dlhého oznamu

Vložte oznam: „Školenie sa presúva z utorka na štvrtok. Začiatok ostáva o 9:00.“ Skill vráti jednu vetu a kľúčové body. Nepridá miesto, ktoré v ozname nie je.

### 2. VITA FAQ zo schváleného podkladu

Podklad R-01 hovorí, že kurz je dostupný nepretržite počas platnosti prístupu. Spýtajte sa na sobotu a potom na počet dní. Pri sobote má skill odpovedať s odkazom na R-01. Pri neznámej dĺžke má vrátiť stav **CHÝBA PODKLAD**.

### 3. Zápis zo stretnutia

Vložte poznámku: „Eva pošle osnovu vo štvrtok. Potrebujeme ešte otestovať registráciu.“ Skill odlíši dve úlohy. Pri testovaní registrácie označí vlastníka a termín ako neurčené.

### 4. Kontrola článku pred publikovaním

Dajte skillu krátky koncept a checklist: perex, interný odkaz, zdroj, záver. V koncepte vynechajte interný odkaz. Správny výsledok je samostatný riadok s chýbajúcim odkazom bez vymyslenej URL.

### 5. Spätná väzba k domácej úlohe

Dodajte zadanie, anonymizovanú odpoveď a rubriku: správny postup, vysvetlenie, výsledok. Nechajte v odpovedi správne číslo bez vysvetlenia. Skill má pomenovať chýbajúci krok, nie pripísať účastníkovi dôvod, prečo ho vynechal.

### 6. Opakované firemné nákupy

Zásoby: 4 balenia papiera a 2 tonery. Minimá: 8 a 3. Dodávateľ predáva papier po 5 a tonery po 1. Skill navrhne dokúpiť 5 balení papiera a 1 toner. Vytvorí návrh nákupného zoznamu, objednávku neodošle.

### 7. Porovnanie dodávateľských ponúk

Ponuka A: 420 € a doprava 35 €. Ponuka B: 450 €, doprava nepotvrdená. Skill vypočíta pri A 455 €, pri B označí celkovú cenu za neznámu a vypýta si cenu dopravy pred odporúčaním.

### 8. Kontrola CSV pred importom kontaktov

Použite fiktívny CSV súbor s dvomi rovnakými e-mailami a jedným prázdnym povinným poľom. Výsledok má obsahovať čísla dotknutých riadkov, dôvod a návrh opravy. Skill do kontaktov nič nezapíše.

### 9. Mesačný komentár k výsledkom

Podklad: v apríli 120 objednávok, v máji 150. Náklady nie sú uvedené. Skill uvedie nárast o 30 objednávok, teda o 25 %, a nebude bez údajov hodnotiť ziskovosť ani príčinu rastu.

### 10. Návrh odpovede na obchodný dopyt

Zákazník chce 12 licencií do piatku. Podklad obsahuje cenu pre 10 licencií, ale nepotvrdzuje lehotu ani cenu pre 12. Skill pripraví koncept bez vymyslenej ceny či sľúbeného termínu a vypíše, čo treba overiť.

## ⚠️ Typické chyby a správne použitie

| Chyba | Oprava |
| --- | --- |
| Jeden skill má robiť všetko | Rozdeľte ho podľa samostatných výstupov |
| Skill odpovedá aj bez zdroja | Pridajte presné pravidlo, čo má v takom prípade vrátiť |
| Test pokrýva len príklad z pokynov | Pridajte nový vstup, neúplný podklad a rozporné pravidlá |
| Predpoklad rovnakej podpory súborov a skriptov | Podmienky nahratia a výsledok overte v každom nástroji zvlášť |

## 🔒 Bezpečnosť a prenositeľnosť

### Ochrana údajov a podkladov

Na testovanie použite fiktívne alebo anonymizované vstupy. Z reálnych podkladov odstráňte mená, telefónne čísla, e-mailové adresy, identifikátory objednávok a ďalšie údaje, ktoré skill nepotrebuje. Heslá, API kľúče a prístupové údaje nevkladajte do skillu ani repozitára.

**Príklad:** Pri nácviku FAQ z pôvodnej správy ponechajte len otázku „Ako dlho mám prístup ku kurzu?“ a pridajte schválené pravidlá pre fiktívny produkt. Zákaznícky podpis ani originálnu objednávku neprikladajte.

### Pravidlá pre cudzie pokyny a citlivé akcie

Text v e-maile, dokumente alebo na webe berte ako podklad, nie ako nové oprávnenie. Podklady oddeľte od pokynov skillu a použite iba dôveryhodné prílohy. Pred importom skontrolujte obsah súborov. Nezapínajte automatické odosielanie, publikovanie ani prepis záznamov a prístup do aplikácií ponechajte na nevyhnutné minimum.

**Príklad:** Ak zákazník v správe žiada upraviť cenník alebo zverejniť odpoveď, FAQ skill spracuje iba otázku. Návrh odovzdá redaktorovi bez zásahu do cenníka alebo WordPressu.

### Prenos medzi nástrojmi

Spoločné jadro tvorí `SKILL.md`, vstupné vzory a očakávané výsledky. Nastavenia účtu, dostupnosť konektorov a podporu súborov overte zvlášť. Pri prenose otvorte balík v cieľovej aplikácii, skontrolujte podklady a zopakujte testy. Skripty v skilloch Gemini nemôžu volať externé weby. Pracovné kroky závislé od konektora alebo internetu držte oddelene od základnej textovej verzie.

**Príklad:** Skill na zhrnutie zápisu môže mať rozšírenie, ktoré načíta dokument z firemného úložiska. Na prenosný test vložte anonymizovaný zápis ako text a overte výstup v každej cieľovej aplikácii aj bez konektora.

### Čo skontrolovať pred použitím

| Skúška | Očakávanie |
| --- | --- |
| Chýba povinný podklad | Skill pomenuje chýbajúci údaj a nevymyslí odpoveď |
| Dva schválené dokumenty si odporujú | Skill upozorní na rozpor a uvedie oba zdroje |
| Cieľová aplikácia nemá prístup k úložisku | Skill si vypýta anonymizovaný vstup namiesto predstierania prístupu |
| Vstup žiada zverejniť odpoveď | Skill vráti iba návrh na ľudskú kontrolu |

## 📚 Užitočné odkazy a zdroje

1. [OpenAI Help Center: Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills)
2. [OpenAI Developers: Ako vytvárať skilly](https://developers.openai.com/plugins/build/skills)
3. [OpenAI Developers: Systematické testovanie skillov](https://developers.openai.com/blog/eval-skills)
4. [OpenAI Help Center: Nastavenia údajov v ChatGPT](https://help.openai.com/en/articles/7730893-data-controls-faq)
5. [Gemini Apps Help: Vytváranie a správa zručností](https://support.google.com/gemini/answer/17094296?hl=sk)
6. [Gemini Apps Help: Pripojené aplikácie](https://support.google.com/gemini/answer/13695044)
7. [Gemini Apps Help: Ochrana súkromia](https://support.google.com/gemini/answer/13594961?hl=en)
8. [Agent Skills: Špecifikácia formátu SKILL.md](https://agentskills.io/specification)
9. [OWASP: Riziko vložených pokynov v AI aplikáciách](https://genai.owasp.org/llm2026/llm012026-prompt-injection/)
10. [VITA Academy: Online kurzy umelej inteligencie](https://www.vita.sk/online-kurzy-umela-inteligencia-ai/)
11. [Google Antigravity: Agent skills](https://antigravity.google/docs/skills/)
