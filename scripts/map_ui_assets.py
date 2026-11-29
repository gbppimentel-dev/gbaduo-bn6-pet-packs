"""Crisp, original PET map symbols and a restrained circuit substrate."""
from PIL import Image,ImageDraw

def build_map_ui(target):
 for kind in ['npc','item','green','locked','gate','object','site']:
  im=Image.new('RGBA',(24,24));d=ImageDraw.Draw(im);ink='#071a32';light='#e9f8ff'
  if kind=='npc':
   d.polygon([(3,3),(21,3),(21,16),(12,16),(7,21),(7,16),(3,16)],fill=ink)
   d.rectangle((5,5,19,14),fill=light);d.polygon([(9,14),(13,14),(9,18)],fill=light)
   for x in [8,12,16]:d.rectangle((x-1,9,x,10),fill='#176894')
  elif kind in ['item','green','locked','site']:
   a,b,c=({'item':('#b8f7ff','#32bdec','#15609c'),'green':('#ddffb0','#6cdb63','#257d56'),'locked':('#f0c6ff','#c47ae5','#6b3c98'),'site':('#b4c4d2','#71869e','#41546d')})[kind]
   d.polygon([(12,1),(22,6),(22,17),(12,23),(2,17),(2,6)],fill=ink)
   d.polygon([(12,3),(20,7),(12,11),(4,7)],fill=a)
   d.polygon([(4,9),(11,13),(11,20),(4,16)],fill=c)
   d.polygon([(13,13),(20,9),(20,16),(13,20)],fill=b)
   if kind=='locked':
    d.rectangle((10,10,17,16),outline=ink,width=2);d.rectangle((8,14,19,22),fill=ink);d.rectangle((10,16,17,20),fill='#ffe8a2');d.point((14,18),fill=ink)
   elif kind=='site':d.line((5,5,19,19),fill=ink,width=2)
  elif kind=='gate':
   d.rectangle((2,3,21,21),fill=ink);d.rectangle((4,5,7,19),fill='#ffbc6c');d.rectangle((17,5,19,19),fill='#ffbc6c')
   for y in [7,13]:d.rectangle((7,y,17,y+2),fill='#ff855f')
   d.rectangle((11,10,15,16),fill=light)
  else:
   d.polygon([(8,2),(16,2),(16,5),(21,8),(21,16),(18,16),(16,21),(8,21),(8,18),(3,16),(3,8),(6,8)],fill=ink)
   d.rectangle((7,7,17,17),fill='#8ba9c4');d.rectangle((10,10,14,14),fill=ink)
  im.save(target/('map-pin-'+kind+'.png'))
 # Tiled low-contrast cyberworld motif. Never resembles a walkable route.
 im=Image.new('RGB',(192,192),'#081b37');d=ImageDraw.Draw(im)
 for x,y in [(48,48),(144,144)]:
  d.ellipse((x-31,y-31,x+31,y+31),outline='#122c50',width=2)
  d.ellipse((x-24,y-24,x+24,y+24),outline='#0e2545',width=1)
  d.line([(x+31,y),(x+42,y),(x+42,y+54),(x+64,y+54)],fill='#173457',width=2)
  d.rectangle((x-3,y-3,x+3,y+3),outline='#183b60')
 for y in range(8,192,16):
  for x in range(8,192,16):d.point((x,y),fill='#163151')
 im.save(target/'map-net-backdrop.png',optimize=True)
