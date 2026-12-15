import base64
from pathlib import Path
data = base64.b64decode(Path('pokemon-yellow-majjor-alex-ptbr.ips.b64').read_text())
Path('pokemon-yellow-majjor-alex-ptbr.ips').write_bytes(data)
print('Patch gerado: pokemon-yellow-majjor-alex-ptbr.ips')
