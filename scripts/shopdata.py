"""Derive vendor schemas and map references from this exact ROM's NPC scripts."""
import struct
from romdata import schemas,unlz

def derive(b,npc_tables):
 def u32(a):return struct.unpack_from('<I',b,a-0x08000000)[0]
 stock=b.index(bytes.fromhex('01017000ff000a0001017000ff001400'))+0x08000000
 candidates=[];needle=struct.pack('<III',0x40,8,0);p=0
 while True:
  p=b.find(needle,p)
  if p<0:break
  a=p-24+0x08000000;p+=1
  try:
   if all(u32(a+i*16) in (0,1) and u32(a+i*16+8)==i*64 and u32(a+i*16+12)==8 for i in range(18)) and u32(a+18*16)==2:candidates.append(a)
  except (struct.error,IndexError):pass
 assert len(candidates)==1,candidates
 table=candidates[0];ops=schemas();cache={};locations={i:[] for i in range(18)}
 def shopids(addr):
  if addr in cache:return cache[addr]
  raw=unlz(b,addr);data=raw[4:];found=set()
  count=int.from_bytes(data[:2],'little')//2
  assert 0<count<=512
  starts=[int.from_bytes(data[i*2:i*2+2],'little') for i in range(count)]
  for start in set(starts):
   end=min([x for x in starts if x>start]+[len(data)]);p=start
   while p<end:
    v=data[p]
    if v<0xe5:p+=2 if 0xe1<=v<=0xe4 else 1;continue
    op=next((o for o in ops.get(v,[]) if p+o['size']<=end and all(data[p+j]&m==(o['base'][j] if j<len(o['base']) else 0)&m for j,m in enumerate(o['mask']))),None)
    if op is None:break
    if op['name'] in ('startShop','checkShopStock'):found.add(data[p+2])
    p+=op['size']
  cache[addr]=found;return found
 for net,root in enumerate(npc_tables):
  for g in range(23 if net else 7):
   gp=u32(root+g*4)
   if not 0x08000000<=gp<0x08800000:continue
   count=(u32(gp)-gp)//4
   assert 0<count<=16,(g,hex(gp),count)
   for area in range(count):
    ap=u32(gp+area*4)
    if not 0x08000000<=ap<0x08800000:continue
    for bank in range(5):
     archive=u32(ap+bank*4)
     for shop in shopids(archive):
      loc=[g+128 if net else g,area]
      if shop in locations and loc not in locations[shop]:locations[shop].append(loc)
 return dict(shopTable=table,shopDefaults=stock,shopLocations=locations)
