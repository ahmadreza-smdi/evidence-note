"""Offline checks for data selection, calculation, sensitivity and reader."""
import unittest
from itertools import product
from fractions import Fraction
import json
import audit
import build


class Study(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw = (audit.HERE / 'observations.csv').read_bytes()
        cls.rows = list(audit.comparisons(cls.raw))
        cls.es = next(r for r in cls.rows if r['geo'] == 'ES' and r['end'] == 2026)

    def test_digest(self):
        for other in (self.raw + b'\n', self.raw.replace(b'17.2', b'17.3')):
            with self.assertRaises(ValueError):
                audit.source(other)

    def test_panel(self):
        keys = {(r['geo'], r['end']) for r in self.rows}
        self.assertEqual(len(keys), 50)
        self.assertEqual(len(self.rows), 50)
        countries = set(audit.MEMBERS) - {'PT', 'NL'}
        self.assertEqual(keys, set(product(countries, [2025, 2026])))
        self.assertEqual(len(audit.source(self.raw)), 225)

    def test_spain(self):
        self.assertEqual([self.es[k] for k in ('share', 'points', 'relative')], ['large', 'medium', 'small'])
        self.assertEqual(self.es['medium_gain_pp'], '18.8')
        self.assertEqual(self.es['small_relative_pct'], '66.3')
        self.assertEqual(self.es['large_end_pct'], '74.4')

    def test_contrasting_case(self):
        row = next(r for r in self.rows if r['geo'] == 'BE' and r['end'] == 2026)
        self.assertEqual((row['share'], row['points'], row['relative']), ('large', 'small', 'small'))

    def test_zero_and_ties(self):
        with self.assertRaises(ValueError):
            audit.score(Fraction(0), Fraction(2))
        with self.assertRaisesRegex(ValueError, 'Tie'):
            audit.leaders({k: (Fraction(3), Fraction(4)) for k in audit.SIZES})
        with self.assertRaisesRegex(ValueError, 'size classes'):
            audit.leaders({})

    def test_all_boundary_combinations(self):
        names = ['small', 'medium', 'large']
        metrics = ['share', 'points', 'relative']
        for r in self.rows:
            sensitive = set()
            values = [int(Fraction(r[k+'_'+f+'_pct']) * 20) for k in names for f in ('start', 'end')]
            for shift in product((-1, 1), repeat=6):
                a, b, c, d, e, f = [x+y for x, y in zip(values, shift)]
                for label, results in zip(metrics, ((b, d, f), (b-a, d-c, f-e),
                                                    (Fraction(b,a), Fraction(d,c), Fraction(f,e)))):
                    largest = max(results)
                    if results.count(largest) > 1 or names[results.index(largest)] != r[label]:
                        sensitive.add(label)
            self.assertEqual(sensitive, set(r['sensitive_to_rounding'].split()))

    def test_first_period(self):
        flags = {r['geo']: r['sensitive_to_rounding'] for r in self.rows if r['sensitive_to_rounding']}
        self.assertEqual(flags, {'BG':'relative','EE':'points relative','FI':'points','MT':'points'})
        self.assertTrue(all(r['end'] == 2025 for r in self.rows if r['sensitive_to_rounding']))

    def test_distinct(self):
        self.assertEqual(sorted(r['geo'] for r in self.rows if r['end'] == 2026 and r['three_distinct']),
                         'AT CY CZ EE EL ES FI IT LU SE SI'.split())
        a, b = audit.totals(self.rows)
        self.assertEqual((a['three'], b['three'], a['different'], b['different']), (3, 11, 21, 21))
        self.assertEqual(b['winners']['relative'], {'small':23, 'medium':2})

    def test_csv(self):
        self.assertEqual(audit.export(self.rows), (audit.HERE / 'audit.csv').read_bytes())

    def test_languages(self):
        words = json.loads(build.read('words.json'))
        self.assertEqual(set(words), {'en','fa','ar'})
        for w in words.values():
            self.assertEqual(set(words['en']), set(w))
            for k in ('labels','questions','formulas'):
                self.assertEqual(len(set(w[k])), 3)

    def test_build(self):
        self.assertEqual(build.build().encode(), (audit.HERE / build.OUTPUT).read_bytes())


if __name__ == '__main__':
    unittest.main()
