"""Recompute percentages and tied ranks from the anonymized TR100 delivery records."""
import csv
from pathlib import Path
from statistics import mean
ROOT = Path(__file__).resolve().parents[1] / 'results'
def read(kind):
    with (ROOT / f'TR100-code-{kind}.csv').open(encoding='utf-8-sig') as stream:
        return list(csv.DictReader(stream, delimiter=';'))
def val(x):
    return float(x.replace(',', '.'))
def key(row):
    return row['model'], row['task'], row['mode']
def main():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    models = {r['model'] for r in read('baseline')}
    assert len(models) == 13
    expected = {(m, f'K0{i}', u) for m in models for i in range(1, 9) for u in ('single','multi')}
    scores = {}
    for kind in ['baseline','updated']:
        rows = read(kind)
        assert len(rows) == len(expected) and {key(r) for r in rows} == expected
        for r in rows:
            assert int(r['tests']) > 0 and 0 <= int(r['passed']) <= int(r['tests'])
            assert abs(val(r['accuracy']) - 100*int(r['passed'])/int(r['tests'])) < 0.00001
            assert val(r['delivery']) == 100*(r['direct_status']=='tested')
            if any(int(r[k]) for k in ['cut','loop','empty']):
                assert val(r['reliable']) == 0
        for mode in ['all','single','multi']:
            for m in models:
                group = [r for r in rows if r['model']==m and (mode=='all' or r['mode']==mode)]
                assert sum(int(x['tests']) for x in group) == (152 if mode=='all' else 76)
                for metric in ['delivery','accuracy','reliable']:
                    scores[kind,mode,metric,m] = mean(val(x[metric]) for x in group)
    pairs = read('pairs')
    assert {key(x) for x in pairs} == {key(x) for x in read('updated') if x['replay']=='1'}
    ranks = read('ranking')
    assert len(ranks) == len({(x['model'],x['metric'],x['mode']) for x in ranks}) == 117
    for x in ranks:
        for kind,col in [('baseline','base'),('updated','updated')]:
            m,mode,metric=x['model'],x['mode'],x['metric']
            v=scores[kind,mode,metric,m]
            assert abs(v-val(x[col]))<0.00002
            assert int(x['rank_'+col]) == 1+sum(scores[kind,mode,metric,n]>v+0.00002 for n in models)
        assert abs(val(x['delta'])-val(x['updated'])+val(x['base']))<0.00002
    print(f'OK | {len(expected)} code deliveries | {len(pairs)} matched replays | {len(ranks)} ranks')
if __name__ == '__main__':
    main()
