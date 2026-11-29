"""Pack-owned substrate and licensed font. Game pixels are decoded from ROM."""
from PIL import Image,ImageDraw
from pathlib import Path
import shutil
ROOT=Path(__file__).resolve().parents[1]
def build_assets(target,b,version):
 from themes import PALETTES
 colors=PALETTES[version]
 target.mkdir(parents=True,exist_ok=True)
 from lcd_grid import build_lcd_assets
 build_lcd_assets(target)
 from map_ui_assets import build_map_ui
 build_map_ui(target)
 from gameart import falzar_beast
 falzar_beast(b).save(target/'falzar-beast.png')
 # Custom front-facing interpretations; generated from Cybeast references.
 # These are edition identifiers, independent of the player's current form.
 shutil.copyfile(ROOT/'artwork/edition-front'/(version.lower()+'.png'),target/'edition-emblem.png')
 # Remove our superseded v0.4 geometric symbols; v0.5 uses actual PET icons.
 for name in ['mission','requests','folder','library','analysis','inventory','progress','navicust','navi','battle','atlas','session','flags','tools','guide','about','pa','shops','emblem']:
  (target/(name+'.png')).unlink(missing_ok=True)
 im=Image.new('RGB',(1080,940),colors['ground']);d=ImageDraw.Draw(im)
 for x in range(-940,1080,72):d.line((x,0,x+940,940),fill=colors['circuit'],width=2)
 for x,y in [(35,120),(1020,270),(70,800),(960,760)]:
  d.line([(x,y),(x+45,y),(x+65,y+20),(x+65,y+80)],fill=colors['circuitHi'],width=3);d.rectangle((x+61,y+76,x+69,y+84),fill=colors['circuitHi'])
 im.save(target/'substrate.png')
 shutil.copyfile(ROOT/'references/companions/mega-man-battle-network-companion/assets/fonts/Jersey10-Regular.ttf',target/'Jersey10-Regular.ttf')
 shutil.copyfile(ROOT/'references/companions/breath-of-fire-companion/assets/fonts/OFL.txt',target/'OFL.txt')

 # Six tiny authentic normal-panel textures, built locally from this ROM.
 # The game places these compressed tiles at VRAM tile A3 and colors them
 # with palette banks 1..8: asm00_1.s sub_80075CA and object.s sub_800C01C.
 from romdata import unlz
 import struct
 u=lambda a:struct.unpack_from('<I',b,a-0x08000000)[0]
 comp=u(0x0800761c);pal=u(0x080075f0);maps=u(0x0800c07c);tiles=unlz(b,comp)
 assert b[maps-0x08000000:maps-0x08000000+4]==bytes.fromhex('a310a410')
 for side,color in enumerate(['red','blue']):
  for row in range(3):
   p=maps+(2*6+side*3+row)*32;im=Image.new('RGBA',(40,24))
   for y in range(24):
    for x in range(40):
     v=int.from_bytes(b[p-0x08000000+((y//8)*5+x//8)*2:p-0x08000000+((y//8)*5+x//8)*2+2],'little')
     t=(v&1023)-0xa3;sx=7-x%8 if v&1024 else x%8;sy=7-y%8 if v&2048 else y%8
     n=(tiles[t*32+sy*4+sx//2]>>(4*(sx%2)))&15
     a=pal+((v>>12)-1)*32+n*2-0x08000000;c=int.from_bytes(b[a:a+2],'little')
     im.putpixel((x,y),((c&31)*255//31,((c>>5)&31)*255//31,((c>>10)&31)*255//31,255 if n else 0))
   im.save(target/f'panel-{color}-{row}.png')
