"""Package editable pack trees. Python 3.9+; no ROM or third-party modules needed."""
from pathlib import Path
import hashlib,zipfile
from validate import ROOT,EXPECTED,validate,files
out=ROOT/'dist';out.mkdir(exist_ok=True)
for name in EXPECTED:
    pack=ROOT/'packs'/name;m=validate(pack);target=out/f"{name}-{m['version']}.zip"
    with zipfile.ZipFile(target,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for p in files(pack):
            info=zipfile.ZipInfo(p.relative_to(pack).as_posix(),date_time=(2026,1,1,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o100644<<16
            z.writestr(info,p.read_bytes(),compresslevel=9)
    with zipfile.ZipFile(target) as z:
        assert z.testzip() is None and 'manifest.json' in z.namelist()
    print(target.name,hashlib.sha256(target.read_bytes()).hexdigest())
(out/'SHA256SUMS').write_text(''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n' for p in sorted(out.glob('*.zip'))))
