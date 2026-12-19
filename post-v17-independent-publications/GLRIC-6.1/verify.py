from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
from subprocess import check_output
import sys
root=Path(__file__).resolve().parent
lines=(root/'SHA256SUMS').read_text().splitlines()
for line in lines:
    digest,name=line.split('  ',1)
    if sha256((root/name).read_bytes()).hexdigest()!=digest:raise ValueError(name)
print('Hashes passed',len(lines))
with TemporaryDirectory() as d:
    for script,receipt in [('check','results'),('check_exchange','exchange'),('check_diversity','diversity'),('test_extensions','extensions'),('inherited','inherited'),('check_revision','revision')]:
        f=script+'.py'
        (Path(d)/f).write_bytes((root/f).read_bytes())
        out=check_output([sys.executable,'-IB',f],cwd=d)
        if out.replace(b'\r\n',b'\n')!=(root/(receipt+'.txt')).read_bytes().replace(b'\r\n',b'\n'):raise ValueError(f)
        print('Matched',f)
    if (Path(d)/'reports.csv').read_bytes()!=(root/'reports.csv').read_bytes(): raise ValueError('reports.csv')
    print('Matched reports.csv')
