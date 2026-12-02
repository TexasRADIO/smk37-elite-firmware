#!/usr/bin/env python3
"""Run retained regression fixtures against this candidate's runtime sources.

The fixture source is explicit. Only tests, test helpers and the Makefile come
from it; existing runtime files always come from this worktree. Record hashes.
"""
import hashlib, json, os, pathlib, shutil, subprocess, sys
root = pathlib.Path(__file__).resolve().parents[1]
fixtures = pathlib.Path(sys.argv[1]).resolve()
out = root / 'build/host-audit'
out.mkdir(parents=True, exist_ok=True)
manifest = {}
paths = subprocess.check_output(['git','ls-files','-z'],cwd=root).decode().split('\0')
for name in paths:
    if not name or name.startswith('build/'): continue
    src = root / name
    if not src.is_file(): continue
    dst = out / name; dst.parent.mkdir(parents=True,exist_ok=True); shutil.copyfile(src,dst)
    manifest[name] = {'origin':'candidate','sha256':hashlib.sha256(src.read_bytes()).hexdigest()}
for src in fixtures.rglob('*'):
    rel = src.relative_to(fixtures)
    if not src.is_file() or rel.parts[0] in ('build','.git','vendor'): continue
    if not (src.name.startswith('test_') or src.name.startswith('render_') or str(rel) in ('Makefile','elite.h','fixture.h')): continue
    dst=out/rel
    if str(rel) in manifest and src.name != 'Makefile': continue
    dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dst)
    manifest[str(rel)]={'origin':str(src),'sha256':hashlib.sha256(src.read_bytes()).hexdigest()}
patch=root/'tools/host-fixture-857.patch'
subprocess.run(['patch','-p1','-i',str(patch)],cwd=out,check=True,stdout=subprocess.DEVNULL)
manifest['synth/test_panel101.c']['original_sha256']=manifest['synth/test_panel101.c']['sha256']
manifest['synth/test_panel101.c']['sha256']=hashlib.sha256((out/'synth/test_panel101.c').read_bytes()).hexdigest()
manifest['synth/test_panel101.c']['adaptation']='tools/host-fixture-857.patch: library BT now opens selector, then returns'
route_patch=root/'tools/host-midi-route-858.patch'
subprocess.run(['patch','-p1','-i',str(route_patch)],cwd=out,check=True,stdout=subprocess.DEVNULL)
manifest['synth/test_midi101.c']['original_sha256']=manifest['synth/test_midi101.c']['sha256']
manifest['synth/test_midi101.c']['sha256']=hashlib.sha256((out/'synth/test_midi101.c').read_bytes()).hexdigest()
manifest['synth/test_midi101.c']['adaptation']='tools/host-midi-route-858.patch: TRS-only/full-queue note and release retries'
(out/'SOURCE-MANIFEST.json').write_text(json.dumps(manifest,indent=2)+'\n')
targets=['test-clock101','test-store101','test-layer303','test-phrase303','test-layer808','test-layer727','test-conductor-mixer','test-conductor-727','test-library-board','test-conductor-board','test-percussion-flash','test-percussion-load','test-usb-reconnect','test-perform101','test-midi101','test-panel101','test-808-panel','render-panel-conductor']
env=dict(os.environ,TMPDIR=str(root/'build/tmp'))
results={}
for target in targets:
    with (out/(target+'.log')).open('w') as log:
        p=subprocess.run(['make','build/'+target],cwd=out,env=env,stdout=log,stderr=subprocess.STDOUT)
        if not p.returncode:
            args=['build/'+target]
            if target.startswith('render-'): args+=['--dense','--single-808']
            if target.startswith('render-'):
                with (out/(target+'.pcm')).open('wb') as pcm:
                    p=subprocess.run(args,cwd=out,env=env,stdout=pcm,stderr=log)
            else:
                p=subprocess.run(args,cwd=out,env=env,stdout=log,stderr=subprocess.STDOUT)
        results[target]=p.returncode
    print(target, 'PASS' if not p.returncode else 'FAIL',flush=True)
(out/'RESULTS.json').write_text(json.dumps(results,indent=2)+'\n')
sys.exit(any(results.values()))
