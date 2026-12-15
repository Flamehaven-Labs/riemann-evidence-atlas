"""Offline consistency checks for the supplied records. Does not invoke Lean."""
import hashlib
import json
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")
here = Path(__file__).resolve().parent
ev = here / 'evidence'
def digest(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()

entries = (here/'SHA256SUMS').read_text('utf8').splitlines()
for entry in entries:
    expected, name = entry.split('  ', 1)
    assert digest(here/name) == expected, name

win, linux = [json.loads((ev/f's-local-cutoff-schedule-{host}-replay.json').read_bytes())
              for host in ('windows', 'colab')]
assert win.pop('lean_version').replace('x86_64-w64-windows-gnu','x86_64-unknown-linux-gnu') == linux['lean_version']
assert linux.pop('lean_version') == 'Lean (version 4.33.1, x86_64-unknown-linux-gnu, commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6, Release)'
assert win == linux and win['status']=='PASS'
src=ev/'E2ASLocalCutoffSchedule.lean'
lock=ev/'lake-manifest.json'
assert win['source_sha256']==digest(src)=='6082f2764d047b8601a1c6813b81c67ec4d4439ea01e66ee30c28292dd9dfe81'
assert win['dependency_lock_sha256']==digest(lock)=='799c3b1ddf8eeffc9ed81510f37d8d6beb5479dc261ce3b3c01a205cd6d27667'
assert (ev/'lean-toolchain').read_text().strip()=='leanprover/lean4:v4.33.1'
revision=next(item['rev'] for item in json.loads(lock.read_bytes())['packages'] if item['name']=='mathlib')
assert revision==win['mathlib_commit']=='0df444a360eaa60ab8c11dca51a86af692955474'
names=[line.split()[-1] for line in src.read_text('utf8').splitlines() if line.startswith('#print axioms ')]
assert len(set(names))==len(names)==5
assert win['axioms']==[f"'{name}' depends on axioms: [propext, Classical.choice, Quot.sound]" for name in names]
assert 's-local-cutoff-schedule: 5 declarations matched' in (ev/'ci-excerpt.txt').read_text('utf8')
print(f'PASS. {len(entries)} digests, two saved Lean receipts, five axiom lists, lock, source and CI excerpt. No new compilation.')

