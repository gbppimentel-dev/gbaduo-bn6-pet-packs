from pathlib import Path
import json,re,struct,zlib,ast
from romdata import ROOT,lua,schemas,extra
from layout_full import layout
from ui_assets import build_assets
from themes import stylesheet
VERSION='0.9.4'
def build():
 chartext=(ROOT/'references/bn6f/charmap.inc').read_text()
 chars={ast.literal_eval(k):int(v,16) for k,v in re.findall(r'\.charmap ("(?:\\.|[^"\\])*")\s*,\s*(0x[0-9A-Fa-f]+)',chartext)}
 def encode(s):
  out=bytearray()
  for token in re.findall(r'\[[^]]+\]|.',s):
   n=chars[token];out.extend(n.to_bytes(2 if n>255 else 1,'big'))
  return bytes(out)
 def archive(b,first):
  pos=b.index(encode(first));matches=[]
  for base in range(max(0,pos-2048),pos,2):
   if struct.unpack_from('<H',b,base)[0]==pos-base:matches.append(base)
  assert len(matches)==1,(first,matches)
  return matches[0]+0x08000000
 glyphs={n:(k if len(k)==1 else k[1:-1]) for k,n in chars.items() if len(k)==1 or k in ['[SP]','[EX]','[RV]']}
 ops=schemas()
 for version,code,crc,color in [('Gregar','BR5E','79452182','#f6ba42'),('Falzar','BR6E','DEE6F2A9','#61dec8')]:
  b=next((ROOT/'roms').glob('*'+version+'*')).read_bytes()
  assert b[0xac:0xb0].decode()==code and f'{zlib.crc32(b):08X}'==crc
  rows=b.index(bytes([0,1]+[255]*14+[2,3,4,5,6]+[255]*11))
  cfg=dict(version=version,code=code,crc32=crc,chips=0x08021da8,names0=archive(b,'MegaBstr@'),names1=archive(b,'DustMan[SP]@'),mapNames=archive(b,'___ACDC Town@'),mapTable=b.index(struct.pack('<II',rows+0x08000000,rows+16+0x08000000))+0x08000000)
  cfg.update(extra(b,version))
  p=ROOT/'packs'/('bn6-'+version.lower()+'-pet');p.mkdir(parents=True,exist_ok=True)
  build_assets(p/'assets',b,version)
  manifest=dict(id=p.name,name='Battle Network 6 · '+version+' Advanced PET',version=VERSION,author='Thor local packs',formatVersion=2,match=dict(gameCode=[code],crc32=[crc]),tickHz=4,layout='layout.json',styles=['style.css'],script='main.lua')
  (p/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
  for filename,data in [('config.lua',cfg),('glyphs.lua',glyphs),('opcodes.lua',ops)]: (p/filename).write_text('return '+lua(data)+'\n')
  for name in ['core','features','textvm','adaptive','link']:(p/(name+'.lua')).write_text((ROOT/'scripts'/(name+'.lua')).read_text())
  (p/'main.lua').write_text((ROOT/'scripts/main_full.lua').read_text())
  (p/'layout.json').write_text(json.dumps(layout(version),indent=2,ensure_ascii=False)+'\n')
  (p/'style.css').write_text((ROOT/'scripts/style_full.css').read_text().replace('ACCENT',color)+'\n'+stylesheet(version))
  (p/'README.txt').write_text(f'Advanced PET {VERSION} / Cybeast {version}\n{code} / USA rev 0 / CRC32 {crc}\n\n22 pages: adaptive Now, apps, mission advice, requests and request detail, folder,\nfolder analysis, library, chip detail, inventory, collection, NaviCust,\nNavi/Cross status, battle, atlas, session, flags, calculator, field guide,\nsettings, Program Advance workshop and shop scout.\n\nRead-only. No memory-write permission or gameScript. No game input injection.\nImport ZIP contents through GBADuo Companion pack > Import pack.\nSee the workspace README and validation report for coverage and limitations.\n\nGame text/art, portraits and PET icons read from your ROM at runtime.\nOriginal substrate and six tiny normal-panel textures from your local ROM included.\nCross/Beast artwork, centered icon wells and six adaptive Now contexts.\nFront-facing Cybeast edition crests: custom AI-generated interpretations of ROM references.\nCompact neutral version containers approved.\nJersey 10 font: SIL OFL 1.1, see assets/OFL.txt.\npreview-data.json is excluded from ZIPs.\nPrimary binary-format references:\nhttps://gbaduo.com/docs/first-pack\nhttps://github.com/dism-exe/bn6f\nhttps://github.com/Prof9/TextPet\nhttps://github.com/tangobattle/tango\n')
  (ROOT/'validation'/f'{version}-addresses-v094.json').write_text(json.dumps(cfg,indent=2)+'\n')
  print('Built',version,VERSION,'with',len(layout(version)['children'][3]['pages']),'pages')
if __name__=='__main__':build()
