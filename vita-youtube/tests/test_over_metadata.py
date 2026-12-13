import json
import unittest
from copy import deepcopy
from pathlib import Path
from over_metadata import over, PIN

class Kontrola(unittest.TestCase):
    def setUp(self):
        self.d=json.loads((Path(__file__).parent.parent/'examples'/'vzor_koncept.json').read_text(encoding='utf-8'))
    def check_bad(self, fn):
        d=deepcopy(self.d)
        fn(d)
        self.assertTrue(over(d)['chyby'])
    def test_correct(self):
        q=over(self.d)
        self.assertEqual(q['chyby'],[])
        self.assertEqual(q['upozornenia'],[])
        self.assertEqual(q['merania']['kapitoly'],4)
    def test_question_mark(self): self.check_bad(lambda d: d.update(nazov=d['nazov'][:-1]))
    def test_case(self): self.check_bad(lambda d: d.update(nazov=d['nazov'].replace('Používať','používať')))
    def test_heading_blank(self): self.check_bad(lambda d: d.update(popis=d['popis'].replace('⭐\n⌨','⭐\n\n⌨')))
    def test_heading_suffix(self): self.check_bad(lambda d: d.update(popis=d['popis'].replace('Začiatočník ⭐','Začiatočník - téma ⭐')))
    def test_missing_opening_url(self): self.check_bad(lambda d: d.update(popis=d['popis'].replace('➡ https://www.vita.sk/','➡ https://example.com/')))
    def test_spacing_time(self): self.check_bad(lambda d: d.update(popis=d['popis'].replace('(00:02:20)','(00:00:05)')))
    def test_malformed_late_chapter(self): self.check_bad(lambda d: d.update(popis=d['popis'].replace('⌨️ (00:04:51)','00:04:51')))
    def test_audience(self): self.check_bad(lambda d: d['komentare'].update(min_odber_dni=1))
    def test_location(self): self.check_bad(lambda d: d.update(miesto='Bratislava'))
    def test_visibility(self): self.check_bad(lambda d: d.update(termin='2026-12-27T09:00:00+01:00'))
    def test_pin(self): self.check_bad(lambda d: d.update(pripnuty_komentar=PIN))
    def test_char_ceiling(self): self.check_bad(lambda d: d.update(popis=d['popis']+'x'*4001))
    def test_tags_are_not_hashtags(self):
        d=deepcopy(self.d); d['stitky_studio_znaky']=120
        self.assertTrue(over(d)['upozornenia']); self.assertFalse(over(d)['chyby'])

    def test_title_part_suffix(self):
        self.d['nazov'] += ' (1. Časť)'
        self.assertEqual(over(self.d)['chyby'], [])
    def test_wrong_vita_course(self):
        self.d['popis'] = self.d['popis'].replace('/online-kurz-google-gemini-ai-i-zaciatocnik/', '/online-kurz-iny/')
        self.assertTrue(any('overenú URL' in e for e in over(self.d)['chyby']))
    def test_wrong_video_id(self):
        self.d['video_id'] = 'mf7_8K8hJew'
        self.assertTrue(any('ID kontrolovaného videa' in e for e in over(self.d)['chyby']))
    def test_wrong_verified_chapter(self):
        self.d['popis'] = self.d['popis'].replace('(00:02:20)', '(00:02:17)')
        self.assertTrue(any('s overeným podkladom' in e for e in over(self.d)['chyby']))
    def test_same_time_for_both_waves(self):
        self.d['oneup'] = dict(datum_premiery='2026-12-14', pasmo='Europe/Bratislava', prva_vlna='2026-12-14 09:00', druha_vlna='2026-12-14 09:00')
        self.assertEqual(over(self.d)['chyby'], [])
        self.d['oneup']['druha_vlna'] = '2026-12-14 09:05'
        self.assertTrue(any('Obe vlny OneUp' in e for e in over(self.d)['chyby']))
