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
