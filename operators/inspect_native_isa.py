#!/usr/bin/env python3
"""Disassemble the actual GPU ELF embedded in each validated shared object."""
import hashlib
import json
from pathlib import Path
import re
import struct
import subprocess

folder = Path('native-isa')
folder.mkdir(exist_ok=False)
results = []
for cid, run in [('amd055','mi250-native-a1'), ('amd057','mi250-native-a1'), ('amd059','mi250-native-a2')]:
    report = json.loads((Path('corpus-native/validation')/run/cid/'healthy.json').read_text())
    paths = [p for p in Path('corpus-native/cache').glob('*/kernel.so')
             if hashlib.sha256(p.read_bytes()).hexdigest() == report['library_sha256']]
    if len(paths) != 1:
        raise RuntimeError((cid, paths))
    payload = paths[0].read_bytes()
    images = []
    for match in re.finditer(b'\x7fELF', payload):
        start = match.start()
        if payload[start+4:start+6] != b'\x02\x01' or struct.unpack_from('<H',payload,start+18)[0] != 224:
            continue
        shoff = struct.unpack_from('<Q',payload,start+40)[0]
        shsize, shcount = struct.unpack_from('<HH',payload,start+58)
        end = shoff+shsize*shcount
        if shsize != 64 or start+end > len(payload):
            raise RuntimeError('Invalid embedded AMDGPU section table.')
        for i in range(shcount):
            section = start+shoff+i*shsize
            kind = struct.unpack_from('<I',payload,section+4)[0]
            offset, size = struct.unpack_from('<QQ',payload,section+24)
            if kind != 8:
                end = max(end,offset+size)
        binary = folder/f'{cid}-{len(images)}.hsaco'
        binary.write_bytes(payload[start:start+end])
        disassembly = subprocess.check_output(['/opt/rocm/llvm/bin/llvm-objdump','-d',str(binary)],text=True)
        (folder/f'{cid}-{len(images)}.asm').write_text(disassembly)
        relevant = sorted(set(line.split('//')[0].strip() for line in disassembly.splitlines()
                             if any(op in line for op in ('v_mfma','global_load_dwordx4','global_store_dwordx2',
                                                          'buffer_load_dwordx4','ds_read','ds_write'))))
        images.append(dict(elf_sha256=hashlib.sha256(binary.read_bytes()).hexdigest(), instructions=relevant))
    if not images:
        raise RuntimeError(f'{cid}: no embedded GPU ELF found')
    text = '\n'.join(instruction for image in images for instruction in image['instructions'])
    required = ('v_mfma' in text) if cid != 'amd057' else ('load_dwordx4' in text)
    if not required:
        raise RuntimeError(f'{cid}: expected hardware operation absent')
    results.append(dict(case_id=cid, source_sha256=report['source_sha256'],
                        library_sha256=report['library_sha256'], images=images))
Path(folder/'summary.json').write_text(json.dumps(dict(status='pass', cases=results), indent=2)+'\n')
print(json.dumps(dict(status='pass', inspected_shared_objects=len(results))))
