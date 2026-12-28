"""Replay the December reader's sources. Use a local Lean 4.37.1 and Python 3.10+."""
from pathlib import Path
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / 'docs'
allowed = {'propext','Classical.choice','Quot.sound'}

def check_lean(folder, path, cache):
    command = ['lean','-DwarningAsError=true']
    if folder.name == 'divisor-mismatch-125':
        command += ['-s','131072']
    if folder.name == 'partition-offsets':
        command += ['-o',str(cache/(path.stem+'.olean'))]
    text=path.read_text()
    if re.search(r'\b(sorry|admit|axiom|native_decide|unsafe|extern|implemented_by|run_tac)\b',text):
        raise ValueError(f'Unexpected proof directive in {path}')
    r=subprocess.run(command+[path.name],cwd=folder,env={**os.environ,'LEAN_PATH':str(cache)},
                     text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    print(r.stdout, end='',flush=True)
    r.check_returncode()
    reports=re.findall(r"'[^']+' (?:does not depend on any axioms|depends on axioms: \[([^\]]*)\])",r.stdout)
    if len(reports)!=len(re.findall(r'^\s*#print axioms ',text,re.M)):
        raise ValueError(f'Missing axiom output in {path}')
    for report in reports:
        if report and not set(map(str.strip,report.split(',')))<=allowed:
            raise ValueError(report)
    return len(reports)

def run():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('slugs',nargs='*',help='Only check these notes. Default is the entire reader.')
    parser.add_argument('--sat',action='store_true',help='Also run the separate python-sat distance-two exclusion')
    args=parser.parse_args()
    if not __debug__:
        raise SystemExit('Keep assertions enabled')
    notes=[x for x in json.loads((DOCS/'records.json').read_text()) if x.get('collection') in ('round2','round3','round4','26dec2026')]
    notes+=json.loads((DOCS/'questions.json').read_text())['companion']
    want=set(args.slugs)
    if want-set(x['slug'] for x in notes): parser.error('Unknown note')
    if any(f.endswith('.lean') for x in notes if not want or x['slug'] in want for f in x['files']):
        version=subprocess.check_output(['lean','--version'],text=True)
        if not re.search(r'version 4\.37\.1\b',version):
            raise SystemExit('Lean 4.37.1 is required for this replay')
        print(version)
    total=count=0
    for x in notes:
        if want and x['slug'] not in want: continue
        print('Checking',x['slug'],flush=True)
        d=ROOT/'problems'/x['slug']
        files=[d/f for f in x['files'] if f.endswith('.lean')]
        if d.name=='partition-offsets':
            files=[d/f for f in ['Stability.lean','Profiles.lean','Isomorphism.lean']]
        with tempfile.TemporaryDirectory() as t:
            for f in files:
                total+=check_lean(d,f,Path(t))
                count+=1
        subprocess.run([sys.executable,'-I','-B','verify.py'],cwd=d,check=True)
        if 'reverse.mjs' in x['files']:
            subprocess.run(['node','reverse.mjs'],cwd=d,check=True)
        if 'lower.py' in x['files']:
            if args.sat:
                subprocess.run([sys.executable,'-I','-B','lower.py'],cwd=d,check=True)
            else:
                print('Skipped distance-two SAT exclusion. Use --sat with python-sat installed.')
        if 'decimal_check.py' in x['files']:
            subprocess.run([sys.executable,'-I','-B','decimal_check.py'],cwd=d,check=True)
    if not want:
        for f in sorted((ROOT/'scripts/checks').glob('*.py')):
            print('Checking',f.name,flush=True)
            subprocess.run([sys.executable,'-I','-B',str(f)],check=True)
    print('Passed',count,'Lean files and',total,'axiom reports. All selected Python checks passed.')

if __name__=='__main__':
    run()
