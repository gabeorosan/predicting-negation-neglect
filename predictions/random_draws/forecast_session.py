"""Reproduce the lock and reveal protocol offline. No model client is required."""
import argparse
import hashlib
import json
from pathlib import Path
from prepare import D, read, materialize

SIZES = (0, 25, 50, 100, 200, 400, 800, 1600, 3200)
EARLY = (0, 75, 150, 300, 600, 1200, 2400)

def validate(values, ids):
    if not isinstance(values, dict) or set(values) != set(ids):
        raise ValueError("Forecast IDs must match the batch")
    for row in values.values():
        if not isinstance(row, list) or len(row) != 4 or not all(
                type(x) in (float,int) and 0 <= x <= 1 for x in row):
            raise ValueError("Expected four probabilities for each target")
    return values

def encode(values):
    return json.dumps(values,ensure_ascii=False,allow_nan=False).encode()

def reveal(batch, n, ids):
    """Run from the controller after first.json is complete, outside the model workspace."""
    if [x['id'] for x in read(batch/'input/targets.json')] != ids:
        raise ValueError("Wrong target order")
    first = batch/'output/first.json'
    if first.is_symlink() or not first.is_file() or first.stat().st_size > 3500:
        raise ValueError("Missing or invalid initial forecast")
    saved = encode(validate(read(first),ids))
    estimates = batch/'input/estimates.json'
    if estimates.exists() or estimates.is_symlink():
        raise FileExistsError(estimates)
    with (batch/'locked.json').open('xb') as lock:
        lock.write(saved)
    if n:
        fitted = read(D/'forecasts'/f'ensemble_{n}'/'all.json')
        selected = validate({i:fitted[i] for i in ids}, ids)
        with estimates.open('xb') as f:
            f.write(encode(selected))
    return hashlib.sha256(saved).hexdigest()

def finish(batch, n, ids, digest):
    locked = (batch/'locked.json').read_bytes()
    out = batch/'output'
    if hashlib.sha256(locked).hexdigest()!=digest or read(out/'first.json')!=json.loads(locked):
        raise ValueError("First forecasts changed after locking")
    path = out/('final.json' if n else 'first.json')
    if path.is_symlink() or path.stat().st_size>3500:
        raise ValueError("Invalid final forecast")
    result = validate(read(path),ids)
    with (batch/'final.json').open('xb') as f:
        f.write(encode(result))

def paths(n, number, early=False, medium_check=False):
    groups=read(D/'protocol'/('triplets.json' if early else 'dozens.json'))
    if n not in (EARLY if early else SIZES) or not 1<=number<=len(groups):
        raise ValueError("No such session")
    if medium_check and (early or n!=3200 or number>5):
        raise ValueError("The medium check covers the first five batches at 3,200")
    suffix=('medium_' if medium_check else '')+str(n)
    first=('search_'+suffix if n else 'blind' if early else 'blind_low')
    file=f'batch{number:02}.json'
    f=D/'forecasts'/first/file
    return groups[number-1],f,(D/'forecasts'/('revised_'+suffix)/file if n else f)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action',choices=['replay','prepare','reveal','finish'])
    parser.add_argument('n',type=int)
    parser.add_argument('batch',type=int)
    parser.add_argument('root',type=Path)
    parser.add_argument('--earlier',action='store_true',help='Three-claim medium sessions')
    parser.add_argument('--medium-check',action='store_true')
    parser.add_argument('--digest',help='SHA-256 printed by reveal, required for finish')
    a=parser.parse_args()
    ids,first,last=paths(a.n,a.batch,a.earlier,a.medium_check)
    batch=a.root/str(a.batch)
    if a.action in ('prepare','replay'):
        materialize(a.n,a.root,**{('batch' if a.earlier else 'dozen'):a.batch})
        if not (batch/'task.txt').is_file():
            raise FileNotFoundError("Missing task prompt")
        with (batch/'condition.json').open('xb') as f:
            f.write(encode([a.n,a.batch,a.earlier,a.medium_check]))
        if a.action=='prepare':
            return
        (batch/'output/first.json').write_bytes(first.read_bytes())
    if read(batch/'condition.json')!=[a.n,a.batch,a.earlier,a.medium_check]:
        raise ValueError("Condition differs from prepared batch")
    if a.action in ('reveal','replay'):
        digest=reveal(batch,a.n,ids)
        print('Locked',digest)
        if a.action=='reveal':
            return
        if digest!=hashlib.sha256(first.read_bytes()).hexdigest():
            raise ValueError("Initial forecast does not match the published record")
        if a.n:
            (batch/'output/final.json').write_bytes(last.read_bytes())
    else:
        digest=a.digest
    finish(batch,a.n,ids,digest)
    if a.action=='replay':
        if read(batch/'final.json')!=read(last):
            raise ValueError("Replay failed")
        print('Replayed',len(ids),'targets')

if __name__=='__main__':
    main()
