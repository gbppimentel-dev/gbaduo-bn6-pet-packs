"""Derive ROM addresses and factual binary schemas; never bundle ROM text or art."""
from pathlib import Path
import re,struct,json
ROOT=Path(__file__).resolve().parents[1]
def lua(v):
 if isinstance(v,bool):return 'true' if v else 'false'
 if isinstance(v,str):return json.dumps(v,ensure_ascii=False)
 if isinstance(v,(int,float)):return str(v)
 if isinstance(v,list):return '{'+','.join(lua(x) for x in v)+'}'
 if isinstance(v,dict):return '{'+','.join('['+lua(k)+']='+lua(x) for k,x in v.items())+'}'
 if v is None:return 'nil'
 raise TypeError(type(v))
def schemas():
 s=(ROOT/'references/TextPet/TextPet/plugins/mmbn6.ini').read_text(encoding='utf-8-sig')
 out=[]; current=None; param=None
 for line in s.splitlines():
  line=line.strip()
  if line.startswith(('#',';')):continue
  if line=='[Command]':
   current={};out.append(current);param=None
  elif line=='[Parameter]' and current is not None:
   param={};current.setdefault('params',[]).append(param)
  elif line.startswith('['):param=None;current=None
  elif '=' in line and current is not None:
   k,v=map(str.strip,line.split('=',1));(param if param is not None else current)[k]=v
 result=[]
 for c in out:
  if 'base' not in c or 'mask' not in c:continue
  try: base=[int(x,16) for x in c['base'].split()]; mask=[int(x,16) for x in c['mask'].split()]
  except ValueError:continue
  ps={}
  for p in c.get('params',[]):
   if 'offs' not in p or not re.fullmatch(r'\d+(?:\.[0-7])?',p['offs']):continue
   a=p['offs'].split('.'); ps[p['name']]=[int(a[0]),int(a[1]) if len(a)>1 else 0,int(p.get('bits','8'))]
  result.append(dict(name=c['name'],base=base,mask=mask,size=len(mask),params=ps))
 # Specific fixed bits must take precedence over generic parameter variants.
 result.sort(key=lambda c:sum(bin(x).count('1') for x in c['mask']),reverse=True)
 groups={}
 for c in result:groups.setdefault(c['base'][0],[]).append(c)
 return groups
def extra(b,version):
 u32=lambda a:struct.unpack_from('<I',b,a-0x08000000)[0]
 isg=version=='Gregar'
 signature=bytes.fromhex('f0b5041c5246d26b107951795246d26b127a')
 sel=b.index(signature)+0x08000000
 table=u32(sel+60)
 assert 0x08000000<table<0x08800000
 req=b.index(struct.pack('<5I',0x1b60,0x1ba0,0x1be0,0x1c20,0x1c60))+0x08000000
 nameptr=0x08042038 if isg else 0x08042068
 itemptr=u32(nameptr-4) # preceding name table entry is the item archive
 # Check the item archive starts with PET (encoded 1a 0f 1e e6).
 off=struct.unpack_from('<H',b,itemptr-0x08000000)[0]
 assert b[itemptr-0x08000000+off:itemptr-0x08000000+off+4]==bytes.fromhex('1a0f1ee6')
 ranges=[[1,17],[19,152],[154,202],[221,274],[301,305]] if isg else [[1,17],[19,152],[154,202],[221,274],[306,310]]
 pa=b.index(bytes.fromhex('03045301470048004900'))+0x08000000
 pa_table=b.index(struct.pack('<III',pa,pa+10,pa+20))+0x08000000
 from gameart import derive as derive_art
 from shopdata import derive
 shops=derive(b,[u32(table),u32(table+4)])
 return dict(**shops,gameArt=derive_art(b),hintReal=u32(table+8),hintNet=u32(table+12),itemNames=itemptr,
  descPointers=0x08027d50,iconPalette=u32(0x0801ed20),
  ncpData=0x0813b22c if isg else 0x0813944c,
  ncpNames=u32(0x08042048 if isg else 0x08042078),
  ncpDesc=u32(0x08130878 if isg else 0x0812ea9c),
  requestNames=u32(req+36),requestDetails=u32(req+40),requestRanks=req+44,
  virusNames=u32(0x0800ecec),enemyNaviNames=u32(0x0800ecf0),paTable=pa_table,legalRanges=ranges)
def unlz(b,a):
 p=a-0x08000000; assert b[p] in (0x10,0)
 size=int.from_bytes(b[p+1:p+4],'little');p+=4;out=bytearray()
 if b[p-4]==0:return b[p:p+size]
 while len(out)<size:
  flags=b[p];p+=1
  for bit in range(7,-1,-1):
   if len(out)>=size:break
   if flags&(1<<bit):
    x,y=b[p:p+2];p+=2;n=(x>>4)+3;dist=((x&15)<<8)+y+1
    for _ in range(n):out.append(out[-dist])
   else:out.append(b[p]);p+=1
 return bytes(out[:size])
