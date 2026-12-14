"""Run with Python 3.9+ from any directory. All prices are in USD."""
import csv
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parent

def money(x):
    return x.quantize(D(".01"), rounding=ROUND_HALF_UP)

def analyze(rows):
    # Exclude the target itself. Keep exact half-cent medians for decisions.
    for r in rows:
        group = [x for x in rows if x != r and x['product']==r['product']
                 and x['package']==r['package']]
        r['peers'] = len(group)
        r['action'] = 'Insufficient'
        if len(group)<5 or r['package']=='Unclear':
            continue
        for field in ('price','delivered'):
            ref = median(x[field] for x in group)
            gap = 100*(ref-r[field])/ref
            r[field+'_median'] = money(ref)
            r[field+'_gap_pct'] = money(gap)
            for cutoff in (10,15,20):
                r[field+'_flag_'+str(cutoff)] = int(gap >= cutoff)
        r['action'] = 'Review' if r['delivered_flag_15'] else 'Pass'

def main():
    with (ROOT/'listings.csv').open(encoding='utf-8-sig') as f:
        rows = list(csv.DictReader(f))
    assert len({r['id'] for r in rows})==len(rows)
    for r in rows:
        r['price'],r['shipping']=D(r['price']),D(r['shipping'])
        assert r['price']>0 and r['shipping']>=0
        r['delivered']=money(r['price']+r['shipping'])
    analyze(rows)
    rows.sort(key=lambda r:r.get('delivered_gap_pct',D('-Infinity')),reverse=True)
    with (ROOT/'results.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rows for k in r)))
        writer.writeheader()
        writer.writerows(rows)
    for product in dict.fromkeys(r['product'] for r in rows):
        group=[r for r in rows if r['product']==product]
        print(product,len(group),median(r['delivered'] for r in group),
              min(group,key=lambda r:r['price'])['id'],min(group,key=lambda r:r['delivered'])['id'])
    print('Comparable',sum(r['action']!='Insufficient' for r in rows))
    for field in ('price','delivered'):
        for cutoff in (10,15,20):
            print(field,cutoff,[r['id'] for r in rows if r.get(field+'_flag_'+str(cutoff))])
    return rows

if __name__=='__main__':
    main()
