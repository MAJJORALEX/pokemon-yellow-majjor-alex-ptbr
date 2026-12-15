import base64, hashlib, sys
from pathlib import Path
if len(sys.argv) < 2:
    raise SystemExit('Uso: python3 aplicar_patch.py "Pokemon - Yellow Version (UE) [C][!].gbc"')
rom = bytearray(Path(sys.argv[1]).read_bytes())
md5 = hashlib.md5(rom).hexdigest()
if md5 != 'd9290db87b1f0a23b89f99ee4469e34b':
    print(f'Aviso: MD5 da ROM é {md5}, diferente da base esperada.')
patch = base64.b64decode(Path('pokemon-yellow-majjor-alex-ptbr.ips.b64').read_text())
assert patch[:5] == b'PATCH'
i = 5
while patch[i:i+3] != b'EOF':
    off = int.from_bytes(patch[i:i+3], 'big')
    size = int.from_bytes(patch[i+3:i+5], 'big')
    i += 5
    if size == 0:
        size = int.from_bytes(patch[i:i+2], 'big')
        data = bytes([patch[i+2]]) * size
        i += 3
    else:
        data = patch[i:i+size]
        i += size
    rom[off:off+len(data)] = data
out = Path('Pokemon Yellow Majjor Alex PT-BR.gbc')
out.write_bytes(rom)
print(f'ROM traduzida gerada: {out}')
