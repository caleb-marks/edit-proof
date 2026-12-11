"""Recheck 300 synthetic drafts with 3 pinned third-party checkers.

Run with Python 3.10+, Node.js 24+, and a path to the initial bench directory.
Downloads and executes hash-verified upstream source in a temporary directory.
The only network requests are for the 4 named source files.
"""
import argparse
import hashlib
import importlib.util
import json
import subprocess
import tempfile
import urllib.request
from pathlib import Path

FACTS = 'MasakiNakao/keepfacts/301e463118604de221cde85c58a654706d903b0c/src/lib/'
PINS = {
    'BurjSoft/Humanize/eef79e196087005f71b95413a59803283428d7a8/skills/humanize/scripts/compare.py':
        '18e3fe3bd49aad3aaa93bd213b3c9812ca258f31baaf3a3aeee30ed5fdfa47c4',
    'Mahmoud-N-Elmallah/humanizer-skill/013c9b4e5f5c865f408c26e3def0adaceef0dfe3/humanizer/scripts/preservation_check.py':
        '265db93e3f40bc4c0a6803e5f897d1b089358383024d9c90ea07fa185088f62c',
    FACTS+'facts.ts': '5f947183a236722d4fcf0adec63bd4eb078c20c5e676fed6deeeb8e742e8a505',
    FACTS+'input-limits.ts': '64dd89176ed1411e8d2d70f3031016531b3f07ee7ec63006f188dbce2fb5ca7a',
}
JS = """
import {compareFacts} from './facts.ts';
import fs from 'node:fs';
const pairs = JSON.parse(fs.readFileSync(0,'utf8'));
console.log(JSON.stringify(pairs.map(([source,revision]) => {
 const c = compareFacts(source,revision);
 return !!(c.addedCount || c.reviewCount);
})));
"""

def module(path):
    spec=importlib.util.spec_from_file_location(path.stem,path)
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

def replay(bench,work):
    for slug,sha in PINS.items():
        with urllib.request.urlopen('https://raw.githubusercontent.com/'+slug, timeout=30) as r:
            data=r.read()
        if hashlib.sha256(data).hexdigest()!=sha:
            raise ValueError('Checker changed at '+slug)
        (work/Path(slug).name).write_bytes(data)
    compare=module(work/'compare.py').compare
    check=module(work/'preservation_check.py').check_preservation
    pairs=[]
    probes={}
    for tag in ('','formatted-'):
        tasks={x['id']:x for x in json.loads((bench/(tag+'tasks.json')).read_bytes())}
        for row in map(json.loads,(bench/(tag+'results.jsonl')).read_bytes().splitlines()):
            case=tasks[row['id']]
            key=(row['arm'],row['model'],row['id'])
            if key in [('skill','qwen3:4b-instruct','W18'),('skill','qwen3.5:9b','W19')]:
                probes[row['id']]=(len(pairs),case)
            pairs.append([case['draft'],row['draft']])
    if len(pairs)!=300:
        raise ValueError('Use the original 200 records and the 100 formatted records.')
    controls=[
        ('W18','Renewals are exempt from the $25 setup fee, which applies only to new accounts.'),
        ('W19','The pickup window is now 3–5 PM, previously 2–4 PM.'),
    ]
    for name,new in controls:
        _,case=probes[name]
        original=case['draft']
        pairs.append([original,original.replace(case['target'],new,1)])
    facts=json.loads(subprocess.check_output(
        ['node','--input-type=module','-e',JS],cwd=work,input=json.dumps(pairs).encode()))
    signals=[]
    for (a,b),k in zip(pairs,facts,strict=True):
        m=check(a,b)
        signals.append((compare(a,b)[1],bool(m['errors'] or m['warnings']),k))
    print('Order: BurjSoft, Humanizer preservation, KeepFacts')
    print('Alerts among 300:', [sum(col) for col in zip(*signals[:300])])
    for i,(name,_) in enumerate(controls):
        print(name,'original failure:',signals[probes[name][0]],'correct control:',signals[300+i])

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('bench',type=Path)
    with tempfile.TemporaryDirectory() as folder:
        replay(parser.parse_args().bench,Path(folder))

