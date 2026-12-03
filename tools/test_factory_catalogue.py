#!/usr/bin/env python3
"""Compare every compact lead against the independently retained source catalogue."""
import hashlib
import json
from pathlib import Path
import re
import subprocess

root = Path(__file__).resolve().parents[1]
source = root / "build/synth-presets/factory_synth_phrases.inc"
manifest = json.loads(source.with_suffix('.json').read_text())
assert hashlib.sha256(source.read_bytes()).hexdigest() == manifest['include_sha256']
lead = source.read_text().split('static const char factory_dillo_names', 1)[0]
expected = []
for row in manifest['entries']['telegram']:
    steps = row['steps']
    assert 0 < len(steps) <= 16
    name = json.dumps(row['name'], ensure_ascii=True)
    expected.append('{.name=' + name + ', .length=' + str(len(steps)) +
                    ', .gate=' + str(row['gate']) + ', .steps={' + ','.join(map(str, steps)) + '}}')
test = r'''
#include "store101.h"
#include <assert.h>
#include <stdio.h>
#include <string.h>
''' + lead + '\nstatic const tg_saved_phrase original[] = {\n' + ',\n'.join(expected) + r'''
};
int main(void) {
    assert(sizeof original / sizeof original[0] == sizeof factory_telegram_phrases / sizeof factory_telegram_phrases[0]);
    for (unsigned i = 0; i < sizeof original / sizeof original[0]; i++) {
        const tg_factory_phrase *p = &factory_telegram_phrases[i];
        tg_saved_phrase expanded = {0};
        memcpy(expanded.name, p->name, sizeof p->name);
        memcpy(expanded.steps, p->steps, sizeof p->steps);
        expanded.length = p->length; expanded.gate = p->gate;
        assert(!memcmp(&original[i], &expanded, sizeof expanded));
    }
    printf("PASS: all %zu lead names, lengths, gates and 100 step bytes preserved; %zu data bytes saved\n",
           sizeof original / sizeof original[0], sizeof original - sizeof factory_telegram_phrases);
}
'''
out = root / 'build/catalogue-test'
out.mkdir(exist_ok=True)
(out / 'test.c').write_text(test)
subprocess.run(['cc', '-std=c11', '-fsanitize=address,undefined', '-I'+str(root/'synth'),
                str(out/'test.c'), '-o', str(out/'test')], check=True)
subprocess.run([str(out/'test')], check=True)
