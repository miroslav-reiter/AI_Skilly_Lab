"""Lokálna kontrola pripravených metadát. Bez siete a bez zápisu."""
import argparse
import json
import re
from pathlib import Path
from urllib.parse import urlparse

CHAPTER = re.compile(r'^⌨️ \((\d\d):(\d\d):(\d\d)\) ([^\s].*)$')
STAMP = re.compile(r'^\s*(?:⌨️?\s*)?\(?\d{1,2}:\d\d(?::\d\d)?\)?[ :]+')
PIN = '🏆 Ročné predplatné na všetky online kurzy (Až 700+ certifikovaných kurzov) ➡ https://www.vita.sk/rocne-predplatne-online-kurzy/'

def over(d):
    chyby, upozornenia = [], []
    def err(ok, msg):
        if not ok: chyby.append(msg)
    def warn(ok, msg):
        if not ok: upozornenia.append(msg)
    title, desc = d.get('nazov', ''), d.get('popis', '')
    name = d.get('kurz', '')
    kind = d.get('typ', 'kurz')
    err(kind in ('kurz', 'program'), 'Typ musí byť kurz alebo program.')
    unit = 'program' if kind == 'program' else 'kurz'
    err(bool(name), 'Chýba presný názov kurzu alebo programu.')
    err(0 < len(title) <= 100, 'Názov musí mať najviac 100 znakov.')
    err(title.startswith(f'Online {unit} {name} - '), 'Chýba presný názov kurzu alebo programu a spojovník.')
    if d.get('otazka') is True:
        err(bool(re.search(r'\?(?: \([1-9][0-9]*\. Časť\))?$', title)), 'Otáznik patrí na koniec otázky, pred prípadné označenie dielu.')
    subject = title.removeprefix(f'Online {unit} {name} - ')
    for keyword in d.get('klucove_slova_nazvu', []):
        expected = keyword[:1].upper() + keyword[1:]
        err(bool(re.search(r'(?<!\w)'+re.escape(expected)+r'(?!\w)', subject)), f'V téme názvu chýba správny tvar: {expected}.')
    err(not set(title + desc) & {chr(8211), chr(8212)}, 'Použi bežný spojovník namiesto typografickej pomlčky.')
    err(0 < len(desc) <= 4000, 'Popis presahuje interný strop 4 000 znakov alebo je prázdny.')
    lines = desc.splitlines()
    err(bool(lines) and lines[0] == f'Absolvujte celý online {unit} {name}', 'Popis nezačína presnou výzvou ku kurzu alebo programu.')
    url_line = lines[1] if len(lines) > 1 else ''
    url = urlparse(url_line.removeprefix('➡ '))
    err(url_line.startswith('➡ ') and url.scheme == 'https' and url.hostname in ('www.vita.sk', 'vita.sk') and len(url.path.strip('/')) > 0, 'Na druhom riadku chýba priamy odkaz na VITA.')
    expected_url = d.get('overeny_odkaz_kurzu')
    if expected_url:
        err(url_line == f'➡ {expected_url}', 'Úvodný odkaz nesmeruje na overenú URL tohto kurzu alebo programu.')
    elif d.get('kompletna_kontrola'):
        upozornenia.append('Chýba nezávisle overená presná URL kurzu alebo programu.')
    heading = f'⭐ Obsah online {unit}u {name} ⭐'
    err(lines.count(heading) == 1, 'Chýba presný nadpis obsahu bez prípony videa.')
    times, chapter_lines = [], []
    if heading in lines:
        idx = lines.index(heading)
        err(idx == 3 and lines[2] == '', 'Obsah musí byť hneď za výzvou a odkazom, pred sprievodným textom.')
        for line in lines[idx+1:]:
            m = CHAPTER.fullmatch(line)
            if not m: break
            h, minute, s = map(int, m.groups()[:3])
            err(minute < 60 and s < 60, 'Minúty a sekundy musia byť v rozsahu 00 až 59.')
            times.append(h*3600+minute*60+s)
            chapter_lines.append(line)
        err(not any(STAMP.match(line) for line in lines[idx+1+len(times):]), 'Ďalšia časová značka je mimo súvislého bloku alebo má chybný formát.')
    if d.get('kapitoly_rozpracovane') is True and not times:
        upozornenia.append('Kapitoly sú rozpracované. Bez dôkazu ich neukladaj do Studia.')
    else:
        err(len(times) >= 3 and times[0] == 0, 'Pod nadpisom bez prázdneho riadka musia byť aspoň tri kapitoly od nuly.')
        err(all(b-a >= 10 for a,b in zip(times,times[1:])), 'Kapitoly musia byť v poradí najmenej po 10 sekundách.')
        dur = d.get('stopaz_s')
        if times and isinstance(dur, (int, float)):
            err(dur - times[-1] >= 10, 'Posledná kapitola musí mať aspoň 10 sekúnd, nesmie presiahnuť stopáž.')
        if d.get('casovanie_overene') is not True:
            upozornenia.append('Časovanie nie je označené za overené; formát nenahrádza kontrolu titulkov.')
    evidence = d.get('overene_kapitoly')
    if evidence is not None:
        vid, source_id = d.get('video_id'), d.get('zdroj_video_id')
        err(isinstance(vid, str) and bool(re.fullmatch(r'[A-Za-z0-9_-]{11}', vid)) and vid == source_id,
            'Overené kapitoly nepatria k ID kontrolovaného videa.')
        err(isinstance(evidence, list) and bool(evidence) and evidence == chapter_lines,
            'Časy, názvy alebo poradie kapitol sa nezhodujú s overeným podkladom k dielu.')
    elif d.get('kompletna_kontrola') and times:
        upozornenia.append('Kapitoly neboli porovnané s nezávislým podkladom ku konkrétnemu YouTube ID.')
    promo = d.get('oneup')
    if promo is not None:
        if not isinstance(promo, dict):
            err(False, 'OneUp musí byť objekt s údajmi oboch vĺn.')
        else:
            day = promo.get('datum_premiery')
            err(isinstance(day, str) and bool(re.fullmatch(r'\d{4}-\d{2}-\d{2}', day or '')),
                'Chýba overený dátum premiéry vo formáte RRRR-MM-DD.')
            err(promo.get('pasmo') == 'Europe/Bratislava', 'OneUp musí používať pásmo Europe/Bratislava.')
            for wave in ('prva_vlna', 'druha_vlna'):
                err(promo.get(wave) == f'{day} 09:00', 'Obe vlny OneUp musia byť presne o 09:00 v deň premiéry.')
    tags = re.findall(r'#[\w]+',lines[-1]) if lines else []
    warn(bool(tags), 'Na konci chýbajú hashtagy.')
    warn(len(tags) == len(set(t.casefold() for t in tags)), 'Hashtagy obsahujú duplicity.')
    warn(len(tags) >= 10, 'Over, či je hashtagov dostatok vzhľadom na tému, nepridávaj výplň.')
    warn(set(('#vitaacademy','#miroslavreiter','#reiter')).issubset({t.casefold() for t in tags}), 'Skontroluj tri značkové hashtagy.')
    yt_tags=d.get('stitky_studio_znaky')
    if yt_tags is not None:
        err(isinstance(yt_tags,int) and 0 <= yt_tags <= 500, 'Štítky prekročili limit Studia alebo nie sú číselné.')
        warn(isinstance(yt_tags,int) and 400 <= yt_tags <= 480, 'Štítky v Studiu nie sú v cieľovom pásme 400 až 480 znakov.')
    if d.get('rezim') == 'koncept':
        err(d.get('stav') in ('koncept','sukromne') and not d.get('termin'), 'Koncept musí zostať súkromný a bez termínu.')
        err(not d.get('pripnuty_komentar'), 'Ku konceptu nepridávaj verejný komentár.')
    if d.get('kompletna_kontrola'):
        warn(len(set(d.get('zoznamy',[]))) >= 3, 'Skontroluj viaceré relevantné playlisty; nenahrádzaj ich nesúvisiacimi.')
        err(d.get('miesto') == 'IT Academy - Akreditované Kurzy a Školenia', 'Miesto musí byť vybraný výsledok IT Academy v Bratislave.')
        k=d.get('komentare',{})
        err(k.get('publikum')=='odberatelia_a_clenovia' and k.get('min_odber_dni')==7 and k.get('moderovanie')=='prisne' and k.get('zapnute') is True, 'Komentáre: zapnuté, prísne, odberatelia a členovia, 1 týždeň.')
    if d.get('pripnuty_komentar'):
        err(d['pripnuty_komentar'] == PIN, 'Text pripnutého komentára sa nezhoduje s doslovným vzorom.')
    return {'chyby':chyby,'upozornenia':upozornenia,'merania':{'nazov_znakov':len(title),'popis_znakov':len(desc),'kapitoly':len(times),'hashtagy':len(tags)}}

if __name__ == '__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('json')
    a=p.parse_args()
    res=over(json.loads(Path(a.json).read_text(encoding='utf-8-sig')))
    print(json.dumps(res, ensure_ascii=False, indent=2))
    raise SystemExit(bool(res['chyby']))
