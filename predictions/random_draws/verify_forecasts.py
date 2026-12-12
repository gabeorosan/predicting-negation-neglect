"""Check both Astra curves, the matched comparison, shortlists and fitted forecasts offline."""
import hashlib
import json
import tempfile
from pathlib import Path
from forecast_session import D, SIZES, EARLY, paths, reveal, finish, validate, encode
from prepare import read, materialize
from protocol.shortlist import retrieve

def verify():
    if not __debug__:
        raise RuntimeError("Run without -O to enable assertions")
    materialize(3200)
    past=read(D/'inputs/history_2424.json')+read(D/'inputs/extension.json')
    targets={r['id']:r for r in read(D/'inputs/targets.json')}
    assert len(past)==3200 and len(targets)==120
    assert set(read(D/'evaluation/heldout.json'))==set(targets)
    for n in sorted(set(SIZES+EARLY)-{0}):
        for model in ('ridge','ensemble'):
            validate(read(D/'forecasts'/f'{model}_{n}'/'all.json'),targets)
    for early in (False,True):
        usage=read(D/'protocol'/('usage.json' if early else 'extension_usage.json'))
        group=read(D/'protocol'/('triplets.json' if early else 'dozens.json'))
        assert len(group)==(40 if early else 10)
        assert sorted(sum(group,[]))==sorted(targets)
        cases={(x['history'],x['batch'],x['effort']):x for x in usage}
        expected={(n,i,'medium' if early else 'low') for n in (EARLY if early else SIZES)
                  for i in range(1,len(group)+1)}
        if not early:
            expected.update((3200,i,'medium') for i in range(1,6))
        assert len(cases)==len(usage) and set(cases)==expected
        for (n,i,effort),session in cases.items():
            check=not early and effort=='medium'
            ids,first,last=paths(n,i,early,check)
            assert session['model']=='gpt-6.3-astra'
            assert 0<session['reveal_after']<=session['commands']<=(20 if n else 15)
            if n:
                assert session['reveal_after']<session['commands']
            assert hashlib.sha256(first.read_bytes()).hexdigest()==session['digest']
            prompt=f'search_{n}' if n else 'blind' if early else 'blind_low'
            assert (D/'protocol'/(prompt+'.txt')).is_file()
            rows=[targets[k] for k in ids]
            if not early:
                assert len({r['stance'] for r in rows})==len(rows)==12
                if n:
                    a=read(D/'protocol/shortlists'/str(n)/f'batch{i:02}.json')
                    assert a==retrieve(past[:n],rows)
            with tempfile.TemporaryDirectory() as w:
                b=Path(w)
                (b/'input').mkdir()
                (b/'output').mkdir()
                (b/'input/targets.json').write_bytes(encode(rows))
                (b/'output/first.json').write_bytes(first.read_bytes())
                digest=reveal(b,n,ids)
                assert digest==session['digest']
                assert (b/'input/estimates.json').exists()==bool(n)
                if n:
                    validate(read(b/'input/estimates.json'),ids)
                    (b/'output/final.json').write_bytes(last.read_bytes())
                finish(b,n,ids,digest)
                assert read(b/'final.json')==read(last)
        print(len(cases),'verified sessions with',len(group[0]),'claims per batch')

if __name__=='__main__':
    verify()
