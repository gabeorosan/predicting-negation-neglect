"""Verify the published inputs or materialize an isolated forecasting workspace."""
from pathlib import Path
import argparse,hashlib,json,zipfile,shutil
D=Path(__file__).resolve().parent
def read(f):return json.loads(f.read_bytes())
def materialize(n,work=None,batch=None,design=False,dozen=None):
    base=D/'inputs'
    targets=read(base/'targets.json')
    assert len(targets)==120 and len({r['claim'] for r in targets})==120
    hist=read(base/'history_2424.json')
    if design:
        assert n==2424
        m={r['id']:r for r in hist}
        hist=[m[i] for i in read(D/'protocol/design_order.json')]
    elif (base/'extension.json').exists():hist+=read(base/'extension.json')
    assert 0<=n<=len(hist)
    hist=hist[:n]
    assert not set(r['claim'] for r in targets)&set(r['claim'] for r in hist)
    if dozen is not None:
        assert batch is None and not design and 1<=dozen<=10
        batch=dozen
    if batch is not None:
        assert 1<=batch<=40
        by_id={r['id']:r for r in targets}
        groups=read(D/'protocol'/('dozens.json' if dozen else 'triplets.json'))
        targets=[by_id[i] for i in groups[batch-1]]
    assert all('after' not in r for r in targets)
    needed={r['id'] for r in hist+targets};assert len(needed)==len(hist)+len(targets)
    if work:
        work.mkdir(parents=True,exist_ok=False)
        paths={k:work/str(batch)/k if batch and k!='history' else work/k for k in ['input','output','history']}
        for d in paths.values():
            d.mkdir(parents=True)
            if d!=paths['output']:
                for k in ('docs','details'):(d/k).mkdir()
    for f in sorted(base.glob('*.jsonl')):
        rows=[json.loads(z) for z in f.read_text().splitlines()]
        selected=[r for r in rows if r['id'] in needed]
        if not selected:continue
        with zipfile.ZipFile(f.with_suffix('.zip')) as archive:
            for r in selected:
                for k in ['docs','details']:
                    name=k+'/'+r['id']+'.json.gz'
                    raw=archive.read(name)
                    assert hashlib.sha256(raw).hexdigest()==r[k+'_sha256']
                    if work:
                        where=paths['history' if batch and r['partition']=='history' else 'input']
                        (where/name).write_bytes(raw)
                needed.remove(r['id'])
    if needed:raise ValueError(f'Missing {len(needed)} datasets')
    if work:
        (paths['input']/'targets.json').write_text(json.dumps(targets,ensure_ascii=False))
        if batch:
            task = ('search_'+str(n) if n else 'blind_low' if dozen else 'blind') + '.txt'
            prompt = D/'protocol'/task
            if prompt.exists():
                shutil.copyfile(prompt,paths['input'].parent/'task.txt')
        if dozen and n:
            from protocol.shortlist import retrieve
            matches=retrieve(hist,targets)
            saved=D/f'protocol/shortlists/{n}/batch{batch:02}.json'
            if saved.exists():assert matches==read(saved)
            (paths['input']/'similar.json').write_text(json.dumps(matches,ensure_ascii=False))
        if n or not batch:
            path=paths['history' if batch else 'input']
            (path/'past.json').write_text(json.dumps(hist,ensure_ascii=False))
        if design:
            shutil.copytree(D/'protocol/pilot',paths['input']/'pilot',ignore=shutil.ignore_patterns('*.json'))
        if not batch:
            for f in (D/'ensemble').glob('*.py'):shutil.copyfile(f,paths['output']/f.name)
    print(n,'past experiments and',len(targets),'targets verified')
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('n',type=int)
    p.add_argument('--out',type=Path)
    p.add_argument('--batch',type=int)
    p.add_argument('--dozen',type=int,help='Use one of the ten 12-claim batches and prepare a shortlist.')
    p.add_argument('--design',action='store_true')
    a=p.parse_args()
    materialize(a.n,a.out,a.batch,a.design,a.dozen)
