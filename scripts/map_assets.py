"""Derive base-terrain maps from the owner's ROM. Live objects are separate pins."""
from pathlib import Path
import struct,hashlib,json
from PIL import Image,ImageOps
from romdata import unlz

def build_maps(target,b):
 target.mkdir(parents=True,exist_ok=True)
 stamp=hashlib.sha256(b).hexdigest()+':map-v6-transparent-cyberworld'
 index=target/'index.json'
 if index.exists():
  old=json.loads(index.read_text())
  if old.get('stamp')==stamp and all((target/v['file']).exists() for v in old['maps'].values()):return old['maps']
 def u(a):return struct.unpack_from('<I',b,a-0x08000000)[0]
 def byte(a):return b[a-0x08000000]
 real,net,end=u(0x080303d8),u(0x080303e0),u(0x080303dc)
 groups={g:u(real+g*4) for g in range(7)};groups.update({128+g:u(net+g*4) for g in range(23) if u(net+g*4)})
 bounds=sorted(set(groups.values())|{end});maps={}
 for group,base in groups.items():
  following=next((p for p in bounds if p>base),base)
  count=min(16,(following-base)//12)
  for area in range(count):
   desc=base+area*12;tileset,pal,tmap=[u(desc+i) for i in (0,4,8)]
   if not all(0x08000000<=a<0x08800000 for a in (tileset,pal,tmap)):continue
   w,h=byte(tmap),byte(tmap+1)
   if not(1<=w<=255 and 1<=h<=255) or byte(tmap+12)!=0x10:continue
   raw=unlz(b,tmap+12)
   if len(raw)!=w*h*4:continue
   tiles=bytearray(0x10000)
   for part in (0,12):
    header=tileset+part;size=u(header)*4;data=unlz(b,tileset+u(header+4));off=u(header+8)
    if size>len(data) or off+size>len(tiles):raise ValueError((group,area,'tileset outside VRAM'))
    tiles[off:off+size]=data[:size]
   bpp8=byte(tmap+2)==1
   colors=[]
   for i in range(min(256,u(pal)//2)):
    c=struct.unpack_from('<H',b,pal+4+i*2-0x08000000)[0];colors.append(((c&31)*255//31,((c>>5)&31)*255//31,((c>>10)&31)*255//31,255))
   cache={}
   def tile(entry):
    if entry not in cache:
     n=entry&1023;bank=entry>>12;pixels=[]
     for y in range(8):
      for x in range(8):
       if bpp8:ci=tiles[n*64+y*8+x];index=ci
       else:ci=(tiles[n*32+y*4+x//2]>>(4*(x%2)))&15;index=bank*16+ci
       pixels.append(colors[index] if ci and index<len(colors) else (0,0,0,0))
     im=Image.new('RGBA',(8,8));im.putdata(pixels)
     if entry&1024:im=ImageOps.mirror(im)
     if entry&2048:im=ImageOps.flip(im)
     cache[entry]=im
    return cache[entry]
   image=Image.new('RGBA',(w*8,h*8),(0,0,0,0) if group>=128 else colors[0])
   # BG2 is behind BG1 in the standard field renderer.
   for layer in (1,0):
    entries=struct.unpack_from('<'+'H'*(w*h),raw,layer*w*h*2)
    for i,entry in enumerate(entries):
     if entry&1023:
      im=tile(entry);image.paste(im,((i%w)*8,(i//w)*8),im)
   key=f'{group:02x}-{area:02x}';filename=key+'.png';image.thumbnail((1024,1024),Image.Resampling.NEAREST);image.save(target/filename,optimize=True)
   maps[key]={'file':filename,'w':w*8,'h':h*8,'imageW':image.width,'imageH':image.height,'descriptor':desc,'bpp':8 if bpp8 else 4}
 index.write_text(json.dumps({'stamp':stamp,'maps':maps},indent=2)+'\n');print('Derived',len(maps),'base-terrain maps',flush=True)
 return maps
