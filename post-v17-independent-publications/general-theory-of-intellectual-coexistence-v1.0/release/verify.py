from pathlib import Path
import hashlib, csv, collections, json, subprocess, sys, math
root=Path(__file__).resolve().parent
rows=[s.split('  ',1) for s in (root/'SHA256SUMS').read_text().splitlines()]
files={str(p.relative_to(root)) for p in root.rglob('*') if p.is_file() and p!=root/'SHA256SUMS'}
assert len(rows)==len(files) and {n for h,n in rows}==files, 'manifest membership'
for h,n in rows: assert hashlib.sha256((root/n).read_bytes()).hexdigest()==h,n

def records(n):
    with (root/n).open(encoding='utf-8') as f: return list(csv.DictReader(f))
q={r['id']:r for r in records('Canonical_question_index.csv')}
assert len(q)==112
assert collections.Counter(r['historical_overlay'] for r in q.values())=={'UNEXAMINED':91,'EXAMINED':18,'REVIEWED':3}
assert set((root/'Atlas_open_IDs.txt').read_text().split())=={i for i,r in q.items() if r['historical_overlay']=='UNEXAMINED'}
links=records('Question_crosswalk.csv');assert len(links)==27
for r in links:
    a=q[r['id']]
    assert (r['canonical_text'],r['registry_sha256'],r['record_status'])==(a['canonical_text'],a['source_sha256'],a['historical_overlay'])
assert len(records('Archive_crosswalk.csv'))==90
assert len(records('Inventory.csv'))==130
assert [r['id'] for r in records('Current_corrections.csv')]==['T3-Z','T5-W','T5-Z']
print('PASS: manifest, question identity and scope, correction registry')
if '--integrity-only' in sys.argv:sys.exit(0)
# Numeric JSON leaves may differ slightly by platform; exact rational strings and all nonnumeric fields remain exact.
def compare(a,b):
    if isinstance(b,dict):return isinstance(a,dict) and a.keys()==b.keys() and all(compare(a[k],v) for k,v in b.items())
    if isinstance(b,list):return isinstance(a,list) and len(a)==len(b) and all(compare(x,y) for x,y in zip(a,b))
    if isinstance(b,float):return isinstance(a,(int,float)) and math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-12)
    return a==b
v=json.loads(subprocess.check_output([sys.executable,'-B',str(root/'Independent_checks.py')]))
assert compare(v,json.loads((root/'Independent_results.json').read_text())), 'independent replay'
actual=subprocess.check_output([sys.executable,'-B',str(root/'Targeted/check.py')]); expected=(root/'Targeted/expected.txt').read_bytes()
# Targeted/check.py rounds the reported floating values to eight decimal places.
assert actual==expected,'targeted replay: check platform if rounded output differs'
print('PASS: included independent and targeted computational checks; not the complete historical replay')
