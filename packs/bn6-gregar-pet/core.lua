local C={cfg=pack.require('config'),glyph=pack.require('glyphs')}
function C.ram(a) return type(a)=='number' and a>=0x02000000 and a<0x02040000 end
function C.rom(a) return type(a)=='number' and a>=0x08000000 and a<0x08800000 end
function C.ptr(o) local p=mem.u32(0x020093B0+o);if C.ram(p) then return p end end
function C.clamp(n,a,b) return math.max(a,math.min(b,n)) end
function C.code(n) return n==26 and '*' or (n>=0 and n<26 and string.char(65+n) or '-') end
function C.flag(id)
 local p=C.ptr(0x44)
 return p and id>=0 and id<0x2d40 and (mem.u8(p+(id>>3)) & (0x80>>(id&7)))~=0 or false
end
function C.item(id) local p=C.ptr(0x50);return p and id>=0 and id<0x190 and mem.u8(p+id) or 0 end
function C.copy(a) local b={};for k,v in pairs(a) do b[k]=v end;return b end
function C.percent(a,b) return b>0 and string.format('%.1f%%',a*100/b) or '0%' end
function C.frames(n) if n>=0x7fffffff then return '—' end;return string.format('%d:%05.2f',math.floor(n/3600),(n%3600)/60) end
function C.contains(s,q) return q=='' or string.find(string.lower(s),string.lower(q),1,true)~=nil end
local names={}
function C.name(id)
 if names[id]==nil then
  names[id]=C.text(id<256 and C.cfg.names0 or C.cfg.names1,id%256)
 end
 return names[id]
end
function C.text(base,id)
 if not C.rom(base) then return '?' end
 local count=mem.u16(base)//2
 if id<0 or id>=count then return '' end
 local a=base+mem.u16(base+id*2);local out={}
 for _=1,120 do
  local v=mem.u8(a);a=a+1
  if v==0xe6 then break end
  if v>=0xe1 and v<=0xe4 then v=(v<<8)|mem.u8(a);a=a+1 end
  if v==0xe9 then out[#out+1]=' ' else out[#out+1]=C.glyph[v] or '?' end
 end
 return table.concat(out):gsub('^_+',''):gsub('_',' '):gsub('%s+$','')
end
function C.art(id,big)
 if id>=320 and id<=349 then id=(C.cfg.paArt or {})[id] or 1 end
 local r=C.cfg.chips+id*44
 local tiles=mem.u32(r+(big and 36 or 32));local pal=big and mem.u32(r+40) or C.cfg.iconPalette
 local img=''
 if C.rom(tiles) and C.rom(pal) then
  local ok,v=pcall(gfx.decode,{tiles=tiles,palette=pal,width=big and 56 or 16,height=big and 48 or 16,lz77=false})
  if ok then img=v end
 end
 -- The app owns an LRU image cache. Re-request visible images so an evicted key is decoded again.
 return img
end
C.elements={[0]='Fire','Aqua','Elec','Wood','Plus','Sword','Cursor','Obstacle','Wind','Break','None'}
C.kinds={[0]='Standard','Mega','Giga','Other','Program Advance','Secret','Dark'}
local chips={}
function C.chip(id,code,icons)
 if not chips[id] then
  local r=C.cfg.chips+id*44;local power=mem.u16(r+26);local codes,codeNums={},{}
  for j=0,3 do local c=mem.u8(r+j);if c<=26 then codes[#codes+1]=C.code(c);codeNums[#codeNums+1]=c end end
  chips[id]={id=id,name=C.name(id),power=power,powerText=power>0 and power<10000 and tostring(power) or '—',mb=mem.u8(r+8),
   kind=C.kinds[mem.u8(r+7)] or 'Other',kindId=mem.u8(r+7),elementId=mem.u8(r+6),element=C.elements[mem.u8(r+6)] or 'None',
   number=mem.u8(r+21),codes=table.concat(codes,'  '),codeNums=codeNums,icon=''}
 end
 local ch=C.copy(chips[id]);ch.code=code or '-';if icons then ch.icon=C.art(id,false) end;return ch
end
function C.location(group,area)
 local gi=group>=128 and group-128+7 or group
 if gi<30 and area<16 then
  local mp=mem.u32(C.cfg.mapTable+gi*4)
  if C.rom(mp) then local id=mem.u8(mp+area);if id<244 then return C.text(C.cfg.mapNames,id) end end
 end
 return string.format('AREA %02X / %02X',group,area)
end
C.naviNames={[0]='MegaMan','HeatMan','ElecMan','SlashMan','EraseMan','ChargeMan','SpoutMan','TomahawkMan','TenguMan','GroundMan','DustMan','ProtoMan'}
function C.snapshot()
 local gs,stats,folders,clock=C.ptr(0x3c),C.ptr(0x74),C.ptr(0x48),C.ptr(0x40)
 local main=C.ptr(0)
 if not (gs and stats and folders and clock and main) or mem.u8(main)==0 or mem.u8(main)==0x10 then return nil end
 local n=mem.u8(gs+1);if n>11 then return nil end
 local ns=stats+(n==0 and 0 or 100)
 local hp,maxhp=mem.u16(ns+64),mem.u16(ns+66)
 local z,b=mem.u32(gs+92),mem.u32(gs+96)
 if maxhp<1 or maxhp>9999 or hp>maxhp or z>999999 or b>999999 then return nil end
 local s={gs=gs,ns=ns,stats=stats,folders=folders,clock=clock,hp=hp,maxHp=maxhp,zenny=z,bugfrags=b,
  naviId=n,navi=C.naviNames[n] or 'MegaMan',frames=mem.u32(clock+24),mode=mem.u8(main),submode=mem.u8(gs),
  group=mem.u8(gs+4),area=mem.u8(gs+5),chapter=mem.u8(gs+6),hintBank=mem.u8(gs+8),hintScript=mem.u8(gs+21),
  equipped=mem.u8(ns+45),numFolders=C.clamp(mem.u8(clock+5),1,3)}
 if s.equipped>2 then return nil end
 -- The field and its twelve submenus share the same live save. Battle is field subsystem 0x0c.
 s.battle=s.mode==4 and s.submode==0x0c
 s.location=C.location(s.group,s.area)
 return s
end
-- Descriptors contain only ROM addresses and sprite geometry; pixels stay in the ROM.
function C.gameArt(key)
 local d=C.cfg.gameArt[key];if not d or not C.rom(d.tiles) or not C.rom(d.palette) then return '' end
 if d.asset then return 'asset:'..d.asset end
 local ok,img=pcall(gfx.sprite,d);return ok and img or ''
end
return C
