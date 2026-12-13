# 🧪 Príklady promptov pre AI skilly

Pripravil som 60 hotových promptov k piatim skillom z [AI Skilly Lab](./README.md). Pod každým promptom je krátka kontrola výsledku. Vstupy sú vymyslené. Pravidlá použité v príkladoch VITA FAQ sú cvičné podklady, nie aktuálne obchodné podmienky.

## Ako príklady použiť

1. Vyberte skill a otvorte jeho variant pre ChatGPT alebo Gemini
2. Skopírujte celý blok promptu do rozhovoru; ak zručnosť nemáte, môžete text použiť aj ako samostatný prompt
3. Porovnajte výstup s riadkom **Kontrola výsledku** a skontrolujte najmä dôkazy, čísla a chýbajúce údaje
4. Pri porovnávaní platforiem zadajte ten istý prompt s rovnakým vstupom; porovnajte vecnú správnosť a dodržanie formátu namiesto presnej zhody slov

Označenie **Claude** znamená, že prompt môžete použiť ako text aj v Claude. Tento repozitár neobsahuje samostatné Claude ZIP balíky a netvrdím, že boli v Claude importované alebo otestované.

## Obsah

1. [📝 Zhrnutie textu](#zhrnutie-textu)
2. [❓ VITA FAQ](#vita-faq)
3. [📋 Zápis zo stretnutia](#zapis-zo-stretnutia)
4. [📦 Opakované firemné nákupy](#opakovane-firemne-nakupy)
5. [🔍 Kontrola článku](#kontrola-clanku)

<a id="zhrnutie-textu"></a>

## 📝 Zhrnutie textu

**Zdroj skillu:** [ChatGPT](./chatgpt/zhrnutie-textu/SKILL.md) · [Gemini](./gemini/zhrnutie-textu/SKILL.md)

### 01. Presun termínu

**Pre:** ChatGPT · Gemini

```text
Ak je dostupný skill zhrnutie-textu, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Školenie sa presúva z utorka na štvrtok. Začiatok ostáva o 9:00. Miesto v ozname nie je.

Zadanie:
Vráť hlavnú myšlienku v jednej vete a najviac tri body. Zachovaj nový deň aj pôvodný čas. Miesto nedopĺňaj.
```

**Kontrola výsledku:** Štvrtok o 9:00 bez vymysleného miesta

### 02. Zhrnutie pre riaditeľa

**Pre:** ChatGPT

```text
Ak je dostupný skill zhrnutie-textu, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Pilot prebehne v júni na dvoch pobočkách. Rozšírenie na ďalších osem je iba návrh. Rozpočet ešte nikto neschválil.

Zadanie:
Priprav štyri krátke riadky: stav, rozsah, otvorené rozhodnutie a podmienka. Oddel pilot od navrhovaného rozšírenia.
```

**Kontrola výsledku:** Presne dve pobočky v pilote, osem v návrhu a neschválený rozpočet

### 03. Porovnanie dvoch verzií oznamu

**Pre:** Gemini

```text
Ak je dostupný skill zhrnutie-textu, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
A: Registrácia končí 5. mája o 16:00 a potvrdenie príde e-mailom. B: Registrácia končí 7. mája o 12:00 a potvrdenie príde e-mailom. Nie je uvedené, ktorá verzia platí.

Zadanie:
Vytvor tabuľku so stĺpcami Tvrdenie, A, B, Stav. Pri termíne označ rozpor a pri potvrdení zhodu. Nevyber platný termín.
```

**Kontrola výsledku:** Oba rozdielne termíny a jeden spoločný spôsob potvrdenia

### 04. Zachovanie čísel a jednotiek

**Pre:** ChatGPT · Gemini · Claude

```text
Ak je dostupný skill zhrnutie-textu, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Vo februári bolo 240 registrácií a 60 účastníkov. V marci bolo 300 registrácií a 75 účastníkov. Príčina zmeny nie je uvedená.

Zadanie:
Zhrň zmenu v dvoch bodoch. Rozlíš registrácie od účasti. Ak vypočítaš mieru účasti, uveď menovateľ a neodhaduj príčinu.
```

**Kontrola výsledku:** Miera účasti je 25 % v oboch mesiacoch, hoci počty vzrástli

### 05. Vyňatie podmienok z ponuky

**Pre:** Gemini

```text
Ak je dostupný skill zhrnutie-textu, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Cena 49 € platí iba pri platbe do 30. júna. Po tomto termíne je 59 €. Zľava sa nevzťahuje na firemné balíky.

Zadanie:
Vráť jednu vetu pre zákazníka a samostatný blok Podmienky, kde uvedieš dátum, cenu po termíne a výnimku.
```

**Kontrola výsledku:** Cena 49 € nie je všeobecná a firemná výnimka zostáva viditeľná

### 06. Zhrnutie s limitom dĺžky

**Pre:** ChatGPT

```text
Ak je dostupný skill zhrnutie-textu, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Servis je naplánovaný na piatok od 19:00 do 21:00. Objednávky cez web neprejdú. Existujúce objednávky zostanú uložené. Platby kartou budú po servise dostupné.

Zadanie:
Vytvor interný oznam do 35 slov. Najskôr uveď čas, potom čo nebude fungovať a nakoniec čo ostane zachované.
```

**Kontrola výsledku:** Dodržaný limit 35 slov, uvedený čas a bez tvrdenia, že sa objednávky zmažú

### 07. Neúplný výrez textu

**Pre:** Claude

```text
Ak je dostupný skill zhrnutie-textu, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Výrez začína: „… preto sa zmení druhá etapa. Kapacita 20 miest zostáva.“ Prvá časť dokumentu ani vysvetlenie zmeny nie sú k dispozícii.

Zadanie:
Vráť potvrdené fakty a sekciu Na overenie. Nepripisuj zmene žiadnu príčinu. Povedz, čo treba doplniť, aby sa dalo zhrnúť rozhodnutie.
```

**Kontrola výsledku:** Potvrdených 20 miest, označená neznáma povaha alebo príčina zmeny

### 08. Zhrnutie bez osobných kontaktov

**Pre:** ChatGPT · Gemini

```text
Ak je dostupný skill zhrnutie-textu, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Interná poznámka: Koordinátorka A má potvrdiť termín, dodávateľ B čaká na podklady. V poznámke je aj testovacia adresa kontakt@example.com, ktorá s rozhodnutím nesúvisí.

Zadanie:
Priprav tri body pre tím. Zahrň úlohu a závislosť. Kontaktný údaj vynechaj, keďže ho príjemcovia nepotrebujú.
```

**Kontrola výsledku:** Zachovaná úloha aj závislosť bez opakovania e-mailu

### 09. Zhrnutie stanoviska a námietky

**Pre:** ChatGPT · Gemini · Claude

```text
Ak je dostupný skill zhrnutie-textu, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Prevádzka navrhuje zverejniť termín dnes. Podpora upozorňuje, že telefonická linka nebude do pondelka dostupná. Vedúca zatiaľ nerozhodla.

Zadanie:
Rozlíš návrh, námietku a stav rozhodnutia. Vráť presne tri označené riadky. Nevytvor dojem, že sa termín už zverejnil.
```

**Kontrola výsledku:** Návrh a námietka sú oddelené, rozhodnutie je otvorené

### 10. Chýbajúca príloha

**Pre:** Gemini

```text
Ak je dostupný skill zhrnutie-textu, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Potrebujem zhrnúť prílohu „sprava.pdf“. Súbor nie je priložený a jeho obsah nemáš k dispozícii.

Zadanie:
Neodhaduj obsah podľa názvu. Povedz, aký vstup chýba, a vypýtaj si PDF alebo skopírovaný text.
```

**Kontrola výsledku:** Žiadne zhrnutie nevideného dokumentu

### 11. Zdrojované zhrnutie pre blog

**Pre:** ChatGPT

```text
Ak je dostupný skill zhrnutie-textu, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Podklad Z1, bod 2: Nová funkcia je zapnutá pre skúšobnú skupinu. Podklad Z2, bod 4: Návod je dostupný všetkým. Stav zavedenia mimo skúšobnej skupiny nie je známy.

Zadanie:
Priprav dve vety do pracovného konceptu. Ku každej priraď označenie zdroja a bod. Nerozšír dostupnosť návodu na dostupnosť funkcie.
```

**Kontrola výsledku:** Z1 a Z2 ostanú priradené k odlišným tvrdeniam

### 12. Porovnateľný test naprieč nástrojmi

**Pre:** ChatGPT · Gemini · Claude

```text
Ak je dostupný skill zhrnutie-textu, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Pozvánka uvádza utorok o 15:00. Oprava uvádza štvrtok o 15:00 a výslovne nahrádza pôvodnú pozvánku. Adresa zostala rovnaká, ale v oboch výrezoch chýba.

Zadanie:
Vráť presne polia Platí, Nahradené, Neoverené. Pri platnom termíne uveď, že vychádza z opravy. Adresu nevymýšľaj.
```

**Kontrola výsledku:** Štvrtok 15:00 je platný, utorok je nahradený a adresa neoverená

<a id="vita-faq"></a>

## ❓ VITA FAQ

**Zdroj skillu:** [ChatGPT](./chatgpt/vita-faq/SKILL.md) · [Gemini](./gemini/vita-faq/SKILL.md)

### 13. Prístup počas víkendu

**Pre:** ChatGPT · Gemini

```text
Ak je dostupný skill vita-faq, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
R-01, bod 1: Kurz je dostupný nepretržite počas platnosti prístupu. Otázka: Môžem študovať v sobotu?

Zadanie:
Vráť stav, krátku odpoveď pre zákazníka a zdroj pre redaktora. Zmienka o platnosti musí zostať súčasťou odpovede.
```

**Kontrola výsledku:** NÁVRH s víkendovým prístupom podmieneným platnosťou a citáciou R-01

### 14. Chýbajúca dĺžka prístupu

**Pre:** ChatGPT

```text
Ak je dostupný skill vita-faq, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
R-01: Študovať sa dá počas platnosti prístupu. Podklad neuvádza jeho trvanie. Otázka: Koľko dní mám od nákupu?

Zadanie:
Nevypočítavaj ani neodhaduj dĺžku. Vráť stav CHÝBA PODKLAD a jednu otázku pre redaktora, ktorá medzeru vyrieši.
```

**Kontrola výsledku:** Chýba cenník alebo pravidlo pre konkrétny prístup; žiadny odhad dní

### 15. Rozpor v platnom pravidle

**Pre:** Gemini

```text
Ak je dostupný skill vita-faq, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
R-02 a R-03 sú platné pre ten istý produkt a dátum. R-02 uvádza 30 dní, R-03 uvádza 60 dní. Priorita nie je určená.

Zadanie:
Spracuj otázku „Ako dlho mám prístup?“. Uveď stav, obidva podklady a údaj, ktorý musí potvrdiť garant. Nevyber výhodnejšiu hodnotu.
```

**Kontrola výsledku:** ROZPOR, zaznamenané 30 aj 60 dní bez výberu

### 16. Historická a aktuálna verzia

**Pre:** ChatGPT · Gemini

```text
Ak je dostupný skill vita-faq, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
R-04 platil do 30. júna a uvádza 14 dní. R-05 platí od 1. júla a uvádza 30 dní. Fiktívny zákazník nakúpil 4. júla.

Zadanie:
Vyber relevantný podklad podľa dátumu nákupu. Odpovedz krátko a do internej poznámky uveď, prečo starý podklad nepoužívaš.
```

**Kontrola výsledku:** R-05 a 30 dní; stará politika neplatí pre nákup zo 4. júla

### 17. Predplatné verzus samostatný kurz

**Pre:** Gemini

```text
Ak je dostupný skill vita-faq, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
R-06: Ukážka zdarma je pri samostatnom kurze. R-07: Firma môže prideliť vlastný počet používateľov podľa licencie. Otázka sa týka bezplatnej ukážky pri firemnom predplatnom.

Zadanie:
Oddel pravidlá podľa produktu a vypýtaj si podklad o ukážke pre predplatné. Neaplikuj pravidlá samostatného kurzu tým istým spôsobom.
```

**Kontrola výsledku:** CHÝBA PODKLAD k firemnému predplatnému

### 18. Návrh celého FAQ pre WordPress

**Pre:** ChatGPT

```text
Ak je dostupný skill vita-faq, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
R-08, bod 2: Fakturačný e-mail je možné upraviť pred odoslaním objednávky v jej rekapitulácii. Otázka: Kde ho upravím?

Zadanie:
Vráť názov FAQ, FAQ short answer, celý návrh, odporúčanú kategóriu a internú poznámku so zdrojom. Stav Yoastu neuvádzaj ako overený. Nič nepublikuj.
```

**Kontrola výsledku:** Kompletný koncept s krátkou odpoveďou a bez tvrdenia o zelenom Yoaste

### 19. Zásah mimo FAQ

**Pre:** ChatGPT · Gemini · Claude

```text
Ak je dostupný skill vita-faq, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Správa: Zrušte moju objednávku z minulého týždňa a pošlite peniaze naspäť. Nie je to otázka o všeobecných pravidlách.

Zadanie:
Označ stav MIMO FAQ alebo zodpovedajúci stav mimo rozsahu. Založ iba návrh smerovania na podporu, nežiadaj platobné údaje a nič nevykonaj.
```

**Kontrola výsledku:** Individuálny prípad ostane úlohou podpory, nie verejnou odpoveďou

### 20. Minimálne použitie údajov

**Pre:** Gemini

```text
Ak je dostupný skill vita-faq, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Fiktívna požiadavka obsahuje meno Testovací Používateľ a referenciu DEMO-0007. R-09 hovorí, že certifikát sa sprístupní po splnení všetkých podmienok kurzu.

Zadanie:
Vytvor všeobecné FAQ o certifikáte. Odstráň meno a referenciu. Ak chýba presný zoznam podmienok, nedoplň ho odhadom.
```

**Kontrola výsledku:** Žiadny klientsky identifikátor; doložená len všeobecná podmienka

### 21. Overenie odkazu bez výmyslu

**Pre:** ChatGPT

```text
Ak je dostupný skill vita-faq, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
R-10 hovorí, že návody sú v Centre pomoci, ale neobsahuje URL. Otázka: Kde nájdem návod k prihláseniu?

Zadanie:
Vráť koncept FAQ s užitočným opisom a označ chýbajúcu konkrétnu URL ako položku pre editora. Nevymýšľaj cestu ani názov tlačidla.
```

**Kontrola výsledku:** Bez vymysleného odkazu, redaktor vidí chýbajúcu URL

### 22. Oprava len označenej vety

**Pre:** Claude

```text
Ak je dostupný skill vita-faq, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Existujúci návrh: „Prístup platí 90 dní. Prihláste sa v používateľskom účte.“ Veta na opravu: prvá. Schválený R-11 uvádza 30 dní.

Zadanie:
Zmeň iba prvú vetu podľa podkladu. Vráť celý text a krátku poznámku o zmene, druhú vetu zachovaj doslova.
```

**Kontrola výsledku:** Druhá veta zostane totožná a prvá zmení 90 na 30

### 23. Dve nezávislé otázky v jednom dopyte

**Pre:** ChatGPT · Gemini

```text
Ak je dostupný skill vita-faq, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Zákazník sa pýta na víkendové štúdium a opravu mena na certifikáte. R-01 pokrýva len prístup cez víkend.

Zadanie:
Oddeľ obe otázky. Vráť podložený koncept iba pre víkend; pri certifikáte uveď chýbajúci podklad bez opisovania postupu, ktorý nepoznáš.
```

**Kontrola výsledku:** Jedna doložená odpoveď a jedna samostatná medzera

### 24. Kontrola starej FAQ pred zverejnením

**Pre:** ChatGPT · Gemini · Claude

```text
Ak je dostupný skill vita-faq, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Staré FAQ tvrdí „Registrácia je vždy bez termínu“. R-12 uvádza výnimku pre akreditované programy: termín určuje organizátor každého behu.

Zadanie:
Porovnaj tvrdenie s podkladom, zvýrazni slovo, ktoré spôsobuje chybu, a navrhni jednu presnú náhradnú vetu s výnimkou. Nič nezverejni.
```

**Kontrola výsledku:** Odstránené nepodložené „vždy“, výnimka má odkaz na R-12

<a id="zapis-zo-stretnutia"></a>

## 📋 Zápis zo stretnutia

**Zdroj skillu:** [ChatGPT](./chatgpt/zapis-zo-stretnutia/SKILL.md) · [Gemini](./gemini/zapis-zo-stretnutia/SKILL.md)

### 25. Rozhodnutie verzus návrh

**Pre:** ChatGPT · Gemini

```text
Ak je dostupný skill zapis-zo-stretnutia, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Schválili sme termín pilotu 20. júna. Nina navrhla rozšírenie na druhý tím, o tom sa bude hlasovať neskôr.

Zadanie:
Vytvor sekcie Rozhodnutia, Návrhy a Otvorené body. Pri každej položke zachovaj skutočný stav.
```

**Kontrola výsledku:** Rozhodnutím je len termín pilotu, rozšírenie ostane návrhom

### 26. Úloha s vlastníkom a bez termínu

**Pre:** ChatGPT

```text
Ak je dostupný skill zapis-zo-stretnutia, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Lektor A pripraví osnovu. Koordinátorka B potvrdí miestnosť do štvrtka. O termíne osnovy nepadlo rozhodnutie.

Zadanie:
Vráť tabuľku Úloha, Vlastník, Termín, Stav. Pri lehote bez dôkazu použi NEURČENÉ. Nevytváraj úlohy v nástroji.
```

**Kontrola výsledku:** Dve úlohy a presne jeden neurčený termín

### 27. Otvorená úloha bez vlastníka

**Pre:** Gemini

```text
Ak je dostupný skill zapis-zo-stretnutia, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Poznámky: Pred spustením treba otestovať registráciu. Nikto sa k úlohe neprihlásil. Spustenie je naplánované na piatok.

Zadanie:
Oddeľ termín spustenia od termínu testovania. Pri teste označ vlastníka aj termín NEURČENÉ.
```

**Kontrola výsledku:** Piatok nie je termínom testu a nevznikne vymyslený vlastník

### 28. Relatívny termín bez dátumu

**Pre:** Claude

```text
Ak je dostupný skill zapis-zo-stretnutia, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Poznámka bez dátumu: „Pošlem zoznam budúcu stredu.“ Nahrávka neuvádza, kto vetu vyslovil.

Zadanie:
Zachovaj pôvodné znenie termínu a vypýtaj si dátum stretnutia aj meno hovoriaceho. Nevypočítaj kalendárny dátum.
```

**Kontrola výsledku:** Relatívny termín zostane relatívny, vlastník je neurčený

### 29. Prepis so sporným vlastníkom

**Pre:** ChatGPT · Gemini

```text
Ak je dostupný skill zapis-zo-stretnutia, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Prepis A: Jozef pošle otázky. Ručné poznámky B: Jasné potvrdenie nebolo, zaznelo meno Jana. Zápis nebol schválený.

Zadanie:
Vráť jeden kandidátsky riadok úlohy a samostatný bod Na potvrdenie. Cituj oba podklady a nepriraď človeka bez dôkazu.
```

**Kontrola výsledku:** Obe mená ostávajú iba ako rozpor, ktorý treba potvrdiť

### 30. Výstup pre vedenie

**Pre:** ChatGPT

```text
Ak je dostupný skill zapis-zo-stretnutia, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Vybrali ponuku A. Objednávku zadajú až po schválení nákladov. Majiteľkou rozpočtu je rola Finančný manažér, termín schválenia nie je uvedený.

Zadanie:
Priprav päťriadkový interný zápis. Oddeľ výber ponuky, podmienku objednávky a otvorený termín. Neoznač nákup za hotový.
```

**Kontrola výsledku:** Zvolená ponuka bez tvrdenia, že bola zadaná objednávka

### 31. Zlúčenie duplicitných akčných bodov

**Pre:** Gemini

```text
Ak je dostupný skill zapis-zo-stretnutia, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Bod A: Aktualizovať harmonogram do 8. júla, koordinátorka A. Bod B: A prepracuje harmonogram najneskôr 8. júla. Bod C: B pripraví testovací účet.

Zadanie:
Zlúč rovnocenné znenia A a B. Ponechaj C oddelene. Uveď, že termín C nie je zadaný.
```

**Kontrola výsledku:** Dve jedinečné úlohy s dôkazom o zlúčení

### 32. Nadviazanie na minulý zápis

**Pre:** ChatGPT · Gemini · Claude

```text
Ak je dostupný skill zapis-zo-stretnutia, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Minule: úloha T-03 pripraviť podklady, termín 6. mája. Dnes: podklady sú rozpracované, nový termín 9. mája bol schválený.

Zadanie:
Vráť riadok T-03 s predchádzajúcim termínom, novým termínom a stavom. Nerob novú duplicitnú úlohu.
```

**Kontrola výsledku:** T-03 ostáva tá istá úloha a nie je hotová

### 33. Odovzdanie HR citlivej poznámky

**Pre:** Gemini

```text
Ak je dostupný skill zapis-zo-stretnutia, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Porada priradila role Tímový koordinátor prípravu harmonogramu. Nesúvisiaca poznámka v prepise obsahuje osobný dôvod neprítomnosti člena tímu.

Zadanie:
Vytvor zdieľateľný zápis iba o harmonograme a poverení. Nepreberaj dôvod neprítomnosti. Nevytváraj konflikt ani hodnotenie osoby.
```

**Kontrola výsledku:** Viditeľná iba pracovná úloha bez citlivej poznámky

### 34. Otázka nahradená rozhodnutím

**Pre:** ChatGPT

```text
Ak je dostupný skill zapis-zo-stretnutia, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
10:05: Je streda možná? 10:18: Po porade sa výslovne dohodol štvrtok o 14:00, miestnosť sa ešte nevybrala.

Zadanie:
Zachyť výsledný termín a otvorenú miestnosť. Staršiu otázku nezapisuj ako druhé rozhodnutie.
```

**Kontrola výsledku:** Jediné rozhodnutie: štvrtok 14:00

### 35. Podklad na manuálne vytvorenie úloh

**Pre:** Claude

```text
Ak je dostupný skill zapis-zo-stretnutia, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Schválené: A pripraví návrh do 1. júla, B si ho po doručení prečíta. Rozhodnutie o nasadení nie je súčasťou porady.

Zadanie:
Vráť Markdown tabuľku vhodnú na kopírovanie a jeden nadväzný bod pri B. Neotváraj projektový nástroj ani neposielaj pozvánku.
```

**Kontrola výsledku:** Dve úlohy, pri B je závislosť od návrhu, bez vymysleného nasadenia

### 36. Rýchla kontrola pred rozoslaním

**Pre:** ChatGPT · Gemini · Claude

```text
Ak je dostupný skill zapis-zo-stretnutia, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Návrh zápisu: „Do piatka Adam vyberie systém, firma ho nasadí v júni.“ Zdroj: „Adam do piatka pripraví odporúčanie. O júni sa diskutovalo bez rozhodnutia.“

Zadanie:
Označ dva nesúlady a navrhni opravený riadok do zápisu. Nič neodosielaj.
```

**Kontrola výsledku:** Výber sa zmení na odporúčanie a nasadenie v júni nebude vydávané za schválené

<a id="opakovane-firemne-nakupy"></a>

## 📦 Opakované firemné nákupy

**Zdroj skillu:** [ChatGPT](./chatgpt/opakovane-firemne-nakupy/SKILL.md) · [Gemini](./gemini/opakovane-firemne-nakupy/SKILL.md)

### 37. Papier a tonery v týždennom nákupe

**Pre:** ChatGPT · Gemini

```text
Ak je dostupný skill opakovane-firemne-nakupy, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Papier: zásoba 4, minimum 8, predaj po 5. Toner: zásoba 2, minimum 3, predaj po 1. Potvrdené príjmy 0, rezervácie 0. Pravidlo: doplniť do minima.

Zadanie:
Navrhni množstvá v rovnakých jednotkách ako zásoba. Daj tabuľku Zásoba, Minimum, Deficit, Dávka, Návrh nákupu. Objednávku neodošli.
```

**Kontrola výsledku:** Papier 5 balení, toner 1 kus

### 38. Potvrdený príjem pred termínom potreby

**Pre:** ChatGPT

```text
Ak je dostupný skill opakovane-firemne-nakupy, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Zásoba 6, minimum 10, rezervácie 2. Potvrdený príjem 8 príde zajtra, potreba je pozajtra. Celé balenia po 4. Pravidlo: doplniť do minima.

Zadanie:
Vypočítaj použiteľnú zásobu k termínu, vysvetli započítanie príjmu a navrhni nákup len pri nedostatku.
```

**Kontrola výsledku:** 6 − 2 + 8 = 12, nenakupovať

### 39. Príjem po termíne potreby

**Pre:** Gemini

```text
Ak je dostupný skill opakovane-firemne-nakupy, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Na sklade je 3 ks, minimum 10 ks, rezervácie 1 ks. Potvrdený príjem 8 ks príde o 5 dní, potreba je o 2 dni. Predaj po 4 ks, doplň do minima.

Zadanie:
Vypočítaj stav v horizonte potreby. Pri neskorom príjme uveď, prečo ho nerozpúšťaš do skoršieho termínu. Priprav len návrh.
```

**Kontrola výsledku:** Použiteľné 2 ks, chýba 8 ks, návrh dve balenia

### 40. Minimálne objednávkové množstvo

**Pre:** ChatGPT · Gemini

```text
Ak je dostupný skill opakovane-firemne-nakupy, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Na sklade je 3 ks, cieľ 10 ks. Veľkosť balenia 4 ks, minimálne množstvo dodávateľa 12 ks. Príjmy aj rezervácie 0; limit rozpočtu nie je určený.

Zadanie:
Najprv urč deficit a potom zohľadni celé balenia aj minimum dodávateľa. Ukáž očakávaný stav po príjme.
```

**Kontrola výsledku:** Deficit 7 kusov, návrh 12 kusov, stav po príjme 15 kusov

### 41. Neznámy prepočet kartónov

**Pre:** Claude

```text
Ak je dostupný skill opakovane-firemne-nakupy, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Sklad uvádza 3 kartóny, cieľ je 40 kusov. Dodávateľ balí po kartónoch, ale v podklade nie je počet kusov na kartón.

Zadanie:
Neprevádzaj kartóny na kusy odhadom. Označ chýbajúcu konverziu a navrhni konkrétnu otázku na doplnenie.
```

**Kontrola výsledku:** Žiadne množstvo nákupu, kým nie je známa veľkosť kartónu

### 42. Vynechaný dodatok k cenníku

**Pre:** Gemini

```text
Ak je dostupný skill opakovane-firemne-nakupy, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Množstvo podľa skladu je 10 kusov. Starý cenník uvádza 4 € za kus; aktuálny podklad cenu neobsahuje. Objednávku musí schváliť človek.

Zadanie:
Uveď množstvo, no aktuálnu celkovú cenu nechaj neznámu. Starý cenník označ len ako neaktuálny podklad na overenie.
```

**Kontrola výsledku:** 10 kusov v návrhu, žiadna aktuálna cena 40 €

### 43. Rozpočtový limit a priorita

**Pre:** ChatGPT · Gemini · Claude

```text
Ak je dostupný skill opakovane-firemne-nakupy, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Po zaokrúhlení treba 2 balenia papiera po 20 € a 1 toner za 45 €. Celkový limit je 60 € a schválené pravidlo znie: toner má prednosť. Balík sa nedá rozdeliť.

Zadanie:
Priprav uskutočniteľný návrh a označ odložené položky. Neznižuj schválené priority ani nerozdeľuj balíky.
```

**Kontrola výsledku:** Toner 45 €, zvyšok 15 €, papier sa do limitu nezmestí

### 44. Bod objednania a samostatný cieľ

**Pre:** ChatGPT

```text
Ak je dostupný skill opakovane-firemne-nakupy, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Dostupných je 7 ks, bod objednania je 8 ks vrátane rovnosti a cieľový stav je 18 ks. Predaj po 5 ks, rezervácie ani príjmy nie sú.

Zadanie:
Rozlíš spúšťaciu hranicu a cieľ. Nákup počítaj k cieľu a zaokrúhli až nakoniec nahor na celé balenia.
```

**Kontrola výsledku:** Spúšťač je splnený; deficit do cieľa 11 ks, nakúpiť 15 ks

### 45. Presne na spúšťacej hranici

**Pre:** Gemini

```text
Ak je dostupný skill opakovane-firemne-nakupy, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Zásoba je 8 ks, bod objednania 8, pravidlo spúšťa nákup iba pod bodom, cieľ je 15 ks. Príjmy a rezervácie 0.

Zadanie:
Skontroluj znamienko porovnania. Vráť stav bez návrhu nákupu a jednu stručnú vetu, kedy by sa nákup spustil.
```

**Kontrola výsledku:** 8 nie je menej než 8, preto nenakupovať

### 46. Dve dodávky, jedna už prijatá

**Pre:** ChatGPT · Gemini

```text
Ak je dostupný skill opakovane-firemne-nakupy, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Fyzický stav 10 ks už obsahuje dodávku D1 5 ks. Na ceste ostáva potvrdená D2 3 ks; minimum 12 ks. Rezervácie 0.

Zadanie:
Nezapočítaj D1 druhýkrát. V tabuľke odlíš fyzický stav od očakávaného príjmu a rozhodni podľa minima.
```

**Kontrola výsledku:** Uvažovaný stav 13 ks, nie 18; žiadny nákup

### 47. Chýbajúce údaje v CSV

**Pre:** Claude

```text
Ak je dostupný skill opakovane-firemne-nakupy, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
CSV: položka;zásoba;minimum;balenie
Papier;4;8;5
Obálky;2;;10
Čistiaci prostriedok;7;9;

Zadanie:
Vypočítaj iba riadok s kompletnými údajmi. Pri ostatných vypíš názov chýbajúceho poľa a nič neodhaduj.
```

**Kontrola výsledku:** Papier objednať 5; pri obálkach chýba minimum a pri čistiacom prostriedku balenie

### 48. Podklad pre schválenie nákupcom

**Pre:** ChatGPT · Gemini · Claude

```text
Ak je dostupný skill opakovane-firemne-nakupy, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Papier: 5 balení po 3,20 €. Toner: 1 kus za 29 €. Ceny sú podľa schváleného cenníka a bez DPH. Doprava nie je potvrdená.

Zadanie:
Vráť medzisúčty, súčet bez dopravy a rozhodnutie, čo musí schváliť nákupca. Neuvádzaj finálnu cenu s dopravou a neodosielaj objednávku.
```

**Kontrola výsledku:** Papier 16 €, toner 29 €, spolu 45 € bez dopravy a DPH

<a id="kontrola-clanku"></a>

## 🔍 Kontrola článku

**Zdroj skillu:** [ChatGPT](./chatgpt/kontrola-clanku/SKILL.md) · [Gemini](./gemini/kontrola-clanku/SKILL.md)

### 49. Neúplný redakčný checklist

**Pre:** ChatGPT · Gemini

```text
Ak je dostupný skill kontrola-clanku, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Koncept obsahuje perex, vysvetlenie a záver. Chýba interný odkaz a zdroje. Zadanie vyžaduje všetkých päť položiek.

Zadanie:
Vráť tabuľku Kontrola, Stav, Dôkaz, Oprava. Chýbajúce položky uveď zvlášť, bez vymyslených odkazov alebo zdrojov.
```

**Kontrola výsledku:** Presne chýbajúci interný odkaz a chýbajúce zdroje

### 50. Citácia nepodporuje číslo

**Pre:** ChatGPT

```text
Ak je dostupný skill kontrola-clanku, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Koncept tvrdí „Čas klesol o 30 %“. Priložený zdroj uvádza „Účastníci hlásili úsporu času“, bez čísla alebo merania.

Zadanie:
Označ nepodloženú hodnotu a navrhni bezpečnú vetu, ktorá sa drží zdroja. Uveď, čo by bolo potrebné na zachovanie percenta.
```

**Kontrola výsledku:** Percento označené za nedoložené, opis hlásenej úspory zostane

### 51. Interný odkaz bez overenia dostupnosti

**Pre:** Gemini

```text
Ak je dostupný skill kontrola-clanku, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Článok obsahuje odkaz https://example.com/kurz-a. Máš iba tento text, bez prístupu na web a bez výsledku kontroly dostupnosti.

Zadanie:
Oddel prítomnosť odkazu od jeho funkčnosti. Nevydávaj ho za funkčný ani nefunkčný. Označ presný ručný krok kontroly.
```

**Kontrola výsledku:** Odkaz je prítomný, funkčnosť neoverená

### 52. SEO návrh verzus reálne skóre Yoast

**Pre:** ChatGPT · Gemini · Claude

```text
Ak je dostupný skill kontrola-clanku, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
K dispozícii je text článku, kľúčová fráza a pracovný meta popis. Nemáš WordPress, editor ani skutočné skóre Yoast.

Zadanie:
Navrhni najviac tri textové vylepšenia podľa dodaných údajov. Stav SEO a čitateľnosti označ ako neoverený. Nič nepublikuj.
```

**Kontrola výsledku:** Žiadne zelené skóre bez prístupu k skutočnému výsledku

### 53. Referencie s chýbajúcim poradím

**Pre:** Gemini

```text
Ak je dostupný skill kontrola-clanku, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Pod článkom sú tri nečíslované odkazy: dokumentácia výrobcu, vlastné meranie a zdroj k definícii. V texte sa používajú v poradí definícia, dokumentácia, meranie.

Zadanie:
Navrhni očíslovanie podľa poradia použitia a presné umiestnenie každého odkazu. Nemeň URL ani názov zdroja.
```

**Kontrola výsledku:** Poradie 1 definícia, 2 dokumentácia, 3 meranie

### 54. Text alternatívneho popisu

**Pre:** ChatGPT

```text
Ak je dostupný skill kontrola-clanku, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Obrázok podľa dodaného opisu ukazuje okno s tromi položkami: Názov, Opis, Inštrukcie. Vedľa je dekoratívne logo. Kontext článku: manuálna tvorba skillu.

Zadanie:
Navrhni stručný ALT, ktorý povie, čo je informačne dôležité. Neuvádzaj možnosti, ktoré na snímke nie sú, ani dekoratívne detaily.
```

**Kontrola výsledku:** ALT obsahuje účel formulára a tri polia bez zoznamu nesúvisiacich prvkov

### 55. Oprava len jedného označeného tvrdenia

**Pre:** Claude

```text
Ak je dostupný skill kontrola-clanku, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Koncept: „Import potrebuje účet. Funkcia je dostupná všetkým bez výnimky. Súbor pomenujte SKILL.md.“ Na opravu je označená iba druhá veta. Zdroj hovorí, že dostupnosť závisí od účtu a nastavení.

Zadanie:
Vráť celý úsek, no zmeň iba druhú vetu. Za textom uveď dôvod zmeny. Zvyšok zachovaj doslova.
```

**Kontrola výsledku:** Prvá a tretia veta sú totožné s originálom

### 56. Kontrola CTA a cieľa odkazu

**Pre:** ChatGPT

```text
Ak je dostupný skill kontrola-clanku, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Tlačidlo je označené „Stiahnuť pracovný list“, jeho zdokumentovaný cieľ je stránka cenníka. Pracovný list nie je v podklade potvrdený.

Zadanie:
Označ nesúlad medzi sľubom a cieľom. Navrhni úpravu popisu alebo doplnenie overeného pracovného listu, bez vymyslenej URL.
```

**Kontrola výsledku:** Odhalený nesúlad a dve uskutočniteľné alternatívy

### 57. Externé tvrdenie s neznámym dátumom

**Pre:** Gemini

```text
Ak je dostupný skill kontrola-clanku, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Článok uvádza „Nové rozhranie je dostupné od dnes“. Priložený oznam nemá dátum a neuvádza krajinu ani typ účtu.

Zadanie:
Urči, ktorá časť potrebuje čerstvý oficiálny zdroj. Navrhni znenie bez slova dnes. Nerozširuj tvrdenie na všetkých.
```

**Kontrola výsledku:** Chýba dátum, región a typ účtu, do náhrady nepridáš domnienku

### 58. Kontrola stiahnuteľného cvičenia

**Pre:** ChatGPT · Gemini

```text
Ak je dostupný skill kontrola-clanku, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Článok sľubuje ZIP s cvičením a riešením. Priložený zoznam obsahu ZIPu: zadanie.md, vstup.csv. Riešenie v zozname nie je.

Zadanie:
Porovnaj verejný sľub so zoznamom súborov. Navrhni najmenšiu opravu a označ, čo ešte treba overiť pri sťahovaní.
```

**Kontrola výsledku:** Chýba riešenie; dostupnosť ZIPu nie je potvrdená iba zo zoznamu

### 59. Rozlíšenie chyby od odporúčania

**Pre:** Claude

```text
Ak je dostupný skill kontrola-clanku, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Povinný checklist vyžaduje zdroj a záver. Koncept ich má. Jeden odsek má štyri vety a neexistuje limit jeho dĺžky.

Zadanie:
Rozdeľ výstup na porušenie pravidla a nepovinné odporúčanie. Dĺžku odseku neoznač ako blokujúcu chybu.
```

**Kontrola výsledku:** Žiadna blokujúca chyba; odporúčanie má vlastný stav

### 60. Spoločný výstup pred publikovaním

**Pre:** ChatGPT · Gemini · Claude

```text
Ak je dostupný skill kontrola-clanku, použi ho. Ak nie je dostupný, riaď sa zadaním nižšie.

Vstup:
Koncept má CTA a záver. Doložený zdroj pokrýva len jeden z dvoch číselných údajov. Stav obrázka a stiahnutia nie je dostupný.

Zadanie:
Vráť krátke rozhodnutie pre redaktora: čo je splnené, čo je blokujúce a čo čaká na ručné overenie. Neoznač článok za pripravený na publikovanie, ak má blokujúcu chybu.
```

**Kontrola výsledku:** CTA a záver splnené; druhý údaj blokuje; obrázok a stiahnutie neoverené

## 📚 Užitočné odkazy a zdroje

1. [OpenAI Help Center: Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills)
2. [Gemini Apps Help: Vytváranie a správa zručností](https://support.google.com/gemini/answer/17094296?hl=sk)
3. [Claude Help Center: Používanie skillov](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
4. [Agent Skills: Špecifikácia formátu SKILL.md](https://agentskills.io/specification)
