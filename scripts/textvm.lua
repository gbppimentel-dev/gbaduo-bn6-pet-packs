-- Read-only rendering of the game's own conditional advice. No game instruction is executed.
local C=pack.require('core');local schema=pack.require('opcodes');local T={}
local cache,order={},{}
local function lz(a)
 if cache[a] then return cache[a] end
 if not C.rom(a) then return nil end
 local typ=mem.u8(a);local size=mem.u8(a+1)|(mem.u8(a+2)<<8)|(mem.u8(a+3)<<16)
 if (typ~=0x10 and typ~=0) or size<6 or size>65536 then return nil end
 local p,out=a+4,{}
 if typ==0 then
  for i=1,size do out[i]=mem.u8(p+i-1) end
 else
  while #out<size do
   local flags=mem.u8(p);p=p+1
   for bit=7,0,-1 do
    if #out>=size then break end
    if (flags & (1<<bit))~=0 then
     local x,y=mem.u8(p),mem.u8(p+1);p=p+2;local n=(x>>4)+3;local dist=((x&15)<<8)+y+1
     if dist>#out then return nil end
     for _=1,n do if #out<size then out[#out+1]=out[#out-dist+1] end end
    else out[#out+1]=mem.u8(p);p=p+1 end
   end
  end
 end
 cache[a]=out;order[#order+1]=a
 if #order>12 then cache[table.remove(order,1)]=nil end
 return out
end
function T.source(a,compressed)
 if (a & 0x80000000)~=0 then a=a & 0x7fffffff;compressed=true end
 if compressed then
  local b=lz(a);if not b then return nil end
  -- Compressed text archives carry a four-byte size prefix before their offset table.
  return function(o) return b[o+5] or 0xe6 end,#b-4
 end
 if not (C.rom(a) or C.ram(a)) then return nil end
 return function(o) if o<0 or o>65535 then return 0xe6 end;return mem.u8(a+o) end,65536
end
local function command(get,p)
 local group=schema[get(p)]
 if not group then return nil end
 for _,s in ipairs(group) do
  local match=true
  for i,m in ipairs(s.mask) do
   if (get(p+i-1)&m)~=((s.base[i] or 0)&m) then match=false;break end
  end
  if match then return s end
 end
end
function T.read(addr,id,s,compressed,plain)
 local get,size=T.source(addr,compressed)
 if not get then return '',false,{} end
 local function word(o) return get(o)|(get(o+1)<<8) end
 local count=word(0)//2
 if count<1 or count>512 or id<0 or id>=count then return '',false,{} end
 local p=word(id*2);local limit=size;local out,trail,shadow={},{},{}
 local function bounds(index)
  limit=size
  for j=index+1,count-1 do local q=word(j*2);if q>p then limit=q;break end end
 end
 bounds(id)
 local function f(id) if shadow[id]~=nil then return shadow[id] end;return C.flag(id) end
 local function emit(x) out[#out+1]=x end
 local function jump(n) if n~=255 then if n>=count then return false end;p=word(n*2);bounds(n) end;return true end
 local complete=false
 for step=1,2500 do
  if p<0 or p>=size or p>=limit then break end
  local v=get(p)
  if v==0xe9 then emit(' ');p=p+1
  elseif v<0xe5 then
   p=p+1
   if v>=0xe1 and v<=0xe4 then v=(v<<8)|get(p);p=p+1 end
   emit(C.glyph[v] or '?')
  else
   local op=command(get,p)
   if not op then break end
   local n=op.name;local start=p;p=p+op.size
   local function arg(k,def)
    local q=op.params[k];if not q then return def or 0 end
    local value=0;local bytes=math.ceil((q[2]+q[3])/8)
    for i=0,bytes-1 do value=value | (get(start+q[1]+i)<<(8*i)) end
    return (value>>q[2]) & ((1<<q[3])-1)
   end
   if n=='end' or n=='waitHold' then complete=true;break
   elseif n=='clearMsg' or n=='keyWait' then emit('\n\n')
   elseif n=='newline' then emit(' ')
   elseif v==0xe9 then emit(' ')
   elseif n=='space' then emit(' ')
   elseif n=='jump' then if not jump(arg('target')) then break end
   elseif n=='checkFlag' then
    local flag=arg('flag');local yes=f(flag)
    if #trail<24 then trail[#trail+1]={label=string.format('FLAG %04X',flag),value=yes and 'SET' or 'CLEAR',flag=flag} end
    if not jump(arg(yes and 'jumpIfTrue' or 'jumpIfFalse')) then break end
   elseif n=='checkChapter' or n=='checkSubArea' then
    if not s then break end
    local val=n=='checkChapter' and s.chapter or s.area;local yes=val>=arg('lower') and val<=arg('upper')
    if not jump(arg(yes and 'jumpIfInRange' or 'jumpIfOutOfRange')) then break end
   elseif n=='checkGameVersion' then
    if not jump(arg(C.cfg.version=='Gregar' and 'jumpIfCybeastGregar' or 'jumpIfCybeastFalzar')) then break end
   elseif n=='checkNaviAll' then
    if not s then break end
    if not jump(arg('jumpIf'..(C.naviNames[s.naviId] or 'MegaMan'))) then break end
   elseif n=='checkItem' then
    local value=C.item(arg('item'));local target=arg('amount')
    if not jump(arg(value==target and 'jumpIfEqual' or (value>target and 'jumpIfGreater' or 'jumpIfLess'))) then break end
   elseif n=='flagSet' then shadow[arg('flag')]=true
   elseif n=='flagClear' then shadow[arg('flag')]=false
   elseif n=='flagToggle' then local flag=arg('flag');shadow[flag]=not f(flag)
   elseif n=='printCurrentNaviOW' or n=='printCurrentNavi' then emit(s and s.navi or 'MegaMan')
   elseif n=='printItem' then emit(arg('buffer')==0 and C.text(C.cfg.itemNames,arg('item')) or '[item]')
   elseif n=='printChip' then emit(arg('buffer')==0 and C.name(arg('chip')) or '[chip]')
   elseif n=='printCode' then emit(arg('buffer')==0 and C.code(arg('code')) or '[code]')
   elseif n=='printZenny' then emit(s and tostring(s.zenny) or '[Zenny]')
   elseif n=='select' or n=='selectText' then complete=true;emit('\n[Choose an option in the game.]');break
   elseif n:sub(1,5)=='check' or n:sub(1,4)=='jump' then break
   elseif n=='printBuffer' then emit('[value]')
   elseif n:sub(1,5)=='print' then emit('[data]')
   elseif n:sub(1,4)=='call' then
    -- Calls can affect control flow or provide buffered values. Do not invent their results.
    if not plain then break end
   end
  end
  if #out>1600 then break end
 end
 local text=table.concat(out):gsub('[ \t]+',' '):gsub(' *\n *','\n'):gsub('\n\n\n+','\n\n'):gsub('^%s+',''):gsub('%s+$','')
 if text:find('%[data%]') or text:find('%[value%]') or text:find('%[item%]') or text:find('%[chip%]') or text:find('%[code%]') then complete=false end
 if text:lower():find('dummy',1,true) or text:lower():find('temporary message',1,true) then text='';complete=false end
 return text,complete,trail
end
function T.hint(s)
 local table=s.group>=128 and C.cfg.hintNet or C.cfg.hintReal
 local g=s.group>=128 and s.group-128 or s.group
 if s.hintBank>3 or g>(s.group>=128 and 22 or 6) then return '',false,{} end
 local p=mem.u32(table+g*4)
 if not C.rom(p) then return '',false,{} end
 local addr=mem.u32(p+s.hintBank*4)
 if not C.rom(addr) then return '',false,{} end
 return T.read(addr,s.hintScript,s,true)
end
return T
