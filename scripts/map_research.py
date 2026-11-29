"""ROM-derived Mystery Data sites and verified object labels, not guessed quest states."""
import struct,re
from pathlib import Path
def derive(b,maps):
 def u(a):return struct.unpack_from('<I',b,a-0x08000000)[0]
 def word(a):return struct.unpack_from('<H',b,a-0x08000000)[0]
 def rom(a):return 0x08000000<=a<0x08800000
 start=b.index(bytes.fromhex('f0b5061c5746ff6b387979798028'))+0x08000000
 tables=[]
 for a in range(start,start+40,2):
  op=word(a)
  if op&0xf800==0x4800 and (op>>8)&7==4:
   p=u(((a+4)&~3)+(op&255)*4)
   if rom(p):tables.append(p)
 assert len(tables)==2
 net,real=tables;sites={};types={}
 for key in maps:
  g,a=[int(v,16) for v in key.split('-')];table=net if g>=128 else real;idx=g-128 if g>=128 else g
  base=u(table+idx*8+4)
  if not rom(base):continue
  rows=u(base+a*4)
  if not rom(rows):continue
  result=[]
  for j in range(64):
   p=rows+j*12;kind=b[p-0x08000000]
   if kind==0:break
   if kind>6:break
   flag=word(p+2);coords=u(p+4)
   if not 0x1400<=flag<0x1800 or not rom(coords):continue
   places=[]
   for k in range(32):
    c=coords+k*8
    if b[c-0x08000000]==0:break
    x,y,z=struct.unpack_from('<hhh',b,c+2-0x08000000);places.append([x,y,z])
   if places:result.append({'flag':flag,'kind':kind,'places':places});types[flag]=kind
  if result:sites[key]=result
 text=(Path(__file__).resolve().parents[1]/'references/bn6f/include/structs/OverworldMapObject.inc').read_text()
 labels={}
 for name,n in re.findall(r'\.equiv OW_MAP_OBJECT_ID_([A-Z0-9_]+), (0x[0-9A-Fa-f]+)',text):
  if not name.startswith('UNK_'):labels[int(n,16)]=name.replace('_',' ').title()
 return {'mysterySites':sites,'mysteryTypes':types,'objectNames':labels}
