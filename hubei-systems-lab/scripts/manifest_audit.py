"""Local root build-manifest hashing and comparison. No subprocesses or network."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

NAMES = frozenset(('CMakeLists.txt','CMakePresets.json','Cargo.toml','Cargo.lock','pyproject.toml','requirements.txt','pubspec.yaml','pubspec.lock','package.json','package-lock.json','build.gradle','build.gradle.kts','Makefile'))
SUFFIXES = frozenset(('.sln','.vcxproj','.csproj'))
LIMIT = 8 * 1024 * 1024

def snapshot(project):
    root = Path(project).expanduser().resolve()
    if not root.is_dir():
        raise ValueError('Project must be an existing directory')
    result, skipped = {}, []
    for p in sorted(root.iterdir(),key=lambda p:p.name):
        if p.name not in NAMES and p.suffix.lower() not in SUFFIXES:
            continue
        if p.is_symlink() or not p.is_file() or p.stat().st_size > LIMIT:
            skipped.append(p.name)
            continue
        with p.open('rb') as f:
            data = f.read(LIMIT+1)
        if len(data)>LIMIT:
            skipped.append(p.name)
            continue
        result[p.name] = hashlib.sha256(data).hexdigest()
    return {'schema':1,'files':result,'skipped':skipped}

def compare(before, after):
    if before.get('schema') != 1 or after.get('schema') != 1:
        raise ValueError('Unsupported snapshot schema')
    a,b = before['files'],after['files']
    if not isinstance(a,dict) or not isinstance(b,dict):
        raise ValueError('Invalid manifest mapping')
    return {'added':sorted(b.keys()-a.keys()),'removed':sorted(a.keys()-b.keys()),'changed':sorted(k for k in a.keys() & b.keys() if a[k]!=b[k]),'skipped_before':before.get('skipped',[]),'skipped_after':after.get('skipped',[])}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    s=p.add_subparsers(dest='cmd',required=True)
    q=s.add_parser('snapshot');q.add_argument('--project',required=True);q.add_argument('--output',required=True)
    q=s.add_parser('compare');q.add_argument('before');q.add_argument('after')
    args=p.parse_args()
    try:
        if args.cmd=='snapshot':
            data=snapshot(args.project)
            out=Path(args.output)
            if out.suffix.lower()!='.json': raise ValueError('Output must end in .json')
            with out.open('x',encoding='utf-8') as f: json.dump(data,f,indent=2)
            print('Snapshot saved; existing files are never overwritten.')
        else:
            read=lambda x:json.loads(Path(x).read_text(encoding='utf-8'))
            print(json.dumps(compare(read(args.before),read(args.after)),indent=2))
        return 0
    except (OSError,ValueError,KeyError,TypeError) as e:
        print('Error: '+str(e),file=sys.stderr);return 2
if __name__=='__main__': sys.exit(main())
