"""Validate a local SWYNEX practice CSV or run a standalone synthetic demo."""
import csv
import sys
from pathlib import Path
from collections import Counter

FIELDS = ['sample_id', 'gene_id', 'condition', 'raw_count', 'library_size']

def inspect_rows(rows):
    if not rows:
        return 'empty input'
    for number, row in enumerate(rows, 1):
        if set(row) != set(FIELDS) or any(not (v or '').strip() for v in row.values()):
            return f'row {number} missing field or extra column'
        if row['condition'] not in ('control','comparison'):
            return f'row {number} unknown condition'
        try:
            count, size = int(row['raw_count']), int(row['library_size'])
        except ValueError:
            return f'row {number} non-integer count or size'
        if count < 0 or size <= 0 or count > size:
            return f'row {number} invalid count or size'
    return f'accepted {len(rows)} rows'

def run():
    original = len(sys.argv) > 1
    if original:
        with Path(sys.argv[1]).open(encoding='utf-8-sig',newline='') as source:
            reader = csv.DictReader(source)
            if reader.fieldnames != FIELDS:
                raise ValueError('Unexpected field names or order')
            rows = list(reader)
        expected = 160
    else:
        rows = [dict(zip(FIELDS,r)) for r in [('demo01','A','control','3','100'),('demo02','A','comparison','0','200')]]
        expected = 2
    if not rows:
        raise ValueError('Input has no data rows')
    # Test failures on independent fictional examples. Never edit the source.
    demo = dict(zip(FIELDS,['demo03','B','control','7','100']))
    tests = [
        ('Original input' if original else 'Demo input',rows,f'accepted {expected} rows','All rows checked'),
        ('Empty input',[],'empty input','Zero rows'),
        ('Negative count',[dict(demo,raw_count='-1')],'row 1 invalid count or size','Count -1 and size 100'),
        ('Missing ID',[dict(demo,sample_id='')],'row 1 missing field or extra column','Empty sample ID'),
        ('Zero size',[dict(demo,library_size='0')],'row 1 invalid count or size','Size 0'),
        ('Above total',[dict(demo,raw_count='101')],'row 1 invalid count or size','Count 101 and size 100'),
        ('Zero count',[dict(demo,raw_count='0')],'accepted 1 rows','Count 0 and size 100'),
        ('Fraction',[dict(demo,raw_count='1.5')],'row 1 non-integer count or size','Count 1.5'),
        ('Unknown group',[dict(demo,condition='other')],'row 1 unknown condition','Group other')]
    output = 'validation.csv' if original else 'demo-results.csv'
    passed = 0
    with open(output,'w',newline='') as out:
        writer = csv.writer(out)
        writer.writerow(['test_id','test_case','expected','observed','pass_fail','evidence'])
        for i,(name,sample,target,note) in enumerate(tests,1):
            actual = inspect_rows(sample)
            success = actual == target
            passed += success
            writer.writerow([f'T{i:02}',name,target,actual,'PASS' if success else 'FAIL',note])
    print(f'{passed}/{len(tests)} checks passed')
    if passed != len(tests):
        raise SystemExit('Review '+output)
    for key in FIELDS[:2]:
        print(key, len(set(r[key] for r in rows)), 'distinct')
    print(dict(Counter(r['condition'] for r in rows)))

if __name__ == '__main__':
    run()
