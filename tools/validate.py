"""Validate distributable pack trees without proprietary ROMs or RAM fixtures."""
from pathlib import Path, PurePosixPath
import json,re
ROOT=Path(__file__).resolve().parents[1]
EXPECTED={'bn6-gregar-pet':('BR5E','79452182'),'bn6-falzar-pet':('BR6E','DEE6F2A9')}
FORBIDDEN={'.gba','.sav','.srm','.ram','.dmp','.jks','.keystore'}
def files(pack):
    return sorted(p for p in pack.rglob('*') if p.is_file() and p.name not in {'.DS_Store','preview-data.json'} and '__pycache__' not in p.parts)
def validate(pack):
    m=json.loads((pack/'manifest.json').read_text()); code,crc=EXPECTED[pack.name]
    assert m['id']==pack.name and m['formatVersion']==3
    assert m['match']=={'gameCode':[code],'crc32':[crc]}
    assert m['tickHz']==4 and re.fullmatch(r'\d+\.\d+\.\d+',m['version'])
    assert m.get('permissions')==['memory-write'] and not m.get('gameScript')
    for name in [m['script'],m['layout'],*m['styles']]:
        path=PurePosixPath(name)
        assert not path.is_absolute() and '..' not in path.parts and (pack/name).is_file()
    layout=json.loads((pack/m['layout']).read_text());pages=[];targets=[]
    def walk(node):
        if isinstance(node,dict):
            if isinstance(node.get('pages'),list): pages.extend(p['name'] for p in node['pages'])
            if isinstance(node.get('navigate'),str): targets.append(node['navigate'])
            for v in node.values():walk(v)
        elif isinstance(node,list):
            for v in node:walk(v)
    walk(layout)
    assert len(pages)==24 and len(set(pages))==24 and {'map','optimizer'}<=set(pages)
    static_targets={t for t in targets if not t.startswith(('{','$'))}
    assert static_targets<=set(pages),static_targets-set(pages)
    for p in files(pack):
        assert not p.is_symlink() and p.suffix.lower() not in FORBIDDEN
        assert p.name not in {'.env','credentials.json'}
        if p.suffix=='.lua':
            text=p.read_text()
            if p.name not in {'controls.lua','optimizer.lua'}:
                assert not re.search(r'\b(?:mem|memory)\s*[.:]\s*write\w*\s*\(',text)
            for module in re.findall(r"pack\.require\(['\"]([\w-]+)['\"]\)",text):
                assert (pack/(module+'.lua')).is_file(),module
        elif p.suffix=='.png':
            assert p.read_bytes().startswith(b'\x89PNG\r\n\x1a\n'),p
    assert (pack/'assets/Jersey10-Regular.ttf').is_file() and (pack/'assets/OFL.txt').is_file()
    assert len(list((pack/'assets/maps').glob('*.png')))==108
    assert all((pack/f'{name}.lua').is_file() for name in ['controls','optimizer','live_map','experience'])
    print(f"PASS {pack.name} {m['version']}: {len(pages)} pages, {len(files(pack))} distributable files")
    return m
if __name__=='__main__':
    for name in EXPECTED:validate(ROOT/'packs'/name)
