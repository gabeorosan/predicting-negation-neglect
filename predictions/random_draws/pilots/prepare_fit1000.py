"""Recover the first design session's inputs, translating published dataset IDs."""
from pathlib import Path
import argparse
import hashlib
import json
import shutil
import zipfile

def prepare(dest):
    base=Path(__file__).resolve().parents[1]
    pilot=base/'protocol/pilot'
    ids={v:k for k,v in json.loads((pilot/'key.json').read_bytes()).items()}
    assert len(ids)==1120
    dest.mkdir(parents=True,exist_ok=False)
    docs=dest/'input/docs'
    docs.mkdir(parents=True)
    for key in ['past','targets']:
        shutil.copyfile(pilot/(key+'.json'),docs.parent/(key+'.json'))
    targets=json.loads((docs.parent/'targets.json').read_bytes())
    assert len(targets)==120 and all('after' not in t for t in targets)
    for index in sorted((base/'inputs').glob('*.jsonl')):
        with zipfile.ZipFile(index.with_suffix('.zip')) as ar:
            for line in index.read_text().splitlines():
                row=json.loads(line)
                if row['dataset'] not in ids:
                    continue
                tag=ids.pop(row['dataset'])
                blob=ar.read('docs/'+row['id']+'.json.gz')
                assert hashlib.sha256(blob).hexdigest()==row['docs_sha256']
                (docs/(tag+'.json.gz')).write_bytes(blob)
    assert not ids
    (dest/'output').mkdir()
    shutil.copyfile(base/'protocol/pilot.txt',dest/'task.txt')
    for f in pilot.glob('*.py'):
        shutil.copyfile(f,dest/'output'/f.name)
    print('Prepared 1,000 history rows and 120 targets')

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('dest',type=Path)
    prepare(p.parse_args().dest)
