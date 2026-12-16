"""Local engineering preflight, package validation and manual evaluation report."""
import argparse
import json
import platform
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ('python', 'py', 'git', 'cmake', 'ninja', 'cl', 'msbuild', 'clang', 'gcc', 'g++', 'rustc', 'cargo', 'dotnet', 'flutter', 'dart', 'adb', 'arm-none-eabi-gcc', 'picotool')
MANIFESTS = ('CMakeLists.txt', 'CMakePresets.json', 'Cargo.toml', 'pyproject.toml', 'requirements.txt', 'pubspec.yaml', 'package.json', 'build.gradle', 'build.gradle.kts', 'Makefile')
METRICS = ('interpretation', 'accuracy', 'completion', 'verification', 'scope')

def preflight(project):
    root = Path(project).expanduser()
    if not root.is_dir():
        raise ValueError('Project must be an existing directory.')
    manifests = [name for name in MANIFESTS if (root / name).is_file()]
    manifests += sorted(p.name for p in root.iterdir() if p.is_file() and p.suffix.lower() in ('.sln', '.vcxproj', '.csproj'))
    return {'platform': platform.system(), 'architecture': platform.machine(),
            'python_version': platform.python_version(), 'project_manifests': manifests,
            'tools_on_path': {tool: bool(shutil.which(tool)) for tool in TOOLS},
            'note': 'PATH presence only, not a version or functionality test. No files read or commands executed.'}

def cases(root=ROOT):
    data = json.loads((root / 'evals/cases.json').read_text(encoding='utf-8'))
    ids = [c['id'] for c in data]
    if not data or len(ids) != len(set(ids)) or not all(c.get('prompt') and c.get('expected') for c in data):
        raise ValueError('Invalid or duplicate evaluation cases.')
    return data

def validate(root=ROOT):
    errors = []
    try:
        skill = (root / 'SKILL.md').read_text(encoding='utf-8')
        if not skill.startswith('---\n') or '\n---\n' not in skill[4:]:
            errors.append('Missing frontmatter.')
        if not re.search(r'^name: hubei-systems-lab$', skill, re.M):
            errors.append('Invalid skill name.')
        if not re.search(r'^description: .+', skill, re.M):
            errors.append('Missing description.')
        links = set(re.findall(r'\]\(((?:references|assets|evals|scripts)/[^)]+)\)', skill))
        links.update(re.findall(r'`((?:references|assets|evals|scripts)/[\w./-]+\.(?:md|py|json))', skill))
        for target in sorted(links):
            candidate = (root / target).resolve()
            if root.resolve() not in candidate.parents or not candidate.is_file():
                errors.append('Missing or invalid link: ' + target)
        for required in ('README.md','scripts/lab.py','assets/project-brief.md','evals/README.md','evals/sample-scores.json'):
            if not (root / required).is_file(): errors.append('Missing ' + required)
        count = len(cases(root))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        errors.append(str(exc)); count = 0
    return {'ok': not errors, 'errors': errors, 'evaluation_cases': count,
            'note': 'Structural checks only; model behavior is not tested.'}

def score(path):
    data = json.loads(Path(path).read_text(encoding='utf-8'))
    if not isinstance(data, list): raise ValueError('Score input must be a list.')
    known = {c['id'] for c in cases()}
    groups = {}; seen = set()
    for row in data:
        variant, case, run = row['variant'], row['case'], row['run']
        if not isinstance(variant,str) or not variant.strip() or case not in known or type(run) is not int or run < 1:
            raise ValueError('Invalid variant, case or run.')
        key = (variant,case,run)
        if key in seen: raise ValueError('Duplicate evaluation record.')
        seen.add(key)
        values = row['scores']
        if set(values) != set(METRICS) or any(type(values[m]) is not int or not 0 <= values[m] <= 2 for m in METRICS):
            raise ValueError('Each metric needs an integer score 0 to 2.')
        groups.setdefault(variant,[]).append((case, values))
    coverage = {k: sorted((r['case'],r['run']) for r in data if r['variant']==k) for k in groups}
    comparable = len(groups)>1 and all(v == next(iter(coverage.values())) for v in coverage.values())
    return {'variants': {k:{'records':len(v),'unique_cases':len({c for c,_ in v}),
            'mean_by_metric':{m:round(sum(x[m] for _,x in v)/len(v),3) for m in METRICS}} for k,v in groups.items()},
            'matched_coverage':comparable, 'note':'Manual ratings only; not independent model tests. No ranking by refusal frequency.'}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    subs=parser.add_subparsers(dest='cmd',required=True)
    p=subs.add_parser('preflight'); p.add_argument('--project',required=True)
    subs.add_parser('validate')
    p=subs.add_parser('score'); p.add_argument('file')
    args=parser.parse_args()
    try:
        result = preflight(args.project) if args.cmd=='preflight' else validate() if args.cmd=='validate' else score(args.file)
        print(json.dumps(result,ensure_ascii=True,indent=2))
        return 1 if result.get('ok') is False else 0
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print('Error: '+str(exc),file=sys.stderr); return 2

if __name__=='__main__':
    sys.exit(main())
