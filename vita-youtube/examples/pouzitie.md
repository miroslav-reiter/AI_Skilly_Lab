# Ako použiť balík

Otvorte alebo importujte skill zo ZIPu podľa možností klienta. V priečinku obsahujúcom `SKILL.md` zostávajú referencie, vzory a oba formáty ikony. Samotný import neposkytuje prístup do YouTube Studia ani povolenie čokoľvek publikovať.

Lokálna kontrola vyžaduje Python 3.9 alebo novší, bez balíčkov tretích strán. Výsledok `chyby: []` hovorí len o dodanom súbore, nie o reálnom stave videa.

```bash
python scripts/over_metadata.py examples/vzor_koncept.json
```

Skúšobné pokyny na aktiváciu:

1. „Priprav z tejto nahrávky koncept VITA. Nič nezverejňuj. Časy over podľa priložených titulkov.“
2. „Skontroluj tento popis oproti pravidlám VITA a nevykonávaj zápis.“
3. „Na tomto koncepte oprav iba miesto videa a hashtagy. Zvyšok nechaj tak.“

## Kontrola konkrétneho dielu a OneUp

- Do `overeny_odkaz_kurzu` zadaj presnú URL nezávisle overenú na stránke kurzu, nie odkaz skopírovaný z kontrolovaného opisu.
- `video_id` musí patriť upravovanému dielu a `zdroj_video_id` jeho overeným titulkom alebo záznamu. `overene_kapitoly` vyplň ako zoznam úplných riadkov s časmi a názvami po nezávislej kontrole. Pri chýbajúcich podkladoch skript nemôže potvrdiť ich správnosť.
- Pri schválenom prome môžeš doplniť objekt `oneup`: `datum_premiery` vo formáte `RRRR-MM-DD`, `pasmo` ako `Europe/Bratislava` a `prva_vlna` aj `druha_vlna` vo formáte `RRRR-MM-DD 09:00`. Nástroj číta dodané údaje, nič neplánuje a neoveruje živý stav. Obe vlny po uložení skontroluj aj v OneUp.
