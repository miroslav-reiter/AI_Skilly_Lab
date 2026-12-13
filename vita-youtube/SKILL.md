---
name: vita-youtube
description: Pripravuje, opravuje a overuje koncepty, videá a premiéry YouTube kanála VITA Academy podľa redakčných pravidiel. Použi pri názve, opise, kapitolách, miniatúrach, zoznamoch, komentároch alebo predpublikačnej kontrole videa VITA.
---

# YouTube VITA Academy

V každom texte a výstupe píš značku **VITA** výhradne veľkými písmenami: je to skratka pre **Virtual IT Academy**. Existujúce URL a technické identifikátory zachovaj doslovne; názov skillu v metadátach musí zostať `vita-youtube`.

Na začiatku načítaj [pravidlá VITA](references/pravidla-vita.md) a porovnaj ich s dostupnou aktuálnou kópiou z [firemného GitHubu](https://github.com/IT-Academy-SK/VITA_Blog_Automatizacia/blob/main/docs/pravidla-youtube-a-video.md). Verzia v balíku je overený snímok k 13. 12. 2026. Posledný výslovný pokyn vlastníka pre konkrétne video má prednosť. Ako formátový vzor otvor jedno aktuálne schválené video VITA; stav cudzieho videa ani šablóny nie je povolenie kopírovať jeho metadáta.

## Najprv urč režim

- **Návrh alebo audit:** priprav výstupy alebo označ rozdiely; nič na kanáli nemeň
- **Príprava konceptu:** uprav iba požadované polia v správnom videu. Zachovaj stav konceptu, bez termínu, komentárov, reakcií a promo publikácie
- **Čiastková oprava:** zapíš iba vymenované zmeny. Ostatné polia môžeš skontrolovať, nie prepísať
- **Schválené zverejnenie alebo premiéra:** postupuj len podľa oprávnenia pre konkrétne video, viditeľnosť a termín. Uloženie formulára, zverejnenie, pripnutie komentára a odoslanie na ďalšie kanály sú odlišné úkony

## Pracovný postup

1. Over kanál @VITA-Academy, ID a konkrétny kurz alebo program. Zaznamenaj aktuálnu viditeľnosť, názov, zdrojový súbor a pri oprave len dotknuté polia. URL Vimeo priečinka nie je identifikátor konkrétneho videa; najprv skontroluj názov, stopáž a zhodu obsahu
2. Priprav slovenský názov do 100 znakov, s presným názvom kurzu, bežným spojovníkom, veľkými začiatočnými písmenami kľúčových slov v téme a otáznikom pri otázke. Ako prvé v opise uveď výzvu „Absolvujte celý online kurz“ s názvom a priamym odkazom
3. Pod výzvu pridaj nadpis obsahu bez prípony s témou videa. Prvá kapitola nasleduje hneď na ďalšom riadku, všetky v tvare `⌨️ (HH:MM:SS) Názov`. Časy použi len z overeného záznamu, prepisu alebo titulkov. Bez dôkazu nevpisuj odhad do Studia. Za kapitolami nasleduje praktický opis, overené odkazy a hashtagy; pri dlhom videu je v poriadku 3 000 až 4 000 znakov vrátane všetkého
4. Oddeľ hashtagy od poľa Štítky (cieľ 400 až 480 znakov podľa počítadla v Studiu). Zaradenie vyber podľa obsahu a existujúcich relevantných zoznamov. Vyber skutočný výsledok miesta IT Academy na Tomášikovej v Bratislave, nenechaj len vyhľadávaný text. Over jazyk, kategóriu a publikum
5. Komentáre: zapnuté, prísne moderovanie, odberatelia a členovia, minimálne 1 týždeň. Schválený obrázok nahraj ako miniatúru, nie ako náhradu iného podkladu. Záverečnú obrazovku, reklamy, vhodnosť pre reklamu, premiéru a komentáre rieš podľa úplných pravidiel a oprávnenia. Neodosielaj nepravdivé alebo neoverené hodnotenie vhodnosti pre reklamu
6. Pred uložením odlíš upravené polia od kontrolovaných. Po uložení obnov Studio a over hodnoty tam, kde ich vidí vlastník. Po publikovaní, ak bolo schválené, zvlášť over stav, funkčnosť prehrávača, kapitoly a prípadné komentáre. Zaznamenaj len overený výsledok; ak sa zápis nepotvrdí, najprv over stav a až potom opakuj. Pri technickej prekážke nezamieňaj chýbajúci dôkaz za neúspech ani za úspech

## Propagácia schválenej premiéry

- Obe vlny OneUp plánuj **presne o 09:00 Europe/Bratislava** v deň potvrdenej premiéry. Žiadny automatický posun o dve či päť minút. Ak termín v Studiu s tým nesedí, nemeň ho bez potvrdenia
- Prvá vlna: schválená miniatúra 16:9. Druhá vlna: samostatný vizuál 1:1 (1080 × 1080), nie orez. Kontroluj v oboch správne YouTube ID, deň, čas, účty a obrázky. Pozri [pravidlá OneUp](references/pravidla-socialne-siete-oneup.md)
- Pri rozdelenom videu over podklady pre konkrétne ID a stopáž dielu; časy z celej verzie neprenášaj. Za otáznikom smie nasledovať označenie dielu, napríklad `? (1. Časť)`. Presnú URL kurzu a kapitoly porovnaj s nezávisle overenými podkladmi podľa [návodu na lokálnu kontrolu](examples/pouzitie.md)

## Podklady podľa potreby

- [Kompletné pravidlá VITA](references/pravidla-vita.md): miniatúry, speňažovanie, záverečné obrazovky, premiéry, štyri komentáre, reakcie a evidencia
- [Rozhodovanie a odovzdanie](references/rozhodovanie-a-kontrola.md): aký zápis je povolený, overovacia matica a známe slepé miesta
- [Vzory dobrej praxe](examples/vzory.md): skutočný Gemini príklad, zámerne chybný koncept a schválenie premiéry
- [Kontrolný nástroj](scripts/over_metadata.py): lokálna kontrola formátu zo súboru JSON; bez siete a bez zmien v Studiu
- [Ikona SVG](assets/icon.svg) a [ikona PNG](assets/icon.png): vlastná grafika pre tento skill, nie logo YouTube ani miniatúra videa
