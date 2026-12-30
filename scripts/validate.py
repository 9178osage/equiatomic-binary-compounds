from pathlib import Path
import csv
from collections import Counter

root = Path(__file__).resolve().parents[1]
def read(name):
    with (root / 'data' / name).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))
rows = read('compounds.csv')
changes = read('changes-v3.0.csv')
summary = read('summary.csv')
assert len(rows) == 533
assert len({r['pair_key'] for r in rows}) == 533
assert [r['id'] for r in rows] == [f'BC-{i:03d}' for i in range(1, 534)]
assert all(r['element_1'] != r['element_2'] and r['pair_key'] == '-'.join(sorted([r['element_1'], r['element_2']])) for r in rows)
statuses = ['isolable', 'detected_or_metastable', 'unconfirmed']
expected = [(47,11,25),(86,14,12),(103,37,35),(19,18,6),(37,18,65)]
counts = Counter((r['tier'], r['status_as_reported']) for r in rows)
assert [tuple(counts[f'T{i}',s] for s in statuses) for i in range(1,6)] == expected
assert Counter(r['status_as_reported'] for r in rows) == dict(zip(statuses, [292,98,143]))
assert len(changes) == 25 and len({r['id'] for r in changes}) == 25
byid = {r['id']:r for r in rows}
assert {r['id'] for r in changes} == {r['id'] for r in rows if r['source_marker']=='\u2021'}
assert all(r['current_status']==byid[r['id']]['status_as_reported'] and r['current_status']!=r['previous_status'] for r in changes)
assert len(summary)==6
for s,expected_row in zip(summary, expected+[(292,98,143)]):
    a,b,c=expected_row
    assert tuple(int(s[k]) for k in statuses)==expected_row
    assert int(s['total'])==a+b+c and int(s['reported_confirmed'])==a+b
    assert s['reported_confirmed_percent']==f'{(a+b)/(a+b+c)*100:.1f}'
print('PASS: 533 unique pairs, 25 changes, 292 / 98 / 143; reported confirmed 73.2%.')
