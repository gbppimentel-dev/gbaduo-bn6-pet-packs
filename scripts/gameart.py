"""Read first-frame sprite descriptors, not artwork, from the owner's exact ROM.
Verified against sprite_initialize/_sprite_loadAnimationData and the five-byte
OAM records in bn6f/asm/asm38.s. gfx.sprite composes the pixels at runtime.
"""
import struct
SHAPES=[[(8,8),(16,16),(32,32),(64,64)],[(16,8),(32,8),(32,16),(64,32)],[(8,16),(8,32),(16,32),(32,64)]]
def sprite(b,addr,animation=0,frame=0,variant=0):
 def u(a,n=4):return int.from_bytes(b[a-0x08000000:a-0x08000000+n],'little')
 assert 0x08000000<=addr<0x08800000 and b[addr-0x08000000+1]==0
 base=addr+4;f=base+u(base+animation*4)+frame*20
 tiles=base+u(f);palette=base+u(f+4);anim=base+u(f+8)
 sequence=anim+u(anim+variant*4);index=u(sequence,1);oam=base+u(f+12);parts=oam+u(oam+index*4)
 assert 0<u(tiles)<=0x20000 and u(palette)%32==0 and 0<u(palette)<=512
 out=[]
 for i in range(64):
  a=parts+i*5;t,x,y,size,shape=[u(a+j,1) for j in range(5)]
  if t==255:break
  w,h=SHAPES[shape&3][size&3]
  out.append(dict(tile=t,x=x-256 if x>=128 else x,y=y-256 if y>=128 else y,w=w,h=h,bank=shape>>4,hflip=bool(size&64),vflip=bool(size&128)))
 assert out and len(out)<64
 x0=min(p['x'] for p in out);y0=min(p['y'] for p in out)
 w=max(p['x']+p['w'] for p in out)-x0;h=max(p['y']+p['h'] for p in out)-y0
 assert 0<w<=256 and 0<h<=256
 for p in out:p['x']-=x0;p['y']-=y0;assert (p['tile']+p['w']*p['h']//64)*32<=u(tiles)
 return dict(tiles=tiles+4,palette=palette+4,width=w,height=h,parts=out,originX=x0,originY=y0)
def trim_alpha(b,d):
 """Tight visible bounds, so asymmetric empty margins cannot bias menu centering."""
 points=[]
 for p in d['parts']:
  for y in range(p['h']):
   for x in range(p['w']):
    sx=p['w']-x-1 if p['hflip'] else x;sy=p['h']-y-1 if p['vflip'] else y
    a=d['tiles']+p['tile']*32+(sy//8*(p['w']//8)+sx//8)*32+(sy%8)*4+(sx%8)//2-0x08000000
    if (b[a]>>(4*(sx%2)))&15:points.append((p['x']+x,p['y']+y))
 assert points
 x=min(p[0] for p in points);y=min(p[1] for p in points)
 d['width']=max(p[0] for p in points)-x+1;d['height']=max(p[1] for p in points)-y+1
 for p in d['parts']:p['x']-=x;p['y']-=y
 return d
def derive(b):
 u=lambda a:struct.unpack_from('<I',b,a-0x08000000)[0]
 table=u(0x0800276c);gui=u(0x08002724);gui=u(gui+0x24)
 # The ROM's mugshot table uses shared empty portraits for unsupported characters.
 out={'mega':sprite(b,u(table+55*4)),'lan':sprite(b,u(table))}
 addr=u(gui)
 for v in range(9):out['menu'+str(v)]=trim_alpha(b,sprite(b,addr,variant=v))
 battle=u(u(0x08002724))
 normal=[0,0x49,0x96,0x97,0x99,0x9a,0x63,0x52,0x98,0xa8,0x56]
 for form,index in enumerate(normal):out['form'+str(form)]=sprite(b,u(battle+index*4))
 navis=u(u(0x08002724)+8)
 for i in range(1,12):out['navi'+str(i)]=sprite(b,u(navis+i*4))
 for i in range(1,13):out['form'+str(i+12 if i<=10 else i)]=sprite(b,u(battle+i*4))
 # Falzar's idle body omits the independently drawn wing object (flat sprite 0x4f).
 out['form12']['asset']='falzar-beast.png'
 return out

def raster(b,d):
 from PIL import Image
 im=Image.new('RGBA',(d['width'],d['height']))
 for p in reversed(d['parts']):
  for y in range(p['h']):
   for x in range(p['w']):
    sx=p['w']-x-1 if p['hflip'] else x;sy=p['h']-y-1 if p['vflip'] else y
    a=d['tiles']+p['tile']*32+(sy//8*(p['w']//8)+sx//8)*32+(sy%8)*4+(sx%8)//2-0x08000000
    c=(b[a]>>(4*(sx%2)))&15
    if c:
     a=d['palette']+p['bank']*32+c*2-0x08000000;v=int.from_bytes(b[a:a+2],'little')
     im.putpixel((p['x']+x,p['y']+y),((v&31)*255//31,((v>>5)&31)*255//31,((v>>10)&31)*255//31,255))
 return im

def falzar_beast(b):
 """Compose the ROM's idle wings behind its body at their original OAM anchor."""
 from PIL import Image
 u=lambda a:struct.unpack_from('<I',b,a-0x08000000)[0]
 battle=u(u(0x08002724))
 body=sprite(b,u(battle+12*4));wings=sprite(b,u(battle+0x4f*4))
 layers=[wings,body]
 x0=min(d['originX'] for d in layers);y0=min(d['originY'] for d in layers)
 x1=max(d['originX']+d['width'] for d in layers);y1=max(d['originY']+d['height'] for d in layers)
 im=Image.new('RGBA',(x1-x0,y1-y0))
 for d in layers:im.alpha_composite(raster(b,d),(d['originX']-x0,d['originY']-y0))
 return im.crop(im.getbbox())

def edition_emblem(b,version):
 """The actual Cybeast boss head, not MegaMan's Beast Out armor or wings."""
 from romdata import unlz
 u=lambda a:struct.unpack_from('<I',b,a-0x08000000)[0]
 table=u(u(0x08002724));index=0x42 if version=='Gregar' else 0x43
 ptr=u(table+index*4);assert ptr&0x80000000
 addr=ptr&0x7fffffff;raw=unlz(b,addr)
 # Expanded sprites retain a size word before their ordinary sprite header.
 offset=addr-0x08000000;expanded=b[:offset]+raw+b[offset+len(raw):]
 desc=sprite(expanded,addr+4,animation=64 if version=='Gregar' else 20)
 im=raster(expanded,desc)
 return im.crop(im.getbbox())
if __name__=='__main__':
 from romdata import ROOT
 from PIL import Image,ImageDraw
 b=next((ROOT/'roms').glob('*Gregar*')).read_bytes();art=derive(b)
 # Local research atlas, excluded from packs. No pixels enter config.lua.
 def image(d):
  def pal(bank,c):
   a=d['palette']+bank*32+c*2-0x08000000;v=int.from_bytes(b[a:a+2],'little');return ((v&31)*255//31,((v>>5)&31)*255//31,((v>>10)&31)*255//31,255 if c else 0)
  im=Image.new('RGBA',(d['width'],d['height']))
  for p in reversed(d['parts']):
   for y in range(p['h']):
    for x in range(p['w']):
     sx=p['w']-x-1 if p['hflip'] else x;sy=p['h']-y-1 if p['vflip'] else y
     a=d['tiles']+p['tile']*32+(sy//8*(p['w']//8)+sx//8)*32+(sy%8)*4+(sx%8)//2-0x08000000
     c=(b[a]>>(4*(sx%2)))&15
     if c:im.putpixel((p['x']+x,p['y']+y),pal(p['bank'],c))
  return im
 keys=list(art);atlas=Image.new('RGB',(900,((len(keys)+5)//6)*140),'#c5dce5');draw=ImageDraw.Draw(atlas)
 for i,k in enumerate(keys):
  im=image(art[k]);im.thumbnail((130,105),Image.Resampling.NEAREST)
  x=i%6*150;y=i//6*140;atlas.paste(im,(x,y+22),im);draw.text((x+3,y+3),k,fill='#123455')
 atlas.save(ROOT/'validation/game-art-research.png')
 print({k:(v['width'],v['height']) for k,v in art.items()})
