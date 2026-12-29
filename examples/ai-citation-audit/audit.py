"""Reproduce the 50 firm-size comparisons. Python 3.10+, no network or dependencies."""
from collections import Counter
import csv
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction
from hashlib import sha256
import io
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
DIGEST = '258f17ec3c88daab3a98853f16719e79642487dc343daa161c4b1d46a877bb2d'
MEMBERS = 'AT BE BG CY CZ DE DK EE EL ES FI FR HR HU IE IT LT LU LV MT NL PL PT RO SE SI SK'.split()
SIZES = {'small': '10-49', 'medium': '50-249', 'large': 'GE250'}
METRICS = ('share', 'points', 'relative')
MARGIN = Fraction(1, 20)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def source(raw):
    require(sha256(raw).hexdigest() == DIGEST, 'Source changed. Review flags and definitions first.')
    table = {}
    for r in csv.DictReader(io.StringIO(raw.decode('utf-8'))):
        geo, year, size = r['geo'], int(r['year']), r['size']
        if geo == 'EU27_2020' or size not in SIZES.values():
            continue
        key = (geo, year, size)
        require(key not in table, 'Duplicate record')
        value = Fraction(r['share_pct']) if r['share_pct'] else None
        require(value is None or MARGIN < value < 100 - MARGIN, 'Check bounds or zero base')
        table[key] = (value, r['flag'])
    expected = {(g, t, s) for g in MEMBERS for t in (2024, 2025, 2026) for s in SIZES.values()}
    require(set(table) == expected, 'Check coverage')
    flags = {k: v[1] for k, v in table.items() if v[1]}
    require(flags == {('NL', 2025, '10-49'): 'b', ('PT', 2026, '50-249'): 'u'}, 'Check flags')
    require([k for k, v in table.items() if v[0] is None] == [('PT', 2026, '50-249')], 'Check missing data')
    return {k: v[0] for k, v in table.items() if k[0] not in ('PT', 'NL')}


def score(before, after):
    require(before > 0, 'Relative change requires a positive starting rate')
    return (after, after - before, (after / before - 1) * 100)


def leaders(pairs):
    """For each size both changes increase with the end rate and decrease with the start."""
    require(set(pairs) == set(SIZES), 'Check size classes')
    values = {k: score(a, b) for k, (a, b) in pairs.items()}
    lower = {k: score(a + MARGIN, b - MARGIN) for k, (a, b) in pairs.items()}
    upper = {k: score(a - MARGIN, b + MARGIN) for k, (a, b) in pairs.items()}
    first, uncertain = [], []
    for i, label in enumerate(METRICS):
        top = max(pairs, key=lambda k: values[k][i])
        require(sum(v[i] == values[top][i] for v in values.values()) == 1, 'Tie at source precision')
        first.append(top)
        if any(upper[k][i] >= lower[top][i] for k in pairs if k != top):
            uncertain.append(label)
    return first, uncertain


def one(value):
    exact = Decimal(value.numerator) / Decimal(value.denominator)
    return str(exact.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP))


def comparisons(raw):
    table = source(raw)
    for year in (2025, 2026):
        for geo in MEMBERS:
            if (geo, year, '10-49') not in table:
                continue
            pairs = {k: (table[geo, year - 1, s], table[geo, year, s]) for k, s in SIZES.items()}
            first, unsure = leaders(pairs)
            row = dict(geo=geo, start=year - 1, end=year)
            for k, (a, b) in pairs.items():
                for label, number in zip(('start_pct', 'end_pct', 'gain_pp', 'relative_pct'),
                                         (a, *score(a, b)), strict=True):
                    row[k + '_' + label] = one(number)
            row.update(zip(METRICS, first, strict=True))
            row.update(three_distinct=int(len(set(first)) == 3), growth_disagrees=int(first[1] != first[2]),
                       sensitive_to_rounding=' '.join(unsure))
            yield row


def export(records):
    out = io.StringIO()
    writer = csv.DictWriter(out, fieldnames=list(records[0]), lineterminator='\n')
    writer.writeheader()
    writer.writerows(records)
    return out.getvalue().encode('utf-8')


def totals(records):
    for year in (2025, 2026):
        group = [r for r in records if r['end'] == year]
        yield dict(end=year, countries=len(group), three=sum(r['three_distinct'] for r in group),
                   different=sum(r['growth_disagrees'] for r in group),
                   sensitive=sum(bool(r['sensitive_to_rounding']) for r in group),
                   winners={m: dict(Counter(r[m] for r in group)) for m in METRICS})


if __name__ == '__main__':
    data = list(comparisons((HERE / 'observations.csv').read_bytes()))
    if sys.argv[1:] == ['--csv']:
        sys.stdout.buffer.write(export(data))
    else:
        require(not sys.argv[1:], 'Use --csv to print the full table')
        require(export(data) == (HERE / 'audit.csv').read_bytes(), 'Output mismatch')
        for result in totals(data):
            print(result)
