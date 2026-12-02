#!/usr/bin/env python3
"""Report measured linker regions, largest symbols and identical constant objects."""
import hashlib,json,pathlib,re,struct,sys
root=pathlib.Path(__file__).resolve().parents[1]
out={}
for name in sys.argv[1:]:
    folder=root/name
    build=json.loads((folder/'build.json').read_text())
    symbols=[]
    for line in (folder/'symbols.txt').read_text().splitlines():
        m=re.match(r'^([0-9a-f]{8})\s+(.*?)\s+(\.\S+)\s+([0-9a-f]{8})\s+(\S+)$',line)
        if m:
            address,flags,section,size,label=m.groups()
            kind='F' if 'F' in flags.split() else 'O'
            symbols.append(dict(name=label,address=int(address,16),kind=kind,section=section,bytes=int(size,16)))
    elf=(folder/'elite-review.elf').read_bytes()
    assert elf[:6]==b'\x7fELF\x01\x01'
    start=struct.unpack_from('<I',elf,32)[0]
    stride,count=struct.unpack_from('<HH',elf,46)
    sections=[struct.unpack_from('<10I',elf,start+i*stride) for i in range(count)]
    blobs={}
    for s in symbols:
        if s['kind']!='O' or s['section']!='.text' or s['bytes']<16:continue
        for sh in sections:
            if sh[1]==1 and sh[3]<=s['address'] and s['address']+s['bytes']<=sh[3]+sh[5]:
                p=sh[4]+s['address']-sh[3];data=elf[p:p+s['bytes']]
                blobs.setdefault((len(data),hashlib.sha256(data).hexdigest()),[]).append(s)
                break
    duplicates=[v for v in blobs.values() if len({s['address'] for s in v})>1]
    drift=[p for p,h in build['source_sha256'].items() if not (root/p).is_file() or hashlib.sha256((root/p).read_bytes()).hexdigest()!=h]
    out[name]={'product':build['product'],'regions':build['regions'],'package_sha256':build['sha256']['elite-review.fwsc'],
               'largest_symbols':sorted(symbols,key=lambda s:s['bytes'],reverse=True)[:25],
               'identical_read_only_objects':duplicates,'source_drift':drift}
print(json.dumps(out,indent=2))
