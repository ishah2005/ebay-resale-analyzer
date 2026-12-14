"""Build a portable HTML view from the output of analyze.py."""
from analyze import ROOT
from html import escape
import csv

with (ROOT/'results.csv').open() as f:
    rows=list(csv.DictReader(f))
html="""<!DOCTYPE html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Resale Product Analyzer</title><style>
body{background:#f5f5ed;color:#173b38;font:18px 'Times New Roman',serif;margin:4% auto;max-width:1100px;padding:0 18px}
h1{font-size:clamp(30px,5vw,52px);margin:8px 0}select{font:inherit;border:1px solid #adc1bd;padding:8px;margin:5px}
table{border-collapse:collapse;width:100%;background:white;white-space:nowrap}
th,td{text-align:right;padding:12px;border-bottom:1px solid #ddd}th{background:#173b38;color:white}
td:nth-child(-n+3),th:nth-child(-n+3){text-align:left}
tr[data-state=Review]{background:#d6efdc}#count{font-weight:bold}div{overflow:auto}
</style><small>WEB ANALYTICS &nbsp; / &nbsp; 14 DECEMBER 2026</small>
<h1>eBay Resale Product Analyzer</h1>
<p>Compare used inventory by price plus shipping. Green rows are at least 15% below the median of five or more comparable offers. Verify condition and completed sales before buying.</p>
<label>Product <select id="product"><option value="">All products</option>"""
for name in sorted({r['product'] for r in rows}):
    html+='<option>'+escape(name)+'</option>'
html+='''</select></label> <label>Decision <select id="decision"><option>Review</option><option value="">All decisions</option><option>Pass</option><option>Insufficient</option></select></label>
<p id="count"></p><div><table><thead><tr>'''
for h in ['ID','Product','Package','Ask','Ship','Total','Peers','Median','Discount','Feedback','Decision']:
    html+='<th>'+h+'</th>'
html+='</tr></thead><tbody>'
for r in rows:
    html+=f'<tr data-state="{escape(r["action"])}">'
    for k in ['id','product','package','price','shipping','delivered','peers','delivered_median','delivered_gap_pct','feedback_pct','action']:
        v=r[k]
        if v and k in ('price','shipping','delivered','delivered_median'):
            v=f'${float(v):.2f}'
        if v and k.endswith('_pct'):
            v+='%'
        html+='<td>'+escape(v or '—')+'</td>'
    html+='</tr>'
html+='''</tbody></table></div><p>All amounts in USD before tax. A negative discount means the offer exceeds the peer median. Insufficient rows lack a reliable comparison group.</p>
<script>
const prod=document.querySelector('#product'),dec=document.querySelector('#decision');
function filterRows(){
 let n=0;
 for(const r of document.querySelectorAll('tbody tr')){
 r.hidden=!!((prod.value && r.cells[1].textContent!==prod.value)||(dec.value && r.dataset.state!==dec.value));
 if(!r.hidden)n++;
 }
 document.querySelector('#count').textContent=n+' offers shown';
}
prod.onchange=dec.onchange=filterRows;filterRows()
</script></html>'''
(ROOT/'Dashboard.html').write_text(html,encoding='utf-8')
