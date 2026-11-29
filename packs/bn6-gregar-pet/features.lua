local C=pack.require('core');local T=pack.require('textvm');local F={}
local function row(label,value,note) return {label=label,value=tostring(value),note=note or ''} end
local function slice(all,page,size)
 page=math.floor(C.clamp(tonumber(page) or 0,0,math.max(0,math.ceil(#all/size)-1)))
 local out={};for i=page*size+1,math.min(#all,(page+1)*size) do out[#out+1]=all[i] end
 return out,string.format('%d / %d · %d entries',page+1,math.max(1,math.ceil(#all/size)),#all)
end
function F.folder(s,index,icons)
 local rows={};local base=s.folders+index*60
 for i=0,29 do
  local v=mem.u16(base+i*2);local id,c=v&511,v>>9
  if id<1 or id>410 or c>26 then return {} end
  local ch=C.chip(id,C.code(c),icons);ch.slot=i;ch.slotLabel=string.format('%02d',i+1)
  local reg=mem.u8(s.ns+46+index)
  local t1,t2=mem.u8(s.ns+86+index*2),mem.u8(s.ns+87+index*2)
  ch.reg=i==reg;ch.tag=i==t1 or i==t2;ch.marker=ch.reg and 'REG' or (ch.tag and 'TAG' or '')
  rows[#rows+1]=ch
 end
 return rows
end
function F.stock(s,id)
 local counts={};local total=0;local p=C.ptr(0x4c)
 if not p or id<0 or id>320 then return counts,0 end
 local c=C.chip(id)
 for i,code in ipairs(c.codeNums) do
  local n=mem.u8(p+id*12+i-1)
  if n<=99 then counts[#counts+1]={label=C.code(code),value=tostring(n),code=C.code(code),qty=n};total=total+n end
 end
 return counts,total
end
function F.folderCopies(s,id)
 local n=0
 for i=0,s.numFolders-1 do
  for _,c in ipairs(F.folder(s,i,false)) do if c.id==id then n=n+1 end end
 end
 return n
end
function F.librarySummary(s)
 local counts={standard=0,mega=0,giga=0,pa=0};local totals={standard=0,mega=0,giga=0,pa=0}
 for _,r in ipairs(C.cfg.legalRanges) do
  for id=r[1],r[2] do
   local ch=C.chip(id);local k=ch.kindId==0 and 'standard' or (ch.kindId==1 and 'mega' or 'giga')
   totals[k]=totals[k]+1;if C.flag(0x1e20+id) then counts[k]=counts[k]+1 end
  end
 end
 -- P.A. Library entries have a separate flag bank: do not mistake possession flags for P.A. execution.
 local out={};for _,k in ipairs({'standard','mega','giga'}) do out[#out+1]=row(k:upper(),counts[k]..' / '..totals[k]) end
 return out,counts,totals
end
function F.library(s,u,out)
 local all={};local mode=u.libMode or 'all';local kind=tonumber(u.libKind) or -1;local code=tonumber(u.libCode) or -1
 local letterGroup=tonumber(u.libLetter) or 0
 local ids={}
 local folderCounts={}
 for folder=0,s.numFolders-1 do for _,ch in ipairs(F.folder(s,folder,false)) do folderCounts[ch.id]=(folderCounts[ch.id] or 0)+1 end end
 if mode=='pa' then for i=320,349 do ids[#ids+1]=i end
 else for _,r in ipairs(C.cfg.legalRanges) do for i=r[1],r[2] do ids[#ids+1]=i end end end
 for _,id in ipairs(ids) do
  local ch=C.chip(id);local registered
  if id>=320 and id<=349 then registered=C.flag(0x1f60+id-320) else registered=C.flag(0x1e20+id) end
  local _,stock=F.stock(s,id);local inFolder=folderCounts[id] or 0
  local matchesCode=code==-1
  for _,n in ipairs(ch.codeNums) do if n==code then matchesCode=true end end
  local first=string.byte(ch.name:sub(1,1):upper()) or 65
  local group=first>=65 and first<=90 and math.floor((first-65)/6)+1 or 5
  if (mode~='missing' or not registered) and (mode~='owned' or stock+inFolder>0) and (kind==-1 or kind==ch.kindId)
    and matchesCode and (letterGroup==0 or letterGroup==group) then
   ch.registered=registered;ch.value=registered and (mode=='pa' and 'USED' or 'LOGGED') or (mode=='pa' and 'UNUSED' or 'MISSING');ch.stock=stock;ch.inFolders=inFolder
   ch.note=mode=='pa' and 'P.A. reference / not a possession entry' or string.format('%s · Pack %d · Folders %d',ch.kind,stock,inFolder)
   all[#all+1]=ch
  end
 end
 table.sort(all,function(a,b) return a.name<b.name end)
 local visible,label=slice(all,u.libPage,12)
 for _,v in ipairs(visible) do v.icon=C.art(v.id,false) end
 out.library,out.libraryPage=visible,label
 out.libraryFilter=(mode:upper())..' / '..(kind==-1 and 'ALL CLASSES' or C.kinds[kind])..' / CODE '..(code==-1 and 'ANY' or C.code(code))
end
function F.analysis(s,u,out)
 local index=math.floor(C.clamp(tonumber(u.folder) or s.equipped,0,2));local chips=F.folder(s,index,false)
 local classes={0,0,0};local codeCounts,names={},{};local star,totalPower,damageChips,totalMB=0,0,0,0
 for _,c in ipairs(chips) do
  if c.kindId<=2 then classes[c.kindId+1]=classes[c.kindId+1]+1 end
  codeCounts[c.code]=(codeCounts[c.code] or 0)+1;names[c.id]=(names[c.id] or 0)+1
  if c.code=='*' then star=star+1 end
  if c.power>0 and c.power<10000 then totalPower=totalPower+c.power;damageChips=damageChips+1 end
  totalMB=totalMB+c.mb
 end
 local codes={};for code,n in pairs(codeCounts) do codes[#codes+1]={label=code,value=tostring(n),count=n} end
 table.sort(codes,function(a,b) return a.count>b.count end)
 local distinct=0;for code,_ in pairs(codeCounts) do if code~='*' then distinct=distinct+1 end end
 local dupe={};for id,n in pairs(names) do if n>1 then dupe[#dupe+1]=row(C.name(id),n..' copies') end end
 table.sort(dupe,function(a,b) return a.label<b.label end)
 local warnings={};local ml,gl=mem.u8(s.ns+11),mem.u8(s.ns+12)
 if #chips~=30 then warnings[#warnings+1]=row('Folder unavailable','Choose an unlocked folder') end
 if classes[2]>ml then warnings[#warnings+1]=row('Mega limit exceeded',classes[2]..' / '..ml) end
 if classes[3]>gl then warnings[#warnings+1]=row('Giga limit exceeded',classes[3]..' / '..gl) end
 if distinct>3 then warnings[#warnings+1]=row('Code diversity',distinct..' letter codes','A wide code spread can reduce same-turn chip chains.') end
 if #warnings==0 then warnings[1]=row('Folder scan','No count/limit warnings','This is a composition check; special per-chip duplicate rules remain the game’s responsibility.') end
 out.analysis={folder=index+1,total=#chips,standard=classes[1],mega=classes[2],giga=classes[3],megaLimit=ml,gigaLimit=gl,
  codes=distinct,stars=star,totalMB=totalMB,avgDamage=damageChips>0 and math.floor(totalPower/damageChips) or 0}
 out.codeCounts,out.duplicates,out.folderWarnings=codes,dupe,warnings
 local id=math.floor(C.clamp(tonumber(u.chip) or 1,1,410));local copies=names[id] or 0;local draw={}
 for n=5,10 do
  local miss=1;for k=0,n-1 do miss=miss*math.max(0,30-copies-k)/(30-k) end
  draw[#draw+1]=row(n..' chip draw',C.percent(1-miss,1))
 end
 out.drawOdds=draw;out.drawChip=C.name(id)..' / '..copies..' copies in this folder'
end
function F.mission(s,u,out)
 local hint,ok,trail=T.hint(s)
 out.chapterLabel=string.format('CURRENT OPERATION / STORY %02X',s.chapter)
 out.chapterCode=string.format('%02X / BANK %d / SCRIPT %d',s.chapter,s.hintBank,s.hintScript)
 out.objective=hint~='' and hint or 'No reliable advice text is available in this state. Use L in the game, or inspect an active request below.'
 out.hintConfidence=(ok and hint~='') and 'LIVE GAME ADVICE / RESOLVED FROM CURRENT FLAGS' or 'PARTIAL OR UNAVAILABLE / CHECK IN-GAME L ADVICE'
 out.hintTrace=trail
 F.requests(s,u,out)
 local active={};for _,r in ipairs(out.allRequests or {}) do if r.active and not r.done then active[#active+1]=r end end
 out.activeRequests=active
end
function F.requests(s,u,out)
 local get=T.source(C.cfg.requestNames,true);local count=0
 if get then count=(get(0)|(get(1)<<8))//2 end
 count=math.min(count,48)
 local all,shown={},{};local done,posted=0,0;local showAll=u.showLocked==true
 for id=0,count-1 do
  local name=T.read(C.cfg.requestNames,id,s,true,true)
 if name~='' and not name:find('XXXXXXXX',1,true) then
   local r={id=id,name=name,posted=C.flag(0x1b60+id),fresh=C.flag(0x1ba0+id),active=C.flag(0x1be0+id),done=C.flag(0x1c20+id),objectiveMet=C.flag(0x1c60+id),rank=mem.u8(C.cfg.requestRanks+id)+1}
   r.value=r.done and 'COMPLETE' or (r.active and (r.objectiveMet and 'REPORT BACK' or 'ACTIVE') or (r.posted and 'POSTED' or 'NOT POSTED'))
   r.note='Rank '..r.rank..(r.fresh and ' / new post' or '')..(id>=25 and ' / extra ROM job; may be unavailable in USA' or '')
   if r.done then done=done+1 end;if r.posted then posted=posted+1 end
   all[#all+1]=r;if showAll or r.posted or r.active or r.done then shown[#shown+1]=r end
  end
 end
 table.sort(shown,function(a,b) local aa=a.active and not a.done;local bb=b.active and not b.done;if aa~=bb then return aa end;return a.id<b.id end)
 out.allRequests=all;out.requests=shown;out.requestSummary=done..' Complete / '..posted..' Posted'
 out.requestVisibility=showAll and 'ALL ROM ENTRIES / SOME ARE UNUSED OR UNAVAILABLE IN USA' or 'POSTED REQUESTS / TAP REVEAL TO SEE ALL ROM ENTRIES'
 local id=math.floor(C.clamp(tonumber(u.request) or 0,0,math.max(0,count-1)))
 local chosen
 for _,r in ipairs(all) do if r.id==id then chosen=C.copy(r) end end
 chosen=chosen or {id=id,name='Request',value='UNAVAILABLE'}
 local desc,complete=T.read(C.cfg.requestDetails,id,s,true,true)
 chosen.description=desc~='' and desc or 'No request text could be decoded.'
 chosen.textStatus=complete and 'ORIGINAL REQUEST TEXT' or 'PARTIAL REQUEST TEXT / VERIFY IN THE GAME'
 chosen.flags=string.format('POST %04X · NEW %04X · ACTIVE %04X · DONE %04X · GOAL %04X',0x1b60+id,0x1ba0+id,0x1be0+id,0x1c20+id,0x1c60+id)
 out.requestDetail=chosen
end
function F.inventory(s,u,out)
 local sub,keys,upgrades={},{},{}
 for id=0,143 do
  local qty=C.item(id)
  if (id>=128 and id<=133) or qty>=0 then
   local name=C.text(C.cfg.itemNames,id)
   if name~='' and name~='?' then
    local r={id=id,label=name,value=tostring(qty),qty=qty}
    if id>=128 then sub[#sub+1]=r elseif id>=112 and id<=117 then upgrades[#upgrades+1]=r else keys[#keys+1]=r end
   end
  end
 end
 out.subchips,out.keyItems,out.upgradeItems=sub,keys,upgrades
 out.subCapacity=C.item(117)
 out.itemNote='Live inventory counts. Zero-count key items are hidden. SubChip capacity: '..out.subCapacity..' each.'
end
function F.progress(s,u,out)
 local lib,counts,totals=F.librarySummary(s)
 out.collection=lib;out.progressRows={
  row('HP Memories',C.item(112),'Base HP '..mem.u16(s.stats+62)..' / NaviCust bonus '..(mem.u16(s.stats+66)-mem.u16(s.stats+62))),
  row('ExpMemry',C.item(113)),row('RegUP 1 / 2 / 3',C.item(114)..' / '..C.item(115)..' / '..C.item(116)),
  row('SubChip capacity',C.item(117)..' each'),row('Regular memory',mem.u8(s.ns+9)..' MB'),
  row('Unlocked folders',s.numFolders),row('Beast Out',C.flag(0xe0) and 'UNLOCKED' or 'LOCKED')}
 F.requests(s,u,out)
 out.collectionRequests=out.requestSummary
end
local colors={[0]='#18313e',[1]='#e7edf3',[2]='#f9d36a',[3]='#f2a1d2',[4]='#ec6b6b',[5]='#6bb9ef',[6]='#7bd29a'}
function F.navicust(s,u,out)
 local grid,parts={},{};local p=C.ptr(0x5c);local gp=C.ptr(0x58)
 if not (p and gp) then out.ncpParts={};out.ncpGrid={};return end
 local slots={}
 for i=0,24 do
  local a=p+i*8;local id=mem.u8(a)
  if id>0 and id<188 then
   local d=C.cfg.ncpData+id*16;local color=mem.u8(d+3)
   local part={slot=i+1,id=id,label=C.text(C.cfg.ncpNames,id//4),color=colors[color] or colors[0],
    solid=mem.u8(d+1)==0,col=mem.u8(a+3),row=mem.u8(a+4),rotation=mem.u8(a+5),compressed=mem.u8(a+6)~=0}
   part.value=string.format('(%d,%d) / %d°%s',part.col,part.row,part.rotation*90,part.compressed and ' / SMALL' or '')
   part.note=part.solid and 'Program / command-line placement matters' or 'Plus part / command-line contact can create a bug'
   slots[i+1]=part;parts[#parts+1]=part
  end
 end
 for y=0,6 do for x=0,6 do
  local slot=mem.u8(gp+y*7+x);local part=slots[slot];local used=part~=nil
  grid[#grid+1]={label=used and tostring(slot) or (y==3 and '─' or '·'),color=used and part.color or (y==3 and '#3c6372' or '#142d3b'),
   ink=used and '#081823' or '#8aabba',outer=x==0 or x==6 or y==0 or y==6}
 end end
 out.ncpGrid,out.ncpParts=grid,parts
 out.ncpSummary=#parts..' Placed Parts / 7 × 7 Grid'
 local id=math.floor(C.clamp(tonumber(u.ncp) or (parts[1] and parts[1].id) or 4,1,187))
 local name=C.text(C.cfg.ncpNames,id//4);local desc,complete=T.read(C.cfg.ncpDesc,id//4,s,false,true)
 out.ncpDetail={name=name,description=desc~='' and desc or 'No description available.',status=complete and 'ROM PROGRAM DESCRIPTION' or 'PARTIAL ROM DESCRIPTION'}
end
function F.navi(s,u,out)
 local ns=s.ns;local boost=mem.u16(s.stats+66)-mem.u16(s.stats+62)
 out.naviStats={row('Attack',mem.u8(ns+1)+1),row('Rapid',mem.u8(ns+2)+1),row('Charge',mem.u8(ns+3)+1),
 row('Base / effective HP',mem.u16(ns+62)..' / '..mem.u16(ns+66)),row('MegaMan HP bonus',boost),row('Regular memory',mem.u8(ns+9)..' MB'),
 row('Custom / Mega / Giga',mem.u8(ns+10)..' / '..mem.u8(ns+11)..' / '..mem.u8(ns+12))}
 out.abilities={};for _,r in ipairs({{'FloatShoes',27},{'AirShoes',28},{'UnderShirt',29},{'SuperArmor',35},{'Humor',37}}) do
  out.abilities[#out.abilities+1]=row(r[1],mem.u8(ns+r[2])>0 and 'ON' or 'OFF')
 end
 out.bugs={};for _,r in ipairs({{'HP drain',24},{'Custom HP bug',25},{'Damage HP bug',22},{'Emotion bug',36},{'Movement bug',49},{'Custom bug delay',99}}) do
  local n=mem.u8(ns+r[2]);if n>0 then out.bugs[#out.bugs+1]=row(r[1],n) end
 end
 out.crosses={};local first=C.cfg.version=='Gregar' and 1 or 6
 local beast=u.fusionMode=='beast';out.fusionIsCross=not beast;out.fusionIsBeast=beast;out.fusionHeading=beast and 'Cross Beast Fusions' or 'Cross Forms'
 local names={'Heat','Elec','Slash','Erase','Charge','Spout','Tomahawk','Tengu','Ground','Dust'}
 for id=first,first+4 do local unlocked=C.flag(0xe1+id) and (not beast or C.flag(0xe0));out.crosses[#out.crosses+1]={label=names[id]..(beast and ' Beast' or ' Cross'),value=unlocked and 'UNLOCKED' or 'LOCKED',icon=C.gameArt('form'..(beast and id+12 or id)),locked=not unlocked,note=string.format('Cross unlock flag %04X',0xe1+id)} end
 out.beastUnlock=C.flag(0xe0) and 'BEAST OUT UNLOCKED' or 'BEAST OUT LOCKED'
end
function F.battle(s,u,out)
 out.inBattle=s.battle;out.battleState=s.battle and 'Live Battle' or 'No Active Battle'
 out.enemies={};out.allies={};out.panels={};out.battleHp=s.hp;out.battleMaxHp=s.maxHp
 out.customGauge=0;out.beastTurns='—';out.form='Normal'
 if not s.battle then return end
 local occupied={}
 local bs=C.ptr(0x18)
 if not bs then return end
 for i=0,7 do
  local a=mem.u32(bs+0x80+i*4)
  if C.ram(a) and a+0xd8<=0x02040000 then
  local flags=mem.u8(a);local maxhp=mem.u16(a+38)
  local x,y=mem.u8(a+18),mem.u8(a+19);local side=mem.u8(a+22)
  if (flags&1)~=0 and maxhp>0 and maxhp<=65535 and x>=1 and x<=6 and y>=1 and y<=3 and side<=1 then
   local hp=mem.u16(a+36);local id=mem.u16(a+40)
   local name=C.text(id<=255 and C.cfg.virusNames or C.cfg.enemyNaviNames,id&255)
   local actor={label=side==0 and (i==0 and s.navi or 'ALLY') or (name~='' and name or ('ENEMY '..tostring(#out.enemies+1))),hp=hp,maxHp=maxhp,
    value=hp..' / '..maxhp,marker=side==1 and tostring(#out.enemies+1) or '',note=string.format('Panel %d, %d',x,y)}
   if side==1 then out.enemies[#out.enemies+1]=actor else out.allies[#out.allies+1]=actor;if i==0 then out.battleHp,out.battleMaxHp=hp,maxhp end end
   occupied[y*8+x]={label=side==0 and (i==0 and '' or 'A') or tostring(#out.enemies),player=i==0 and side==0,enemy=side==1}
  end
 end end
 for y=1,3 do for x=1,6 do local p=occupied[y*8+x] or {};out.panels[#out.panels+1]={label=p.label or '',player=p.player==true,enemy=p.enemy==true,occupied=p.label and p.label~='' or false,texture='asset:panel-'..(x<=3 and 'red' or 'blue')..'-'..(y-1)..'.png'} end end
 out.customGauge=C.clamp(mem.u16(0x020352a0),0,0x4000)
 local ns=0x0203ce00
 local counter=mem.u8(ns+33)
 out.beastTurns=counter<=3 and counter or string.format('STATE %02X',counter)
 local form=mem.u8(ns+44)
 local forms={[0]='Normal','Heat Cross','Elec Cross','Slash Cross','Erase Cross','Charge Cross','Spout Cross','Tomahawk Cross','Tengu Cross','Ground Cross','Dust Cross','Gregar Beast','Falzar Beast','Heat Beast','Elec Beast','Slash Beast','Erase Beast','Charge Beast','Spout Beast','Tomahawk Beast','Tengu Beast','Ground Beast','Dust Beast','Gregar Beast Over','Falzar Beast Over'}
 out.form=forms[form] or ('Form '..form)
 local art=s.naviId>0 and C.gameArt('navi'..s.naviId) or C.gameArt('form'..(form==23 and 11 or (form==24 and 12 or form)));out.activeFormArt=art~='' and art or C.gameArt('form0')
 for _,p in ipairs(out.panels) do p.icon=out.activeFormArt end
 out.battleAbilities={row('Beast turns',out.beastTurns),row('Custom gauge',C.percent(out.customGauge,0x4000)),row('Transformation',out.form),row('Battle mood (raw)',mem.u8(ns+14)),row('Chips held',mem.u8(0x0203a9b0+26))}
end
function F.atlas(s,u,out)
 local group=math.floor(C.clamp(tonumber(u.atlasGroup) or (s.group>=128 and s.group-128+7 or s.group),0,29))
 local g=group<7 and group or group-7+128;local mp=mem.u32(C.cfg.mapTable+group*4);local rooms={}
 if C.rom(mp) then for n=0,15 do local id=mem.u8(mp+n);if id<244 then
  rooms[#rooms+1]={label=C.text(C.cfg.mapNames,id),value=string.format('%02X:%02X',g,n),note=g==s.group and n==s.area and 'YOU ARE HERE' or 'ROM atlas entry',current=g==s.group and n==s.area}
 end end end
 out.atlasRooms=rooms;out.atlasLabel=string.format('GROUP %02X / %s',g,g>=128 and 'CYBERWORLD' or 'REAL WORLD')
 out.warps={};local warp=C.ptr(0x14)
 if warp and not s.battle then
  local a=mem.u32(warp+20)
  if C.rom(a) then for i=0,23 do
   local r=a+i*16;local dg,dn,typ,face=mem.u8(r),mem.u8(r+1),mem.u8(r+2),mem.u8(r+3)
   if mem.u32(r)==0 or face>7 or (dg>6 and (dg<128 or dg>150)) or dn>15 then break end
   out.warps[#out.warps+1]={label=C.location(dg,dn),value=string.format('%02X:%02X',dg,dn),note='Destination in current area warp table / gates and story conditions may apply'}
  end end
 end
 out.arrival=string.format('Stored arrival: X %d / Y %d / Z %d',mem.u32(s.gs+36)>>16,mem.u32(s.gs+40)>>16,mem.u32(s.gs+44)>>16)
end
local session={last=nil,events={},flags={},started=nil,battles=0,netZ=0,netBug=0,progress=nil}
local function event(s,label,value)
 table.insert(session.events,1,{label=label,value=tostring(value),note=C.frames(s.frames)})
 if #session.events>40 then table.remove(session.events) end
end
function F.session(s,u,out)
 local last=session.last
 if not session.started or (last and s.frames<last.frames) then
  session.started=s.frames;session.events={};session.battles=0;session.netZ=0;session.netBug=0;session.progress=nil
  event(s,'PET connected',s.location)
 elseif last then
  if s.location~=last.location then event(s,'Area',s.location) end
  if s.chapter~=last.chapter then event(s,'Story advanced',string.format('%02X → %02X',last.chapter,s.chapter)) end
  if s.zenny~=last.zenny then session.netZ=session.netZ+s.zenny-last.zenny;event(s,'Zenny',string.format('%+d',s.zenny-last.zenny)) end
  if s.bugfrags~=last.bugfrags then session.netBug=session.netBug+s.bugfrags-last.bugfrags;event(s,'BugFrags',string.format('%+d',s.bugfrags-last.bugfrags)) end
  if s.battle and not last.battle then session.battles=session.battles+1;event(s,'Battle started',s.location) end
  if not s.battle and last.battle then event(s,'Battle ended',s.location) end
 end
 session.last={frames=s.frames,chapter=s.chapter,location=s.location,zenny=s.zenny,bugfrags=s.bugfrags,battle=s.battle}
 local progress={}
 for _,id in ipairs({112,113,114,115,116,117}) do
  local key='i'..id;progress[key]=C.item(id)
  if session.progress and progress[key]>session.progress[key] then event(s,'Upgrade acquired',C.text(C.cfg.itemNames,id)..' +'..(progress[key]-session.progress[key])) end
 end
 for id=0,34 do
  local key='r'..id;progress[key]=C.flag(0x1c20+id)
  if session.progress and progress[key] and not session.progress[key] then event(s,'Request completed',T.read(C.cfg.requestNames,id,s,true,true)) end
 end
 for id=0xe0,0xeb do
  local key='c'..id;progress[key]=C.flag(id)
  if id~=0xe1 and session.progress and progress[key] and not session.progress[key] then event(s,'Navi unlock',id==0xe0 and 'Beast Out' or (C.naviNames[id-0xe1]..' Cross')) end
 end
 session.progress=progress
 out.sessionRows={row('Connected play time',C.frames(s.frames-session.started)),row('Battles entered',session.battles),row('Net Zenny',string.format('%+d',session.netZ)),row('Net BugFrags',string.format('%+d',session.netBug))}
 out.sessionLog=session.events
end
function F.flags(s,u,out)
 local start=math.floor(C.clamp(tonumber(u.flagPage) or 0,0,361))*32
 local rows={};for id=start,math.min(start+31,0x2d3f) do rows[#rows+1]=row(string.format('%04X',id),C.flag(id) and 'SET' or 'CLEAR') end
 out.flags=rows;out.flagLabel=string.format('%04X — %04X / READ ONLY',start,start+31)
 local ptrs={};for _,r in ipairs({{'Game state',60},{'Event flags',68},{'Chip folders',72},{'Chip pack',76},{'Inventory',80},{'Navi stats',116}}) do
  local p=C.ptr(r[2]);ptrs[#ptrs+1]=row(r[1],p and string.format('%08X',p) or 'UNAVAILABLE')
 end
 out.pointerRows=ptrs
end
function F.tools(s,u,out)
 local id=math.floor(C.clamp(tonumber(u.chip) or 1,1,410));local ch=C.chip(id)
 local boost=math.floor(C.clamp(tonumber(u.boost) or 0,0,100));local hits=math.floor(C.clamp(tonumber(u.hits) or 1,1,10))
 local synchro=u.synchro==true and 2 or 1;local weak=u.weakness==true and 2 or 1
 out.calcChip=ch.name;out.calcBase=ch.power;out.calcBoost=boost;out.calcHits=hits
 out.calcDamage=(ch.power+boost)*hits*synchro*weak
 out.calcFormula=string.format('(%d + %d) × %d hits × %d Synchro × %d weakness',ch.power,boost,hits,synchro,weak)
 out.calcSynchro=synchro==2 and 'ON' or 'OFF';out.calcWeakness=weak==2 and 'ON' or 'OFF'
 F.analysis(s,u,out)
end
function F.chipDetail(s,u,out)
 local id=math.floor(C.clamp(tonumber(u.chip) or 1,1,410));local c=C.chip(id,u.chipCode,true)
 c.art=C.art(id,true);c.artCaption=id>=320 and id<=349 and 'First Ingredient Artwork' or 'Original Chip Artwork';c.registered=id<=320 and C.flag(0x1e20+id);c.libraryStatus=id>=320 and id<=349 and (C.flag(0x1f60+id-320) and 'P.A. RECORDED' or 'P.A. NOT YET RECORDED') or (c.registered and 'REGISTERED' or 'MISSING FROM LIBRARY')
 c.stock,c.totalStock=F.stock(s,id);c.inFolders=F.folderCopies(s,id)
 local ptr=mem.u32(C.cfg.descPointers+(id//256)*4)
 local desc,ok=T.read(ptr,id%256,s,false,true)
 c.description=desc~='' and desc or 'Description unavailable for this entry.';c.descStatus=ok and 'ROM CHIP DESCRIPTION' or 'PARTIAL ROM CHIP DESCRIPTION'
 out.detail=c
 F.shops(s,{shopMode="selected",chip=id,shopPage=0},out)
end
function F.pa(s,u,out)
 local folder=F.folder(s,math.floor(C.clamp(tonumber(u.folder) or s.equipped,0,2)),false)
 local counts={};for _,c in ipairs(folder) do counts[c.id]=(counts[c.id] or 0)+1 end
 local all,ready={},{};local usedIds,totalIds={},{}
 local function legal(id) for _,r in ipairs(C.cfg.legalRanges) do if id>=r[1] and id<=r[2] then return true end end;return false end
 for i=0,63 do
  local a=mem.u32(C.cfg.paTable+i*4)
  if not C.rom(a) then break end
  local n,kind,id=mem.u8(a),mem.u8(a+1),mem.u16(a+2)
  if n<3 or n>5 or id<320 or id>349 then break end
  local needed,parts={},{};local available=true
  if kind==0 then
   local ing=mem.u16(a+4);needed[ing]=n;parts[1]=n..' × '..C.name(ing);available=legal(ing)
  elseif kind==4 then
   for k=0,n-1 do local ing=mem.u16(a+4+k*2);needed[ing]=(needed[ing] or 0)+1;parts[#parts+1]=C.name(ing);if not legal(ing) then available=false end end
  else available=false end
  local deficit=0;for ing,qty in pairs(needed) do deficit=deficit+math.max(0,qty-(counts[ing] or 0)) end
  local compatible=false
  if deficit==0 then
   for letter=0,25 do
    local ok=true
    if kind==0 then
     if letter>23 then ok=false else
      local ing=mem.u16(a+4);local have={};local stars=0
      for _,c in ipairs(folder) do if c.id==ing then if c.code=='*' then stars=stars+1 else have[c.code]=(have[c.code] or 0)+1 end end end
      local missing=0;for k=0,n-1 do if not have[C.code(letter+k)] then missing=missing+1 end end
      ok=missing<=1 and missing<=stars
     end
    else
     for ing,qty in pairs(needed) do
      local have=0;for _,c in ipairs(folder) do if c.id==ing and (c.code==C.code(letter) or c.code=='*') then have=have+1 end end
      if have<qty then ok=false;break end
     end
    end
    if ok then compatible=true;break end
   end
  end
  local recorded=C.flag(0x1f60+id-320)
  local r={id=id,artId=mem.u16(a+4),label=C.name(id),value=compatible and 'FOLDER READY' or (deficit==0 and 'CHECK CODES' or ('NEED '..deficit)),
   note=table.concat(parts,' → ')..' / '..(kind==0 and 'consecutive codes, at most one *' or 'matching code; * can substitute'),
   state=recorded and 'RECORDED' or 'NOT RECORDED',available=available}
  if not available then r.note=r.note..' / includes unavailable USA or opposite-version ingredient' end
  if available then totalIds[id]=true;if recorded then usedIds[id]=true end end
  if available or u.showLocked==true then all[#all+1]=r end
  if compatible and available then ready[#ready+1]=r end
 end
 out.paRecipes=all;out.paReady=ready
 local total,used=0,0;for _ in pairs(totalIds) do total=total+1 end;for _ in pairs(usedIds) do used=used+1 end
 out.paSummary=used..' / '..total..' Advances Recorded / '..#ready..' Ready In This Folder'
end
-- Stock is read from the live toolkit. ROM defaults identify rows even after depletion.
function F.shops(s,u,out)
 local all={};local live=C.ptr(0x54);local mode=u.shopMode or 'missing';local selected=math.floor(C.clamp(tonumber(u.chip) or 1,1,410))
 local affordable,seen=0,{}
 out.shopModeLabel=({recovery='Recovery Items',current='Current Vendor',missing='MISSING CHIPS',selected='SELECTED: '..C.name(selected),upgrades='UPGRADE ITEMS',all='ALL SHOP STOCK'})[mode] or 'MISSING CHIPS'
 out.shopOffers={}
 for shop=0,17 do
  local def=C.cfg.shopTable+shop*16;local currency=mem.u32(def);local offset=mem.u32(def+8)
  local unit=currency==1 and ' BF' or ' Z';local wallet=currency==1 and s.bugfrags or s.zenny
  local refs={};local here=false
  for _,loc in ipairs(C.cfg.shopLocations[shop] or {}) do refs[#refs+1]=C.location(loc[1],loc[2]);if s.group==loc[1] and s.area==loc[2] then here=true end end
  local place=#refs>0 and table.concat(refs,' / ') or 'LOCATION UNRESOLVED'
  for j=0,7 do
   local a=C.cfg.shopDefaults+offset+j*8;local kind,id=mem.u8(a),mem.u16(a+2);local code=mem.u8(a+4)
   if kind>=1 and kind<=3 and mem.u8(a+1)>0 then
    local p=live and live+offset+j*8;local valid=p and p+8<=0x02040000 and mem.u8(p)==kind and mem.u16(p+2)==id and mem.u8(p+4)==code
    local qty=valid and mem.u8(p+1) or nil
    local price=mem.u16(valid and p+6 or a+6)*(currency==1 and 1 or 100)
    local missing=kind==2 and not C.flag(0x1e20+id)
    local blocked=kind==1 and id==112 and s.naviId~=0
    local fits=qty and qty>0 and wallet>=price and not blocked
    if missing and fits and not seen[id] then affordable=affordable+1;seen[id]=true end
    local name=kind==2 and (C.name(id)..' '..C.code(code)) or (kind==1 and C.text(C.cfg.itemNames,id) or C.text(C.cfg.ncpNames,(id+0x90)//4))
    local stock=qty==nil and 'STOCK UNAVAILABLE' or (qty==0 and 'SOLD OUT' or (qty==255 and 'UNLIMITED' or 'STOCK '..qty))
    local budget=blocked and 'MEGAMAN REQUIRED' or (wallet>=price and 'BUDGET FITS' or ('NEED '..(price-wallet)..unit))
    local label='SHOP '..string.format('%02d',shop)..' / '..place
    local entry={label=name,value=price..unit,note=label,state=stock..' · '..budget..(missing and ' · LIBRARY MISSING' or ''),id=id,chipId=kind==2 and id or 0,kind=kind,shop=shop,slot=j,price=price,quantity=qty or -1,currency=currency,affordable=fits==true,here=here,missing=missing,blocked=blocked,code=C.code(code)}
    if (mode=='recovery' and kind==1 and (id==128 or id==129)) or (mode=='current' and shop==tonumber(u.currentShop)) or (mode=='all') or (mode=='selected' and kind==2 and id==selected) or (mode=='upgrades' and kind==1 and id>=112 and id<=117) or ((mode=='missing' or mode==nil) and missing) then all[#all+1]=entry end
    if kind==2 and id==selected then out.shopOffers[#out.shopOffers+1]=row(price..unit..' / '..stock,place,budget..' · SHOP '..string.format('%02d',shop)) end
   end
  end
 end
 table.sort(all,function(a,b) if a.here~=b.here then return a.here end;if a.currency~=b.currency then return a.currency<b.currency end;if a.price~=b.price then return a.price<b.price end;if a.shop~=b.shop then return a.shop<b.shop end;return a.slot<b.slot end)
 out.shopRows,out.shopPageLabel=slice(all,u.shopPage,12)
 out.shopSummary=affordable..' unregistered chip IDs fit your current budget and have stock.'
 out.shopCount=#all
end
return F
